# SPDX-License-Identifier: Apache-2.0
"""The real model on a clip of known speech: a Russian line, pink noise, an
English line, silence. The speech is synthesised on the spot (`say` on a Mac,
`espeak-ng` elsewhere), so its times are known from the pieces' lengths.

`tools` tests: `uv run pytest -m tools`. The first run downloads the weights
(about 0.7 GB) into PARAKEET_CACHE, else REMINISCOR_PLUGIN_DATA/weights,
else the Hugging Face cache."""

from __future__ import annotations

import io
import json
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import pytest

from parakeet import main as program

pytestmark = [pytest.mark.tools, pytest.mark.skipif(not shutil.which("ffmpeg"), reason="needs ffmpeg on PATH")]

RU = "Привет, это проверка расшифровки речи."
EN = "The quick brown fox jumps over the lazy dog."
TOLERANCE_S = 0.35  # the detector pads speech a little, and synthesised speech starts after a breath
RATE = 16000


def speak(text: str, lang: str, path: Path) -> None:
    raw = path.with_suffix(".raw.wav")
    if sys.platform == "darwin" and shutil.which("say"):
        voice = {"ru": "Milena", "en": "Samantha"}[lang]
        aiff = path.with_suffix(".aiff")
        subprocess.run(["say", "-v", voice, "-o", str(aiff), text], check=True)
        src = aiff
    elif shutil.which("espeak-ng"):
        subprocess.run(["espeak-ng", "-v", lang, "-w", str(raw), text], check=True)
        src = raw
    else:
        pytest.skip("needs `say` (Mac) or `espeak-ng` to make speech")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ac", "1", "-ar", str(RATE), str(path)], check=True)


def silence(path: Path, seconds: float, noise: bool = False) -> None:
    src = f"anoisesrc=d={seconds}:c=pink:a=0.03:r={RATE}" if noise else f"anullsrc=r={RATE}:cl=mono"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", src, "-t", str(seconds),
                    "-ac", "1", "-ar", str(RATE), "-c:a", "pcm_s16le", str(path)], check=True)


def length(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        return w.getnframes() / w.getframerate()


@pytest.fixture(scope="module")
def clip(tmp_path_factory):
    """1.5 s silence, the Russian line, 4 s pink noise, the English line, 2 s
    silence, as a video; with each line's start and end."""
    d = tmp_path_factory.mktemp("clip")
    parts = [d / f"{i}.wav" for i in range(5)]
    silence(parts[0], 1.5)
    speak(RU, "ru", parts[1])
    silence(parts[2], 4.0, noise=True)
    speak(EN, "en", parts[3])
    silence(parts[4], 2.0)
    lens = [length(p) for p in parts]
    ru = (lens[0], lens[0] + lens[1])
    en = (sum(lens[:3]), sum(lens[:4]))
    joined = d / "talk.mp4"
    args = ["ffmpeg", "-v", "error", "-y"]
    for p in parts:
        args += ["-i", str(p)]
    args += ["-f", "lavfi", "-i", f"color=c=black:s=64x64:d={sum(lens):.3f}",
             "-filter_complex", "".join(f"[{i}]" for i in range(5)) + "concat=n=5:v=0:a=1[a]",
             "-map", "5:v", "-map", "[a]", "-c:v", "libx264", "-c:a", "aac", "-shortest", str(joined)]
    subprocess.run(args, check=True)
    return joined, ru, en, sum(lens)


def run(monkeypatch, capsys, out: Path, command: str, inputs: dict) -> dict:
    out.mkdir(exist_ok=True)
    req = {"api": 1, "plugin": "parakeet", "command": command, "inputs": inputs, "config": {}, "out_dir": str(out)}
    monkeypatch.setattr("sys.stdin", io.StringIO(json.dumps(req)))
    code = program.main()
    got = capsys.readouterr()
    answer = json.loads(got.out.strip().splitlines()[-1])
    assert code == 0, (answer, got.err[-2000:])
    return answer


def test_known_speech_at_known_times(monkeypatch, capsys, tmp_path, clip):
    video, ru, en, total = clip
    out = tmp_path / "out"
    answer = run(monkeypatch, capsys, out, "transcribe", {"media": str(video), "language": "ru"})
    t = json.loads((out / "transcript.json").read_text(encoding="utf-8"))
    assert answer["outputs"]["seconds"] == pytest.approx(total, abs=0.1)

    segs = t["segments"]
    assert len(segs) == 2, segs  # the noise between gives nothing
    first, second = segs
    assert "проверка" in first["text"].lower() and "расшифровки" in first["text"].lower()
    assert "fox" in second["text"].lower() and "dog" in second["text"].lower()
    assert first["start"] == pytest.approx(ru[0], abs=TOLERANCE_S) and first["end"] == pytest.approx(ru[1], abs=TOLERANCE_S)
    assert second["start"] == pytest.approx(en[0], abs=TOLERANCE_S) and second["end"] == pytest.approx(en[1], abs=TOLERANCE_S)
    assert "other_language" not in first and second["other_language"] is True
    for s in segs:
        assert s["words"] and s["start"] <= s["words"][0]["start"] <= s["start"] + 0.3  # model frames are 80 ms
        assert all(a["start"] <= b["start"] for a, b in zip(s["words"], s["words"][1:]))
        assert all(s["start"] <= w["start"] <= w["end"] <= s["end"] for w in s["words"])

    found = run(monkeypatch, capsys, tmp_path / "f1", "find",
                {"transcript": str(out / "transcript.json"), "phrase": "проверка расшифровки", "pad": 0})
    assert found["outputs"]["found"] == 1
    a, b = map(float, found["outputs"]["stretches"][0].split("-"))
    assert ru[0] < a < b <= ru[1] + TOLERANCE_S

    found = run(monkeypatch, capsys, tmp_path / "f2", "find",
                {"transcript": str(out / "transcript.json"), "phrase": "lazy dog"})
    a, b = map(float, found["outputs"]["stretches"][0].split("-"))
    assert en[0] + 1 < a < b <= en[1] + 0.2 + TOLERANCE_S  # the line's end, not its start
