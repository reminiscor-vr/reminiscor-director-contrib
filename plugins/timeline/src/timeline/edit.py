"""The edit: what the editor saves, what render reads.

{"timeline_version": 1, "size": [1080, 1920], "fps": 30,
 "sources": {"take-3-2": {"path": "/abs/file.mp4", "kind": "video", "duration": 5.0, ...}},
 "tracks": [{"id": "V1", "kind": "video", "clips": [{"src": "take-3-2", "at": 0, "in": 1.5, "out": 4}]},
            {"id": "A1", "kind": "audio", "clips": [...]}],
 "markers": [{"at": 2.5, "label": "drop"}]}

Video tracks are listed bottom to top: a later one is drawn over an earlier
one. A clip plays its source from `in` to `out` (seconds of the source) at
`speed`, starting at `at` on the timeline, so it lasts (out - in) / speed.
"""

from __future__ import annotations

import copy
import re
from pathlib import Path

from .media import Info, MediaError, probe

VERSION = 1
FITS = ("contain", "cover", "stretch")
CLIP_DEFAULTS = {"speed": 1.0, "gain_db": 0.0, "mute": False, "opacity": 1.0, "rect": None, "fit": "contain",
                 "fade_in": 0.0, "fade_out": 0.0}
RANGES = {"speed": (0.1, 10.0), "gain_db": (-60.0, 24.0), "opacity": (0.0, 1.0), "fade_in": (0.0, None),
          "fade_out": (0.0, None), "at": (0.0, None), "in": (0.0, None)}
CLIP_KEYS = {"src", "at", "in", "out", *CLIP_DEFAULTS}
IMAGE_SECONDS = 3.0
EPS = 1e-6


class EditError(Exception):
    """The edit is not what render reads; the text says where and what is valid."""


def name_of(path: Path) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "-", path.stem).strip("-") or "clip"


def name_sources(paths: list[Path], names: list[str] | None) -> dict[str, Path]:
    """Each clip's name: the given one, in order, else its file name; unique."""
    names = list(names or [])
    if len(names) > len(paths):
        raise EditError(f"{len(names)} names for {len(paths)} clips: give one --names per --clips, in order")
    out: dict[str, Path] = {}
    for i, p in enumerate(paths):
        given = str(names[i] or "").strip() if i < len(names) else ""
        base = re.sub(r"[^\w.-]+", "-", given).strip("-") or name_of(p)
        name, n = base, 2
        while name in out:
            name, n = f"{base}_{n}", n + 1
        out[name] = p
    return out


def clip_length(c: dict) -> float:
    return (c["out"] - c["in"]) / c["speed"]


def length(edit: dict) -> float:
    ends = [c["at"] + clip_length(c) for t in edit["tracks"] for c in t["clips"]]
    return max(ends, default=0.0)


def blank(sources: dict[str, dict]) -> dict:
    """A new edit: picture clips one after another on V1, sounds on A1."""
    first = next((s for s in sources.values() if s["kind"] in ("video", "image") and s.get("width")), None)
    size = [first["width"], first["height"]] if first else [1920, 1080]
    size = [max(2, size[0] // 2 * 2), max(2, size[1] // 2 * 2)]
    fpsrc = next((s for s in sources.values() if s["kind"] == "video" and s.get("fps")), None)
    fps = fpsrc["fps"] if fpsrc else 30
    fps = round(fps, 3) if 1 <= fps <= 120 else 30
    v1, a1 = [], []
    tv = ta = 0.0
    for name, s in sources.items():
        if s["kind"] in ("video", "image"):
            out = s["duration"] if s["kind"] == "video" else IMAGE_SECONDS
            v1.append({"src": name, "at": round(tv, 6), "in": 0.0, "out": out})
            tv += out
        else:
            a1.append({"src": name, "at": round(ta, 6), "in": 0.0, "out": s["duration"]})
            ta += s["duration"]
    return {"timeline_version": VERSION, "size": size, "fps": fps, "sources": sources,
            "tracks": [{"id": "V1", "kind": "video", "clips": v1}, {"id": "V2", "kind": "video", "clips": []},
                       {"id": "A1", "kind": "audio", "clips": a1}, {"id": "A2", "kind": "audio", "clips": []}],
            "markers": []}


def resolve(edit_sources: dict, given: dict[str, Path]) -> dict[str, dict]:
    """Every source with its file probed: a given clip by name wins, else the
    path the edit remembers. A source with no file is kept, marked missing."""
    out: dict[str, dict] = {}
    for name, s in (edit_sources or {}).items():
        path = given.get(name) or (Path(s["path"]) if isinstance(s, dict) and s.get("path") else None)
        if path and path.is_file():
            out[name] = {"path": str(path), **probe(path).as_dict()}
        else:
            out[name] = {**(s if isinstance(s, dict) else {}), "missing": True}
    for name, path in given.items():
        if name not in out:
            out[name] = {"path": str(path), **probe(path).as_dict()}
    return out


def _num(v, where: str) -> float:
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise EditError(f"{where}: {v!r} is not a number")
    return float(v)


def check(raw: dict, *, need_files: bool = False) -> dict:
    """The edit with defaults filled in, or EditError naming what is wrong."""
    if not isinstance(raw, dict) or not isinstance(raw.get("tracks"), list):
        raise EditError("not a timeline edit: it needs a `tracks` list")
    if raw.get("timeline_version", VERSION) != VERSION:
        raise EditError(f"timeline_version {raw.get('timeline_version')!r}: this plugin reads {VERSION}")
    e = copy.deepcopy(raw)
    e["timeline_version"] = VERSION
    size = e.get("size", [1920, 1080])
    if not (isinstance(size, list) and len(size) == 2 and all(isinstance(x, (int, float)) for x in size)
            and 16 <= size[0] <= 8192 and 16 <= size[1] <= 8192):
        raise EditError(f"size: {size!r}; give [width, height], 16 to 8192 each")
    e["size"] = [int(size[0]) // 2 * 2, int(size[1]) // 2 * 2]
    fps = _num(e.get("fps", 30), "fps")
    if not 1 <= fps <= 120:
        raise EditError(f"fps: {fps}; 1 to 120")
    e["fps"] = fps
    sources = e.get("sources") or {}
    if not isinstance(sources, dict):
        raise EditError("sources: give an object of name → {path, kind, duration}")
    e["sources"] = sources
    ids = set()
    for ti, t in enumerate(e["tracks"]):
        tw = f"tracks[{ti}]"
        if not isinstance(t, dict):
            raise EditError(f"{tw}: not an object")
        kind = t.get("kind") or ("audio" if str(t.get("id", "")).upper().startswith("A") else "video")
        if kind not in ("video", "audio"):
            raise EditError(f"{tw}.kind: {kind!r}; video or audio")
        t["kind"] = kind
        t["id"] = str(t.get("id") or f"{kind[0].upper()}{ti + 1}")
        if t["id"] in ids:
            raise EditError(f"{tw}.id: {t['id']} twice")
        ids.add(t["id"])
        t["mute"] = bool(t.get("mute", False))
        t["hidden"] = bool(t.get("hidden", False))
        clips = t.get("clips") or []
        if not isinstance(clips, list):
            raise EditError(f"{tw}.clips: not a list")
        for ci, c in enumerate(clips):
            cw = f"{t['id']} clip {ci + 1}"
            if not isinstance(c, dict):
                raise EditError(f"{cw}: not an object")
            extra = set(c) - CLIP_KEYS - {"id"}
            if extra:
                raise EditError(f"{cw}: unknown key(s) {', '.join(sorted(extra))}; a clip has "
                                f"{', '.join(sorted(CLIP_KEYS))}")
            src = c.get("src")
            if src not in sources:
                raise EditError(f"{cw}: source {src!r} is not in `sources` ({', '.join(sources) or 'none'})")
            s = sources[src]
            skind = s.get("kind")
            if kind == "video" and skind == "audio":
                raise EditError(f"{cw}: {src} is a sound; put it on an audio track")
            if kind == "audio" and skind == "image":
                raise EditError(f"{cw}: {src} is a picture; put it on a video track")
            for k, v in CLIP_DEFAULTS.items():
                c.setdefault(k, v)
            c.pop("id", None)
            for k in ("at", "in", "out", "speed", "gain_db", "opacity", "fade_in", "fade_out"):
                c[k] = _num(c.get(k, 0.0), f"{cw}.{k}")
            for k, (lo, hi) in RANGES.items():
                if c[k] < lo - EPS or (hi is not None and c[k] > hi + EPS):
                    raise EditError(f"{cw}.{k}: {c[k]:g}; {lo:g} to {hi:g}" if hi is not None
                                    else f"{cw}.{k}: {c[k]:g}; at least {lo:g}")
            if c["out"] <= c["in"] + EPS:
                raise EditError(f"{cw}: out ({c['out']:g}) must be after in ({c['in']:g})")
            dur = float(s.get("duration") or 0)
            if skind in ("video", "audio") and dur and c["out"] > dur + 0.05:
                raise EditError(f"{cw}: out {c['out']:g} s is past the end of {src} ({dur:g} s)")
            c["mute"] = bool(c["mute"])
            if c["fit"] not in FITS:
                raise EditError(f"{cw}.fit: {c['fit']!r}; one of {', '.join(FITS)}")
            if c["rect"] is not None:
                r = c["rect"]
                if not (isinstance(r, list) and len(r) == 4 and all(isinstance(x, (int, float)) for x in r)
                        and r[2] > 0 and r[3] > 0):
                    raise EditError(f"{cw}.rect: {r!r}; [x, y, width, height] as parts of the frame (0..1)")
            if c["fade_in"] + c["fade_out"] > clip_length(c) + EPS:
                raise EditError(f"{cw}: fades ({c['fade_in']:g} + {c['fade_out']:g} s) are longer than the clip "
                                f"({clip_length(c):.3f} s)")
        t["clips"] = sorted(clips, key=lambda c: c["at"])
    markers = e.get("markers") or []
    if not isinstance(markers, list):
        raise EditError("markers: not a list")
    for mi, m in enumerate(markers):
        if not isinstance(m, dict):
            raise EditError(f"markers[{mi}]: not an object")
        m["at"] = _num(m.get("at"), f"markers[{mi}].at")
        m["label"] = str(m.get("label") or "")
    e["markers"] = sorted(markers, key=lambda m: m["at"])
    if need_files:
        used = {c["src"] for t in e["tracks"] for c in t["clips"]}
        missing = sorted(n for n in used if sources[n].get("missing") or not sources[n].get("path"))
        if missing:
            raise EditError(f"no file for {', '.join(missing)}: pass each as --clips with --names <its name>, "
                            "in the same order")
    return e


def for_disk(edit: dict) -> dict:
    """The edit as saved: sources keep only what describes them."""
    e = copy.deepcopy(edit)
    keep = ("path", "kind", "duration", "width", "height", "fps", "audio")
    e["sources"] = {n: {k: s[k] for k in keep if k in s} for n, s in e.get("sources", {}).items()}
    return e


__all__ = ["EditError", "MediaError", "Info", "check", "blank", "resolve", "name_sources", "for_disk", "length",
           "clip_length"]
