"""An edit cut and assembled into one MP4 by one ffmpeg run.

Picture: a black frame of the edit's size, then every visible clip of the
video tracks overlaid on it, bottom track first, each scaled into its rect
(the whole frame by default) with its opacity and fades. Sound: every clip
of the audio tracks, and the video tracks' clips' own sound, each at its
speed (pitch kept), level and fades, summed."""

from __future__ import annotations

import sys
from pathlib import Path

from . import media
from .edit import EditError, clip_length, length

RATE = 48000
CRF = {"high": ("18", "medium"), "medium": ("23", "medium"), "draft": ("28", "veryfast")}


def _n(v: float) -> str:
    return f"{v:.6f}".rstrip("0").rstrip(".") or "0"


def atempo(speed: float) -> list[str]:
    parts = []
    while speed > 2.0 + 1e-9:
        parts.append("atempo=2")
        speed /= 2.0
    while speed < 0.5 - 1e-9:
        parts.append("atempo=0.5")
        speed /= 0.5
    if abs(speed - 1.0) > 1e-9:
        parts.append(f"atempo={_n(speed)}")
    return parts


def _window(clip: dict, start: float, end: float) -> dict | None:
    """The clip cut to [start, end) of the timeline and moved to start at 0."""
    s, d = clip["at"], clip_length(clip)
    a, b = max(s, start), min(s + d, end)
    if b - a <= 1e-4:
        return None
    c = dict(clip)
    c["in"] = clip["in"] + (a - s) * clip["speed"]
    c["out"] = clip["in"] + (b - s) * clip["speed"]
    c["at"] = a - start
    # fades stay where they were on the timeline: drop what was cut off
    c["fade_in"] = max(0.0, clip["fade_in"] - (a - s))
    c["fade_out"] = max(0.0, clip["fade_out"] - (s + d - b))
    return c


def command(edit: dict, out: Path, *, quality: str = "high", start: float = 0.0, end: float | None = None,
            encoder: str = "libx264") -> tuple[list[str], float]:
    """The ffmpeg argv and the film's length."""
    total = length(edit)
    end = total if end is None else min(end, total)
    dur = end - start
    if dur <= 1e-3:
        raise EditError("nothing to render: the edit is empty" if total <= 0
                        else f"nothing between {start:g} and {end:g} s (the edit is {total:.2f} s)")
    W, H = edit["size"]
    fps = edit["fps"]
    sources = edit["sources"]
    args = [media.ffmpeg(), "-hide_banner", "-v", "error", "-nostdin", "-y"]
    graph: list[str] = [f"color=c=black:s={W}x{H}:r={_n(fps)}:d={_n(dur)},format=yuv420p[b0]"]
    audio: list[str] = []
    n_in = 0
    base = "b0"

    def add_input(src: dict, c: dict) -> int:
        nonlocal n_in, args
        if src["kind"] == "image":
            args += ["-loop", "1", "-framerate", _n(fps), "-t", _n(clip_length(c)), "-i", src["path"]]
        else:
            args += ["-ss", _n(c["in"]), "-t", _n(c["out"] - c["in"]), "-i", src["path"]]
        n_in += 1
        return n_in - 1

    def sound(i: int, c: dict, k: str) -> None:
        L = clip_length(c)
        chain = ["asetpts=PTS-STARTPTS", *atempo(c["speed"]),
                 f"aformat=sample_fmts=fltp:sample_rates={RATE}:channel_layouts=stereo"]
        if abs(c["gain_db"]) > 1e-6:
            chain.append(f"volume={_n(c['gain_db'])}dB")
        if c["fade_in"] > 0:
            chain.append(f"afade=t=in:st=0:d={_n(c['fade_in'])}")
        if c["fade_out"] > 0:
            chain.append(f"afade=t=out:st={_n(max(0.0, L - c['fade_out']))}:d={_n(c['fade_out'])}")
        chain.append(f"atrim=0:{_n(L)}")
        if c["at"] > 0:
            chain.append(f"adelay=delays={int(round(c['at'] * 1000))}:all=1")
        graph.append(f"[{i}:a]{','.join(chain)}[a{k}]")
        audio.append(f"[a{k}]")

    k = 0
    tracks = edit["tracks"]
    for t in [t for t in tracks if t["kind"] == "video"]:
        for clip in t["clips"]:
            c = _window(clip, start, end)
            if c is None:
                continue
            src = sources[c["src"]]
            plays_picture = not t["hidden"]
            plays_sound = src.get("audio") and not c["mute"] and not t["mute"]
            if not (plays_picture or plays_sound):
                continue
            i = add_input(src, c)
            k += 1
            L = clip_length(c)
            if plays_picture:
                x, y, w, h = c["rect"] or [0, 0, 1, 1]
                bw, bh = max(2, round(w * W) // 2 * 2), max(2, round(h * H) // 2 * 2)
                bx, by = round(x * W), round(y * H)
                chain = []
                if src["kind"] == "image":
                    chain.append("setpts=PTS-STARTPTS")
                else:
                    chain.append(f"setpts=(PTS-STARTPTS)/{_n(c['speed'])}")
                chain.append(f"fps={_n(fps)}")
                if c["fit"] == "cover":
                    chain += [f"scale={bw}:{bh}:force_original_aspect_ratio=increase", f"crop={bw}:{bh}"]
                elif c["fit"] == "stretch":
                    chain.append(f"scale={bw}:{bh}")
                else:
                    chain.append(f"scale={bw}:{bh}:force_original_aspect_ratio=decrease")
                chain += ["setsar=1", "format=yuva420p"]
                if c["opacity"] < 1:
                    chain.append(f"colorchannelmixer=aa={_n(c['opacity'])}")
                if c["fade_in"] > 0:
                    chain.append(f"fade=t=in:st=0:d={_n(c['fade_in'])}:alpha=1")
                if c["fade_out"] > 0:
                    chain.append(f"fade=t=out:st={_n(max(0.0, L - c['fade_out']))}:d={_n(c['fade_out'])}:alpha=1")
                chain.append(f"trim=0:{_n(L)}")
                chain.append(f"setpts=PTS+{_n(c['at'])}/TB")
                graph.append(f"[{i}:v]{','.join(chain)}[v{k}]")
                nxt = f"b{k}"
                graph.append(f"[{base}][v{k}]overlay=x={bx}+({bw}-overlay_w)/2:y={by}+({bh}-overlay_h)/2"
                             f":eof_action=pass:enable='between(t,{_n(c['at'])},{_n(c['at'] + L)})'[{nxt}]")
                base = nxt
            if plays_sound:
                sound(i, c, str(k))
    for t in [t for t in tracks if t["kind"] == "audio"]:
        if t["mute"]:
            continue
        for clip in t["clips"]:
            c = _window(clip, start, end)
            if c is None or c["mute"]:
                continue
            src = sources[c["src"]]
            if not src.get("audio"):
                continue
            i = add_input(src, c)
            k += 1
            sound(i, c, str(k))

    graph.append(f"[{base}]format=yuv420p[vout]")
    if audio:
        mix = "".join(audio) + (f"amix=inputs={len(audio)}:normalize=0:duration=longest," if len(audio) > 1 else "")
        graph.append(f"{mix}apad,atrim=0:{_n(dur)}[aout]")
    else:
        args += ["-f", "lavfi", "-t", _n(dur), "-i", f"anullsrc=r={RATE}:cl=stereo"]
        graph.append(f"[{n_in}:a]anull[aout]")
        n_in += 1
    crf, preset = CRF.get(quality, CRF["high"])
    if encoder == "libx264":
        venc = ["-c:v", "libx264", "-preset", preset, "-crf", crf]
    elif encoder == "h264_videotoolbox":
        venc = ["-c:v", "h264_videotoolbox", "-q:v", {"18": "70", "23": "60", "28": "45"}[crf]]
    else:
        venc = ["-c:v", "mpeg4", "-q:v", {"18": "2", "23": "4", "28": "7"}[crf]]
    args += ["-filter_complex", ";".join(graph), "-map", "[vout]", "-map", "[aout]", *venc, "-pix_fmt", "yuv420p",
             "-r", _n(fps), "-c:a", "aac", "-b:a", "192k", "-ar", str(RATE), "-t", _n(dur),
             "-movflags", "+faststart", "-f", "mp4", str(out)]
    return args, dur


def pick_encoder() -> str:
    for e in ("libx264", "h264_videotoolbox"):
        if media.has_encoder(e):
            return e
    return "mpeg4"


def render(edit: dict, out: Path, *, quality: str = "high", start: float = 0.0, end: float | None = None) -> float:
    """The film at `out`: written to a .part file beside it, renamed when
    ffmpeg is done; a failed or stopped render leaves no file."""
    part = out.with_name(out.stem + ".part" + out.suffix)
    args, dur = command(edit, part, quality=quality, start=start, end=end, encoder=pick_encoder())
    print("ffmpeg " + " ".join(args[1:]), file=sys.stderr)
    media.partials.add(part)
    try:
        done = media.run(args, text=True, writes=part)
        if done.returncode != 0 or not part.is_file():
            print(done.stderr, file=sys.stderr)
            tail = [line for line in done.stderr.strip().splitlines() if line.strip()][-2:]
            raise media.MediaError("ffmpeg failed rendering the edit: " + " / ".join(tail))
        part.replace(out)
    finally:
        part.unlink(missing_ok=True)
        media.partials.discard(part)
    return dur
