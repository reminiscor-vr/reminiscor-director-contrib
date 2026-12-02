# ableton

Music for the film made in the creator's Ableton Live (11 or later, 12.2+ for the guide track): you, the creator or both write it in Live, scored to the film's cuts, then `render` records it back as an audio asset for the timeline. Free; nothing leaves the computer.

## When to use it

The creator has Live and wants to score the film in it, by hand, by you, or by both. Not when they want music without Live: their own samples and a beat are the `sampler` plugin; generated music is `gen_music`.

## Once: install

```bash
reminiscor-director plugin run ableton install
```

It copies the bridge (a MIDI Remote Script called ReminiscorDirector) into Live's User Library and writes a token for it. Then the creator, in Live: **Settings → Link, Tempo & MIDI → Control Surface → ReminiscorDirector**, with Input and Output **None**. If Live was open during install, they quit and reopen it first. Then check:

```bash
reminiscor-director plugin run ableton status
```

Run `status` at the start of every session in Live too: it tells you the tempo, the tracks and their clips as they are now. The creator may have changed things by hand.

## The flow

1. **Prepare** the set for the film. Get the cut times from `project status` (each shot's start on the timeline, in seconds):

   ```bash
   reminiscor-director plugin run ableton prepare --film <rendered film.mp4> \
     --cues $'0 opening\n6.5 the door\n14.2 chase\n31 ending' --tempo 92
   ```

   - The film's sound goes on a track called **Film (guide)** at bar 1, unwarped, so it stays in sync whatever the tempo. Prepare again and it is replaced.
   - `--cues`: one cut per line as `<seconds> <label>`, or just `6.5, 14.2, 31`. They become the track **Film cuts**: one empty clip per shot, from its cut to the next, named `cut 1 opening`, `cut 2 the door`, …. Not locators: Live snaps a locator set from the API to the grid, so it would miss the cut. Prepare again and the track is replaced.
   - `--tempo` first, then the cuts: they are placed in beats, so a tempo change later moves them off the cuts (the guide stays right, it's unwarped). Prepare again after a tempo change.
   - The picture can't be placed from the API. If the creator wants to watch while writing, they drag the film into the Arrangement at bar 1.

2. **Write the music** with `exec` (below), or let the creator play and write. Work in the **Arrangement**, from bar 1 = 0 s of the film. Seconds to beats: `beat = seconds * tempo / 60`.

3. **Render**:

   ```bash
   reminiscor-director plugin run ableton render --project <p>
   ```

   It plays the Arrangement in real time and records Live's master into a new track (input *Resampling*), with **Film (guide)** muted, then removes that track and puts the set back as it was. A 45 s film takes about 45 s. Without `--end` it stops where the guide ends (else at the last clip). `--start 12 --end 30` renders a part; place it at 12 s on the timeline. With `--project` the WAV becomes an `audio` asset; put it on the timeline as any other audio.

## exec: Python in Live

```bash
reminiscor-director plugin run ableton exec --code '<python>'
```

The code runs on Live's main thread with these names: `song`, `app`, `tracks`, `returns`, `master`, `browser`, `Live`, `MidiNoteSpecification`, `find_track(name)`, `find_item(parent, query)`, `find_items(parent, query)`, `load_to(track, parent, query)`, `json`, `time`. An expression returns its value; statements return what they put in `result`. Each call is a fresh scope.

A MIDI part in the Arrangement:

```python
song.create_midi_track(-1)
t = song.tracks[len(song.tracks) - 1]
t.name = "Pads"
load_to(t, browser.instruments, "Drift")
clip = t.create_midi_clip(0.0, 32.0)          # start beat, length in beats (Live 12)
clip.add_new_notes(tuple([
    MidiNoteSpecification(pitch=48, start_time=0.0, duration=8.0, velocity=80),
    MidiNoteSpecification(pitch=55, start_time=0.0, duration=8.0, velocity=70),
]))
result = clip.name
```

- `track.create_midi_clip(start, length)` and `track.create_audio_clip(path, start)` put clips in the Arrangement (Live 12). On Live 11, write in Session clip slots and ask the creator to record them into the Arrangement.
- Read the set: `[(t.name, [(c.name, c.start_time, c.end_time) for c in t.arrangement_clips]) for t in song.tracks]`.
- The cuts: `[(c.name, c.start_time) for c in find_track("Film cuts").arrangement_clips]` (in beats).
- Loading: `load_to(track, browser.instruments | browser.drums | browser.sounds | browser.audio_effects, "<name>")`. Put `time.sleep(0.3)` between two loads in one call, or loads silently fail.
- Swap an instrument: `track.delete_device(0)`, then `load_to(...)`; the new one goes first, the effects after it stay.
- Device parameters are numbers, often 0–1 whatever the knob shows. Read the real unit with `p.str_for_value(v)` and search for the value that gives the one you want; quantized ones list their choices in `p.value_items` (set the index).
- Mixer: `track.mixer_device.volume.value` (0–1, 0.85 = 0 dB; find a dB with `str_for_value`), `.panning.value` (−1…1). The fader comes after the devices: turning a distorted track down keeps its distortion.
- Levels while playing: `track.output_meter_level` (0–1, Live's meter scale), `song.master_track.output_meter_level`. For a real measure, `render` a part and check it with ffmpeg.
- Sidechain (a ducking "pump"): a Compressor's `input_routing_type` from `available_input_routing_types` by `display_name` (the kick track), and its `S/C On` parameter. Release shorter than a beat, or the pump comes and goes.
- Automation can't be written into an Arrangement clip (`create_automation_envelope` refuses). Build a Session copy instead: `slot.create_clip(len)`, copy the notes, `env = clip.create_automation_envelope(param)`, `env.insert_step(start, length, value)` per step, then `track.duplicate_clip_to_arrangement(clip, start)` (replaces what's there) and `slot.delete_clip()`.
- Arrangement notes: `clip.get_notes_extended(0, 128, 0.0, clip.length)`, change `.pitch`/`.velocity`/`.duration` and `clip.apply_note_modifications(notes)`; `clip.remove_notes_by_id([...])`.
- A call has 12 s on Live's main thread. Split long work into several calls.
- Stopped, Live ignores `song.current_song_time = x`: set the start marker, `song.start_time = x`, then `song.start_playing()`. While playing, `current_song_time` jumps.
- Use `find_track(name)`, not indexes: indexes shift when tracks are added or removed.
- Multi-line code that fails halfway has done its first half. `song.undo()` takes back one step.
- Tell the creator what you put in the set; it's their set. Don't delete their tracks or clips unless they ask.
- The creator may work in Live at the same time: read the set again (devices, faders, mutes) before each change and keep what they changed. Muting is undone with one click; prefer it to deleting.

## Settings (`plugin config ableton`)

- `port`: the bridge's local port (16620). Only if something else uses it; then `install` again and restart Live.
- `user_library`: empty finds it from Live's settings. Set it if `install` says there's no User Library.

## Pitfalls

- **Live closed, or the control surface not chosen**: every command but `install` stops with a sentence saying which. Ask the creator; you can't open Live or choose it for them.
- **"Live refused the token"**: Live is running an older bridge. Ask the creator to restart Live.
- `render` records what Live plays: everything not muted, live. Solo'd tracks or an audio device that is off show up in the result; a count-in (Settings → Record) only delays it. The creator shouldn't touch Live while it records; pressing Stop ends the render with an error.
- The guide is unwarped audio; tempo automation in the set would move the music against it. Keep one tempo, or tell the creator.
- `render` returns 24-bit WAV at Live's sample rate. Check it with `project loudness` before the final render.
- Anything `exec` runs is real Python in Live with the creator's files in reach: only run code you wrote for this set.
