# Notice

`SKILL.md` here draws on two sources, each under the MIT licence below. From both we took the method, not the text: the skill is written anew in English in our own words, and reads and writes the Story instead of the sources' own files.

## byteplus-sa/seed-cinema-studio, `illustrated-story-short`

[byteplus-sa/seed-cinema-studio](https://github.com/byteplus-sa/seed-cinema-studio) at commit `bf97eada55080f2ba9cc5569be834e399bf3f4fc`, its `.agents/skills/illustrated-story-short`: `SKILL.md` (what the narrator says beside what the viewer discovers, each discovery named in visible terms, the word or pause that cues a reveal, timing marked provisional until the selected recording exists, a described change shown taking place, invented stories marked as fiction, important non-fiction claims tied to a source passage or time and unsupported ones flagged) and `references/historical-reconstruction.md` (each claim mapped to a source locator with the source's certainty, the order of events checked before cause or simultaneity is implied, presence and likeness evidence kept apart, the observable fact recorded apart from the dramatized action).

**What we changed:** we kept its method and wrote it anew: the narration and discovery pairs became the script's narrator lines and action lines, the cue word a delivery mark, its planning packet the Story's synopsis, beats, plans and a facts part **Sources**; we added the rules for the narrator's lines, the children's tale, the four readings and the findings. Everything about its drawing style, image, voice-synthesis and video models, element and asset ids, reference roles, character sheets, the edit, captions and its production manager is left out: pictures and sound follow the director's own guides. Its worked example's shape (a ticket whose punch is revealed on a word) is echoed in one example of ours, written anew.

**Nothing of the source runs.** The `illustrated-story-short` folder has no scripts (its `evals/evals.json` and `agents/openai.yaml` are data). Elsewhere in the repository, read as data and not carried: `.agents/scripts/archive_update.py` downloads the repository's own updates from GitHub (`api.github.com`, `codeload.github.com`) and unpacks them into the workspace; `html-graphic-render/scripts/render_html.py` serves local files over a local HTTP server and drives a headless browser over its DevTools connection to render HTML to images and video; `showcase-html/renderer.js` is a review page that reads the project's files and posts selections to a local service (`showcase-html/scripts/selection_service.py`); the other scripts (`studio_project.py`, `validate_request.py`, `prepare_request.py`, `editorial.py`, `deliverables.py`, `make_subtitles.py`, `scene_board.py`, `generate_showcase.py` and the rest) read and write the workspace's JSON records and run ffmpeg, ffprobe, `npx hyperframes` or git as local programs. None uses `eval` or `exec`; the only base64 (in `render_html.py`) is the browser's screenshot data and a WebSocket key, not a payload.

```
MIT License

Copyright (c) 2026 byteplus-sa contributors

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

## AgriciDaniel/claude-youtube

[AgriciDaniel/claude-youtube](https://github.com/AgriciDaniel/claude-youtube) at commit `6b4b9d94c3b2c0f07058610a7d241fb2cea53c1e`, `skills/claude-youtube/references/retention-scripting-guide.md`: the opening in three moves (grab, promise, why it matters), no greeting or channel-first opening, open loops, returning to the core point, a pause before a key point.

**What we changed:** we took its method only, in our own words, as rhythm keys of the Story's `pacing` instead of its timestamps; its retention, algorithm, length, revenue and call-to-action figures and its creator quotes are left out.

**Its scripts are not carried or run.** We read them as data: `execution/fetch_channel_data.py`, `fetch_video_analytics.py` and `search_competitor_videos.py` call the YouTube Data and Analytics APIs over the network (with OAuth or an API key, `utils/youtube_auth.py`, and a local quota file, `utils/quota_tracker.py`); `fetch_transcript.py` fetches captions through that API or by running `yt-dlp`; `install.sh` and `install.ps1` clone the repository from GitHub and copy the skill into the user's agent folder, and the uninstall scripts remove it. None uses `eval`, `exec` or encoded payloads.

```
MIT License

Copyright (c) 2025 Daniel Agrici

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
