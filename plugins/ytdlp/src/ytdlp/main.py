# SPDX-License-Identifier: Apache-2.0
"""The ytdlp plugin's program: one JSON request on stdin, one JSON answer on
stdout (reminiscor-director plugin API 1), its log on stderr.

- **video**: a link's video (or a stretch of it) as an H.264/AAC MP4.
- **audio**: only its sound, as WAV or M4A.
- **info**: what the link is (title, channel, length, sizes, licence), as JSON,
  without downloading.
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path

from . import fetch
from .words import Refused, clock, describe, slug, stretch


def _need_ffmpeg() -> str:
    ffmpeg = fetch.find_ffmpeg()
    if not ffmpeg:
        raise Refused("no ffmpeg: the director passes its own as REMINISCOR_FFMPEG; "
                      "run `reminiscor-director setup`, which installs it")
    return ffmpeg


def _span_words(span: tuple[float, float] | None) -> str:
    return f", the stretch {clock(span[0])}–{clock(span[1])} ({span[1] - span[0]:g} s)" if span else ""


def _license(info: dict) -> str:
    lic = info.get("license")
    return f" Licence: {lic}." if lic else ""


def video(inputs: dict, config: dict, out_dir: Path) -> dict:
    ffmpeg = _need_ffmpeg()
    settings = fetch.Settings.from_config(config, inputs.get("max_height"))
    with tempfile.TemporaryDirectory(prefix="ytdlp-") as tmp:
        work = Path(tmp)
        log = fetch._Log()
        opts = fetch.options(settings, work, log, ffmpeg)
        with fetch._ydl(opts, settings) as ydl:
            info = fetch.look(ydl, inputs["url"], settings)
        span = stretch(inputs.get("from_s"), inputs.get("to_s"), info.get("duration"))
        with fetch._ydl({**opts, **fetch.video_opts(settings, span)}, settings) as ydl:
            got, done = fetch.download(ydl, info, settings)
        p = fetch.probe(ffmpeg, got)
        if p.vcodec is None:
            raise Refused("the download has no picture: use the `audio` command for a link that is only sound")
        name = slug(done.get("title"), done.get("id") or "video")
        dst = out_dir / f"{name}.mp4"
        recoded = p.vcodec != "h264" or p.acodec not in (None, "aac") or got.suffix.lower() != ".mp4"
        if recoded:
            fetch.to_h264(ffmpeg, got, dst, p)
        else:
            shutil.move(str(got), dst)
    final = fetch.probe(ffmpeg, dst)
    note = (f"{describe(done)}{_span_words(span)}: {final.width}×{final.height}, {clock(final.seconds)}, "
            f"H.264{'/AAC' if final.acodec else ', no sound'}"
            f"{f' (re-encoded from {p.vcodec}/{p.acodec})' if recoded else ''}. "
            f"From {done.get('webpage_url') or inputs['url']}.{_license(done)} Name: {name}.")
    if settings.max_height and final.height and final.height < min(settings.max_height, 720):
        note += f" Only {final.height}p was offered."
    return {"outputs": {"video": dst.name}, "note": note[:2000]}


def audio(inputs: dict, config: dict, out_dir: Path) -> dict:
    ffmpeg = _need_ffmpeg()
    settings = fetch.Settings.from_config(config)
    with tempfile.TemporaryDirectory(prefix="ytdlp-") as tmp:
        work = Path(tmp)
        log = fetch._Log()
        opts = fetch.options(settings, work, log, ffmpeg)
        with fetch._ydl(opts, settings) as ydl:
            info = fetch.look(ydl, inputs["url"], settings)
        span = stretch(inputs.get("from_s"), inputs.get("to_s"), info.get("duration"))
        with fetch._ydl({**opts, **fetch.audio_opts(settings, span)}, settings) as ydl:
            got, done = fetch.download(ydl, info, settings)
        p = fetch.probe(ffmpeg, got)
        if p.acodec is None:
            raise Refused("the link has no sound")
        name = slug(done.get("title"), done.get("id") or "audio")
        dst = out_dir / f"{name}{got.suffix.lower()}"
        shutil.move(str(got), dst)
    note = (f"{describe(done)}{_span_words(span)}: sound only, {settings.audio_format.upper()}, "
            f"{clock(p.seconds)}. From {done.get('webpage_url') or inputs['url']}.{_license(done)} Name: {name}.")
    return {"outputs": {"audio": dst.name}, "note": note[:2000]}


def info(inputs: dict, config: dict, out_dir: Path) -> dict:
    settings = fetch.Settings.from_config(config)
    with tempfile.TemporaryDirectory(prefix="ytdlp-") as tmp:
        log = fetch._Log()
        opts = fetch.options(settings, Path(tmp), log, fetch.find_ffmpeg())
        with fetch._ydl(opts, settings) as ydl:
            got = fetch.look(ydl, inputs["url"], settings)
    formats = got.get("formats") or []
    heights = sorted({int(f["height"]) for f in formats
                      if f.get("height") and f.get("vcodec") not in (None, "none")})
    has_audio = any(f.get("acodec") not in (None, "none") for f in formats) or not formats
    card = {
        "url": got.get("webpage_url") or inputs["url"],
        "site": got.get("extractor_key") or got.get("extractor"),
        "id": got.get("id"),
        "title": got.get("title"),
        "channel": got.get("channel") or got.get("uploader"),
        "seconds": got.get("duration"),
        "length": clock(got.get("duration")),
        "upload_date": got.get("upload_date"),
        "license": got.get("license"),
        "age_limit": got.get("age_limit"),
        "availability": got.get("availability"),
        "heights": heights,
        "has_video": bool(heights) or not formats,
        "has_audio": has_audio,
        "thumbnail": got.get("thumbnail"),
        "description": (got.get("description") or "")[:600],
        "name": slug(got.get("title"), got.get("id") or "video"),
    }
    (out_dir / "info.json").write_text(json.dumps(card, ensure_ascii=False, indent=2), encoding="utf-8")
    note = (f"{describe(got)}; {('up to ' + str(heights[-1]) + 'p') if heights else 'no picture sizes listed'}"
            f"{'' if has_audio else ', no sound'}.{_license(got)} Name: {card['name']}.")
    return {"outputs": {"info": "info.json"}, "note": note[:2000]}


COMMANDS = {"video": video, "audio": audio, "info": info}


def main() -> int:
    try:
        req = json.loads(sys.stdin.read())
        command, inputs, out_dir = req["command"], req["inputs"], Path(req["out_dir"])
        config = req.get("config") or {}
    except (json.JSONDecodeError, KeyError, TypeError) as e:
        print(f"ytdlp: a bad request on stdin: {e}", file=sys.stderr)
        return 2
    run = COMMANDS.get(command)
    if run is None:
        print(f"ytdlp: no command {command!r} ({', '.join(COMMANDS)})", file=sys.stderr)
        return 2
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        got = run(inputs, config, out_dir)
    except Refused as e:
        print(f"ytdlp: {e}", file=sys.stderr)
        print(json.dumps({"error": f"ytdlp {command}: {e}"}, ensure_ascii=False))
        return 1
    print(json.dumps(got, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
