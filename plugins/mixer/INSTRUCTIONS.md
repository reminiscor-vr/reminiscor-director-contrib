# mixer

Several finished audio files mixed into one stereo WAV, each with its own level, start, cut, fades and pan. No AI, free, nothing leaves the computer (ffmpeg on this machine).

## When to use it

The creator wants one music file from several: stems from the sampler (`sampler_beat`, `sampler_drums`, `sampler_melody`), a recorded part over a beat, a piece to hand on or reuse as one asset.

Not for:

- **Sound under a film.** Music, voice and effects under the shots belong on the director's timeline tracks, where each clip has its gain, fades and volume line and stays editable. Mix there, not here.
- **One piece from samples.** Drums and a melody played from samples belong in one sampler score (several tracks in one JSON score), not in separate renders mixed afterwards.

## How

```bash
reminiscor-director plugin run mixer mix --tracks drums.wav --tracks melody.wav --mix mix.json --project <p>
```

- `--tracks` once per file; any audio ffmpeg reads (WAV, MP3, FLAC, M4A…). A track's name is its file name without the extension (`drums.wav` is `drums`). Two tracks can't share a name: copy one under another name first.
- `--mix mix.json` (optional): per-track settings, below. Without it every track plays from 0 s at its own level.
- `--seconds 30` cuts or pads the result to that length.
- `--project <p>` adds the WAV to the project as an `audio` asset, named after the plugin and the first track (`mixer_drums`), or `--asset-name <name>`: use it when the creator names the piece (`--asset-name theme`). A run under the same name again is its next version.

The answer's note says the tracks mixed, the length, the peak and the integrated loudness, and warns of a mix that went over 0 dBFS before the limiter, a track cut by `--seconds`, or one that starts after the end.

### The mix JSON (write it for the creator)

```json
{"tracks": {
  "drums":  {"gain_db": -2},
  "melody": {"gain_db": -4, "start_s": 4.8, "from_s": 0, "length_s": 10, "fade_in_s": 0.5, "fade_out_s": 1, "pan": -0.3}
}}
```

Every key is optional, and a track not listed plays from 0 s at 0 dB.

- `gain_db`: -60 to +24.
- `start_s`: when the track starts in the mix.
- `from_s`, `length_s`: the part of the file that plays (from `from_s`, for `length_s` seconds).
- `fade_in_s`, `fade_out_s`: fades at the start and end of that part.
- `pan`: -1 (left only) to 1 (right only), 0 centred; a balance, so a stereo track keeps its own width.

An unknown track name or key, or a value out of range, stops the run with a sentence listing what is valid.

## Settings (`plugin config mixer`)

- `sample_rate`: 48000 (video) or 44100.
- `limiter`: on (default), the mix's peaks stay under -1 dBFS. Off, a mix over full scale clips.
- `loudness`: `off` (default), or a LUFS target such as `-14` (streaming) or `-23` (broadcast); the mix is then turned to that loudness. Ask the creator only if they say where the music goes.

## Pitfalls

- Levels add up: tracks are summed at their own levels, not averaged. When stacking many tracks, turn each down (-3 to -6 dB each) instead of leaning on the limiter; a note saying the mix peaked over 0 dBFS before the limiter means it is working hard and may sound squashed.
- Listen before using it, and measure it in the project: `reminiscor-director project loudness <p> <asset>`.
- Times are in seconds, not beats: to start a part on a bar, work it out from the tempo (at 100 BPM a 4/4 bar is 2.4 s).
