# Notice

The one-episode review in `SKILL.md` here (the two roles, depths, the finding's parts, severities, the kinds checked in one episode, the fix discipline) follows the method of `short-drama-factory`'s script review. The checks across joins are after Tomsawyerhu/Chinese-WebNovel-Skill, which carries no licence: method only, no text taken.

The source is [lixiaoxiao9888-create/short-drama-factory](https://github.com/lixiaoxiao9888-create/short-drama-factory) at commit `f679435ded588ae4739a05125fb7d36f86ed8bc9`, under the MIT licence below. **What we changed:** we took its method, not its text: our skill is written anew in English in our own words, without its market, genre catalogues, platform rules or production parts, and reads and writes the Story instead of the source's own files.

**Its scripts are not carried or run.** We read them as data: `validate_episode.py` and `validate_series.py` check an episode file and the ledger against fixed rules (many by Chinese word lists and characters per second) and print results; `final_qc.py` runs both (`validate_series.py` through `subprocess` with the same Python) and may write a report; `rolling_checkpoint.py` writes a rolling-state summary; `extract_world_rules.py` writes a world-rules JSON by keyword heuristics; `export_script_json.py` writes an episode as JSON; `run_all_checks.py` runs the others' self-tests through `subprocess`. None uses the network, `eval`, `exec` or encoded payloads. Rules tied to one country's regulator and to Chinese text were dropped; the rest became criteria in our text, written anew.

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

The broken promises counted as errors (§5), the check that a delayed truth pays something (§3) and the list of false cliffs (§4) follow the method of `oh-story-claudecode`: its review rubric's veto on commercial poisons (`story-review/references/quality-rubric.md`, and the built-in rubric in `story-review/SKILL.md`), what a delay delivers (`story-short-analyze/references/analysis-short-suspense.md`) and its hook types with their false positives (`story-short-analyze/references/stage2-3-structure-emotion.md`).

The source is [zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) at commit `82bd19d2685729c826b91d1d85a1399632d59f4a`, under the MIT licence below. **What we changed:** we took its method, not its text: our part is written anew in English in our own words, without its Chinese web-fiction market, genre packs, word lists, platform rules or paywall, and reads and writes the Story instead of the source's own files.

**Its scripts are not carried or run.** We read those of the skills we drew on as data: `check-ai-patterns.js` and `check-degeneration.js` scan a chapter file for AI phrasing (by Chinese regular expressions) and for repeated or cut-off text, and print a report; `tracking_commit.js` and `wordcount_core.js` keep the source's own JSON story state and its Markdown views, writing them with a temp file and a rename; `measure-short-metrics.js` and `validate-short-output.js` count and check the analysis's files and print. All work on local files only; none uses the network, `eval`, `new Function` or encoded payloads.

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
