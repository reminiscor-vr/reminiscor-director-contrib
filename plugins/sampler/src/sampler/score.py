"""A score as hits: when each sample plays, how long, at what pitch and level.

Two kinds of score:

- JSON, a pattern written by hand or by Claude:

      {"bpm": 100, "loop": 2, "tracks": [
        {"sample": "kick",  "steps": "x...x...x...x..."},
        {"sample": "snare", "steps": "....X.......X...", "gain_db": -2},
        {"sample": "piano", "notes": [{"beat": 0, "pitch": 60, "beats": 2}, {"beat": 2, "pitch": 64}]}]}

  `steps`: one character per step (`step` beats long, default 0.25, a 16th):
  `x` a hit, `X` an accented one, `.` or `-` a rest. `notes`: `beat` when it
  starts, `pitch` a MIDI note (played against the root note), `beats` how
  long (none: the whole sample), `velocity` 1-127. A track's `sample` is a
  sample file's name without its extension.

- MIDI (.mid): every note. With `map` (`36=kick,38=snare,42=hat`) each mapped
  note plays its sample as it is and other notes are skipped; without it, one
  sample plays every note at its pitch.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


class ScoreError(ValueError):
    pass


@dataclass
class Hit:
    sample: str  # a sample's stem
    at: float  # seconds
    length: float | None = None  # seconds; None: the whole sample
    semitones: float = 0.0  # pitch against the sample's own
    gain: float = 1.0  # linear


def parse_map(text: str | None) -> dict[int, str]:
    out: dict[int, str] = {}
    for part in (text or "").replace(";", ",").split(","):
        if not part.strip():
            continue
        note, _, sample = part.partition("=")
        try:
            out[int(note.strip())] = sample.strip()
        except ValueError:
            raise ScoreError(f"map: {part.strip()!r} is not note=sample (e.g. 36=kick)") from None
        if not sample.strip():
            raise ScoreError(f"map: {part.strip()!r} names no sample")
    return out


def db(x: float) -> float:
    return 10 ** (x / 20)


def from_json(path: Path, samples: list[str], root: float, tempo: float | None) -> list[Hit]:
    try:
        score = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        raise ScoreError(f"{path.name} is no valid JSON: {e}") from None
    if not isinstance(score, dict) or not isinstance(score.get("tracks"), list):
        raise ScoreError('a JSON score is {"bpm": 100, "tracks": [...]}')
    bpm = float(tempo or score.get("bpm", 120))
    if bpm <= 0:
        raise ScoreError("bpm must be above 0")
    beat = 60.0 / bpm
    loops = int(score.get("loop", 1))
    hits: list[Hit] = []
    pattern_beats = 0.0
    for i, t in enumerate(score["tracks"]):
        name = t.get("sample")
        if name not in samples:
            raise ScoreError(f"track {i + 1}: no sample {name!r}; the samples are {', '.join(samples)}")
        gain = db(float(t.get("gain_db", 0)))
        if "steps" in t:
            step = float(t.get("step", 0.25))
            steps = "".join(c for c in str(t["steps"]) if not c.isspace() and c != "|")
            for n, c in enumerate(steps):
                if c in "xX":
                    hits.append(Hit(name, n * step * beat, None, 0.0, gain * (1.0 if c == "X" else 0.75)))
                elif c not in ".-":
                    raise ScoreError(f"track {i + 1}: step {n + 1} is {c!r}; use x, X, . or -")
            pattern_beats = max(pattern_beats, len(steps) * step)
        for n in t.get("notes", []):
            start = float(n.get("beat", 0))
            length = n.get("beats")
            vel = float(n.get("velocity", 100)) / 127
            hits.append(Hit(name, start * beat, float(length) * beat if length else None,
                            float(n.get("pitch", root)) - root, gain * vel))
            pattern_beats = max(pattern_beats, start + float(length or 0))
        if "steps" not in t and "notes" not in t:
            raise ScoreError(f"track {i + 1}: give `steps` or `notes`")
    length_beats = float(score.get("beats", 0)) or pattern_beats
    if loops > 1:
        span = length_beats * beat
        hits = [Hit(h.sample, h.at + k * span, h.length, h.semitones, h.gain) for k in range(loops) for h in hits]
    return hits


def from_midi(path: Path, samples: list[str], root: float, tempo: float | None, mapping: dict[int, str]) -> tuple[list[Hit], int]:
    import mido

    try:
        mid = mido.MidiFile(path)
    except (OSError, ValueError, EOFError) as e:
        raise ScoreError(f"{path.name} is no MIDI file mido can read: {e}") from None
    if not mapping and len(samples) != 1:
        raise ScoreError("several samples and no map: say which note plays which (`--map 36=kick,38=snare`), "
                         "or give one sample to play the melody on")
    for note, name in mapping.items():
        if name not in samples:
            raise ScoreError(f"map: note {note} plays {name!r}, which is no sample; the samples are {', '.join(samples)}")
    first_tempo = next((m.tempo for tr in mid.tracks for m in tr if m.type == "set_tempo"), 500000)
    scale = (mido.tempo2bpm(first_tempo) / tempo) if tempo else 1.0
    now, open_notes, hits, skipped = 0.0, {}, [], 0
    for msg in mid:  # times in seconds, tempo changes applied
        now += msg.time
        if msg.type == "note_on" and msg.velocity > 0:
            open_notes.setdefault((msg.channel, msg.note), []).append((now, msg.velocity))
        elif msg.type in ("note_off", "note_on"):
            starts = open_notes.get((msg.channel, msg.note))
            if not starts:
                continue
            start, vel = starts.pop(0)
            if mapping:
                if msg.note not in mapping:
                    skipped += 1
                    continue
                hits.append(Hit(mapping[msg.note], start * scale, None, 0.0, vel / 127))
            else:
                hits.append(Hit(samples[0], start * scale, (now - start) * scale, msg.note - root, vel / 127))
    return hits, skipped
