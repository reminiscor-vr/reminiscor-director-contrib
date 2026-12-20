# Notice

`SKILL.md` here draws on one source, under the MIT licence below. We took the method, not the text: the skill is written anew in English in our own words, and reads and writes the Story instead of the source's own documents.

## mbfinotti/advertising-skills, `ad-creative-brief` and `ugc-ad-scripts`

[mbfinotti/advertising-skills](https://github.com/mbfinotti/advertising-skills) at commit `ab1eb51a249978c9b7bd24b3d589c713a6198fd3`: `skills/ad-creative-brief` (`SKILL.md`, `references/brief-template.md`, `references/angle-frameworks.md`: asking before briefing, concept directions offered with one recommended and an approval gate, the chain from pain or desire through persona, angle, awareness level and hook to format, the five awareness levels, the hook in three layers, eight hook triggers gated by awareness and ranked by cost, delete rather than demote, references over adjectives, at most two do's and don'ts, the brief's failure modes) and, for the claims, `skills/ugc-ad-scripts/SKILL.md` (never invent a hook, claim or testimonial).

**What we changed:** we kept its method and wrote it anew. The brief became the Story's `extras["ad-brief"]`; the interview became one message of questions; the classic single-minded proposition stands beside its angle. We left out everything about media buying: the primary KPI and its benchmarks, budgets, the falsifiable test hypothesis and its testing block, minimum spend before a call, asset naming, platform enhancements, safe-zone pixels, the persona tests of a buying committee, the brief's own success metrics and every statistic and practitioner quote; its rules of particular regulators and markets are replaced by the creator naming the disclosures their market needs. Web browsing for evidence is replaced by what the creator gives.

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
