"""ffmpeg and ffprobe: what a source file is, a still of it, its sound's peaks."""

from __future__ import annotations

import json
import math
import os
import shutil
import signal
import subprocess
import sys
import threading
import time
from dataclasses import dataclass, asdict
from pathlib import Path

IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}


_running: set[subprocess.Popen] = set()
partials: set[Path] = set()  # files being written, removed if the plugin is stopped
_lock = threading.Lock()
STOP_GRACE_S = 3.0


def run(args: list[str], *, text: bool = False, writes: Path | None = None) -> subprocess.CompletedProcess:
    """subprocess.run for ffmpeg and ffprobe, in a process group of its own
    behind a guard (guard.py), so stopping the plugin stops them too, even a
    plugin killed outright; `writes`, the file it writes, goes when it is
    stopped. stop_all() stops what is running."""
    if os.name == "posix":
        rm = ["--rm", str(writes)] if writes else []
        argv = [sys.executable, "-m", "timeline.guard", str(os.getpid()), *rm, "--", *args]
        p = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=text,
                             start_new_session=True)
    else:
        p = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=text,
                             creationflags=subprocess.CREATE_NEW_PROCESS_GROUP)
    with _lock:
        _running.add(p)
    try:
        out, err = p.communicate()
    finally:
        with _lock:
            _running.discard(p)
    return subprocess.CompletedProcess(args, p.returncode, out, err)


def stop_all() -> None:
    """Stop every ffmpeg and ffprobe this process started: TERM to each
    group, KILL to what is left after a few seconds."""
    with _lock:
        procs = list(_running)

    def send(p: subprocess.Popen, sig) -> None:
        try:
            if os.name == "posix":
                os.killpg(p.pid, sig)
            elif sig == signal.SIGTERM:
                p.terminate()
            else:
                p.kill()
        except (ProcessLookupError, PermissionError, OSError):
            pass

    for p in procs:
        send(p, signal.SIGTERM)
    end = time.time() + STOP_GRACE_S + 1  # the guard gives its child STOP_GRACE_S itself
    for p in procs:
        try:
            p.wait(max(0.0, end - time.time()))
        except subprocess.TimeoutExpired:
            send(p, getattr(signal, "SIGKILL", signal.SIGTERM))
            try:
                p.wait(2)
            except subprocess.TimeoutExpired:
                pass


class MediaError(Exception):
    """Something about a file or ffmpeg the creator or Claude can fix."""


def ffmpeg() -> str:
    """The director's ffmpeg (REMINISCOR_FFMPEG), else the one on PATH."""
    given = os.environ.get("REMINISCOR_FFMPEG")
    if given and Path(given).is_file():
        return given
    found = shutil.which("ffmpeg")
    if not found:
        raise MediaError("no ffmpeg: run `reminiscor-director setup`, which installs it")
    return found


def ffprobe() -> str:
    ff = Path(ffmpeg())
    beside = ff.with_name("ffprobe" + ff.suffix)
    if beside.is_file():
        return str(beside)
    found = shutil.which("ffprobe")
    if not found:
        raise MediaError("no ffprobe next to ffmpeg or on PATH")
    return found


@dataclass
class Info:
    kind: str  # video, audio or image
    duration: float  # seconds; 0 for an image
    width: int = 0
    height: int = 0
    fps: float = 0.0
    audio: bool = False

    def as_dict(self) -> dict:
        return asdict(self)


def _rate(s: str | None) -> float:
    try:
        a, b = (s or "0/1").split("/")
        return float(a) / float(b) if float(b) else 0.0
    except ValueError:
        return 0.0


def probe(path: Path) -> Info:
    done = run([ffprobe(), "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)], text=True)
    if done.returncode != 0:
        raise MediaError(f"{path.name} is no file ffmpeg can read: {done.stderr.strip()[-300:]}")
    data = json.loads(done.stdout or "{}")
    streams = data.get("streams") or []
    video = [s for s in streams if s.get("codec_type") == "video"
             and not (s.get("disposition") or {}).get("attached_pic")]
    audio = [s for s in streams if s.get("codec_type") == "audio"]
    try:
        duration = float((data.get("format") or {}).get("duration") or 0)
    except ValueError:
        duration = 0.0
    if video:
        v = video[0]
        w, h = int(v.get("width") or 0), int(v.get("height") or 0)
        rot = 0
        for side in v.get("side_data_list") or []:
            if "rotation" in side:
                rot = int(side["rotation"])
        if abs(rot) % 180 == 90:
            w, h = h, w
        still = path.suffix.lower() in IMAGE_EXT or (
            not audio and duration <= 0.05 and int(v.get("nb_frames") or 1) <= 1)
        if still:
            return Info("image", 0.0, w, h, 0.0, False)
        fps = _rate(v.get("avg_frame_rate")) or _rate(v.get("r_frame_rate"))
        return Info("video", duration, w, h, round(fps, 3), bool(audio))
    if audio:
        return Info("audio", duration, audio=True)
    raise MediaError(f"{path.name} has neither picture nor sound")


def still(path: Path, at: float, height: int = 72) -> bytes:
    """One JPEG frame of a video (or the picture itself) at `at` seconds."""
    args = [ffmpeg(), "-v", "error", "-nostdin"]
    if at > 0:
        args += ["-ss", f"{at:.3f}"]
    args += ["-i", str(path), "-frames:v", "1", "-vf", f"scale=-2:{height}", "-f", "image2", "-c:v", "mjpeg",
             "-q:v", "5", "pipe:1"]
    done = run(args)
    if done.returncode != 0 or not done.stdout:
        raise MediaError(f"no still of {path.name} at {at:.2f} s")
    return done.stdout


def peaks(path: Path, per_second: int = 50) -> list[float]:
    """The sound's peak level per 1/per_second s, 0..1, mono."""
    rate = per_second * 40
    done = run([ffmpeg(), "-v", "error", "-nostdin", "-i", str(path), "-vn", "-ac", "1", "-ar", str(rate),
                "-f", "s16le", "pipe:1"])
    raw = done.stdout
    n = len(raw) // 2
    if not n:
        return []
    import array
    samples = array.array("h")
    samples.frombytes(raw[: n * 2])
    step = rate // per_second
    out = []
    for i in range(0, n, step):
        chunk = samples[i:i + step]
        peak = max(max(chunk), -min(chunk)) / 32768.0
        # a dB-ish curve so quiet sound still shows
        out.append(round(max(0.0, 1 + math.log10(max(peak, 1e-3)) / 3), 3))
    return out


def has_encoder(name: str) -> bool:
    done = run([ffmpeg(), "-hide_banner", "-encoders"], text=True)
    return any(line.split()[1:2] == [name] for line in done.stdout.splitlines() if line.strip())


def keep(path: Path, folder: Path) -> Path:
    """The file in `folder`, linked when the disk allows (no copy) else
    copied: the director removes a run's staged inputs when the run ends,
    and the edit must still find its files after that."""
    folder.mkdir(parents=True, exist_ok=True)
    path = Path(path)
    try:
        if path.resolve().parent == folder.resolve():
            return path
    except OSError:
        pass
    dest, n = folder / path.name, 2
    while dest.exists():
        if dest.stat().st_size == path.stat().st_size and os.path.samefile(dest, path):
            return dest
        dest, n = folder / f"{path.stem}_{n}{path.suffix}", n + 1
    try:
        os.link(path, dest)
    except OSError:
        shutil.copyfile(path, dest)
    return dest
