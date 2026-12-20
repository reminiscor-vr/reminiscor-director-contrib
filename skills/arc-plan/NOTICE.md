# Notice

`SKILL.md` here draws on two sources, each under the MIT licence below. From both we took the method, not the text: the skill is written anew in English in our own words, and reads and writes the Story instead of the sources' own files.

## zenstory-ai/oh-story-claudecode, `story-long-write`

[zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) at commit `82bd19d2685729c826b91d1d85a1399632d59f4a`, its `skills/story-long-write`: `references/flow-opening-plan.md` (the volume table with the current volume written whole and the later ones only by function and size, a volume's text locked once written and grown only at its end, the four planning questions, the two ways one stretch hands over to the next), `references/flow-outline.md` (batches of at most ten chapters, the six checks before a batch, one main scene per chapter, the first three chapters, the checks for a run past fifty chapters) and `references/tracking-protocol.md` (each event's objective fact, the reader's knowledge and its reveal status and chapter).

**What we changed:** chapters became episodes and volumes arcs, written into the Story's arc records and each Episode's `viewer`; its web-fiction market, platform and word-count tables, its 38 genre packs, its romance and gender-market rules, its benchmark books and its paywall are left out; its tracking JSON became the Story's own records, and its event table a working note.

**Its scripts are not carried or run.** We read those of `story-long-write` as data: `storyctl.js` measures, checks and commits chapters, running the skill's other scripts with the same Node (`child_process.spawnSync`); `tracking_commit.js` and `author_memory_commit.js` keep the tracking state and the author's preferences as JSON with Markdown views in the book's folder; `build_architect_brief.js` and `build_writer_prompt.js` assemble a sub-agent's brief from the book's files and write it out (the latter `require`s the book's author-memory script by its path); `outline_view.js` prints a slice of a volume outline; `check-outline-contract.js`, `check-outline-copy.js`, `check-ai-patterns.js`, `check-degeneration.js` check outline and chapter files and print results; `normalize-punctuation.js` rewrites a chapter's punctuation in place; `recall_long_benchmark.js` and `slice_long_genre_pack.js` read the benchmark library and genre packs; the rest are shared helpers and word lists. All read and write local files only. None uses the network, `eval`, `new Function` or encoded payloads.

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

## jtydhr88/screenwriting-skills, `sw-series-engine-bible`

[jtydhr88/screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) at commit `81110874ee98d4415f86efb8310e06b0e778e2d9`, its `plugins/screenwriting/skills/sw-series-engine-bible/SKILL.md` (in Chinese), sections on the engine: a long series cut into stretches by the hero's same skill used a new way each time, each settled episode leaving a debt that a named later episode pays, the landmines each lead carries hung under one master question, and the closed series whose length is argued from the episode where its plot engine loses pressure.

**What we changed:** method only, in our own words: none of its text, film and book examples, quotations or tables is taken, and its industry and pitching parts (pilot types, bibles for sale, the writers' room) are left out. Its sources are the screenwriting books it names.

**Nothing of it runs.** The skill's folder has no scripts. Elsewhere in the repository (read as data, not carried): `tools/check-skills.py` checks each skill's front matter and that its relative links resolve, reading local files only, with no network, `eval` or `exec`.

```
MIT License

Copyright (c) 2026 Terry Jia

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
