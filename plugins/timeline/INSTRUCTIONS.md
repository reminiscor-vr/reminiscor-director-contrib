# timeline

A multitrack edit of the project's clips, as in DaVinci Resolve: picture tracks V1, V2… (a higher one drawn over a lower one) and sound tracks A1, A2…, with clips cut, trimmed, moved, overlaid, sped up or slowed down, copied, and markers. `edit` opens an editor page in the creator's browser and returns the edit as JSON; `render` cuts and assembles that JSON into one MP4 with ffmpeg. No AI, free, nothing leaves the computer.

## When to use it

The creator wants to cut something together by hand from clips they have: takes, source videos, pictures, music. "Let me split it myself", "I want a timeline like in DaVinci", "put the logo in the corner for 3 seconds", "this part at double speed", "copy that piece to the end".

Not for:

- **The film itself.** The order of shots, their captions, fades, title cards, music tracks with volume lines and the watermark are the director's own timeline (`guide render`). Render this plugin's edit into an asset and put that asset in a shot or on the film's timeline like any source.
- **Cutting one shot's output.** `shot output <p> N --items "4[1.5-3.0]"` does it (`guide shots` § 5).
- **An edit made in DaVinci itself.** `video-ops otio` reads the `.otio` Resolve exports (`guide render` § 4).

## How

### 1. Open the editor

```bash
reminiscor-director plugin run timeline edit --clips take:3/2 --names take-3-2 --clips asset:city --names city --clips asset:music --names music --project <p> --asset-name cut
```

- `--clips` once per file the creator wants on hand (videos, pictures, sounds), as project refs, so the Canvas shows what the edit is made of. `--names`, once per clip **in the same order**, the name it gets in the editor and in the JSON; without it a clip is named after its file, which for a project file is usually meaningless. Use the creator's words: `take-3-2`, `city`, `music`.
- A new edit lays the pictures one after another on V1 and the sounds on A1, at the first picture's size and rate.
- To go on with an earlier edit: `--edit <its edit.json>` (the path, see "The edit's file" below; and the same `--clips`/`--names`, plus any new ones). The edit keeps its files in its run's folder and finds them there, but give them again anyway: the refs draw the Canvas lines.
- `--asset-name` names the edit's asset; a run under the same name again is its next version.

The command **waits until the creator presses Done** in the page (up to 55 minutes): run it in the background and tell the creator a browser tab opened with the editor. If they say no tab opened, the address is the last `timeline editor: http://127.0.0.1:…` line of the plugin's log (`<data>/logs/plugins/timeline.log`); give it to them. Every change is autosaved, so a page closed without Done (3 minutes with no word from it) still returns its last state, and the note says so. Cancel returns an error and saves nothing. `close` (below) ends it from the chat.

**More files while it's open.** When the creator wants another clip, sound or picture in the open editor (one of the project's, or one they just sent: add it to the project first), don't close it: send it there.

```bash
reminiscor-director plugin run timeline add --clips asset:ano_midnight_blue_audio --names ano-audio --clips asset:voice --names voice --project <p>
```

It shows up in the page's media within a couple of seconds, highlighted; tell the creator to drag it onto a track. The note lists the names it got (a taken name gets `_2`). It goes to the editor opened last; with none open it says so, and then it's `edit` with those clips. `add` makes no asset: what it adds is saved in the edit when the creator presses Done.

**Closing it from the chat.** When the creator says in the chat that they're done ("all set, render it", "close the timeline"), close it for them instead of asking them to press Done:

```bash
reminiscor-director plugin run timeline close
```

The page saves what it has (changes not yet autosaved too) and shows that Claude closed it; the `edit` run then returns the edit as Done would, its note starting with "closed at Claude's request". Wait for that run's answer before `render`. Close only on the creator's word: it ends their session in the page. With no editor open it says so.

What the creator does there (the page lists the keys too): drag media onto a track; **B** blade, click a clip to cut it, **⌘B** cut at the playhead; drag a clip's edge to trim, its body to move (also to another track of the same kind), **⌥**-drag for a copy; a clip dropped over another cuts it away (overwrite); **⌘C/⌘V** paste at the playhead, **⌘D** duplicate after it, **⌫** delete, **⇧⌫** ripple delete; **M** marker; speed, level, fades, opacity, fit and the box (picture-in-picture presets) in the panel on the right; **Space** plays.

### The edit's file

**Pass an edit by its path, not as `asset:cut`.** The director refuses a document asset as a plugin input for now ("… is a document (json), never a generation input", [seedance_director#367](https://github.com/reminiscor-vr/seedance_director/issues/367)). Each `edit` run writes its `edit.json` in its own folder, `<data>/outputs/plugins/timeline/<time>/edit.json` (the run's answer names it; else it's the newest such folder with an `edit.json`): keep that path and pass it as `--edit <path>`. The edit is still saved in the project as an asset, but the Canvas draws no line from it to the film until that's fixed.

### 2. Render it

```bash
reminiscor-director plugin run timeline render --edit <edit.json path> --clips take:3/2 --names take-3-2 --clips asset:city --names city --clips asset:music --names music --project <p> --asset-name cut-film
```

- The same `--clips`/`--names` as for `edit` and `add`, for the Canvas lines; without them render uses the files the edit kept. A source with no file stops the run, naming it.
- `--from-s 4 --to-s 12` renders only that stretch of the edit (a quick check of a part).
- The film is an H.264/AAC MP4 at the edit's size and rate: a `source` asset (`--take <shot>` makes it that shot's next take instead).
- Rendering takes about as long as the film on a laptop at `high`; `draft` (settings) is quicker for checks.

The answer's note gives the length, size, clips, sources and markers (with their times and labels): say them back in plain words, and use the markers when the creator asks to cut "at the markers".

### Editing the JSON yourself

When the creator asks in words ("make the second clip twice as fast", "cut the city at 4 seconds", "put the logo top right from 2 to 5 s"), change the edit JSON yourself, no editor needed; then render. Copy the edit's file (above) to your work folder, change it, render `--edit <work>/edit.json`, and add it to the project as a document so the creator has it (`reminiscor-director project add <p> --media <work>/edit.json --name cut-2 --role document`). Tell the creator what you changed in plain words.

```json
{"timeline_version": 1, "size": [1080, 1920], "fps": 30,
 "sources": {"city": {"path": "/abs/city.mp4", "kind": "video", "duration": 8.0},
             "logo": {"path": "/abs/logo.png", "kind": "image"}},
 "tracks": [
   {"id": "V1", "kind": "video", "clips": [
     {"src": "city", "at": 0, "in": 0, "out": 4},
     {"src": "city", "at": 4, "in": 4, "out": 8, "speed": 2}]},
   {"id": "V2", "kind": "video", "clips": [
     {"src": "logo", "at": 2, "in": 0, "out": 3, "rect": [0.62, 0.04, 0.34, 0.34], "opacity": 0.9}]},
   {"id": "A1", "kind": "audio", "clips": [{"src": "music", "at": 0, "in": 12, "out": 18, "gain_db": -6, "fade_out": 1}]}],
 "markers": [{"at": 4, "label": "drop"}]}
```

- A clip plays its source from `in` to `out` (seconds of the source) at `speed` (0.1–10, sound keeps its pitch), from `at` on the timeline; it lasts `(out - in) / speed`. A picture's `in`/`out` only give its length.
- Video tracks are listed **bottom to top**: a later one is drawn over an earlier one. Clips on one track must not overlap; to cut a clip, make two clips (the second's `in` is the first's `out`, its `at` the first's end).
- `rect`: `[x, y, width, height]` as parts of the frame (`null`: the whole frame); `fit`: `contain` (letterbox, default), `cover` (fill and crop), `stretch`.
- `gain_db` (-60 to +24), `mute`, `fade_in`, `fade_out` (seconds: picture to what lies under it, and sound). A video clip's own sound plays unless muted; a video on an audio track plays only its sound.
- A track's `mute` silences it, `hidden` hides its picture.
- A wrong value stops the run with the clip and the field named (`V1 clip 2.speed: 50; 0.1 to 10`).

## Settings (`plugin config timeline`)

- `open_browser`: on (default), `edit` opens its page in the default browser itself.
- `quality`: `high` (default, CRF 18), `medium`, `draft` (quick, for checks).

## Pitfalls

- `edit` blocks until Done: don't run it in the foreground of a short command, and don't start a second one while one is open: `add` brings more files into it.
- `--names` go with `--clips` by order: a missing name shifts nothing, but two names for one clip do. Give every clip a name.
- The preview in the page plays each clip's own file in the browser; a codec the browser can't play (ProRes, HEVC on some systems) shows black there but renders fine.
- Stopping a render (the command cut off, a signal) stops its ffmpeg and removes the half-written film; so does the plugin being killed outright, within a second or so.
- The page can preview a level only up to 0 dB; louder (`gain_db` > 0) is heard in the render.
