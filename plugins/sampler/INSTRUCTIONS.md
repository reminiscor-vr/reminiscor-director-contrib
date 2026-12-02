# sampler

Music made from the creator's own samples, played from a score. No AI, free, nothing leaves the computer.

## When to use it

The creator wants music or a beat from their own sounds: drum hits, a recorded note, a MIDI file they wrote. Not when they want generated music (that is `gen_music`).

## How

```bash
reminiscor-director plugin run sampler render \
  --score beat.json --samples kick.wav --samples snare.wav --samples hat.wav \
  --project <p>
```

- `--samples` once per sound file. A sample's name in the score is its file name without the extension (`kick.wav` is `kick`). Two samples can't share a name.
- `--project <p>` adds the WAV to the project as an `audio` asset; put it on the timeline as any other audio.
- `--tempo 96` changes the speed (BPM); `--seconds 30` cuts or pads the result to that length.

### A JSON score (write it for the creator)

```json
{"bpm": 100, "loop": 4, "tracks": [
  {"sample": "kick",  "steps": "x...x...x...x..."},
  {"sample": "snare", "steps": "....X.......X...", "gain_db": -2},
  {"sample": "hat",   "steps": "x.x.x.x.x.x.x.x.", "gain_db": -8},
  {"sample": "piano", "notes": [{"beat": 0, "pitch": 60, "beats": 2}, {"beat": 2, "pitch": 67, "beats": 2}]}
]}
```

- `steps`: one character per 16th note (`"step": 0.5` for 8ths): `x` a hit, `X` accented, `.` a rest. `|` and spaces are ignored, so `"x...|x...|"` reads well.
- `notes`: `beat` when it starts, `pitch` a MIDI note, `beats` how long (leave it out to play the whole sample), `velocity` 1–127.
- `loop`: how many times the pattern repeats. `beats` at the top sets the pattern's length when it should be longer than its last note.

### A MIDI file

- A drum part: map notes to samples, `--map 36=kick,38=snare,42=hat`. Notes not in the map are skipped, and the answer's note says how many.
- A melody: one sample and no map. Every note plays that sample at its pitch, against the root note in the settings (60 = middle C, the pitch the sample was recorded at).

## Settings (`plugin config sampler`)

- `root_note`: the note a melodic sample plays at its own pitch. Ask the creator which note their sample is, if it isn't C.
- `sample_rate`: 48000 (video) or 44100.
- `normalize`: on, the result peaks at -1 dB.

## Pitfalls

- Pitch is changed the classic sampler way, by playing faster or slower, so a high note is also shorter. Far from the root note it sounds thin; for a melody across octaves, ask for samples recorded nearer those notes.
- A long sample with no `beats` rings over the next notes. Give melodic notes a length.
- Listen before using it: `reminiscor-director project loudness` on the result, then render the timeline.
