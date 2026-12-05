"""The editor: a page on 127.0.0.1 that this run serves until the creator
presses Done (or Cancel, or closes it, or the hour is nearly up).

Under /<token>/: the page, /state (the edit and its sources), /media/<name>
(a source file, with byte ranges for seeking), /still/<name>?t= (a frame),
/peaks/<name> (the sound's level), /rev (bumped when sources are added),
POST /save, /done, /cancel, /ping, /add (more sources, from the `add`
command while the page is open), /close (from the `close` command: the
page saves what it has and the run ends).

While it runs, a file in the registry folder says where it is, so `add`
finds it: {url, pid, out_dir, started}."""

from __future__ import annotations

import json
import mimetypes
import os
import secrets
import sys
import threading
import time
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib import resources
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from . import edit as E
from . import media

DEADLINE_S = 55 * 60
UNOPENED_S = 15 * 60
SILENT_S = 180
CLOSE_WAIT_S = 6  # how long a close waits for the page's last save


class Session:
    def __init__(self, edit: dict, out: Path):
        self.edit = edit
        self.out = out
        self.token = secrets.token_urlsafe(12)
        self.finished = threading.Event()
        self.how = ""
        self.last_ping = 0.0
        self.lock = threading.Lock()
        self.stills: dict[tuple[str, float], bytes] = {}
        self.peaks: dict[str, list[float]] = {}
        self.rev = 0
        self.closing = False

    def path_of(self, name: str) -> Path | None:
        s = self.edit["sources"].get(name)
        if not s or s.get("missing") or not s.get("path"):
            return None
        return Path(s["path"])

    def save(self, raw: dict) -> dict:
        raw = dict(raw)
        raw["sources"] = self.edit["sources"]  # the page can't change where files are
        checked = E.check(raw)
        with self.lock:
            self.edit = checked
            tmp = self.out.with_suffix(".tmp")
            tmp.write_text(json.dumps(E.for_disk(checked), indent=1))
            tmp.replace(self.out)
        return checked

    def add(self, files: list[dict]) -> list[str]:
        """New sources, probed, under names not taken yet; their names."""
        added = []
        probed = []
        for f in files:
            p = Path(str(f.get("path") or ""))
            if not p.is_absolute() or not p.is_file():
                raise E.EditError(f"no file {p}")
            probed.append((str(f.get("name") or "").strip() or E.name_of(p), p, media.probe(p)))
        with self.lock:
            sources = dict(self.edit["sources"])
            for base, p, info in probed:
                name, n = base, 2
                while name in sources:
                    if sources[name].get("path") == str(p):
                        break
                    name, n = f"{base}_{n}", n + 1
                sources[name] = {"path": str(p), **info.as_dict()}
                added.append(name)
            self.edit = {**self.edit, "sources": sources}
            tmp = self.out.with_suffix(".tmp")
            tmp.write_text(json.dumps(E.for_disk(self.edit), indent=1))
            tmp.replace(self.out)
            self.rev += 1
        return added

    def finish(self, how: str) -> None:
        if not self.finished.is_set():
            self.how = how
            self.finished.set()


def _page() -> bytes:
    return resources.files("timeline").joinpath("editor.html").read_bytes()


def make_handler(s: Session):
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, fmt, *args):  # quiet: stderr is the plugin's log
            pass

        def _send(self, code: int, body: bytes, ctype: str, extra: dict | None = None) -> None:
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store" if ctype.startswith(("application/json", "text/html"))
                             else "max-age=3600")
            for k, v in (extra or {}).items():
                self.send_header(k, v)
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)

        def _json(self, obj, code: int = 200) -> None:
            self._send(code, json.dumps(obj).encode(), "application/json")

        def _route(self) -> tuple[str, dict] | None:
            u = urlparse(self.path)
            parts = u.path.split("/", 2)
            if len(parts) < 2 or parts[1] != s.token:
                self._send(404, b"not found", "text/plain")
                return None
            return "/" + (parts[2] if len(parts) > 2 else ""), parse_qs(u.query)

        def do_HEAD(self):
            self.do_GET()

        def do_GET(self):
            r = self._route()
            if not r:
                return
            path, q = r
            try:
                if path == "/":
                    self._send(200, _page(), "text/html; charset=utf-8")
                elif path == "/rev":
                    self._json({"rev": s.rev, "closing": s.closing})
                elif path == "/state":
                    s.last_ping = time.time()
                    self._json({"rev": s.rev, "edit": E.for_disk(s.edit),
                                "sources": {n: {k: v for k, v in src.items() if k != "path"}
                                            for n, src in s.edit["sources"].items()}})
                elif path.startswith("/media/"):
                    self._media(unquote(path[7:]))
                elif path.startswith("/still/"):
                    name = unquote(path[7:])
                    p = s.path_of(name)
                    if not p:
                        return self._send(404, b"", "text/plain")
                    t = round(float((q.get("t") or ["0"])[0]) * 2) / 2
                    key = (name, t)
                    if key not in s.stills:
                        try:
                            s.stills[key] = media.still(p, t)
                        except media.MediaError:
                            s.stills[key] = media.still(p, 0) if t > 0 else b""
                    self._send(200 if s.stills[key] else 404, s.stills[key], "image/jpeg")
                elif path.startswith("/peaks/"):
                    name = unquote(path[7:])
                    p = s.path_of(name)
                    if not p:
                        return self._json([], 404)
                    if name not in s.peaks:
                        s.peaks[name] = media.peaks(p)
                    self._json({"per_second": 50, "peaks": s.peaks[name]})
                else:
                    self._send(404, b"not found", "text/plain")
            except (BrokenPipeError, ConnectionResetError):
                pass

        def _media(self, name: str) -> None:
            p = s.path_of(name)
            if not p or not p.is_file():
                return self._send(404, b"", "text/plain")
            size = p.stat().st_size
            ctype = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
            rng = self.headers.get("Range")
            start, end = 0, size - 1
            code = 200
            if rng and rng.startswith("bytes="):
                a, _, b = rng[6:].split(",")[0].partition("-")
                if a:
                    start = int(a)
                    end = int(b) if b else size - 1
                else:
                    start = max(0, size - int(b))
                end = min(end, size - 1)
                if start > end:
                    self.send_response(HTTPStatus.REQUESTED_RANGE_NOT_SATISFIABLE)
                    self.send_header("Content-Range", f"bytes */{size}")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                code = 206
            n = end - start + 1
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Content-Length", str(n))
            if code == 206:
                self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
            self.end_headers()
            if self.command == "HEAD":
                return
            with open(p, "rb") as f:
                f.seek(start)
                left = n
                while left > 0:
                    chunk = f.read(min(1 << 20, left))
                    if not chunk:
                        break
                    self.wfile.write(chunk)
                    left -= len(chunk)

        def do_POST(self):
            r = self._route()
            if not r:
                return
            path, _ = r
            n = int(self.headers.get("Content-Length") or 0)
            body = self.rfile.read(n) if n else b""
            try:
                if path == "/add":   # from the add command, not the page: no sign of the page being there
                    try:
                        names = s.add(json.loads(body or b"{}").get("files") or [])
                    except (E.EditError, media.MediaError, ValueError) as e:
                        return self._json({"ok": False, "error": str(e)}, 400)
                    return self._json({"ok": True, "added": names, "rev": s.rev})
                if path == "/close":  # from the close command: the page saves, else the last autosave stands
                    page_there = s.last_ping and time.time() - s.last_ping < 30
                    s.closing = True
                    self._json({"ok": True, "page": bool(page_there)})
                    if page_there:
                        threading.Timer(CLOSE_WAIT_S, s.finish, ("asked",)).start()
                    else:
                        s.finish("asked")
                    return
                s.last_ping = time.time()
                if path == "/ping":
                    return self._json({"ok": True})
                if path == "/cancel":
                    self._json({"ok": True})
                    return s.finish("cancelled")
                if path in ("/save", "/done"):
                    try:
                        saved = s.save(json.loads(body or b"{}"))
                    except (E.EditError, ValueError) as e:
                        return self._json({"ok": False, "error": str(e)}, 400)
                    self._json({"ok": True, "length": E.length(saved)})
                    if path == "/done":
                        s.finish("asked" if s.closing else "done")
                    return
                self._send(404, b"not found", "text/plain")
            except (BrokenPipeError, ConnectionResetError):
                pass

    return Handler


class _Server(ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, request, client_address):  # a page that went away mid-answer
        if not isinstance(sys.exc_info()[1], (ConnectionError, TimeoutError)):
            super().handle_error(request, client_address)


def registry() -> Path:
    """Where open editors say where they are: the plugin's own data folder."""
    base = os.environ.get("REMINISCOR_PLUGIN_DATA")
    return (Path(base) if base else Path.home() / ".reminiscor-timeline") / "sessions"


def open_editors() -> list[dict]:
    """The editors open now, the latest first; stale entries are removed."""
    import urllib.request
    found = []
    folder = registry()
    for f in folder.glob("*.json") if folder.is_dir() else []:
        try:
            info = json.loads(f.read_text())
            with urllib.request.urlopen(info["url"] + "rev", timeout=3) as r:
                r.read()
            found.append(info)
        except Exception:  # noqa: BLE001 - gone, unreadable or not answering: not open
            f.unlink(missing_ok=True)
    return sorted(found, key=lambda i: i.get("started", 0), reverse=True)


def open_editor(edit: dict, out: Path, *, open_browser: bool = True, port: int = 0,
                on_url=None) -> tuple[str, dict]:
    """Serve the editor until it's finished; how it ended and the last saved edit."""
    s = Session(E.check(edit), out)
    httpd = _Server(("127.0.0.1", port), make_handler(s))
    url = f"http://127.0.0.1:{httpd.server_address[1]}/{s.token}/"
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    print(f"timeline editor: {url}", file=sys.stderr, flush=True)
    entry = registry() / f"{s.token}.json"
    try:
        entry.parent.mkdir(parents=True, exist_ok=True)
        entry.write_text(json.dumps({"url": url, "pid": os.getpid(), "out_dir": str(out.parent),
                                     "started": time.time()}))
    except OSError as e:
        print(f"timeline: `add` won't find this editor: {e}", file=sys.stderr)
    if on_url:
        on_url(url)
    if open_browser:
        try:
            webbrowser.open(url)
        except Exception as e:  # noqa: BLE001 - only the log needs it
            print(f"could not open the browser: {e}", file=sys.stderr)
    began = time.time()
    try:
        while not s.finished.wait(2):
            now = time.time()
            if now - began > DEADLINE_S:
                s.finish("timeout")
            elif not s.last_ping and now - began > UNOPENED_S:
                s.finish("unopened")
            elif s.last_ping and now - s.last_ping > SILENT_S:
                s.finish("closed")
        time.sleep(2.0 if s.closing else 0.3)  # let the last answers reach the page
    finally:
        entry.unlink(missing_ok=True)
        httpd.shutdown()
        httpd.server_close()
    return s.how, s.edit
