# Writing a story skill

The checklist for writing a story skill of ours, or adapting one, for this folder. A skill is read by Claude in the creator's director, from a copy of this folder at a pinned commit; nothing in it is installed or run. What every skill does at run time is in [story-rules.md](story-rules.md): don't repeat it in the skill, link it.

## The folder

```
skills/<name>/
  SKILL.md       the method, for Claude
  FIELD-MAP.md   where each piece of the skill's result goes in the Story
  NOTICE.md      the source's licence notice, for MIT, Apache and CC-BY sources only
```

`<name>` is lowercase words joined by `-`, named after what the skill does (`season-beats`), not after its source.

## SKILL.md

- **Front matter**: `name` (the folder's name) and `description`: what it does and when to use it, in one or two sentences Claude can match a request against.
- **Header**, right under the title, one line:
  `Method after <repo>@<commit> (<licence>).`
  with the full commit id read, and the licence as the source's LICENSE file says it (`MIT`, `Apache-2.0`, `CC-BY-4.0`), or `no licence`, `GPL-3.0`, `CC-BY-ND-4.0`. A skill drawing on two sources names both.
- **Then one line**: `Follow [story-rules.md](../story-rules.md) over anything below.`
- **The method**, in numbered steps. Each step says what it reads from the Story, what it does, where it stops for the creator, and when it is done.
- **What it fills**: the Story fields the skill writes (settings, script lines, characters, Episodes, arcs, threads, findings, extras), the same list as its field map.
- **Credit line**, at the end:
  `Written for reminiscor-director-contrib under Apache-2.0; method after <source>, <how: written anew / adapted, its text kept>.`

## FIELD-MAP.md

A table, one row per piece of the result: **result → Story target → note**. Targets are a settings field, a script line (`>` synopsis, `Hook:`, `Cliff:`, `# Act`, a scene for Claude to cut into plans), a record field (character `role` / `aliases` / `voice` / `notes`, Episode `handoff` / `viewer`, an arc's run and `goal`, Thread ends, Finding `check` / `severity` / `evidence` / target), `facts`, `extras[<name>]` on a record, the workspace, or nowhere. Then:

- **What it reads from the Story at each step**, by command. For a rewrite of a source that keeps state, which Story reads replace which of the source's files.
- **Severity**: how the skill's own levels, if any, map onto error / warning / note.
- **Workspace**: what notes it keeps there, and that nothing else goes in.

## The checklist

Before the PR, every line holds:

**Method, not market**
- [ ] It carries the source's method, in our own words: no style, idioms, genre habits or settings of the source's country, no regulator's rules, no word-swap tables.
- [ ] It is in English. The creator gets their own language at run time (story-rules § 1).

**Licence**
- [ ] The header names `<repo>@<full commit>` and the licence.
- [ ] **MIT, Apache-2.0, CC-BY**: the source's licence notice (its copyright line and licence text, or for CC-BY the attribution and a link) is kept in `NOTICE.md`, with what we changed.
- [ ] **NC** (non-commercial) sources: not taken at all.
- [ ] **ND, GPL, or no licence**: method only. Our own structure and wording, no close retelling of its text, its examples or its tables; the credit line says "written anew, no text taken".
- [ ] An English source under MIT with no scripts may be **adapted**: its text kept, our rules and Story fields added, its notice kept.
- [ ] Our text is under this repository's Apache-2.0, with the credit line.

**Nothing runs**
- [ ] No upstream script is carried or run. Scripts were read as data during the rewrite, and the PR says what each does (network, files, `eval`, payloads). A check worth keeping becomes a code check in the director or a script of ours written from scratch, in its own PR.
- [ ] No API, service or model of the skill's own; nothing paid outside the director's Run card.
- [ ] No installs, downloads, sign-ups, and no links Claude is told to open. Links to the source in the header and credit line are for people.
- [ ] No advice on getting past a platform's face, likeness or content checks or its moderation.
- [ ] No shot lists, image or video prompts, storyboards: video follows the director's own guides.

**The Story**
- [ ] **Story-first**: each step starts by reading the current Story (`story show`, `script show --episode`, the small `show` commands). Nothing is read back from the skill's own earlier output.
- [ ] **No copy of Story data in the workspace**: only working notes, rejected ideas, verdicts. No ledger, state file, episode map, character list or hashes of its own.
- [ ] **Story ids, never its own**: characters, places, props and Variants by the Story's subject ids; names in prose matched through `aliases`. No `C01`, `CHAR-…`, no pairing table.
- [ ] **No acceptance flag**: landed and not undone is accepted.
- [ ] It writes scenes, not plans; Claude cuts them.
- [ ] It writes nothing about a paywall.
- [ ] Its rhythm numbers (when the hook lands, how often something changes, the longest speech, when a mid hook is due) are the Story's `pacing` keys, named with micro-drama's value beside them, never numbers of its own (story-rules § 1).
- [ ] It writes `Hook:` and `Cliff:` only where the format has them (story-rules § 4).
- [ ] Findings carry `check`, `severity` (error / warning / note), `evidence` and a target.
- [ ] It names every Story field it fills, in SKILL.md and FIELD-MAP.md alike.

**Text**
- [ ] It names no issue, ticket or private repository: the creator's Claude can't open them.
- [ ] It doesn't repeat story-rules.md; it links it.
- [ ] The README's table lists it, with what it does in one line.
