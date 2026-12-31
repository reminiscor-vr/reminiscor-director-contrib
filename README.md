# reminiscor-director-contrib

Plugins for [reminiscor-director](https://github.com/reminiscor-vr/skills). A plugin adds an ability to the director without changing it: a program with a described JSON input and output, ComfyUI node packs and workflows, or both, plus `INSTRUCTIONS.md` that tells Claude when and how to use it.

Each folder under `plugins/` is one plugin.

| Plugin | What it does |
|---|---|
| [sampler](plugins/sampler) | Music from your own samples and a score (MIDI or a JSON pattern), no AI |
| [mixer](plugins/mixer) | Several audio files mixed into one WAV, each with its own level, start, cut, fades and pan, no AI |
| [parakeet](plugins/parakeet) | Speech to text with each segment's and word's times, and a phrase found as a stretch to cut; NVIDIA Parakeet TDT 0.6B v3 (CC-BY-4.0, [notice](plugins/parakeet/NOTICE.md)) on the CPU, 25 European languages |
| [ytdlp](plugins/ytdlp) | A video or only its sound from a link (YouTube and other sites) as a project asset, a stretch of it if asked; [yt-dlp](https://github.com/yt-dlp/yt-dlp) with Deno for YouTube, both installed with the plugin |
| [docx](plugins/docx) | A Word document (.docx) as Markdown, so the Canvas shows it as text and the story skills read it: headings, lists, tables, links; each picture a marked place; [mammoth](https://github.com/mwilliamson/python-mammoth) (BSD-2) and [markdownify](https://github.com/matthewwithanm/python-markdownify) (MIT), no AI |
| [timeline](plugins/timeline) | A multitrack edit of clips as in DaVinci Resolve (cut, trim, move, overlay, speed, copy and paste, markers) in an editor page it opens in the browser, saved as JSON and rendered to MP4 by ffmpeg, no AI |
| [llm-text](plugins/llm-text) | Text written by another model (Grok, DeepSeek, Kimi, Qwen, GLM, GPT, Claude…) through ComfyUI's OpenRouter partner node, as a paid `text` generation: the request and the answer are Prompt cards on the Canvas; no program, one workflow |

Recipes (plugin API 3, [reminiscor-vr/seedance_director#370](https://github.com/reminiscor-vr/seedance_director/issues/370)):

| Recipe | What it makes |
|---|---|
| [recipe-photos](plugins/recipe-photos) | A series of realistic photos from a brief, no script or storyboard |
| [recipe-reels](plugins/recipe-reels) | A vertical reel, 15–30 s, straight to takes with no storyboard |
| [recipe-music](plugins/recipe-music) | A track from the creator's own samples (`sampler`, `mixer`) |
| [recipe-edit](plugins/recipe-edit) | A video cut from footage the creator has (`timeline`, `parakeet`, `ytdlp`) |

Story skills (for the director's `story-skills` plugin): skills for Claude, not plugins, each a folder under [skills/](skills) with a `SKILL.md`. Every one follows [skills/story-rules.md](skills/story-rules.md) when it runs; [skills/AUTHORING.md](skills/AUTHORING.md) is the checklist for writing or adapting one. All are our own English text, written from a source's method:

Each skill has its `FIELD-MAP.md` (where its result lands in the Story) and, for a source under MIT, Apache or CC-BY, a `NOTICE.md` with the source's licence. One skill per step, in the order of the stacks:

| Step | Skill | What it does | Method after |
|---|---|---|---|
| Brief (a spot) | [ad-brief](skills/ad-brief) | A commercial's, brand film's or product video's brief settled with the creator: product, goal, audience and how aware they are, the one proposition and its proof, the claims it may make and what backs each, one call to action, mandatory elements and disclosures, the brand's limits, where it plays and how long; then two or three concepts and hook directions in three layers to pick from | mbfinotti/advertising-skills (MIT) |
| Idea and greenlight | [greenlight](skills/greenlight) | An idea taken to GO, REVISE or STOP: where it plays and as what (a serial, one story, one moment), engine × fresh twist, eight axes scored, the biggest risk and the cheapest test, a premise and, for a serial, a three-episode pilot | Hao0321/ai-short-drama (MIT) |
| Source adaptation | [source-intake](skills/source-intake) | A creator's text (novel, chat, synopsis) taken into a Story: whose story it is, graded A–D0 for the screen, what to keep, merge or cut | zhlmi/narrative-to-screen-reader (no licence: method only) |
| Source adaptation | [novel-breakdown](skills/novel-breakdown) | The text read chapter by chapter into story units, ranked payoffs, characters and world with evidence, each unit judged for the screen, and episode candidates | zenstory-ai/drama-skills (MIT) |
| Bible and characters | [story-bible](skills/story-bible) | The story core and its knot, the engine that escalates, world rules, characters as two-way leverage, looks, places, props, secrets and who knows, and, for a serial, the episode map with goal, turn, hook, cliff and hand-off | zenstory-ai/drama-skills (MIT) |
| Arc plan | [arc-plan](skills/arc-plan) | A long serial (60 episodes and more) cut into arcs of 10–20 episodes by how the hero uses the same power: the current arc planned whole and the next by goal and size, written never replanned, episodes laid out ten at a time with a no-repeat check and the last batch's tails picked up, a strong first three for every arc, and what the viewer knows by each episode | oh-story-claudecode story-long-write (MIT); jtydhr88/screenwriting-skills sw-series-engine-bible (MIT, method only) |
| Season outline and hooks | [season-beats](skills/season-beats) | Save the Cat over the season and inside each episode, seven kinds of opening hook, five forms of cliff and what is not one, the debt each episode leaves and what a delay must pay, pressure and release; for longer episodes (a web or YouTube series) an act grid with a cold open, act-outs and a tag, A/B/C storylines woven across the season, serial, episodic or hybrid endings, and the shape of a six-to-ten-episode season | catyiqian/qianqianwriting (no licence: method only); short-drama-factory (MIT); oh-story-claudecode (MIT); jtydhr88/screenwriting-skills sw-series-structure (MIT, method only) |
| Structure of one story | [story-beats](skills/story-beats) | One story's structure (a short film, a social short): the final image first, the Story Spine, the beats over its length (seven for a short, fifteen for 10–20 minutes, or for 90 seconds and under expectation, break and redefinition), the emotion curve, false hooks, and audits of the beat sheet | mblode/video-studio storycraft (MIT), adapted: its text kept where it serves; gyoridavid/short-drama-skills (MIT); oh-story-claudecode (MIT) |
| Episode scripts | [episode-scripts](skills/episode-scripts) | Episodes written as scenes with action and lines from the map, for Claude to cut into plans | zenstory-ai/drama-skills (MIT) |
| Episode scripts (a narrated story) | [narration-script](skills/narration-script) | A story told by a voice over pictures (a children's tale, an explainer, a history or documentary short): the narrator's line beside what the viewer discovers, the voice never repeating the picture, a reveal landing on its word, the read paced by the Story's pacing, and for non-fiction every claim tied to a source the creator gave, with fact kept apart from staging | byteplus-sa/seed-cinema-studio illustrated-story-short (MIT, method only); AgriciDaniel/claude-youtube retention guide (MIT, method only) |
| Episode scripts (a spot) | [spot-script](skills/spot-script) | The spot written from its brief as one Episode: a hook that lands with the sound off within the Story's hook seconds, the body in the concept's shape (problem and answer, before and after, a demonstration, a person to camera, a small story), one proof, one ask, and an end card with every mandatory element, using only the claims the brief backs | mbfinotti/advertising-skills (MIT) |
| Prose (another telling) | [prose-telling](skills/prose-telling) | The Story told as prose to be read, a chapter per Episode (one chapter for a story told in one piece), in the Story's language: point of view, tense, voice and length agreed first, each chapter outlined, drafted from the characters, beats and script, checked against the Story and its hand-offs, line-edited, landed on the Episode so `story undo` brings the last one back, and exported as one Markdown file on the creator's word | danjdewhurst/story-skills (MIT), adapted: its text kept where it serves; haowjy/creative-writing-skills prose-writing (Apache-2.0, method only) |
| Review | [episode-continuity](skills/episode-continuity) | The joins between a serial's episodes checked lowest layer first, and each episode (or the one story) on its own (opening, cliff, pacing, lines, what is shown), broken promises as errors, with findings and the smallest fix | Tomsawyerhu/Chinese-WebNovel-Skill (no licence: method only); short-drama-factory (MIT); oh-story-claudecode (MIT) |
| Review (a spot) | [brief-check](skills/brief-check) | The spot checked against its brief: every mandatory element, every claim backed, one call to action, nothing the brand rules out, then the proposition, the hook with the sound off, the promise paid, the end card and the length, with findings and the cheapest fix; several openings compared two at a time | mbfinotti/advertising-skills (MIT) |
| De-AI | [humanizer](skills/humanizer) | Machine-made prose in the Story rewritten to read like the writer, without touching what happens; the triple retelling, and the moves to look for in Chinese | blader/humanizer (MIT), adapted: its text kept; oh-story-claudecode (MIT) |

Themes:

| Theme | How it looks |
|---|---|
| [theme-eva-01](plugins/theme-eva-01) | «Ева 01»: a control room in Unit-01's purple and lime green, on black with a glow, square corners, condensed capitals; set with `theme set theme-eva-01/eva-01` |

## Install one

```bash
reminiscor-director plugin add reminiscor-vr/reminiscor-director-contrib/plugins/sampler
```

Without `--commit` it takes the latest commit of the default branch; `--commit <id>` pins one (this repo is SHA-256, so commit ids are 64 hex). Nothing of a plugin runs until the creator ticks **Trusted** on its card on the director's plugins page (`http://127.0.0.1:8765/plugins`), and an update asks again.

A creator doesn't type any of this: they ask Claude to add the plugin, and Claude runs `plugin add` and sends them to the page.

- **Update:** the same `plugin add` again. Plugins don't update by themselves; a new commit is a new version, which waits for Trusted again.
- **Remove:** Delete on its card, or `reminiscor-director plugin remove <name>`.
- **What's installed:** `reminiscor-director plugin list`.

It needs a reminiscor-director with plugins: `reminiscor-director plugin --help` answers.

---

# Making a plugin

A plugin is a program with a described JSON input and output, ComfyUI node packs and workflows, or both, plus `INSTRUCTIONS.md` for Claude. It may also bring cards for the Canvas, views that draw its files, themes and the rules of the model its workflow runs. Some come with the program itself (`check`, `video-ops`, `music`, `finishing`); they follow the same rules, and `reminiscor-director plugin list` shows them.

## The folder

```
plugins/<name>/
  plugin.toml        what it is, its commands, settings, what the computer needs
  INSTRUCTIONS.md    for Claude: when to use it and how
  pyproject.toml     for run = "uv": a Python project with a console script
  src/<name>/…       its code
  workflows/…        optional: ComfyUI workflows in API format, with test/ and parms/ beside them
  views/…            optional: Canvas views, one HTML file each
  models/…           optional: model files, in the program's workflows/models/ format
  themes/…           optional: CSS themes
```

`plugin.toml` and `INSTRUCTIONS.md` are required. A plugin does at least one thing: a `[[commands]]` entry or a `[comfy]` workflow.

## plugin.toml

A full example, then each table:

```toml
[plugin]
name = "sampler"                       # lowercase letters, digits, _ and -, at most 48
description = "Music from your own samples and a score, no AI"
run = "uv"                             # "uv" or "exec"; only with [[commands]]
entry = "sampler"                      # run = "uv": a [project.scripts] name in pyproject.toml

[plugin.meta]
license = "Apache-2.0"
homepage = "https://github.com/reminiscor-vr/reminiscor-director-contrib"

[requires]
plugin_api = 1                         # 1, or 2 when it uses [[records]] / makes
systems = ["mac-arm64", "linux-x64", "windows-x64"]
ram_gb = 1
gpu = "none"                           # none, any, nvidia, apple
vram_gb = 0
disk_gb = 0.2
# comfyui = ">=0.3.60,<0.4"           # when it needs ComfyUI at some version

[[commands]]
name = "render"
description = "Play a score with your samples into one WAV"
takes = { score = "file:midi|json", samples = "file:audio[]", tempo = "number?" }
returns = { audio = "file:audio" }
# price = "{'type': 'usd', 'usd': 0.05 * inputs.samples}"   # only for a paid command
# makes = ["note"]                    # plugin_api 2: the record kinds its answer may carry

[[config]]
name = "root_note"
label = "Root note of a melodic sample"
type = "number"
default = 60
description = "the MIDI note a sample plays at its own pitch"
```

### `[plugin]`

- `run = "uv"`: a Python project. On its first run after the creator's yes the director runs `uv sync` in the plugin's folder (its own `.venv`), then each command is `uv run --project <folder> --no-sync <entry> <command>`. Put dependencies in `pyproject.toml`; nothing is shared with the director or ComfyUI.
- `run = "exec"`: a ready program per system, `exec = { "mac-arm64" = "bin/tool", "linux-x64" = "bin/tool", "windows-x64" = "bin/tool.exe" }`, paths inside the plugin. It is called as `<program> <command>` and made executable on Mac and Linux.

### `[requires]`

Checked before install, and again before the first run. A computer that lacks something gets a refusal that says what. All keys are optional; `systems` defaults to all three.

`plugin_api` is the protocol the plugin is spoken to in (§ How a command runs). The program speaks 1 and 2 and refuses any other at `add`. 1: files, texts and numbers in and out. 2: also records (`[[records]]`, `makes`); a manifest that uses them must say 2. A version 1 plugin runs unchanged.

### `[[commands]]`

`takes` and `returns` map a name to a type:

| Type | Means |
|---|---|
| `file:<kind>` | a file; several kinds with `\|`, as `file:midi\|json` |
| `text`, `number`, `bool` | a value |
| `…[]` | a list of them |
| `…?` | optional |

The kind of a returned file decides what it becomes in a project with `--project`: `audio` an audio asset, `video` a source, `image` a reference, anything else a document. The asset is named after the plugin and its first input file (`sampler_drums` from `drums.mid`), or `--asset-name <name>`; a run under the same name again is its next version. A command with several file outputs adds each output's name (`<name>_<output>`). With `--take <shot>` each video it returns becomes that shot's next take (one off the project's ratio is taken with a warning); a sound stays an audio asset.

A file input, with `--project`, may be anything the director knows, not only a path: `asset:drums`, `take:3/2`, `frame:2/1`, `panel:g12#4`, `render:r7`, or a name the creator gave. The plugin gets each as a file; the asset the run makes records the plugin, command, settings and every input, and the Canvas draws a line from each input to it.

`price` makes a command paid: a [JSONata](https://jsonata.org) formula, as ComfyUI's price badges are, over `{inputs, config}`, where a file input counts as how many files it is. It gives `{"type": "usd", "usd": n}`, `{"type": "range_usd", "min_usd": a, "max_usd": b}` or `{"type": "list_usd", "usd": [...]}`. A paid command runs only after the creator says yes to its Run card, once per yes: the run claims its id before the program starts, so a failed paid run has used its yes too. Leave `price` out for a free command. With `--project` a paid run is a line of the project's spend: the `usd` its answer gives (§ How a command runs), else the price.

`makes` (plugin API 2) lists the record kinds its answer may carry, each a `[[records]]` kind. A command that makes records needs `--project`, and may return no files at all.

### `[[config]]`

Settings the creator sets on the plugins page, or Claude with `plugin config <name> key=value`. `name` is lowercase letters, digits and `_`. Types: `text`, `number`, `bool`, `choice` (with `choices = [...]`), `file`, `secret`. `required = true` stops runs until it's set. Settings survive updates of the plugin.

A `secret` (the plugin's own API key) is typed only on the page, never in chat, and reaches the program only as the environment variable `PLUGIN_<NAME>` (`token` → `PLUGIN_TOKEN`). It has no default.

### `[comfy]` (optional)

```toml
[comfy]
nodes = [{ repo = "owner/ComfyUI-SomeNodes", commit = "<full commit id>", name = "SomeNodes" }]
workflows = ["workflows/upscale.json", { file = "workflows/clean.json", name = "clean", description = "…" }]
```

or, a workflow per table:

```toml
[[comfy.workflows]]
file = "workflows/upscale_pruna.json"
name = "upscale_pruna"
description = "one video upscaled to 1080p at 30 fps (PARM_VIDEO_0), as a take in mode reference"
serves = { kinds = ["take"], modes = ["reference"] }
```

- `nodes`: node packs installed into ComfyUI at the first run after the creator's yes, pinned to a commit. A pack is refused when its Python packages would change any package ComfyUI already has (a dry run of the same `uv pip install` setup does), and a plugin never replaces a pack it didn't install. `name` is its `custom_nodes` folder; default is the repo's name.
- `workflows`: ComfyUI workflows in API format (ComfyUI: Workflow → Export (API)). An entry takes `file`, `name`, `description`, `serves`. `plugin workflow <plugin> <name> --project P` adds one to a project as `<plugin>-<name>`; then it is priced, shown on a Run card and generated like any workflow.
- `serves`: what the workflow makes, in the keys of `[serves]` in the program's own workflow library (`workflows/parms/*.toml` next to the executable): `kinds` (`grid`, `frame`, `take`, `sheet`, `plate`, `track`), `modes` for a take (`text`, `reference`, `first-last frame`, `swap`, `edit`, `extend`), `task_type` (a mode = its task type), `sized`. A plugin's workflow is never a default, but where a kind and mode have no default Claude is shown the trusted plugins' workflows that serve it. Without `serves` it is still usable, by name.
- Next to a workflow, in the library's layout and both optional: its free test twin `test/<same file name>` (used while testing, instead of the paid one) and its param spec `parms/<stem>.toml` (the library's format, without `[serves]`, which goes on the entry). Without a spec its params are read from ComfyUI as any project workflow's.

### `models/` (optional): a model's rules

When a workflow runs a partner model the director has no file for, its runs get a "rules not declared" warning and only the director's own checks. A model file in the plugin's `models/`, in the format of the program's `workflows/models/*.toml` (`name`, `[recognise]`, `[checks]`, `[limits]`, `[advice]`, an image model's `[size]`), gives its runs that model's rules. Files are checked at `add`; a bad one is a bad manifest. They count only while the plugin is trusted, and after the library's: the program's own file for a model wins.

### `[[views]]` (optional): how its files look on the Canvas

A plugin can draw the files it reads in their Canvas cards: the sampler shows a score as a piano roll instead of JSON text.

```toml
[[views]]
name = "score"
title = "Piano roll"
file = "views/score.html"
ext = ["json"]
keys = ["bpm", "tracks"]     # JSON only: the top-level keys a file must have
```

The view applies to a project file whose extension is in `ext` and, for JSON, whose top-level object has every key in `keys`. Pick keys that only your files have: the mixer's mix has `tracks` too, but no `bpm`. When several plugins' views fit, the first trusted one wins. A view without `ext` applies to no file: it is a record kind's own view (§ `[[records]]`).

The view is one HTML file with its CSS and JavaScript inline. It only gets the file's text and draws it: it runs **sandboxed**, in a frame of its own with no origin, and the policy that does it comes before any line of yours, so the view can't loosen it. What that means when you write one:

- **One file, all inline.** No `<script src>`, no stylesheet, font or image from a URL, no `@import`. Bundle a library into the file if you need one.
- **No network.** `fetch`, `XMLHttpRequest`, `WebSocket` and `EventSource` fail, to the internet and to the director alike. The view can't send anything anywhere.
- **No `eval`.** `eval` and `new Function` throw: a library that compiles code at run time won't work.
- **Nothing kept.** `localStorage`, `sessionStorage`, `IndexedDB` and cookies throw a `SecurityError`. Zoom, scroll and the like start afresh on every reload.
- **Read only.** It can't change the file or call the director. It can't reach the Canvas page either, only `postMessage` to it, and the page answers only `reminiscor-view-ready`, with that card's file or record.
- **Images and fonts only from `data:` and `blob:`.** Draw on a `<canvas>`, use SVG, or make images in the view itself.
- **No `<audio>` or `<video>`.** Media elements can't load, not even a `blob:` URL. The Web Audio API (`AudioContext`, oscillators) does run.
- **No popups, dialogs, forms or workers.** `window.open` gives `null`, `alert`/`confirm`/`prompt` do nothing, forms don't submit, a link can't open a window or leave the card, `new Worker` fails.
- **Text only.** A file comes as text: a file view suits JSON, TOML, YAML, CSV and other text, not binary files.

The protocol, both ways by `postMessage`:

```js
// the view, once loaded:
parent.postMessage({type: "reminiscor-view-ready"}, "*");
// the page answers with the card's file:
window.addEventListener("message", (e) => {
  if (e.source !== parent || e.data?.type !== "reminiscor-view-file") return;
  const {name, text, error} = e.data;   // text: the file as text; error when it couldn't be read
  draw(JSON.parse(text));
});
```

It is shown only while the plugin is trusted, in a frame about 240 px high and as wide as the card: scroll inside it for more. Follow `prefers-color-scheme` for dark mode. To try it, open the project's Canvas after `plugin add` and Trusted; after a change, `plugin add` again and Trusted again, then reload the Canvas.

### `[[records]]` (optional, plugin API 2): cards on the Canvas

A record is a remark a command leaves in a project: a card on the Canvas next to what it is about, such as the slide of the `check` plugin that comes with the program (a still and a note). It is never material of the film: no ref names it as an input, it is never in a template package, and the creator renames, discards and restores it like any card. **To assets** in its menu makes a file of it an asset of the project.

```toml
[requires]
plugin_api = 2

[[records]]
kind = "slide"                 # lowercase slug, unique in the plugin
label = "Check slide"          # the card's header when the record has no name
group = "Check"                # the Canvas group it goes in, beside its shot
tint = "red"                   # red, orange, pink, blue, purple, yellow, gray, green
fields = { still = "file:image", note = "text" }
# view = "slide"               # one of its [[views]] (one without ext) draws the body

[[commands]]
name = "slide"
description = "a check slide: the still of `from` (at `at` seconds of a video) and the note"
takes = { from = "file:video|image", at = "number?", note = "text" }
makes = ["slide"]
```

`fields` take the same types as `takes`; a text field holds at most 1 MB. The command's answer carries them (§ How a command runs). A record is about one of the run's file inputs (`about`, its input's name) at a second of it (`at`), and sits by that input's shot; one about nothing, or an asset, sits by `--shot N` or else by the timeline. `about` must name an input given as something of the project (`asset:…`, `take:…`), not a file from the disk.

Without a `view` the director draws the card from its fields. With one, the view's frame gets the record instead of a file:

```js
window.addEventListener("message", (e) => {
  if (e.source !== parent || e.data?.type !== "reminiscor-view-record") return;
  const {record, error} = e.data;   // record: {plugin, kind, version, ref, fields}
  // a file field is {name, media, data}: data is a data: URL, since the frame has no network
});
```

If the plugin is removed, not trusted, or the project was imported without it, the director draws the card itself, marked.

### `[[themes]]` (optional): looks for the pages

```toml
[[themes]]
name = "noir"                  # lowercase letters, digits and -
file = "themes/noir.css"
```

A theme is a CSS file laid over the pages' own look: it sets only what it changes, CSS variables (`reminiscor-director theme show default` lists them) and rules on the pages' elements. It may load nothing: no `@import`, no `url()` but `data:`, at most 2 MB; a file that breaks that is refused when listed or used. The creator lists and sets a plugin's theme as `<plugin>/<name>`; adding a plugin never changes the look. While the plugin waits for a new yes, or after it is removed, the pages show the default.

## How a command runs

One process per run:

1. **argv:** `<entry or program> <command>`.
2. **stdin:** one JSON request:

   ```json
   {"api": 1, "plugin": "sampler", "command": "render",
    "inputs": {"score": "/abs/beat.json", "samples": ["/abs/kick.wav", "/abs/snare.wav"], "tempo": 96.0},
    "config": {"root_note": 60, "sample_rate": "48000", "normalize": true},
    "out_dir": "/…/outputs/plugins/sampler/20261202-211500-123456"}
   ```

   `api` is the version the plugin named. Inputs are already checked against `takes`: files are absolute paths that exist, numbers are numbers, a `[]` input is always a list, an optional one left out is missing from `inputs`. `config` has every setting but secrets, defaults filled in.
3. **cwd** is `out_dir`, a fresh folder for this run. Write every file you return there.
4. **stdout:** one JSON answer, on the **last line**:

   ```json
   {"outputs": {"audio": "render.wav"}, "note": "12 notes, 2 skipped: not in the map"}
   ```

   Files are paths inside `out_dir` (relative is fine). Every output in `returns` that isn't optional must be there, of its kind; anything else is ignored. `note` (up to 2000 characters) reaches Claude, so say there what the creator should know.

   - **Records** (plugin API 2): `"records": [{"kind": "slide", "about": "from", "at": 2.5, "fields": {"still": "still.png", "note": "…"}}]`. `kind` is one of the command's `makes`; `about` and `at` are optional; file fields are paths in `out_dir`. Each record is checked on its own: a bad one is refused with the reason and the others are kept. A command that only makes records may leave `outputs` out.
   - **What a paid run spent:** `"usd": 0.12` (0: nothing was charged). Without it the project's spend counts the price.
   - **An error in words:** `{"error": "the score has no notes", "usd": 0}` fails the run with that message, whatever the exit code, and may still say what it spent.
5. **stderr** is the plugin's log, appended to `<data>/logs/plugins/<name>.log`. Exit non-zero on failure: Claude sees the last lines of stderr, so make them say what went wrong in words.
6. **Environment:** the director's clean environment plus `REMINISCOR_PLUGIN_API` (the version it is spoken to in), `REMINISCOR_FFMPEG` (the path of the director's ffmpeg: bring none of your own), `REMINISCOR_PLUGIN_DATA` and the plugin's own secrets as `PLUGIN_<NAME>`. The creator's Comfy key is never passed.
   - **ffmpeg by name:** the director's ffmpeg folder comes first on `PATH`, so `ffmpeg` and `ffprobe` called by name (by yt-dlp, say) are the director's.
   - **The plugin's own data:** `REMINISCOR_PLUGIN_DATA` is a folder of the plugin's own (`<data>/plugins/.data/<name>/`), there before the run starts. Keep there what must outlive a run and an update: model weights, caches. An update or a re-add under the same name keeps it; `plugin remove` (or Delete on the plugins page) deletes it. The plugin's card shows how much space it takes.
7. **Time:** a run is stopped after an hour. Runs go through the running app, so a long one finishes, and its files land in the project, even when Claude's command is cut off.

Python, the whole contract:

```python
import json, sys
from pathlib import Path

def main() -> int:
    req = json.loads(sys.stdin.read())
    out = Path(req["out_dir"])
    if req["command"] != "render":
        print(f"no command {req['command']}", file=sys.stderr)
        return 2
    try:
        (out / "render.wav").write_bytes(make_it(req["inputs"], req["config"]))
    except ValueError as e:
        print(json.dumps({"error": f"sampler: {e}"}))
        return 1
    print(json.dumps({"outputs": {"audio": "render.wav"}}))
    return 0
```

Print nothing else to stdout, or print it before the answer: only the last line is read.

## INSTRUCTIONS.md

Claude reads it (`plugin guide <name>`) before using the plugin. Write it for Claude, short:

- **When to use it**, and when not (what in the director does the neighbouring job instead).
- **How:** the exact `reminiscor-director plugin run <name> <command> --<input> <value> … --project <p>` lines. A `[]` input is given once per value (`--samples a.wav --samples b.wav`). Inputs from the project as refs (`--samples asset:kick`), so the Canvas shows what was made from what.
- Any input format Claude has to write for the creator (the sampler's JSON score), with an example.
- **Settings:** what each means and when to ask the creator about it.
- **Records:** when to make one and what to write in it.
- **Pitfalls:** what goes wrong and how it shows.

[plugins/sampler/INSTRUCTIONS.md](plugins/sampler/INSTRUCTIONS.md) is a good model. To see one that makes records, `reminiscor-director plugin guide check`.

## Trying it locally

You need reminiscor-director set up and its app running (`reminiscor-director setup`, `reminiscor-director start`). While testing, point it at a scratch data folder (`--data-dir` or `REMINISCOR_DIRECTOR_HOME`).

```bash
git clone https://github.com/reminiscor-vr/reminiscor-director-contrib.git
cd reminiscor-director-contrib
reminiscor-director plugin add ./plugins/<name>
```

Then open `http://127.0.0.1:8765/plugins`, read its card and tick **Trusted**. Run it:

```bash
reminiscor-director plugin list
reminiscor-director plugin run <name> <command> --<input> <value>
reminiscor-director plugin run <name> <command> --<input> <value> --project <p>
```

- A local folder's version is a hash of its files, so after each change run `plugin add ./plugins/<name>` again and tick Trusted again. Its dependencies install again too.
- What the program wrote to stderr: `<data>/logs/plugins/<name>.log` (data is `~/Library/Application Support/reminiscor-director` on a Mac, `~/.local/share/reminiscor-director` on Linux, `%USERPROFILE%\reminiscor-director\data` on Windows).
- The files of each run stay in `<data>/outputs/plugins/<name>/<time>/`.
- Before calling it through the director, you can feed the program a request yourself: `echo '{"api":1,"command":"render","inputs":{…},"config":{…},"out_dir":"/tmp/x"}' | uv run <entry> render`.
- `plugin remove <name>` deletes it with its settings, secrets and the node packs only it installed.

## Adding a plugin to this repo

From your folder to everyone's director:

1. **Write and try it locally** (§ Trying it locally): `plugin add ./plugins/<name>`, Trusted, `plugin run`, until it works.
2. **Open a PR** with the new folder under `plugins/` and a row in the table at the top.
3. **Try it from GitHub before the merge**, at the PR's last commit: GitHub serves any commit of the repo, a branch's too.

   ```bash
   reminiscor-director plugin add reminiscor-vr/reminiscor-director-contrib/plugins/<name> --commit <commit id>
   ```

4. **After the merge** anyone installs it without `--commit` (§ Install one), and gets the latest `main`.

Before the PR:

- [ ] `plugin add ./plugins/<name>` passes on a clean data folder, and each command runs through the director on every system in `requires.systems` you claim.
- [ ] Every command's `returns` matches what the program really writes; an error exits non-zero with a sentence on stderr, or answers `{"error": …}`.
- [ ] `plugin_api = 2` if it has `[[records]]` or `makes`.
- [ ] Secrets are `type = "secret"` settings, read from `PLUGIN_<NAME>`; no keys in the repo.
- [ ] A command that costs money has a `price`, and its answer says `usd` when it knows what it spent.
- [ ] Node packs are pinned to a full commit id; a paid workflow has its free twin in `test/`.
- [ ] `INSTRUCTIONS.md` says when not to use it.
- [ ] A licence in `[plugin.meta]`; this repo is Apache-2.0.

---

# Making a recipe

> Needs a director with recipes (plugin API 3, [reminiscor-vr/seedance_director#370](https://github.com/reminiscor-vr/seedance_director/issues/370)); an older one refuses a recipe at `plugin add`.

A recipe is a plugin that runs nothing: a kind of project and the order of its steps. "Let's make photos", "a reel, auto": Claude starts a project with the recipe, and the Canvas shows that recipe's next step, so a photo project is never told to make a storyboard. Two recipes come with the program as plugins, `film` (the film; a story with no kind of work named gets it) and `free` (no steps and no hints: Claude does what is asked; work that fits no recipe gets it). Don't name a recipe `film` or `free`. The creator picks a recipe in the chat: Claude starts the project with `project new --recipe <name> [--mode auto]`. A recipe can use anything on the creator's computer: other plugins, files, links, Claude's own work; a template for the site is a different thing (only what ComfyUI and Video Tools do, run on the server).

```
plugins/recipe-<name>/
  plugin.toml        [recipe]: its title, modes, the plugins it works with, the new project's settings
  RECIPE.md          the steps: the program reads the table
  INSTRUCTIONS.md    for Claude: when to use it, what each mode means
```

## plugin.toml

```toml
[plugin]
name = "recipe-reels"
description = "Recipe: a vertical Reels/Shorts video, 15–30 s"

[requires]
plugin_api = 3

[recipe]
title = "Reels 9:16"
file = "RECIPE.md"
modes = ["auto", "default", "manual"]   # what the creator may ask for; Claude reads what each means in INSTRUCTIONS.md
default_mode = "default"
uses = ["ytdlp"]                         # plugins it works with; never required: Claude offers to add a missing one

[recipe.project]                         # the new project's settings, as `project new` takes them
ratio = "9:16"
resolution = "720p"
```

No `[[commands]]` and no `[comfy]`: a recipe is the one plugin that does nothing itself. `INSTRUCTIONS.md` is still required.

- `file`: the steps, `RECIPE.md` if left out.
- `modes`: some of `auto`, `default`, `manual`; `default_mode` one of them.
- `[recipe.project]` takes only these, as `project new` does: `ratio` (`16:9`, `9:16`, `4:3`, `3:4`, `1:1`, `21:9`), `resolution` (`480p`, `720p`, `1080p`), `ai_caption`, `watermark_color`, `fps`. A value `project new` refuses makes `project new --recipe` fail.

## RECIPE.md

A title and one table, the same four columns as the film's `LOOP.md`:

```markdown
| step | when | hint | Claude |
|---|---|---|---|
| idea | no_script | Next: what is the reel about — tell Claude | Ask for the idea; write a 15–30 s script in scenes (`## Scene 1: Hook`). |
| takes | shot.no_takes | Next: takes — ask Claude | Straight from text, no storyboard. |
```

- **step**: a short name, shown by `project status` (`next: takes`).
- **when**: the step is not done yet. Checks joined by `and`; the first row whose `when` holds is the next step. Rows with a `shot.` check hold per shot.
- **hint**: what the Canvas shows the creator. Short, starts with `Next:`, says what they do or ask.
- **Claude**: what Claude does at that step, pointing at the guide (`guide shots` § 4) or a plugin (`plugin guide sampler`) instead of retelling it, so the recipe stays right when they change.

Hints never block anything: the creator works in any order, and a skipped step is no error.

**The script needs scenes.** Whatever a recipe makes, its brief is the project's script, and the director refuses a script without `## Scene N: <title>` headings ("the script has no scenes"). A step that writes it says how its scenes split: one per photo, one per part of a track, one per part of a cut.

### Checks

| check | holds when the project has… |
|---|---|
| `no_script`, `no_facts`, `no_subjects`, `no_shots`, `timeline_empty`, `no_render` | the film's checks, as in `LOOP.md` |
| `shot.no_storyboard`, `shot.no_takes`, `shot.no_output` | per shot, as in `LOOP.md` |
| `no_asset:<role>` | no file the creator supplied in that role: `reference` (a picture), `source` (a video), `audio`, `style`, `document`, … |
| `no_gen:<kind>` | nothing generated of that kind: `grid`, `frame`, `take`, `sheet`, `plate`, `track`, `text`, `image` (a generated picture of no shot or subject) |
| `no_made:<plugin>` | no asset made by a run of that plugin (`no_made:sampler`) |

A discarded card counts for none. A check the program doesn't know makes its row never hold, so a newer recipe doesn't break an older program.

## INSTRUCTIONS.md

As for any plugin (§ INSTRUCTIONS.md), and:

- **When to use it**, and which recipe or the film to use instead.
- **Needs**: the plugins in `uses`, and what to do without each.
- **Modes**: what Claude asks and what it decides by itself in each. Every mode stops at Run cards: a paid run always waits for the creator's yes.

[plugins/recipe-reels](plugins/recipe-reels) is a good model.

## A recipe from a project

A finished project can become a recipe: at least its steps in order and their settings (workflows, ratio, lengths); the Look, prompts and the rest when the creator wants the same style again. Never the creator's media. (Later: a second version, with a ★ "keep this one" on any card.)

---

## License

Apache-2.0, see [LICENSE](LICENSE).
