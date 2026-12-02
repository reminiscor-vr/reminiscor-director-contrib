"""The mixer's program fed a request on stdin, as the director feeds it, with
test sounds made by ffmpeg. Run: uv run --project plugins/mixer pytest"""

from __future__ import annotations

import io
import json
import math
import shutil
import struct
import subprocess
import wave
from pathlib import Path

import pytest

from mixer import main as mixer

pytestmark = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="needs ffmpeg on PATH")
RATE = 48000


def tone(path: Path, seconds: float, freq: int = 440, volume_db: float = -6) -> Path:
    """A mono sine at `volume_db` dBFS peak."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"sine=f={freq}:d={seconds}:r={RATE}",
                    "-af", f"volume={volume_db + 18.06}dB", str(path)], check=True)
    return path


def noise(path: Path, seconds: float) -> Path:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anoisesrc=d={seconds}:a=0.1:r={RATE}",
                    "-ac", "2", str(path)], check=True)
    return path


def run(monkeypatch, capsys, tmp_path, tracks, mix=None, seconds=None, **config):
    out = tmp_path / "out"
    out.mkdir(exist_ok=True)
    inputs = {"tracks": [str(t) for t in tracks]}
    if mix is not None:
        m = tmp_path / "mix.json"
        m.write_text(json.dumps(mix))
        inputs["mix"] = str(m)
    if seconds is not None:
        inputs["seconds"] = float(seconds)
    req = {"api": 1, "plugin": "mixer", "command": "mix", "inputs": inputs,
           "config": {"sample_rate": "48000", "limiter": True, "loudness": "off", **config}, "out_dir": str(out)}
    monkeypatch.setattr("sys.stdin", io.StringIO(json.dumps(req)))
    code = mixer.main()
    got = capsys.readouterr()
    answer = json.loads(got.out.strip().splitlines()[-1]) if code == 0 else None
    return code, answer, got.err, out


def samples(path: Path) -> tuple[int, int, list[tuple[int, int]]]:
    with wave.open(str(path), "rb") as w:
        frames = w.readframes(w.getnframes())
        data = list(struct.iter_unpack("<hh", frames))
        return w.getframerate(), w.getnchannels(), data


def peak_db(frames, start_s=0.0, end_s=None, channel=None) -> float:
    a, b = int(start_s * RATE), int(end_s * RATE) if end_s is not None else len(frames)
    chans = [channel] if channel is not None else [0, 1]
    p = max((abs(f[c]) for f in frames[a:b] for c in chans), default=0)
    return 20 * math.log10(p / 32768) if p else float("-inf")


def test_mixes_at_own_levels_with_offset_and_gain(monkeypatch, capsys, tmp_path):
    a = tone(tmp_path / "drums.wav", 2, 220)
    b = tone(tmp_path / "melody.wav", 2, 660)
    code, answer, err, out = run(monkeypatch, capsys, tmp_path, [a, b],
                                 mix={"tracks": {"melody": {"start_s": 3, "gain_db": -12}}}, limiter=False)
    assert code == 0, err
    assert answer["outputs"] == {"audio": "mix.wav"}
    assert "2 track(s) mixed" in answer["note"]
    rate, channels, frames = samples(out / "mix.wav")
    assert (rate, channels) == (48000, 2)
    assert len(frames) / rate == pytest.approx(5.0, abs=0.01)  # melody ends at 3 + 2 s
    # drums alone at its own level (not divided by 2: normalize=0)
    assert peak_db(frames, 0.1, 1.9) == pytest.approx(-6, abs=0.3)
    assert peak_db(frames, 2.05, 2.95) == float("-inf")  # the gap before the melody
    assert peak_db(frames, 3.1, 4.9) == pytest.approx(-18, abs=0.3)  # -6 dB source, -12 dB gain


def test_seconds_cuts_pans_and_warns(monkeypatch, capsys, tmp_path):
    a = tone(tmp_path / "pad.wav", 4)
    late = tone(tmp_path / "late.wav", 1)
    code, answer, err, out = run(monkeypatch, capsys, tmp_path, [a, late], seconds=2.5,
                                 mix={"tracks": {"pad": {"pan": -1}, "late": {"start_s": 3}}})
    assert code == 0, err
    rate, _, frames = samples(out / "mix.wav")
    assert len(frames) / rate == pytest.approx(2.5, abs=0.01)
    assert peak_db(frames, channel=1) == float("-inf")  # panned hard left
    assert peak_db(frames, channel=0) == pytest.approx(-6, abs=0.3)
    assert "late starts at 3 s, after the mix ends" in answer["note"]


def test_seconds_pads_with_silence(monkeypatch, capsys, tmp_path):
    a = tone(tmp_path / "a.wav", 1)
    code, _, err, out = run(monkeypatch, capsys, tmp_path, [a], seconds=3)
    assert code == 0, err
    rate, _, frames = samples(out / "mix.wav")
    assert len(frames) / rate == pytest.approx(3.0, abs=0.01)
    assert peak_db(frames, 1.1, 3) == float("-inf")


def test_cut_and_fades(monkeypatch, capsys, tmp_path):
    a = tone(tmp_path / "a.wav", 6)
    code, _, err, out = run(monkeypatch, capsys, tmp_path, [a],
                            mix={"tracks": {"a": {"from_s": 1, "length_s": 3, "fade_in_s": 1, "fade_out_s": 1}}})
    assert code == 0, err
    rate, _, frames = samples(out / "mix.wav")
    assert len(frames) / rate == pytest.approx(3.0, abs=0.01)
    assert peak_db(frames, 0, 0.1) < -20  # fading in
    assert peak_db(frames, 1.2, 1.8) == pytest.approx(-6, abs=0.3)
    assert peak_db(frames, 2.95, 3) < -20  # faded out


def test_limiter_catches_a_loud_stack(monkeypatch, capsys, tmp_path):
    tracks = [tone(tmp_path / f"t{i}.wav", 2, 440, -2) for i in range(3)]  # same phase: sums to about +7.5 dBFS
    code, answer, err, out = run(monkeypatch, capsys, tmp_path, tracks)
    assert code == 0, err
    _, _, frames = samples(out / "mix.wav")
    assert peak_db(frames) <= -0.9
    assert "peaked at +" in answer["note"] and "before the limiter" in answer["note"]


def test_loudness_target(monkeypatch, capsys, tmp_path):
    a = noise(tmp_path / "n.wav", 5)
    code, answer, err, _ = run(monkeypatch, capsys, tmp_path, [a], loudness="-16")
    assert code == 0, err
    lufs = float(answer["note"].split(" LUFS")[0].rsplit(" ", 1)[-1])
    assert lufs == pytest.approx(-16, abs=1)


@pytest.mark.parametrize("mix, words", [
    ({"tracks": {"bass": {"gain_db": -2}}}, ["bass", "the tracks are: a, b"]),
    ({"tracks": {"a": {"volume": 1}}}, ["unknown setting", "volume", "gain_db"]),
    ({"tracks": {"a": {"gain_db": 30}}}, ["a.gain_db is from -60 to 24, not 30"]),
    ({"tracks": {"a": {"pan": -2}}}, ["a.pan is from -1 to 1"]),
    ({"tracks": {"a": {"start_s": -1}}}, ["a.start_s is 0 or more"]),
    ({"levels": {}}, ["unknown key", "levels", "tracks"]),
])
def test_bad_mix_json(monkeypatch, capsys, tmp_path, mix, words):
    a, b = tone(tmp_path / "a.wav", 1), tone(tmp_path / "b.wav", 1)
    code, _, err, out = run(monkeypatch, capsys, tmp_path, [a, b], mix=mix)
    assert code == 1
    assert err.startswith("mixer: ")
    for w in words:
        assert w in err
    assert not (out / "mix.wav").exists()


def test_duplicate_stems(monkeypatch, capsys, tmp_path):
    (tmp_path / "x").mkdir()
    a = tone(tmp_path / "drums.wav", 1)
    b = tone(tmp_path / "x" / "drums.wav", 1)
    code, _, err, _ = run(monkeypatch, capsys, tmp_path, [a, b])
    assert code == 1
    assert "same name drums" in err and str(a) in err and str(b) in err


def test_bad_loudness(monkeypatch, capsys, tmp_path):
    a = tone(tmp_path / "a.wav", 1)
    code, _, err, _ = run(monkeypatch, capsys, tmp_path, [a], loudness="loud")
    assert code == 1 and "LUFS target such as -14" in err
    code, _, err, _ = run(monkeypatch, capsys, tmp_path, [a], loudness="-2")
    assert code == 1 and "from -70 to -5 LUFS" in err


def test_no_ffmpeg(monkeypatch, capsys, tmp_path):
    a = tone(tmp_path / "a.wav", 1)
    monkeypatch.setattr(mixer.shutil, "which", lambda name: None)
    code, _, err, _ = run(monkeypatch, capsys, tmp_path, [a])
    assert code == 1
    assert "no ffmpeg on PATH" in err and "reminiscor-director setup" in err
