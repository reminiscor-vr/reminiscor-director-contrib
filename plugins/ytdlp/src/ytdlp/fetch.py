# SPDX-License-Identifier: Apache-2.0
"""yt-dlp as a library: what a link is, and its video or sound downloaded
into a folder. ffmpeg is the director's (REMINISCOR_FFMPEG); Deno, the
JavaScript runtime YouTube needs, is the one installed with the plugin."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import yt_dlp
from yt_dlp.utils import download_range_func

from .words import Refused, explain

LIVE = ("is_live", "is_upcoming")


class _Log:
    """yt-dlp's messages go to stderr (the plugin's log): stdout is the answer's."""

    def __init__(self) -> None:
        self.warnings: list[str] = []

    def debug(self, msg: str) -> None:
        if not msg.startswith("[debug] "):
            print(msg, file=sys.stderr)

    def info(self, msg: str) -> None:
        print(msg, file=sys.stderr)

    def warning(self, msg: str) -> None:
        self.warnings.append(msg)
        print(f"WARNING: {msg}", file=sys.stderr)

    def error(self, msg: str) -> None:
        print(msg, file=sys.stderr)


def find_ffmpeg() -> str | None:
    given = os.environ.get("REMINISCOR_FFMPEG")
    if given and Path(given).is_file():
        return given
    return shutil.which("ffmpeg")


def find_deno() -> str | None:
    """The plugin's own Deno (the `deno` wheel), else one on PATH."""
    try:
        import deno

        path = deno.find_deno_bin()
        if path and Path(path).is_file():
            return str(path)
    except Exception as e:  # noqa: BLE001 - a missing wheel is not fatal off YouTube
        print(f"no bundled deno: {e}", file=sys.stderr)
    return shutil.which("deno")


@dataclass
class Settings:
    max_height: int = 1080
    audio_format: str = "wav"
    browser: str = "none"
    cookies: Path | None = None

    @classmethod
    def from_config(cls, config: dict, max_height=None) -> "Settings":
        try:
            height = int(float(max_height if max_height is not None else config.get("max_height") or 1080))
        except (TypeError, ValueError):
            raise Refused(f"max_height is a number of pixels, such as 1080, not {max_height!r}") from None
        if height < 144:
            raise Refused(f"max_height {height} is too small: 144 or more")
        fmt = str(config.get("audio_format") or "wav").lower()
        if fmt not in {"wav", "m4a"}:
            raise Refused(f"audio_format is wav or m4a, not {fmt!r}")
        cookies = config.get("cookies")
        cookies = Path(cookies) if cookies else None
        if cookies is not None and not cookies.is_file():
            raise Refused(f"the cookies file {cookies} is not there: set the plugin's `cookies` again")
        return cls(height, fmt, str(config.get("cookies_from_browser") or "none").lower(), cookies)


def options(settings: Settings, work: Path, log: _Log, ffmpeg: str | None) -> dict:
    opts: dict = {
        "logger": log,
        "quiet": True,
        "noprogress": True,
        "noplaylist": True,
        "color": {"stdout": "no_color", "stderr": "no_color"},
        "paths": {"home": str(work), "temp": str(work)},
        "outtmpl": {"default": "download.%(ext)s"},
        "overwrites": True,
        "retries": 3,
        "fragment_retries": 3,
    }
    deno = find_deno()
    if deno:
        opts["js_runtimes"] = {"deno": {"path": deno}}
    if ffmpeg:
        opts["ffmpeg_location"] = ffmpeg
        # yt-dlp's check for cutting a stretch looks for ffmpeg on PATH only,
        # ignoring ffmpeg_location: put the director's first on this process's PATH.
        folder = str(Path(ffmpeg).parent)
        if folder not in os.environ.get("PATH", "").split(os.pathsep):
            os.environ["PATH"] = folder + os.pathsep + os.environ.get("PATH", "")
    if settings.cookies is not None:
        # a copy: yt-dlp writes the jar back at the end, and the creator's file stays as it was
        jar = work / "cookies.txt"
        shutil.copyfile(settings.cookies, jar)
        opts["cookiefile"] = str(jar)
    elif settings.browser != "none":
        opts["cookiesfrombrowser"] = (settings.browser,)
    return opts


def _ydl(opts: dict, settings: Settings) -> yt_dlp.YoutubeDL:
    try:
        return yt_dlp.YoutubeDL(opts)
    except Exception as e:  # noqa: BLE001 - reading a browser's cookies fails here
        raise Refused(explain(str(e), settings.browser)) from None


def look(ydl: yt_dlp.YoutubeDL, url: str, settings: Settings) -> dict:
    """What the link is, without downloading; one video, never a playlist."""
    url = (url or "").strip()
    if not re.match(r"^https?://", url, re.I):
        raise Refused(f"url is a web link starting with http:// or https://, not {url[:80]!r}")
    try:
        info = ydl.extract_info(url, download=False, process=False)
    except Exception as e:  # noqa: BLE001 - DownloadError, ExtractorError, cookie errors
        raise Refused(explain(str(e), settings.browser)) from None
    if info is None:
        raise Refused("yt-dlp found nothing at this link")
    if info.get("_type") in ("playlist", "multi_video"):
        entries = info.get("entries")
        count = len(entries) if isinstance(entries, list) else None
        title = info.get("title") or "a playlist"
        raise Refused(f"the link is a playlist ({title}{f', {count} videos' if count else ''}), and the plugin "
                      "takes one video per link: give the link of one video in it")
    if info.get("_type") in ("url", "url_transparent"):
        try:
            info = ydl.extract_info(info["url"], download=False, process=False,
                                    ie_key=info.get("ie_key"))
        except Exception as e:  # noqa: BLE001
            raise Refused(explain(str(e), settings.browser)) from None
    if info.get("live_status") in LIVE or info.get("is_live"):
        raise Refused("the video is live now (or not started yet): download it after the stream ends")
    return info


def download(ydl: yt_dlp.YoutubeDL, info: dict, settings: Settings) -> tuple[Path, dict]:
    try:
        done = ydl.process_ie_result(info, download=True)
    except Exception as e:  # noqa: BLE001
        raise Refused(explain(str(e), settings.browser)) from None
    files = [Path(d["filepath"]) for d in (done.get("requested_downloads") or []) if d.get("filepath")]
    files = [f for f in files if f.is_file()]
    if not files:
        raise Refused("yt-dlp finished but wrote no file")
    return files[0], done


def video_opts(settings: Settings, span: tuple[float, float] | None) -> dict:
    h = settings.max_height
    opts = {
        # the tallest picture up to h, H.264 and AAC first among equals; one file with sound
        "format": f"bv*[height<={h}]+ba/b[height<={h}]/bv*+ba/b",
        "format_sort": [f"res:{h}", "vcodec:h264", "acodec:aac", "ext:mp4:m4a"],
        "merge_output_format": "mp4",
    }
    if span:
        opts["download_ranges"] = download_range_func(None, [span])
        opts["force_keyframes_at_cuts"] = True
    return opts


def audio_opts(settings: Settings, span: tuple[float, float] | None) -> dict:
    opts = {
        "format": "ba/b",
        "postprocessors": [{"key": "FFmpegExtractAudio", "preferredcodec": settings.audio_format,
                            "preferredquality": "0"}],
    }
    if span:
        opts["download_ranges"] = download_range_func(None, [span])
        opts["force_keyframes_at_cuts"] = True
    return opts


@dataclass
class Probe:
    vcodec: str | None
    acodec: str | None
    width: int | None
    height: int | None
    seconds: float | None


def probe(ffmpeg: str, path: Path) -> Probe:
    """Codecs, size and length of a file, from what ffmpeg says opening it."""
    done = subprocess.run([ffmpeg, "-hide_banner", "-i", str(path)], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")
    err = done.stderr
    v = re.search(r"Stream #\S+.*?: Video: (\w+).*?, (\d{2,5})x(\d{2,5})", err)
    a = re.search(r"Stream #\S+.*?: Audio: (\w+)", err)
    d = re.search(r"Duration: (\d+):(\d+):(\d+(?:\.\d+)?)", err)
    seconds = int(d[1]) * 3600 + int(d[2]) * 60 + float(d[3]) if d else None
    return Probe(v[1] if v else None, a[1] if a else None, int(v[2]) if v else None,
                 int(v[3]) if v else None, seconds)


def to_h264(ffmpeg: str, src: Path, dst: Path, p: Probe) -> None:
    """An MP4 every editor and the director play: H.264 (yuv420p) and AAC,
    re-encoding only the stream that isn't already."""
    cmd = [ffmpeg, "-hide_banner", "-nostats", "-loglevel", "error", "-y", "-i", str(src), "-map", "0:v:0",
           "-map", "0:a:0?"]
    if p.vcodec == "h264":
        cmd += ["-c:v", "copy"]
    else:
        cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p"]
    cmd += ["-c:a", "copy"] if p.acodec in (None, "aac") else ["-c:a", "aac", "-b:a", "192k"]
    cmd += ["-movflags", "+faststart", str(dst)]
    done = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if done.returncode != 0:
        raise Refused(f"ffmpeg couldn't make an H.264 MP4 of the download: {done.stderr.strip()[-300:]}")
