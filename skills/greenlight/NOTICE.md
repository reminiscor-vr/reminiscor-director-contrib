# Notice

`SKILL.md` here follows the method of the `ai-short-drama` skill, its greenlight step: the concept test, the eight-axis sheet, the premise and the three-episode pilot.

The source is [Hao0321/ai-short-drama](https://github.com/Hao0321/ai-short-drama) at commit `a1a00d3949fedd74edb6830a79d189a2c76920db`, under the MIT licence below. **What we changed:** we took its method, not its text: our skill is written anew in English in our own words, without its market, genre catalogues, platform rules or production parts, and reads and writes the Story instead of the source's own files.

**Its scripts are not carried or run.** We read them as data: `scripts/drama_lint.py` validates a production-pack JSON (required fields, ids, debts opened, paid and due) and `scripts/studio_lint.py` a studio-plan JSON; both read one file or stdin and print a report, with no network, no subprocess, no `eval`, no writes. `tests/test_studio_lint.py` imports the second as a module. The two `*.schema.json` files are data. No payloads.

```
MIT License

Copyright (c) 2026 Hao0321 and ai-short-drama contributors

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
