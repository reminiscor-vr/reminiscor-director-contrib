# Notice

`SKILL.md` here draws on one source, under the MIT licence below. We took the method, not the text: the skill is written anew in English in our own words, and writes the Story's findings instead of the source's scorecard.

## mbfinotti/advertising-skills, `ad-hook-analyzer`, `ad-creative-brief` and `ugc-ad-scripts`

[mbfinotti/advertising-skills](https://github.com/mbfinotti/advertising-skills) at commit `ab1eb51a249978c9b7bd24b3d589c713a6198fd3`: `skills/ad-hook-analyzer/SKILL.md` (hard gates before any judgement: the opening legible with the sound off, the opening's promise paid by the rest, the right viewer stopped, two openings differing only in words being one; bands with anchors instead of numbers; openings compared two at a time instead of by score; the cheapest fix that removes the failure first), and the failure modes in `skills/ad-creative-brief/SKILL.md` (several messages in one ad, more than one ask) and `skills/ugc-ad-scripts/SKILL.md` (a generic hook, a still or logo-card first frame, a body that drops the hook, invented claims and testimonials).

**What we changed:** we kept its method and wrote it anew as a check of one spot against its brief: the gates became the brief's mandatory elements, backed claims, one call to action and its never list; the bands became holds, weak and fails, and the findings the Story's (`brief.*`, error, warning, note). Left out: the hook-rate dimensions and every performance figure, statistic and practitioner quote, the calibration against measured results, the shipping gate of three openings, placement windows of particular platforms, and anything about wording that passes ad review.

**Nothing of the source runs.** The skills' folders hold Markdown and `evals/evals.json` (data). Elsewhere in the repository, read as data and not carried: `evals/_harness/run_skill.py` runs the `claude` command-line program as subprocesses to grade the skills with and without them (writing results as JSON, making and deleting temporary folders); `evals/_harness/run_batch.sh` runs it for every pending skill and commits and pushes the results with git; `evals/_harness/aggregate.py` reads the result files and prints a table. None uses `eval`, `exec` or encoded payloads; the network is reached only through the `claude` program and `git push`.

```
MIT License

Copyright (c) 2026 Nativa Labs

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
