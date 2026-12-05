"""The program fed a request on stdin, as the director feeds it, against files
served from this machine (yt-dlp's generic extractor takes a direct link), so
no site is needed. One test, marked `network`, downloads from YouTube itself:
uv run --project plugins/ytdlp pytest -m network"""

from __future__ import annotations

import functools
import http.server
import io
import json
import shutil
import subprocess
import threading
from pathlib import Path

import pytest

from ytdlp import fetch, main as ytdlp

FFMPEG = shutil.which("ffmpeg")
pytestmark = pytest.mark.skipif(not FFMPEG, reason="needs ffmpeg on PATH")
CONFIG = {"max_height": "1080", "audio_format": "wav", "cookies_from_browser": "none"}


@pytest.fixture(scope="module")
def site(tmp_path_factory):
    """A folder served over HTTP: an H.264 MP4 and a VP9/Opus WebM of 6 s, and a silent-free MP3."""
    root = tmp_path_factory.mktemp("site")
    src = ["-f", "lavfi", "-i", "testsrc2=s=640x360:r=25:d=6", "-f", "lavfi", "-i", "sine=f=440:d=6"]
    subprocess.run([FFMPEG, "-v", "error", "-y", *src, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    # faststart: this server answers no Range requests, so ffmpeg must find the index first
                    "-shortest", "-movflags", "+faststart", str(root / "clip.mp4")], check=True)
    subprocess.run([FFMPEG, "-v", "error", "-y", *src, "-c:v", "libvpx-vp9", "-b:v", "300k", "-deadline", "realtime",
                    "-c:a", "libopus", "-shortest", str(root / "clip.webm")], check=True)
    subprocess.run([FFMPEG, "-v", "error", "-y", "-f", "lavfi", "-i", "sine=f=220:d=4", str(root / "tune.mp3")],
                   check=True)
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(root))
    handler.log_message = lambda *a: None
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()


def run(monkeypatch, capsys, tmp_path, command, inputs, **config):
    out = tmp_path / "out"
    out.mkdir(exist_ok=True)
    monkeypatch.setenv("REMINISCOR_FFMPEG", FFMPEG)
    req = {"api": 1, "plugin": "ytdlp", "command": command, "inputs": inputs,
           "config": {**CONFIG, **config}, "out_dir": str(out)}
    monkeypatch.setattr("sys.stdin", io.StringIO(json.dumps(req)))
    code = ytdlp.main()
    got = capsys.readouterr()
    lines = got.out.strip().splitlines()
    answer = json.loads(lines[-1]) if lines else None
    assert len(lines) <= 1, f"stdout holds only the answer, got: {got.out!r}"
    return code, answer, got.err, out


def test_video_h264_is_kept(monkeypatch, capsys, tmp_path, site):
    code, answer, err, out = run(monkeypatch, capsys, tmp_path, "video", {"url": f"{site}/clip.mp4"})
    assert code == 0, err
    f = out / answer["outputs"]["video"]
    assert f.name == "clip.mp4"
    p = fetch.probe(FFMPEG, f)
    assert (p.vcodec, p.acodec, p.width, p.height) == ("h264", "aac", 640, 360)
    assert "re-encoded" not in answer["note"] and "H.264/AAC" in answer["note"]


def test_video_in_another_codec_is_made_h264(monkeypatch, capsys, tmp_path, site):
    code, answer, err, out = run(monkeypatch, capsys, tmp_path, "video", {"url": f"{site}/clip.webm"})
    assert code == 0, err
    f = out / answer["outputs"]["video"]
    assert f.suffix == ".mp4"
    p = fetch.probe(FFMPEG, f)
    assert (p.vcodec, p.acodec) == ("h264", "aac")
    assert "re-encoded from vp9/opus" in answer["note"]


def test_video_stretch(monkeypatch, capsys, tmp_path, site):
    code, answer, err, out = run(monkeypatch, capsys, tmp_path, "video",
                                 {"url": f"{site}/clip.mp4", "from_s": 2, "to_s": 4})
    assert code == 0, err
    p = fetch.probe(FFMPEG, out / answer["outputs"]["video"])
    assert 1.8 <= p.seconds <= 2.3
    assert "the stretch 0:02–0:04 (2 s)" in answer["note"]


def test_audio_wav(monkeypatch, capsys, tmp_path, site):
    code, answer, err, out = run(monkeypatch, capsys, tmp_path, "audio", {"url": f"{site}/clip.mp4"})
    assert code == 0, err
    f = out / answer["outputs"]["audio"]
    assert f.suffix == ".wav"
    p = fetch.probe(FFMPEG, f)
    assert p.vcodec is None and p.acodec.startswith("pcm_") and 5.8 <= p.seconds <= 6.2


def test_audio_m4a_stretch(monkeypatch, capsys, tmp_path, site):
    code, answer, err, out = run(monkeypatch, capsys, tmp_path, "audio",
                                 {"url": f"{site}/tune.mp3", "from_s": 1, "to_s": 3}, audio_format="m4a")
    assert code == 0, err
    f = out / answer["outputs"]["audio"]
    assert f.suffix == ".m4a"
    p = fetch.probe(FFMPEG, f)
    assert p.acodec == "aac" and 1.8 <= p.seconds <= 2.3


def test_video_of_a_sound_is_refused(monkeypatch, capsys, tmp_path, site):
    code, answer, err, _ = run(monkeypatch, capsys, tmp_path, "video", {"url": f"{site}/tune.mp3"})
    assert code == 1 and "`audio` command" in answer["error"]


def test_info(monkeypatch, capsys, tmp_path, site):
    code, answer, err, out = run(monkeypatch, capsys, tmp_path, "info", {"url": f"{site}/clip.mp4"})
    assert code == 0, err
    card = json.loads((out / answer["outputs"]["info"]).read_text())
    assert card["title"] == "clip" and card["name"] == "clip" and card["url"].endswith("/clip.mp4")
    assert not list(out.glob("*.mp4")), "info downloads nothing"


def test_missing_file_is_in_words(monkeypatch, capsys, tmp_path, site):
    code, answer, err, _ = run(monkeypatch, capsys, tmp_path, "video", {"url": f"{site}/none.mp4"})
    assert code == 1 and "unavailable" in answer["error"]


def test_not_a_link(monkeypatch, capsys, tmp_path):
    code, answer, _, _ = run(monkeypatch, capsys, tmp_path, "info", {"url": "youtube cats"})
    assert code == 1 and "http://" in answer["error"]


def test_bad_height(monkeypatch, capsys, tmp_path, site):
    code, answer, _, _ = run(monkeypatch, capsys, tmp_path, "video", {"url": f"{site}/clip.mp4", "max_height": 10})
    assert code == 1 and "too small" in answer["error"]


def test_missing_cookies_file(monkeypatch, capsys, tmp_path, site):
    code, answer, _, _ = run(monkeypatch, capsys, tmp_path, "info", {"url": f"{site}/clip.mp4"},
                             cookies=str(tmp_path / "gone.txt"))
    assert code == 1 and "cookies file" in answer["error"]


def test_cookies_file_is_copied_not_written(monkeypatch, capsys, tmp_path, site):
    jar = tmp_path / "cookies.txt"
    jar.write_text("# Netscape HTTP Cookie File\n")
    before = jar.read_text()
    code, _, err, _ = run(monkeypatch, capsys, tmp_path, "info", {"url": f"{site}/clip.mp4"}, cookies=str(jar))
    assert code == 0, err
    assert jar.read_text() == before


def test_unknown_command(monkeypatch, capsys, tmp_path):
    code, _, err, _ = run(monkeypatch, capsys, tmp_path, "playlist", {"url": "https://x"})
    assert code == 2 and "video, audio, info" in err


def test_options_use_the_bundled_deno(tmp_path):
    opts = fetch.options(fetch.Settings(), tmp_path, fetch._Log(), FFMPEG)
    assert Path(opts["js_runtimes"]["deno"]["path"]).is_file()
    assert opts["noplaylist"] and opts["ffmpeg_location"] == FFMPEG


def test_options_browser_cookies(tmp_path):
    opts = fetch.options(fetch.Settings(browser="firefox"), tmp_path, fetch._Log(), FFMPEG)
    assert opts["cookiesfrombrowser"] == ("firefox",)
    assert "cookiefile" not in opts


@pytest.mark.network
def test_youtube_stretch(monkeypatch, capsys, tmp_path):
    """Big Buck Bunny (Blender, CC BY): 3 s of it as video and as sound, Deno solving YouTube's player."""
    url = "https://www.youtube.com/watch?v=aqz-KE-bpKQ"
    code, answer, err, out = run(monkeypatch, capsys, tmp_path, "video", {"url": url, "from_s": 60, "to_s": 63})
    assert code == 0, err
    p = fetch.probe(FFMPEG, out / answer["outputs"]["video"])
    assert (p.vcodec, p.acodec, p.height) == ("h264", "aac", 1080)
    assert "Creative Commons" in answer["note"]
    code, answer, err, out = run(monkeypatch, capsys, tmp_path, "audio", {"url": url, "from_s": 60, "to_s": 63})
    assert code == 0, err
