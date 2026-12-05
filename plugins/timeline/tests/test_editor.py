"""The edit command's page, driven over HTTP as the browser drives it."""

from __future__ import annotations

import json
import shutil
import subprocess
import threading
import urllib.request
from pathlib import Path

import pytest

from timeline import edit as E
from timeline import main as M
from timeline import server

pytestmark = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="needs ffmpeg on PATH")


def call(url: str, body=None, headers=None) -> tuple[int, bytes, dict]:
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers or {}, method="POST" if data is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read(), dict(e.headers)


def test_edit_serves_the_page_and_returns_what_done_saved(tmp_path, monkeypatch):
    clip = tmp_path / "shot.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=160x90:r=25:d=3", "-f", "lavfi",
                    "-i", "sine=d=3", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(clip)],
                   check=True)
    monkeypatch.setenv("REMINISCOR_PLUGIN_DATA", str(tmp_path / "data"))
    urls: list[str] = []
    monkeypatch.setattr(server, "open_editor", _with_url(server.open_editor, urls))
    out = tmp_path / "out"
    out.mkdir()
    result: dict = {}
    req = {"api": 1, "command": "edit", "inputs": {"clips": [str(clip)], "names": ["take 3/2"]},
           "config": {"open_browser": False}, "out_dir": str(out)}
    th = threading.Thread(target=lambda: result.update(M.handle(req)))
    th.start()
    for _ in range(100):
        if urls:
            break
        threading.Event().wait(0.05)
    base = urls[0]
    code, page, _ = call(base)
    assert code == 200 and b"<title>Timeline</title>" in page
    assert call(base.replace(base.split("/")[3], "wrong"))[0] == 404
    code, body, _ = call(base + "state")
    st = json.loads(body)
    assert list(st["sources"]) == ["take-3-2"] and "path" not in st["sources"]["take-3-2"]
    size = clip.stat().st_size
    code, part, h = call(base + "media/take-3-2", headers={"Range": "bytes=10-19"})
    assert code == 206 and len(part) == 10 and h["Content-Range"] == f"bytes 10-19/{size}"
    code, jpg, _ = call(base + "still/take-3-2?t=1")
    assert code == 200 and jpg[:2] == b"\xff\xd8"
    assert json.loads(call(base + "peaks/take-3-2")[1])["peaks"]
    # the add command reaches the open editor; its file outlives the add run's own
    staged = tmp_path / "staged"
    staged.mkdir()
    tone = staged / "tone.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=d=2", str(tone)], check=True)
    rev = json.loads(call(base + "rev")[1])["rev"]
    got = M.handle({"api": 1, "command": "add", "inputs": {"clips": [str(tone), str(clip)], "names": ["music", "take 3/2"]},
                    "config": {}, "out_dir": str(tmp_path / "addrun")})
    assert got["outputs"]["added"] == ["music", "take-3-2"]     # the same file under its name: no second copy
    shutil.rmtree(staged)                                         # as the director removes a run's inputs
    assert json.loads(call(base + "rev")[1])["rev"] == rev + 1
    st = json.loads(call(base + "state")[1])
    assert st["sources"]["music"]["kind"] == "audio"
    e = st["edit"]
    e["tracks"][2]["clips"] = [{"src": "music", "at": 0, "in": 0, "out": 2}]
    bad = json.loads(json.dumps(e))
    bad["tracks"][0]["clips"][0]["speed"] = 99
    code, body, _ = call(base + "save", bad)
    assert code == 400 and "speed" in json.loads(body)["error"]
    c = e["tracks"][0]["clips"][0]
    e["tracks"][0]["clips"] = [{**c, "out": 1.0}, {**c, "at": 1.0, "in": 2.0, "out": 3.0, "speed": 2}]
    e["markers"] = [{"at": 1.0, "label": "cut"}]
    code, body, _ = call(base + "done", e)
    assert code == 200, body
    th.join(10)
    assert result["outputs"] == {"edit": "edit.json"}
    saved = json.loads((out / "edit.json").read_text())
    assert [c["out"] for c in saved["tracks"][0]["clips"]] == [1.0, 3.0]
    assert saved["sources"]["take-3-2"]["path"] == str(out / "media" / "shot.mp4")
    assert Path(saved["sources"]["music"]["path"]).is_file()
    assert saved["tracks"][2]["clips"][0]["src"] == "music"
    assert not list((tmp_path / "data" / "sessions").glob("*.json"))   # gone from the registry
    assert E.length(E.check(saved)) == pytest.approx(2.0)          # the music runs past the pictures' 1.5 s
    assert "markers: 1.00 s cut" in result["note"]


def test_add_with_no_editor_open_says_so(tmp_path, monkeypatch):
    monkeypatch.setenv("REMINISCOR_PLUGIN_DATA", str(tmp_path))
    (tmp_path / "sessions").mkdir()
    (tmp_path / "sessions" / "old.json").write_text(json.dumps({"url": "http://127.0.0.1:9/x/", "started": 0}))
    clip = tmp_path / "a.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=d=1", str(clip)], check=True)
    with pytest.raises(E.EditError, match="no timeline editor is open"):
        M.handle({"api": 1, "command": "add", "inputs": {"clips": [str(clip)]}, "config": {}, "out_dir": str(tmp_path)})
    assert not (tmp_path / "sessions" / "old.json").exists()


def _with_url(real, urls):
    def wrapped(edit, out, **kw):
        return real(edit, out, **kw, on_url=urls.append)
    return wrapped


def _open_edit(tmp_path, monkeypatch, clip: Path) -> tuple[threading.Thread, dict, str, Path]:
    monkeypatch.setenv("REMINISCOR_PLUGIN_DATA", str(tmp_path / "data"))
    urls: list[str] = []
    monkeypatch.setattr(server, "open_editor", _with_url(server.open_editor, urls))
    out = tmp_path / "out"
    out.mkdir()
    result: dict = {}
    req = {"api": 1, "command": "edit", "inputs": {"clips": [str(clip)]}, "config": {"open_browser": False},
           "out_dir": str(out)}
    th = threading.Thread(target=lambda: result.update(M.handle(req)))
    th.start()
    for _ in range(100):
        if urls:
            break
        threading.Event().wait(0.05)
    return th, result, urls[0], out


@pytest.fixture
def tone(tmp_path) -> Path:
    p = tmp_path / "tone.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=d=3", str(p)], check=True)
    return p


def test_close_has_the_page_save_then_edit_returns(tmp_path, monkeypatch, tone):
    th, result, base, out = _open_edit(tmp_path, monkeypatch, tone)
    st = json.loads(call(base + "state")[1])            # the page is there
    closed: dict = {}
    ct = threading.Thread(target=lambda: closed.update(M.handle(
        {"api": 1, "command": "close", "inputs": {}, "config": {}, "out_dir": str(tmp_path)})))
    ct.start()
    for _ in range(100):                                 # the page sees the request on its next poll
        if json.loads(call(base + "rev")[1])["closing"]:
            break
        threading.Event().wait(0.05)
    e = st["edit"]
    e["markers"] = [{"at": 0.5, "label": "unsaved till now"}]
    assert call(base + "done", e)[0] == 200
    th.join(10)
    ct.join(30)
    assert result["note"].startswith("closed at Claude's request")
    assert json.loads((out / "edit.json").read_text())["markers"][0]["label"] == "unsaved till now"
    assert closed["note"].startswith("closed the editor")


def test_close_with_no_page_keeps_the_autosave(tmp_path, monkeypatch, tone):
    th, result, base, out = _open_edit(tmp_path, monkeypatch, tone)
    got = M.handle({"api": 1, "command": "close", "inputs": {}, "config": {}, "out_dir": str(tmp_path)})
    th.join(10)
    assert not th.is_alive() and got["note"].startswith("closed the editor")
    assert result["outputs"] == {"edit": "edit.json"}
    with pytest.raises(E.EditError, match="no timeline editor is open"):
        M.handle({"api": 1, "command": "close", "inputs": {}, "config": {}, "out_dir": str(tmp_path)})
