"""A render stopped midway leaves no ffmpeg running and no half-written film,
whether the plugin is told to stop or killed outright."""

from __future__ import annotations

import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

pytestmark = pytest.mark.skipif(os.name != "posix" or not shutil.which("ffmpeg") or not shutil.which("pgrep"),
                                reason="needs ffmpeg and pgrep on a POSIX system")


def slow_render(tmp_path: Path) -> tuple[subprocess.Popen, Path]:
    clip = tmp_path / "clip.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=320x180:r=25:d=2",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", str(clip)], check=True)
    # 2 s played at a tenth of its speed, 4K, four layers: long enough to stop midway
    clips = [{"src": "c", "at": 0, "in": 0, "out": 2, "speed": 0.1, "rect": [i * .1, i * .1, .8, .8]} for i in range(4)]
    edit = {"timeline_version": 1, "size": [3840, 2160], "fps": 30, "sources": {"c": {"path": str(clip)}},
            "tracks": [{"id": f"V{i + 1}", "kind": "video", "clips": [c]} for i, c in enumerate(clips)]}
    (tmp_path / "e.json").write_text(json.dumps(edit))
    out = tmp_path / "out"
    out.mkdir()
    req = {"api": 1, "command": "render", "inputs": {"edit": str(tmp_path / "e.json")},
           "config": {"quality": "high"}, "out_dir": str(out)}
    p = subprocess.Popen([sys.executable, "-m", "timeline.main"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, text=True)
    p.stdin.write(json.dumps(req))
    p.stdin.close()
    for _ in range(200):  # until ffmpeg is writing
        if (out / "edit.part.mp4").exists():
            break
        time.sleep(0.05)
    assert (out / "edit.part.mp4").exists(), p.stderr.read() if p.poll() is not None else "no .part file"
    time.sleep(0.5)
    return p, out


def ffmpeg_alive(out: Path) -> bool:
    return subprocess.run(["pgrep", "-f", str(out / "edit.part.mp4")], capture_output=True).returncode == 0


def gone_within(out: Path, seconds: float) -> bool:
    end = time.time() + seconds
    while time.time() < end:
        if not ffmpeg_alive(out):
            return True
        time.sleep(0.2)
    return False


@pytest.mark.parametrize("sig", [signal.SIGTERM, signal.SIGINT])
def test_stopped_render_stops_ffmpeg_and_removes_the_part(tmp_path, sig):
    p, out = slow_render(tmp_path)
    assert ffmpeg_alive(out)
    p.send_signal(sig)
    assert p.wait(15) == 128 + sig
    assert gone_within(out, 2)
    assert not list(out.glob("edit*.mp4"))


def test_killed_plugin_takes_ffmpeg_with_it(tmp_path):
    p, out = slow_render(tmp_path)
    p.kill()                                   # no handler runs: the guard has to notice
    p.wait(5)
    try:
        assert gone_within(out, 8)
        assert not list(out.glob("edit*.mp4"))
    finally:
        subprocess.run(["pkill", "-9", "-f", str(out / "edit.part.mp4")])
