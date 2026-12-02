# reminiscor-director-contrib

Plugins for [reminiscor-director](https://github.com/reminiscor-vr/skills). A plugin adds an ability to the director without changing it: a program with a described JSON input and output, ComfyUI node packs and workflows, or both, plus `INSTRUCTIONS.md` that tells Claude when and how to use it.

Each folder under `plugins/` is one plugin.

| Plugin | What it does |
|---|---|
| [sampler](plugins/sampler) | Music from your own samples and a score (MIDI or a JSON pattern), no AI |
| [mixer](plugins/mixer) | Several audio files mixed into one WAV, each with its own level, start, cut, fades and pan, no AI |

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

## The folder

```
plugins/<name>/
  plugin.toml        what it is, its commands, settings, what the computer needs
  INSTRUCTIONS.md    for Claude: when to use it and how
  pyproject.toml     for run = "uv": a Python project with a console script
  src/<name>/…       its code
  workflows/…        optional: ComfyUI workflows in API format
```

`plugin.toml` and `INSTRUCTIONS.md` are required. `views/` holds optional Canvas views (§ `[[views]]`). A plugin does at least one thing: a `[[commands]]` entry or a `[comfy]` workflow.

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
plugin_api = 1                         # the protocol below; the program refuses another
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

### `[[commands]]`

`takes` and `returns` map a name to a type:

| Type | Means |
|---|---|
| `file:<kind>` | a file; several kinds with `\|`, as `file:midi\|json` |
| `text`, `number`, `bool` | a value |
| `…[]` | a list of them |
| `…?` | optional |

The kind of a returned file decides what it becomes in a project with `--project`: `audio` an audio asset, `video` a source, `image` a reference, anything else a document. The asset is named after the plugin and its first input file (`sampler_drums` from `drums.mid`), or `--asset-name <name>`; a run under the same name again is its next version. A command with several file outputs adds each output's name (`<name>_<output>`).

`price` makes a command paid: a [JSONata](https://jsonata.org) formula, as ComfyUI's price badges are, over `{inputs, config}`, where a file input counts as how many files it is. It gives `{"type": "usd", "usd": n}`, `{"type": "range_usd", "min_usd": a, "max_usd": b}` or `{"type": "list_usd", "usd": [...]}`. A paid command runs only after the creator says yes to its Run card, once per yes. Leave `price` out for a free command.

### `[[config]]`

Settings the creator sets on the plugins page, or Claude with `plugin config <name> key=value`. `name` is lowercase letters, digits and `_`. Types: `text`, `number`, `bool`, `choice` (with `choices = [...]`), `file`, `secret`. `required = true` stops runs until it's set.

A `secret` (the plugin's own API key) is typed only on the page, never in chat, and reaches the program only as the environment variable `PLUGIN_<NAME>` (`token` → `PLUGIN_TOKEN`). It has no default.

### `[comfy]` (optional)

```toml
[comfy]
nodes = [{ repo = "owner/ComfyUI-SomeNodes", commit = "<full commit id>", name = "SomeNodes" }]
workflows = ["workflows/upscale.json", { file = "workflows/clean.json", name = "clean", description = "…" }]
```

- `nodes`: node packs installed into ComfyUI at the first run after the creator's yes, pinned to a commit. A pack is refused when its Python packages would change any package ComfyUI already has (a dry run of the same `uv pip install` setup does), and a plugin never replaces a pack it didn't install. `name` is its `custom_nodes` folder; default is the repo's name.
- `workflows`: ComfyUI workflows in API format (ComfyUI: Workflow → Export (API)). `plugin workflow <plugin> <name> --project P` adds one to a project as `<plugin>-<name>`; then it is priced, shown on a Run card and generated like any workflow.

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

The view applies to a project file whose extension is in `ext` and, for JSON, whose top-level object has every key in `keys`. Pick keys that only your files have: the mixer's mix has `tracks` too, but no `bpm`. When several plugins' views fit, the first trusted one wins.

The view is one HTML file with its CSS and JavaScript inline. It only gets the file's text and draws it: it runs **sandboxed**, in a frame of its own with no origin, and the policy that does it comes before any line of yours, so the view can't loosen it. What that means when you write one:

- **One file, all inline.** No `<script src>`, no stylesheet, font or image from a URL, no `@import`. Bundle a library into the file if you need one.
- **No network.** `fetch`, `XMLHttpRequest`, `WebSocket` and `EventSource` fail, to the internet and to the director alike. The view can't send anything anywhere.
- **No `eval`.** `eval` and `new Function` throw: a library that compiles code at run time won't work.
- **Nothing kept.** `localStorage`, `sessionStorage`, `IndexedDB` and cookies throw a `SecurityError`. Zoom, scroll and the like start afresh on every reload.
- **Read only.** It can't change the file or call the director. It can't reach the Canvas page either, only `postMessage` to it, and the page answers only `reminiscor-view-ready`, with that card's file.
- **Images and fonts only from `data:` and `blob:`.** Draw on a `<canvas>`, use SVG, or make images in the view itself.
- **No `<audio>` or `<video>`.** Media elements can't load, not even a `blob:` URL. The Web Audio API (`AudioContext`, oscillators) does run.
- **No popups, dialogs, forms or workers.** `window.open` gives `null`, `alert`/`confirm`/`prompt` do nothing, forms don't submit, a link can't open a window or leave the card, `new Worker` fails.
- **Text only.** The file comes as text: a view suits JSON, TOML, YAML, CSV and other text, not binary files.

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

   Inputs are already checked against `takes`: files are absolute paths that exist, numbers are numbers, a `[]` input is always a list, an optional one left out is missing from `inputs`. `config` has every setting but secrets, defaults filled in.
3. **cwd** is `out_dir`, a fresh folder for this run. Write every file you return there.
4. **stdout:** one JSON answer, on the **last line**:

   ```json
   {"outputs": {"audio": "render.wav"}, "note": "12 notes, 2 skipped: not in the map"}
   ```

   Files are paths inside `out_dir` (relative is fine). Every output in `returns` that isn't optional must be there, of its kind; anything else is ignored. `note` (up to 2000 characters) reaches Claude, so say there what the creator should know.
5. **stderr** is the plugin's log, appended to `<data>/logs/plugins/<name>.log`. Exit non-zero on failure: Claude sees the last lines of stderr, so make them say what went wrong in words.
6. **Environment:** the director's clean environment plus `REMINISCOR_PLUGIN_API=1` and the plugin's own secrets as `PLUGIN_<NAME>`. The creator's Comfy key is never passed.
7. **Time:** a run is stopped after an hour.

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
        print(f"sampler: {e}", file=sys.stderr)
        return 1
    print(json.dumps({"outputs": {"audio": "render.wav"}}))
    return 0
```

Print nothing else to stdout, or print it before the answer: only the last line is read.

## INSTRUCTIONS.md

Claude reads it (`plugin guide <name>`) before using the plugin. Write it for Claude, short:

- **When to use it**, and when not (what in the director does the neighbouring job instead).
- **How:** the exact `reminiscor-director plugin run <name> <command> --<input> <value> … --project <p>` lines. A `[]` input is given once per value (`--samples a.wav --samples b.wav`).
- Any input format Claude has to write for the creator (the sampler's JSON score), with an example.
- **Settings:** what each means and when to ask the creator about it.
- **Pitfalls:** what goes wrong and how it shows.

[plugins/sampler/INSTRUCTIONS.md](plugins/sampler/INSTRUCTIONS.md) is a good model.

## Trying it locally

You need reminiscor-director set up and its app running (`reminiscor-director setup`, `reminiscor-director start`).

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
- [ ] Every command's `returns` matches what the program really writes; an error exits non-zero with a sentence on stderr.
- [ ] Secrets are `type = "secret"` settings, read from `PLUGIN_<NAME>`; no keys in the repo.
- [ ] A command that costs money has a `price`.
- [ ] Node packs are pinned to a full commit id.
- [ ] `INSTRUCTIONS.md` says when not to use it.
- [ ] A licence in `[plugin.meta]`; this repo is Apache-2.0.

## License

Apache-2.0, see [LICENSE](LICENSE).
