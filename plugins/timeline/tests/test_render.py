"""The program fed requests as the director feeds them, on clips made by
ffmpeg. Run: uv run --project plugins/timeline pytest"""

from __future__ import annotations

import io
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from timeline import edit as E
from timeline import main as M
from timeline.render import atempo

pytestmark = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="needs ffmpeg on PATH")


def ff(*args: str) -> None:
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


@pytest.fixture(scope="module")
def clips(tmp_path_factory) -> dict[str, Path]:
    d = tmp_path_factory.mktemp("clips")
    red, blue, green, tone = d / "red.mp4", d / "blue.mp4", d / "green.png", d / "tone.wav"
    for path, color, f in ((red, "red", 440), (blue, "blue", 880)):
        ff("-f", "lavfi", "-i", f"color=c={color}:s=320x180:r=25:d=4", "-f", "lavfi", "-i", f"sine=f={f}:d=4",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(path))
    ff("-f", "lavfi", "-i", "color=c=lime:s=200x200", "-frames:v", "1", str(green))
    ff("-f", "lavfi", "-i", "sine=f=220:d=6", str(tone))
    return {"red": red, "blue": blue, "green": green, "tone": tone}


def run(req: dict, monkeypatch, capsys) -> tuple[int, dict]:
    monkeypatch.setattr("sys.stdin", io.StringIO(json.dumps(req)))
    code = M.main()
    out = capsys.readouterr().out.strip().splitlines()[-1]
    return code, json.loads(out)


def probe(path: Path) -> dict:
    return json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json",
                                      str(path)], capture_output=True, text=True, check=True).stdout)


def pixel(path: Path, at: float, x: int, y: int) -> tuple[int, int, int]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(at), "-i", str(path), "-frames:v", "1",
                          "-vf", f"crop=2:2:{x}:{y}", "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"],
                         capture_output=True, check=True).stdout
    return raw[0], raw[1], raw[2]


def test_atempo_chains_out_of_range_speeds():
    assert atempo(1) == []
    assert atempo(4) == ["atempo=2", "atempo=2"]
    assert atempo(0.25) == ["atempo=0.5", "atempo=0.5"]


def test_new_edit_lays_clips_out(clips):
    given = E.name_sources([clips["red"], clips["green"], clips["tone"]], ["r", None])
    e = E.blank(E.resolve({}, given))
    assert list(e["sources"]) == ["r", "green", "tone"]
    v1 = e["tracks"][0]["clips"]
    assert [c["src"] for c in v1] == ["r", "green"]
    assert v1[1]["at"] == pytest.approx(4.0, abs=0.1)
    assert e["size"] == [320, 180]
    assert e["tracks"][2]["clips"][0]["src"] == "tone"


def test_check_names_the_bad_field(clips):
    e = E.blank(E.resolve({}, E.name_sources([clips["red"]], None)))
    e["tracks"][0]["clips"][0]["speed"] = 50
    with pytest.raises(E.EditError, match=r"V1 clip 1\.speed: 50; 0\.1 to 10"):
        E.check(e)
    e["tracks"][0]["clips"][0]["speed"] = 1
    e["tracks"][0]["clips"][0]["out"] = 99
    with pytest.raises(E.EditError, match="past the end"):
        E.check(e)
    e["tracks"][0]["clips"][0]["out"] = 2
    e["tracks"][2]["clips"].append({"src": "red", "at": 0, "in": 0, "out": 1, "wobble": 1})
    with pytest.raises(E.EditError, match="unknown key"):
        E.check(e)


def test_render_split_speed_overlay_and_sound(clips, tmp_path, monkeypatch, capsys):
    edit = {
        "timeline_version": 1, "size": [320, 180], "fps": 25,
        "sources": {"red": {"path": str(clips["red"])}, "blue": {"path": str(clips["blue"])},
                    "green": {"path": str(clips["green"])}, "tone": {"path": str(clips["tone"])}},
        "tracks": [
            {"id": "V1", "kind": "video", "clips": [
                {"src": "red", "at": 0, "in": 0, "out": 1},
                {"src": "blue", "at": 1, "in": 0, "out": 4, "speed": 2},    # 2 s at double speed
                {"src": "red", "at": 3, "in": 2, "out": 3}]},
            {"id": "V2", "kind": "video", "clips": [
                {"src": "green", "at": 0.5, "in": 0, "out": 2, "rect": [0.5, 0, 0.5, 0.5], "fit": "stretch"}]},
            {"id": "A1", "kind": "audio", "clips": [{"src": "tone", "at": 0, "in": 0, "out": 4, "gain_db": -6,
                                                     "fade_out": 1}]}],
        "markers": [{"at": 1, "label": "cut"}],
    }
    path = tmp_path / "in.json"
    path.write_text(json.dumps(edit))
    out = tmp_path / "out"
    out.mkdir()
    code, ans = run({"api": 1, "plugin": "timeline", "command": "render", "inputs": {"edit": str(path)},
                     "config": {"quality": "draft"}, "out_dir": str(out)}, monkeypatch, capsys)
    assert code == 0, ans
    film = out / ans["outputs"]["video"]
    info = probe(film)
    assert float(info["format"]["duration"]) == pytest.approx(4.0, abs=0.1)
    assert {s["codec_type"] for s in info["streams"]} == {"video", "audio"}
    r, g, b = pixel(film, 0.2, 40, 150)
    assert r > 200 and g < 60 and b < 60          # red first
    r, g, b = pixel(film, 2.0, 40, 150)
    assert b > 200 and r < 60                      # blue in the middle
    r, g, b = pixel(film, 1.0, 280, 40)
    assert g > 200 and r < 60                      # the green overlay top right
    r, g, b = pixel(film, 1.0, 40, 40)
    assert b > 200 or r > 200                      # not under the overlay
    assert "markers: 1.00 s cut" in ans["note"]


def test_render_a_stretch_and_a_missing_source(clips, tmp_path, monkeypatch, capsys):
    given = E.name_sources([clips["red"], clips["tone"]], ["shot", "music"])
    e = E.for_disk(E.blank(E.resolve({}, given)))
    e["sources"]["shot"]["path"] = "/nowhere/shot.mp4"
    path = tmp_path / "e.json"
    path.write_text(json.dumps(e))
    out = tmp_path / "o"
    out.mkdir()
    code, ans = run({"api": 1, "command": "render", "inputs": {"edit": str(path)}, "config": {},
                     "out_dir": str(out)}, monkeypatch, capsys)
    assert code == 1 and "no file for shot" in ans["error"]
    code, ans = run({"api": 1, "command": "render", "inputs": {"edit": str(path), "clips": [str(clips["red"])],
                                                                "names": ["shot"], "from_s": 1, "to_s": 2.5},
                     "config": {"quality": "draft"}, "out_dir": str(out)}, monkeypatch, capsys)
    assert code == 0, ans
    assert float(probe(out / "edit.mp4")["format"]["duration"]) == pytest.approx(1.5, abs=0.1)
