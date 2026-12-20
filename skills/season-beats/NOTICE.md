# Notice

The hooks and cliffs in `SKILL.md` here (the seven opening kinds, the five cliff forms, the first-episode steps, the rotation of ways to win) follow the method of `short-drama-factory`. The season beats themselves are after catyiqian/qianqianwriting, which carries no licence: method only, no text taken.

The source is [lixiaoxiao9888-create/short-drama-factory](https://github.com/lixiaoxiao9888-create/short-drama-factory) at commit `f679435ded588ae4739a05125fb7d36f86ed8bc9`, under the MIT licence below. **What we changed:** we took its method, not its text: our skill is written anew in English in our own words, without its market, genre catalogues, platform rules or production parts, and reads and writes the Story instead of the source's own files.

**Its scripts are not carried or run.** We read them as data: `validate_episode.py` and `validate_series.py` check an episode file and the ledger against fixed rules (many by Chinese word lists and characters per second) and print results; `final_qc.py` runs both (`validate_series.py` through `subprocess` with the same Python) and may write a report; `rolling_checkpoint.py` writes a rolling-state summary; `extract_world_rules.py` writes a world-rules JSON by keyword heuristics; `export_script_json.py` writes an episode as JSON; `run_all_checks.py` runs the others' self-tests through `subprocess`. None uses the network, `eval`, `exec` or encoded payloads. What their checks look for became criteria in our text, written anew.

```
MIT License

Copyright (c) 2026 lixiaoxiao9888-create (老李)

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

---

The list of what is not a cliff (§5), the rule that a delay must pay something (§6) and the rule of pressure and release (§7, rule 8) follow the method of `oh-story-claudecode`: its hook types with their false positives and its curve shapes (`story-short-analyze/references/stage2-3-structure-emotion.md`), what a delay delivers and how an answer is judged (`story-short-analyze/references/analysis-short-suspense.md`), and its ledger of pressure and release (`story-review/references/quality-rubric.md`).

The source is [zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) at commit `82bd19d2685729c826b91d1d85a1399632d59f4a`, under the MIT licence below. **What we changed:** we took its method, not its text: our part is written anew in English in our own words, without its Chinese web-fiction market, genre packs, word lists, platform rules or paywall, and reads and writes the Story instead of the source's own files.

**Its scripts are not carried or run.** We read those of the skills we drew on as data: `measure-short-metrics.js` counts characters, sections and prose metrics of a story file; `validate-short-output.js` checks the analysis's own output files and fields; both only read local files and print. None uses the network, `eval`, `new Function` or encoded payloads.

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

---

The act grid, the act-outs, the A/B/C lines, who knows what and the shape of a short season (§ 9) follow the method of `sw-series-structure`: its four-act function chain with the cold open and the tag, the act-out forms and the rules for them, the cliffhanger rule that an act-out grows from a character's jeopardy, the four information tools, the A/B/C/runner definitions and weaving rules, and the six-episode season shape with its contained episode.

The source is [jtydhr88/screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) at commit `81110874ee98d4415f86efb8310e06b0e778e2d9`, its `plugins/screenwriting/skills/sw-series-structure/SKILL.md` and `reference.md` (in Chinese), under the MIT licence below. Its own NOTICE says the licence covers the repository's original work, not the quotations from screenwriting books and scripts it carries. **What we changed:** method only, in our own words: none of its text, quotations, page and scene counts, show examples or tables is taken; its broadcast page anchors, commercial breaks, writers' room and production parts are left out; the grid is given as shares of a 5–15-minute episode, and it reads and writes the Story instead of an outline document.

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
