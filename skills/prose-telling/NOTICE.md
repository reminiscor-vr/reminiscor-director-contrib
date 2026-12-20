# Notice

`SKILL.md` here draws on two sources.

## danjdewhurst/story-skills

[danjdewhurst/story-skills](https://github.com/danjdewhurst/story-skills) at commit `66f5eabdbb39ba2864d9d7a42e21d91a6289b756`, five of its skills with their references: `chapter-writing` (`SKILL.md`, `references/writing-guidelines.md`, `chapter-template.md`, `scene-template.md`, `prose-companion.md`), `scene-craft` (`SKILL.md`, `references/deep-pov.md`, `dialogue-subtext.md`, `exposition.md`, `flashbacks-time.md`, `openings.md`, `scene-cards.md`, `scene-sequel.md`, `try-fail.md`), `voice-style` (`SKILL.md`, `references/prose-checks.md`, `style-sheet-guide.md`), `line-editing` (`SKILL.md`, `references/line-edit-checklist.md`, `copyedit-checklist.md`, `edit-note-format.md`, `language-conventions.md`, `read-aloud-guide.md`) and `revision-continuity` (`SKILL.md`, `references/prose-continuity.md`, `pass-checklists.md`, `draft-versions.md`, `structural-edits.md`).

**What we changed:** adapted, its text kept where it serves. Kept nearly word for word: the chapter prose guidelines and the bounded-scene rules (`writing-guidelines.md`), the drafting rules of `chapter-writing` (draft only from the agreed brief, the two lists of facts and authorized inventions, names and quantities preserved, every state change verified, permission to invent covering only that payoff), the outline's contents, the psychic-distance table and the deep-POV moves, openings and introductions, dialogue and subtext, exposition, scene and sequel, try/fail, flashbacks and time skips, the voice record from `style-sheet-guide.md`, the line-edit checklist, the "Responding" notes of `prose-checks.md`, the read-aloud symptoms table, the edit note format, the consistency part of the copyedit checklist, the dialogue-and-punctuation table by language, and the tracing of a change against canon from `prose-continuity.md`. Shortened or reworded where its files, records or commands were named. Its outline and scene cards became the outline shown to the creator, its style sheet the telling kept in the Story's `extras["prose-telling"]`, its chapter files a chapter on an Episode's `extras["prose-telling"]`, its canon files (`story.md`, `characters/`, `continuity/state.md`, `plot/`, the manuscript bible) the Story's own reads, its continuity state the Episode's `handoff` and `viewer`, its edit-note labels a chapter and paragraph number, its review results Story findings `prose-telling.*`, and its snapshots and Git tags the Story's revisions and `story undo`.

Left out: the `story` command-line program and every command of it (`story context`, `prose`, `voices`, `continuity`, `passes`, `reindex`, `wordcount`, `check`, `pacing`, `build`, `snapshot`, `compare`, `move`, `split`, `merge` and the rest), the project's file layout and front matter, scene metadata fields, registries, word lists and counted thresholds, pass tracking, the length and structure passes, the proof pass on a built copy, text-to-speech, Git, and the `prose-companion.md` look-up of a companion skill with its link (no other skill is looked for, installed or linked). We added the screen-to-page section, the Story reads per step, the telling's list of what may be invented, the stops for the creator, where each result lands, the findings and their severities, and the export.

**Its scripts are not carried or run.** We read them as data: `bin/story.js` and the bundled `skills/story-maintenance/scripts/story.js` are the `story` program (the latter a single built file of about 1.9 MB), built from `src/*.js`: it reads and writes the book's Markdown and YAML files, builds HTML, EPUB, DOCX, ODT and print copies, and runs `git` (snapshots, compares) and, for PDF, a local Chrome or Prince as programs; `scripts/*.js` are the repository's own build and release tooling (building binaries and skill zips, checking links, metadata and packages, a release script, and a publish gate that calls the GitHub API over the network, a pin of Bun that points at its install page); `scripts/issue-worktree.sh` makes Git worktrees for issues. None of them uses `eval` or `new Function` or carries an encoded payload.

```
MIT License

Copyright (c) 2026 Daniel Dewhurst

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

## haowjy/creative-writing-skills

[haowjy/creative-writing-skills](https://github.com/haowjy/creative-writing-skills) at commit `d9fbc565c208a4c0cef37bc022a466d8c1ae8689`, `skills/creative-writing-craft/resources/prose-writing.md`: psychic distance moved on purpose rather than held at one flat middle, free indirect speech in close third, interiority as what prose has and a screenplay hasn't, contracting in action and opening out in reflection, and a feeling shown by what a person does rather than labelled.

**What we changed:** we took its method only and wrote it anew in English in our own words, inside the drafting step; none of its text or examples is kept. The repository is under the Apache License, Version 2.0, the same licence as this repository (its text is in this repository's [LICENSE](../../LICENSE)); it has no NOTICE file and its LICENSE names no copyright holder (the template's placeholder line is left as it is), so the attribution is to the authors of haowjy/creative-writing-skills.

**Its scripts are not carried or run.** Read as data: `scripts/check_refs.py` reads the repository's skill files and checks the references between them; `scripts/create_skill_zips.py` packs the skills into zip files; `scripts/check_release.sh` compares version numbers across the package files with `jq` and extracts a changelog section. All work on local files only; none uses the network, `eval` or encoded payloads.
