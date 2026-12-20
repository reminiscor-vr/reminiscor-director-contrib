# Notice

`SKILL.md` here draws on one source, under the MIT licence below. We took the method, not the text: the skill is written anew in English in our own words, and writes the Story's script instead of the source's script package.

## mbfinotti/advertising-skills, `ugc-ad-scripts` and `ad-hook-analyzer`

[mbfinotti/advertising-skills](https://github.com/mbfinotti/advertising-skills) at commit `ab1eb51a249978c9b7bd24b3d589c713a6198fd3`: `skills/ugc-ad-scripts` (`SKILL.md`, `references/hook-archetypes.md`: the spine of hook, problem, answer, proof and call to action fitted to the length, the hook as three layers each carrying different information, the first body line carrying the hook's premise on, problem-agitate-solve as the default and before-after-bridge when the before can be filmed, one ask, never brand language in a person's mouth, the generic-hook test, never a still or logo-card first frame, never an invented claim or testimonial) and `skills/ad-hook-analyzer/SKILL.md` (the opening read with the sound off, the opening's promise paid by the rest of the spot, the opening that stops the right viewer).

**What we changed:** we kept its method and wrote it anew for one spot at the Story's length: every line written, since a generated performer says only what is written, where the source locks only the hook and the call to action and leaves the middle to a filmed creator's own words; the beats placed at the Story's shares and `pacing` keys instead of seconds; the end card and the brief's mandatory elements added; a story-shaped spot taken to the three moves of our `story-beats`. Left out: hook and call-to-action variants for testing, delivery notes for a film crew, usage rights, the measurement plan, hook rates and every benchmark, statistic and practitioner quote, the business-to-business formats' committee planning, and the compliance checklist's laws of particular markets and its advice on wording that passes ad review (story-rules § 8); disclosures come from the brief, as the creator names them.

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
