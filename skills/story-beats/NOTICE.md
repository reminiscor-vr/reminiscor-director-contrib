# Notice

`SKILL.md` here draws on three sources, each under the MIT licence below.

## mblode/video-studio, `storycraft`

[mblode/video-studio](https://github.com/mblode/video-studio) at commit `c7371a56a94e20e97bd179ef55658186405d4a4b`, its `skills/storycraft` (`SKILL.md` and `references/story-principles.md`, `treatment.md`, `beat-sheet.md`, `tentpoles.md`, `theme-and-structure.md`). Its own sources are named in it: Pixar's 22 rules (Emma Coats), Kenn Adams's Story Spine, Blake Snyder's *Save the Cat*, Michael Arndt's lecture "Toy Story 3: Mistakes Made, Lessons Learned", and Craig Mazin on theme and structure.

**What we changed:** adapted, its text kept where it serves: the final image first, the throughline and the argument, the logline formula, plotting backwards, the ugly truth, the opponent as a dark double, the Story Spine, the six tentpole checks, the short-film reduction (kept nearly word for word), the six beat-sheet audits and "when not to use this". We cut the lecture's timestamps and film examples, everything about Seedance, generation counts, rows per generation, cost and wall clock, anchors, the style bible, the screenplay and the shot list (video follows the director's own guides), and the `films/` and `vs` references; we added the frames by length, the Story's fields, `pacing` keys, stops for the creator and findings.

**Nothing of the source runs.** The `storycraft` folder has no scripts. Elsewhere in the repository (read as data, not carried): the `vs` command-line program in `src/` (TypeScript) drives paid image and video providers over the network and runs ffmpeg; `skills/brand-film-craft/check-film-craft.py` runs ffprobe and ffmpeg on a render and a cut recipe and prints checks, with no network.

```
The MIT License (MIT)

Copyright (c) 2026 Matthew Blode

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## gyoridavid/short-drama-skills

[gyoridavid/short-drama-skills](https://github.com/gyoridavid/short-drama-skills) at commit `365937d292306163261f9ce848138bb8125de71c`, `skills/short-drama-skill/references/series-planning.md` § 12 "Format presets": a short film as one piece of a few minutes in three acts with a resolved ending and a last image, and one scene as one situation, one turn and one image that stays, each with its cast on screen.

**What we changed:** we took its method, not its text: the frames by length (§ 1) and the seven beats of a short (§ 4) are written anew in our own words, without its generation units, files or paywall.

**Its scripts are not carried or run.** We read them as data: `produce.py` plans generation jobs, asks for a typed confirmation and records outputs, downloading an output given as an `https` link (`urllib`) and converting it with ffmpeg; `subtitles_tool.py` installs a speech aligner (a `uv` environment, `transformers` from GitHub, PyTorch wheels) and aligns and exports subtitles; `cohere_align_worker.py` loads a speech model (its weights downloaded by `from_pretrained`) for it; `assemble_episode.py` and `measure_video.py` run ffmpeg and ffprobe on local files; `check_episode.py`, `estimate_runtime.py`, `project_tool.py` and `source_index.py` read and write local project files. None uses `eval`, `exec` or encoded payloads.

```
MIT License

Copyright (c) 2026 David

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

---

Parts of this work are adapted from the following projects, also under the MIT
License (same terms as above):

- drama-skills - Copyright (c) 2026 drama-skills contributors
  (scripts ported to English: production, edit, breakdown, duration, novel
  index / episode intake and project tools; craft notes)
- bang-film - Copyright (c) 2026 Bang Tutorial
  (prompt structure and the prompt checker that check_episode.py extends)
```

## zenstory-ai/oh-story-claudecode

[zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) at commit `82bd19d2685729c826b91d1d85a1399632d59f4a`, `skills/story-short-analyze/references/stage2-3-structure-emotion.md`: the shapes of the emotion curve and where the first conflict lands (§ 4 here), and the hook types with their false positives (§ 6 here).

**What we changed:** we took its method, not its text: written anew in English in our own words, without its Chinese web-fiction market, genre packs, word lists, platform rules or paywall, and reading and writing the Story instead of the source's own files.

**Its scripts are not carried or run.** We read those of `story-short-analyze` as data: `measure-short-metrics.js` counts characters, sections and prose metrics of a story file; `validate-short-output.js` checks the analysis's own output files and fields; both only read local files and print. None uses the network, `eval`, `new Function` or encoded payloads.

```
MIT License

Copyright (c) 2025-2026 oh-story-claudecode

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
