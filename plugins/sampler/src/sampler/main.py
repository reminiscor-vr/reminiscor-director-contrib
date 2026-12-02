"""The sampler plugin's program: one JSON request on stdin, one JSON answer
on stdout (reminiscor-director plugin API 1)."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

from .score import Hit, ScoreError, from_json, from_midi, parse_map

RELEASE = 0.03  # seconds of fade where a note is cut short
TAIL = 0.0  # nothing after the last sound ends


def load_sample(path: Path, rate: int) -> np.ndarray:
    """A sound file as float32 stereo at `rate`, decoded by ffmpeg."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise ScoreError("no ffmpeg on PATH: run `reminiscor-director setup`")
    done = subprocess.run([ffmpeg, "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(rate), "-"],
                          capture_output=True)
    if done.returncode != 0 or not done.stdout:
        raise ScoreError(f"{path.name} is no sound ffmpeg can read: {done.stderr.decode(errors='replace')[-300:]}")
    return np.frombuffer(done.stdout, dtype=np.float32).reshape(-1, 2).copy()


def repitch(x: np.ndarray, semitones: float) -> np.ndarray:
    """Played faster or slower, as a sampler does: higher is shorter."""
    if abs(semitones) < 1e-6:
        return x
    ratio = 2 ** (semitones / 12)
    n = max(1, int(len(x) / ratio))
    src = np.arange(n) * ratio
    idx = np.arange(len(x))
    return np.stack([np.interp(src, idx, x[:, c]) for c in range(2)], axis=1).astype(np.float32)


def render(hits: list[Hit], samples: dict[str, np.ndarray], rate: int, seconds: float | None) -> np.ndarray:
    pieces = []
    for h in hits:
        x = repitch(samples[h.sample], h.semitones)
        if h.length is not None:
            n = int((h.length + RELEASE) * rate)
            if n < len(x):
                x = x[:n].copy()
                fade = min(len(x), int(RELEASE * rate))
                if fade:
                    x[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)[:, None]
        pieces.append((int(round(h.at * rate)), x * h.gain))
    end = max((at + len(x) for at, x in pieces), default=0) + int(TAIL * rate)
    if seconds:
        end = int(seconds * rate)
    out = np.zeros((max(end, 1), 2), dtype=np.float32)
    for at, x in pieces:
        if at >= len(out):
            continue
        x = x[: len(out) - at]
        out[at: at + len(x)] += x
    return out


def write_wav(path: Path, x: np.ndarray, rate: int, normalize: bool) -> float:
    peak = float(np.max(np.abs(x))) if x.size else 0.0
    target = 10 ** (-1 / 20)
    if peak > 0 and (normalize or peak > target):
        x = x * (target / peak)
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(pcm.tobytes())
    return peak


def handle(req: dict) -> dict:
    if req.get("command") != "render":
        raise ScoreError(f"no command {req.get('command')!r}")
    inp, cfg = req["inputs"], req.get("config") or {}
    rate = int(cfg.get("sample_rate") or 48000)
    root = float(cfg.get("root_note") if cfg.get("root_note") is not None else 60)
    files = [Path(p) for p in (inp["samples"] if isinstance(inp["samples"], list) else [inp["samples"]])]
    stems = [p.stem for p in files]
    if len(set(stems)) != len(stems):
        raise ScoreError("two samples have the same name; rename one")
    score = Path(inp["score"])
    tempo = inp.get("tempo")
    skipped = 0
    if score.suffix.lower() in (".mid", ".midi"):
        hits, skipped = from_midi(score, stems, root, tempo, parse_map(inp.get("map")))
    else:
        hits = from_json(score, stems, root, tempo)
    if not hits:
        raise ScoreError("the score plays nothing")
    used = {h.sample for h in hits}
    sounds = {p.stem: load_sample(p, rate) for p in files if p.stem in used}
    mix = render(hits, sounds, rate, inp.get("seconds"))
    out = Path(req["out_dir"]) / "sampler.wav"
    peak = write_wav(out, mix, rate, cfg.get("normalize", True) is not False)
    note = f"{len(hits)} notes from {len(used)} sample(s), {len(mix) / rate:.2f} s"
    if skipped:
        note += f"; {skipped} MIDI notes had no sample in the map and were skipped"
    if peak > 1:
        note += "; it was louder than full scale and was turned down"
    return {"outputs": {"audio": out.name}, "note": note}


def main() -> int:
    try:
        req = json.loads(sys.stdin.read())
        answer = handle(req)
    except ScoreError as e:
        print(f"sampler: {e}", file=sys.stderr)
        return 1
    print(json.dumps(answer))
    return 0


if __name__ == "__main__":
    sys.exit(main())
