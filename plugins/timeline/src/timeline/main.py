"""The timeline plugin's program: one JSON request on stdin, one JSON answer on
the last line of stdout (reminiscor-director plugin API 1)."""

from __future__ import annotations

import json
import signal
import sys
from pathlib import Path

from . import edit as E
from . import media
from .media import MediaError, keep
from .render import render

OUT_EDIT = "edit.json"
OUT_VIDEO = "edit.mp4"


MEDIA = "media"


def _given(inputs: dict, kept: Path | None = None) -> dict[str, Path]:
    """The clips by name; with `kept`, each linked into that folder first."""
    named = E.name_sources([Path(p) for p in inputs.get("clips") or []], inputs.get("names"))
    return {n: keep(p, kept) for n, p in named.items()} if kept else named


def _read(path: str) -> dict:
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError) as e:
        raise E.EditError(f"{Path(path).name} is not JSON: {e}") from e


def load(inputs: dict, kept: Path | None = None) -> dict:
    """The edit to work on: the given one with its sources found, else a new
    one laid out from the clips."""
    given = _given(inputs, kept)
    if inputs.get("edit"):
        raw = _read(inputs["edit"])
        if not isinstance(raw, dict):
            raise E.EditError("the edit is not a JSON object")
        raw["sources"] = E.resolve(raw.get("sources") or {}, given)
        return E.check(raw)
    if not given:
        raise E.EditError("give --clips (and --names), or --edit with an earlier edit")
    return E.check(E.blank(E.resolve({}, given)))


def summary(e: dict) -> str:
    clips = sum(len(t["clips"]) for t in e["tracks"])
    used = sorted({c["src"] for t in e["tracks"] for c in t["clips"]})
    W, H = e["size"]
    s = (f"{E.length(e):.2f} s, {W}x{H} at {e['fps']:g} fps, {clips} clip(s) on "
         f"{sum(1 for t in e['tracks'] if t['clips'])} track(s) from {', '.join(used) or 'no source'}")
    if e["markers"]:
        s += "; markers: " + ", ".join(f"{m['at']:.2f} s{' ' + m['label'] if m['label'] else ''}"
                                       for m in e["markers"][:20])
    return s


def do_edit(req: dict) -> dict:
    from .server import open_editor

    e = load(req["inputs"], kept=Path(req["out_dir"]) / MEDIA)
    out = Path(req["out_dir"]) / OUT_EDIT
    out.write_text(json.dumps(E.for_disk(e), indent=1))
    how, final = open_editor(e, out, open_browser=bool(req["config"].get("open_browser", True)))
    if how == "cancelled":
        return {"error": "the creator cancelled in the editor: nothing saved"}
    note = summary(final)
    if how == "asked":
        note = "closed at Claude's request, with the page's last changes: " + note
    elif how == "closed":
        note = "the editor's page was closed without Done; kept its last autosave: " + note
    elif how == "timeout":
        note = "the editor ran out of time (55 min); kept its last autosave, run edit again to go on: " + note
    elif how == "unopened":
        return {"error": "the editor's page was never opened (15 min): see the plugin's log for its address"}
    missing = sorted(n for n, s in final["sources"].items() if s.get("missing"))
    if missing:
        note += f"; no file for {', '.join(missing)}: give them as --clips with --names to edit or render"
    return {"outputs": {"edit": OUT_EDIT}, "note": note[:2000]}


def do_render(req: dict) -> dict:
    inputs = req["inputs"]
    e = load(inputs)
    e = E.check(e, need_files=True)
    start = float(inputs.get("from_s") or 0.0)
    end = inputs.get("to_s")
    out = Path(req["out_dir"]) / OUT_VIDEO
    dur = render(e, out, quality=str(req["config"].get("quality", "high")), start=start,
                 end=float(end) if end is not None else None)
    note = f"rendered {dur:.2f} s" + (f" (from {start:g} s)" if start else "") + " of the edit: " + summary(e)
    return {"outputs": {"video": OUT_VIDEO}, "note": note[:2000]}


def do_add(req: dict) -> dict:
    """More clips for the editor `edit` has open, without closing it."""
    import urllib.request
    from .server import open_editors

    inputs = req["inputs"]
    named = E.name_sources([Path(p) for p in inputs.get("clips") or []], inputs.get("names"))
    if not named:
        raise E.EditError("give --clips (and --names) to add")
    editors = open_editors()
    if not editors:
        raise E.EditError("no timeline editor is open: run `edit` with these clips "
                          "(and --edit with the edit to go on with) instead")
    target = editors[0]
    folder = Path(target["out_dir"]) / MEDIA
    files = [{"name": n, "path": str(keep(p, folder))} for n, p in named.items()]
    req_ = urllib.request.Request(target["url"] + "add", data=json.dumps({"files": files}).encode(),
                                  headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req_, timeout=120) as r:
            got = json.loads(r.read())
    except urllib.error.HTTPError as e:
        got = json.loads(e.read() or b"{}")
    except OSError as e:
        raise E.EditError(f"the open editor didn't answer: {e}") from e
    if not got.get("ok"):
        raise E.EditError(f"the open editor refused the clips: {got.get('error', 'no reason given')}")
    note = f"added to the open editor's media: {', '.join(got['added'])}"
    renamed = [f"{n} as {a}" for n, a in zip(named, got["added"]) if n != a]
    if renamed:
        note += f" (names taken: {', '.join(renamed)})"
    if len(editors) > 1:
        note += f"; {len(editors)} editors are open, they went to the latest"
    return {"outputs": {"added": got["added"]}, "note": note}


def do_close(req: dict) -> dict:
    """Close the open editor as Done would: the page saves what it has, and
    the `edit` run returns the edit."""
    import time
    import urllib.request
    from .server import open_editors

    editors = open_editors()
    if not editors:
        raise E.EditError("no timeline editor is open")
    target = editors[0]
    r = urllib.request.Request(target["url"] + "close", data=b"{}", method="POST")
    try:
        with urllib.request.urlopen(r, timeout=10) as resp:
            json.loads(resp.read())
    except OSError as e:
        raise E.EditError(f"the open editor didn't answer: {e}") from e
    for _ in range(40):  # until the edit run has its answer: its registry entry goes
        if not any(i["url"] == target["url"] for i in open_editors()):
            break
        time.sleep(0.5)
    else:
        return {"outputs": {"closed": target["url"]},
                "note": "asked the editor to close; it hasn't finished yet: the edit run will return the edit"}
    note = "closed the editor; the edit run returns the edit (its last changes saved)"
    if len(editors) > 1:
        note += f"; {len(editors) - 1} more editor(s) still open"
    return {"outputs": {"closed": target["url"]}, "note": note}


def handle(req: dict) -> dict:
    cmd = req.get("command")
    if cmd == "edit":
        return do_edit(req)
    if cmd == "render":
        return do_render(req)
    if cmd == "add":
        return do_add(req)
    if cmd == "close":
        return do_close(req)
    raise E.EditError(f"no command {cmd!r}: edit, add, close or render")


def _stopped(signum, _frame) -> None:
    """Stopped (cancelled, the command cut off): ffmpeg stops with us and
    a half-written film goes."""
    print(f"timeline: stopped ({signal.Signals(signum).name}): stopping ffmpeg", file=sys.stderr, flush=True)
    media.stop_all()
    for p in list(media.partials):
        p.unlink(missing_ok=True)
    raise SystemExit(128 + signum)


def main() -> int:
    for name in ("SIGTERM", "SIGINT", "SIGHUP"):
        if hasattr(signal, name):
            signal.signal(getattr(signal, name), _stopped)
    try:
        req = json.loads(sys.stdin.read())
        answer = handle(req)
    except (E.EditError, MediaError) as e:
        print(f"timeline: {e}", file=sys.stderr)
        print(json.dumps({"error": str(e)}))
        return 1
    except (ValueError, KeyError, TypeError) as e:
        print(f"timeline: the request is not what the plugin API gives: {e!r}", file=sys.stderr)
        return 1
    print(json.dumps(answer))
    return 1 if "error" in answer else 0


if __name__ == "__main__":
    sys.exit(main())
