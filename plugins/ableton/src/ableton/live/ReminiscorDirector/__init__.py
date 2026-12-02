# ReminiscorDirector: a MIDI Remote Script for the reminiscor-director
# `ableton` plugin.
#
# Based on the Remote Script of opendining/ableton-mcp-server
# (https://github.com/opendining/ableton-mcp-server, commit 1eb6287, MIT,
# Copyright (c) 2026 Tim Ridgely; see LICENSE-ableton-mcp-server).
# Changes: its own name; the port and a token come from settings.json next
# to this file (the plugin's `install` writes it), and a line without the
# token is refused; a socket timeout so a stuck client can't hold the bridge.
#
# Runs inside Live's Python. Accepts NDJSON over TCP on 127.0.0.1, runs
# Python against the Live Object Model on Live's main thread, and answers
# with the serialized result.

from __future__ import annotations

import hmac
import json
import os
import socket
import socketserver
import threading
import time
import traceback
from typing import TYPE_CHECKING

from _Framework.ControlSurface import ControlSurface

if TYPE_CHECKING:
    from typing import Any

NAME = "ReminiscorDirector"
DEFAULT_PORT = 16620
EXEC_TIMEOUT = 12  # seconds of Live's main thread one message may take
IDLE_TIMEOUT = 120  # seconds a connection may stay silent


def create_instance(c_instance: Any) -> ReminiscorDirector:
    return ReminiscorDirector(c_instance)


def _settings() -> dict:
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "settings.json")
    try:
        with open(path, encoding="utf-8") as f:
            got = json.load(f)
        return got if isinstance(got, dict) else {}
    except (OSError, ValueError):
        return {}


# ---- TCP layer (stdlib socketserver) ----


class _Handler(socketserver.StreamRequestHandler):
    """NDJSON messages from one client at a time."""

    timeout = IDLE_TIMEOUT

    def setup(self) -> None:
        super().setup()
        self.server.controller._active_conn = self.connection

    def finish(self) -> None:
        self.server.controller._active_conn = None
        super().finish()

    def handle(self) -> None:
        ctrl = self.server.controller
        while True:
            try:
                line = self.rfile.readline()
            except (socket.timeout, OSError):
                break
            if not line:
                break
            try:
                resp = ctrl._dispatch(line)
                self.wfile.write(json.dumps(resp, default=str).encode("utf-8") + b"\n")
                self.wfile.flush()
            except Exception as exc:
                ctrl._log(f"handler error: {exc}")
                try:
                    err = json.dumps({"status": "error", "error": str(exc)}).encode("utf-8") + b"\n"
                    self.wfile.write(err)
                    self.wfile.flush()
                except Exception:
                    break


class _Server(socketserver.TCPServer):
    allow_reuse_address = True


# ---- Control Surface ----


class ReminiscorDirector(ControlSurface):
    """Lets the reminiscor-director plugin run Python against the Live Object Model."""

    def __init__(self, c_instance: Any) -> None:
        ControlSurface.__init__(self, c_instance)
        self._tcp: _Server | None = None
        self._active_conn: socket.socket | None = None
        cfg = _settings()
        self._token = str(cfg.get("token") or "")
        port = int(cfg.get("port") or DEFAULT_PORT)
        if not self._token:
            self._log("no token in settings.json: run the plugin's install again; refusing all requests")
        try:
            srv = _Server(("127.0.0.1", port), _Handler)
            srv.controller = self
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            self._tcp = srv
            self._log(f"listening on 127.0.0.1:{port}")
            self.show_message(f"{NAME}: ready")
        except Exception as exc:
            self._log(f"failed to start on port {port}: {exc}")
            self.show_message(f"{NAME}: port {port} is busy")

    def disconnect(self) -> None:
        if self._active_conn:
            try:
                self._active_conn.close()
            except Exception:
                pass
        if self._tcp:
            self._tcp.shutdown()
            self._tcp.server_close()
        ControlSurface.disconnect(self)

    def _log(self, msg: object) -> None:
        self.log_message(f"{NAME}: {msg}")

    # ---- Message dispatch ----

    def _dispatch(self, raw: bytes) -> dict[str, Any]:
        try:
            msg = json.loads(raw)
        except (ValueError, UnicodeDecodeError):
            return {"status": "error", "error": "Malformed JSON"}
        if not isinstance(msg, dict):
            return {"status": "error", "error": "Malformed JSON"}

        given = str(msg.get("token") or "")
        if not self._token or not hmac.compare_digest(given.encode(), self._token.encode()):
            return {"status": "error", "error": "bad token", "auth": False}

        if msg.get("ping"):
            return {"status": "ok", "pong": True, "name": NAME}

        code = msg.get("code", "")
        if not code or not code.strip():
            return {"status": "error", "error": "No code provided"}

        return self._execute(code)

    # ---- Code execution ----

    def _execute(self, code: str) -> dict[str, Any]:
        """Run Python code on Live's main thread and return the result."""
        self._log(f"exec: {code[:200]}")

        try:
            scope = self._build_scope()
        except Exception as exc:
            return {"status": "error", "error": f"Scope unavailable: {exc}", "hint": "Live may still be loading."}

        multiline = "\n" in code.strip()
        done = threading.Event()
        container = [None]

        def on_main_thread():
            t0 = time.time()
            try:
                # An expression returns its value directly.
                try:
                    value = eval(code, scope)
                    container[0] = {"status": "ok", "result": serialize(value),
                                    "elapsed": round(time.time() - t0, 3)}
                    return
                except SyntaxError:
                    pass
                # Statements: read `result` if they set it.
                exec(code, scope)
                container[0] = {"status": "ok", "result": serialize(scope.get("result")),
                                "elapsed": round(time.time() - t0, 3)}
            except Exception as exc:
                self._log(f"error: {exc}")
                resp = {"status": "error", "error": str(exc), "traceback": traceback.format_exc()}
                if multiline:
                    resp["warning"] = "Multi-line code may have partially executed. Use song.undo() to roll back."
                container[0] = resp
            finally:
                done.set()

        try:
            self.schedule_message(0, on_main_thread)
        except (AssertionError, RuntimeError):
            on_main_thread()

        if done.wait(timeout=EXEC_TIMEOUT):
            return container[0]
        return {"status": "error", "error": f"Timed out after {EXEC_TIMEOUT}s",
                "warning": "Code may still be running on the main thread."}

    def _build_scope(self) -> dict[str, Any]:
        """The names every piece of code sees."""
        import Live

        song = self.song()
        app = self.application()
        bro = app.browser if app else None

        def find_track(name):
            """A track by name (case-insensitive), or None."""
            q = name.lower()
            for t in song.tracks:
                if t.name.lower() == q:
                    return t
            return None

        def load_to(track, parent, query):
            """Find a browser item and load it onto a track. Raises ValueError if not found."""
            item = find_item(parent, query)
            if item is None:
                raise ValueError(f"No loadable item matching {query!r}")
            song.view.selected_track = track
            bro.load_item(item)
            return item

        return {
            "song": song,
            "app": app,
            "tracks": song.tracks,
            "returns": song.return_tracks,
            "master": song.master_track,
            "browser": bro,
            "Live": Live,
            "MidiNoteSpecification": Live.Clip.MidiNoteSpecification,
            "find_item": find_item,
            "find_items": find_items,
            "find_track": find_track,
            "load_to": load_to,
            "log": self.log_message,
            "json": json,
            "time": time,
        }


# ---- Helpers in every scope ----


def find_items(parent: Any, query: str, max_depth: int = 5, limit: int = 20) -> list:
    """Loadable browser items matching query (case-insensitive), breadth-first:
    exact names first, then prefixes, then substrings."""
    q = query.lower()
    exact, prefix, substring = [], [], []
    queue = [(parent, 0)]
    while queue:
        node, depth = queue.pop(0)
        if depth > max_depth:
            continue
        try:
            for child in node.children:
                if child.is_loadable:
                    name = child.name.lower()
                    bare = name.rsplit(".", 1)[0] if "." in name else name
                    if bare == q:
                        exact.append(child)
                    elif bare.startswith(q):
                        prefix.append(child)
                    elif q in name:
                        substring.append(child)
                if hasattr(child, "children") and child.children:
                    queue.append((child, depth + 1))
        except (AttributeError, RuntimeError):
            pass
    return (exact + prefix + substring)[:limit]


def find_item(parent: Any, query: str, max_depth: int = 5) -> Any:
    """The best-matching loadable browser item, or None."""
    results = find_items(parent, query, max_depth=max_depth, limit=1)
    return results[0] if results else None


# ---- Serialization ----


def serialize(obj: Any, _depth: int = 0) -> Any:
    """Live API objects as JSON-ready values (4 levels deep at most)."""
    if _depth > 4:
        return str(obj)
    d = _depth + 1
    if obj is None or isinstance(obj, (bool, int, float, str)):
        return obj
    if isinstance(obj, bytes):
        return obj.decode("utf-8", errors="replace")
    if isinstance(obj, dict):
        return {str(k): serialize(v, d) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [serialize(x, d) for x in obj]
    if isinstance(obj, (set, frozenset)):
        return [serialize(x, d) for x in sorted(obj, key=str)]
    if hasattr(obj, "pitch") and hasattr(obj, "start_time"):
        try:
            return {"pitch": obj.pitch, "start_time": obj.start_time, "duration": obj.duration,
                    "velocity": obj.velocity, "mute": getattr(obj, "mute", False)}
        except Exception:
            return str(obj)
    if hasattr(obj, "name"):
        try:
            out = {"name": obj.name}
            for attr in ("value", "min", "max", "is_enabled", "is_active", "is_quantized"):
                if hasattr(obj, attr):
                    try:
                        out[attr] = serialize(getattr(obj, attr), d)
                    except Exception:
                        pass
            return out
        except Exception:
            return str(obj)
    try:
        return [serialize(x, d) for x in obj]
    except (TypeError, RuntimeError):
        return str(obj)
