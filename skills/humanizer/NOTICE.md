# Notice

`SKILL.md` here is an adaptation of the `humanizer` skill from [blader/humanizer](https://github.com/blader/humanizer) at commit `a7d8ee075f06e624024beac0d4485b179a5e16ab`.

**What we changed:** a new front-matter description, a header naming the source, and the section "In a Story" (our own text, Apache-2.0), which adds the Story's rules and fields and takes precedence where it differs. The original text from "Start with the reader" to "Sources" is kept unchanged. The repository's `scripts/validate-package.py` (a check of the package's own files: it reads `SKILL.md` and the plugin manifests from disk and compares pattern numbers; no network, no writes, no `eval`) is not carried.

The original's licence:

```
MIT License

Copyright (c) 2025 Siqi Chen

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

The subsection "In Chinese" and the pattern "The triple retelling" in "In a Story" follow the method of `oh-story-claudecode`'s de-AI skill: its three layers and the moves it rewrites (`story-deslop/references/deslop-guide.md`), its index of signals (`story-deslop/references/signal-index.md`) and what fast short fiction keeps (`story-deslop/references/short-deslop.md`). We name each move with one or two short forms to recognise it by; its word list (`banned-words.md`) is not taken.

The source is [zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) at commit `82bd19d2685729c826b91d1d85a1399632d59f4a`, under the MIT licence below. **What we changed:** we took its method, not its text: our part is written anew in English in our own words, without its Chinese web-fiction market, genre packs, word lists, platform rules or paywall, and reads and writes the Story instead of the source's own files.

**Its scripts are not carried or run.** We read them as data: `check-ai-patterns.js` (with `ai-patterns-long.js`, `ai-patterns-short.js` and `style-whitelist.js`) scans a text file for 31 kinds of AI phrasing by Chinese regular expressions and prints hints; `check-degeneration.js` looks for repeated phrases, cut-off text and leaked refusals or placeholders, and prints; `normalize-punctuation.js` rewrites a file's punctuation in place. All work on local files only; none uses the network, `eval`, `new Function` or encoded payloads.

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
