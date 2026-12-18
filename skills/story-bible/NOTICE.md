# Notice

`SKILL.md` here follows the method of `short-drama-develop` (brief, story core, engine, characters, set-ups, episode map) and the bible part of `short-drama-assets` (looks, places, props) in `drama-skills`.

The source is [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills) at commit `624e9ec85be0450262d1610b43f6cf7ab4ed9337`, under the MIT licence below. **What we changed:** we took its method, not its text: our skill is written anew in English in our own words, without its market, genre catalogues, platform rules or production parts, and reads and writes the Story instead of the source's own files.

**Its scripts are not carried or run.** We read them as data: `short-drama-develop/scripts/episode_intake.py` indexes a multi-episode script by its headings, verifies, slices and merges an episode map, and checks the map's shape (ids, keys, placeholders); it reads local files and writes only its own outputs atomically, with no network, subprocess or `eval`. No payloads.

```
MIT License

Copyright (c) 2026 drama-skills contributors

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
