# Story rules

Every story skill in this folder reads this file before it runs, and follows it over anything the skill says. A skill's own text says only how it thinks; these rules say how its work reaches the creator and the Story.

The **Story** is the reminiscor-director project that holds one story in a format, a season of a serial, a film, a spot…: its script, facts, characters, places and props, Episodes, arcs, threads and findings. A story told in one piece is a Story of one Episode. The words used here (Story, Episode, Plan, Variant, Thread, Finding, Story change, Story revision, Field map, Skill workspace, Stack) mean what the director's glossary says; `reminiscor-director guide story` gives the commands and their exact options.

## 1. Language, market and format

- Write to the creator, and write everything that lands in the Story, in the Story's language (`story show` gives it), or the creator's language when the Story has none yet.
- Write for the Story's market and platform. A skill carries a method, not a culture: no idioms, genre habits, names or settings of the source's country unless the creator's story is set there, and no regulator's rules of any one country.
- Translate a skill's own terms into the creator's words; never show them its labels as jargon.
- **The format** is what kind of story it is: a season of a serial (a vertical micro-drama, a web series), a short film, a social short, a spot… Read it from the Story settings' `extras["story-skills"].format`; when that is empty, from the Story template the settings came from (`story show` → `template`; `story templates` gives its title and what it is); when neither says, ask the creator once and keep their answer there, beside the genre and the platform (the `story-skills` entry is written whole, so repeat what it holds: `story set <p> --extras '{"story-skills": {"format": "a short film", "genre": "…", "platform": "…"}}'`). A skill made for another format says so in one line before it runs.
- **A spot** (a commercial, a brand film, a product video) is written to a brief: it is the Story settings' `extras["ad-brief"]`, its own entry beside `story-skills`, and every step of a spot reads it before it writes.
- **The unit** follows from the format, and a skill with modes works by it: a **serial** (a season of episodes, each making you watch the next: a micro-drama, a web series), **one story** (complete in itself, with a middle: a short film, each story of an anthology) or **one moment** (one situation, one turn and one image that stays, up to about 90 seconds: a social short). When the format leaves it open, ask with the format and keep the answer beside it (`"unit": "one story"`).
- **The format's numbers** are the Story's `pacing`, never a skill's text: `hook_seconds` (the hook lands within them), `change_seconds` (something visible changes every so many seconds, at least and at most), `speech_seconds` (the longest stretch of speech without a break) and `mid_hook_after` (an episode longer than this has a mid hook). A skill names them by key, with micro-drama's value beside it. Where the Story's `pacing` has none, take micro-drama's (3 s; 15–30 s; 15 s; 2:30) when the format is micro-drama or not known yet; for another format propose its own, marked **proposed**, and set them on the creator's yes (`story set <p> --pacing '{"change_seconds": [20, 45]}'`).

## 2. Read the Story first

- **Before every step**, read the current Story: `story show <p>` for the settings, the stack, characters and threads; `script show <p> --episode N` for the episodes the step touches; `episode show`, `story findings <p>` and the other small `show` commands for what the step needs. Note the revision you read.
- Never work from memory of an earlier step, or from the skill workspace, for anything the Story holds. The creator may have changed it since.
- **Coming back to a skill**: `story workspace <p> --skill <name>` says when the skill last landed ("last landed at revision N; the Story is at M"). Read `story revisions <p> --since N` and take that in before going on, so old notes don't undo the creator's edits.

## 3. Names and ids

- Name characters, places, props and Variants by the Story's subject ids (`sasha`, `kitchen-night`, `sasha-uniform`). A skill has no ids of its own (`C01`, `CHAR-…`) and no pairing table.
- A name in prose ("Сашка") is matched to a subject through its name and `aliases`. When a name matches none, propose a new subject (or a new alias) in the Story change; never invent an id quietly.
- A look, a time of day or a state of a prop that the camera must show is a Variant (`variant_of` the base), not a new subject.

## 4. Where results go

- A step's result is a **Story change**: the Story's own shape (settings, characters, acts, episodes, threads, findings, extras), written by the skill's field map (`FIELD-MAP.md` beside its `SKILL.md`).
- Land it with `story apply <p> --file change.json --base <revision you read>`, or a small command (`script set --episode N --base …`, `episode set`, `thread add`, `finding add`). Landing needs no yes: every revision can be undone. When the creator says "show me first", use `--dry-run` and land on their word.
- If the write is refused because the Story moved, read it again and redo the step on what is there now. Never force it.
- `apply` keeps what the creator set by hand and says what it skipped: tell the creator in one line.
- Remove nothing silently. A removal is named in the change and said in the chat.
- **The script's fixed lines.** Under an episode's `## Episode N: title` comes its `>` synopsis (2–3 sentences: the goal, who opposes it, the turn), then `Hook: …` and `Cliff: …` where the format has them: a serial's episode opens on a hook and ends on a cliff; a social short may have a hook and no cliff; a film or a spot may have neither. Leave out a line the format doesn't have; never write one empty. Acts are `# Act N: title` headings above the episode each starts with; an act heading ends the episode above it, so the acts inside one Episode are its beats (Story settings `beats`), never headings. Everything else the skill has about an episode goes into the synopsis prose or into `extras`.
- **Plans.** A skill writes scenes, not plans. Claude cuts each scene into plans (`### 06.03 · 0:05 · kitchen-night · day 3`, `With:`, `On screen: "…"`, `Speaker (delivery): "line"`) by the director's guide, with lengths from the Story's `pacing`.
- **Threads** name their setup, echoes and payoff by plan (`06.03`) or, before plans exist, by episode (`ep 6`). A thread's status is worked out by the director; never write one.
- **Handoff**: what holds at an Episode's end (who knows what, who holds what, looks, relations, open debts) is the Episode's `handoff`, a short text.
- **What the viewer knows** by an Episode's end that the characters may not, and the reveals still open, is the Episode's `viewer`, a short text beside `handoff` (which is the characters' side).
- **Arcs**: a long serial's runs of episodes between the act and the episode are the Story's arcs, each a name, its run (`first`–`last`, which may name episodes not written yet) and its goal, landed as `arcs` in a Story change or with `arc add`; an arc is never a script heading. What else a skill has about an arc goes to that arc's `extras`.
- **Characters** carry `role` (lead / support / minor), `aliases` and `voice` (a short description of how they sound). Their arc and anything else go in `notes`.
- **Extras.** What the Story has no field for goes to `extras` under the skill's name, on the record it belongs to. Nothing in the program reads it; keep it short.
- **No paywall.** The Story holds none for now. A skill writes nothing about paywalls, not even in extras.
- **Marks.** A claim the creator will act on carries one mark in its text: **from the text** (stated in the source or script), **read from the text** (a strong reading of it) or **proposed** (the skill's suggestion). Counts, lengths and budgets are **rough**.

## 5. Findings

- An AI finding has its `check` (`<skill>.<kind>`, e.g. `continuity.knowledge`), its `severity`, its `evidence` (a short quote from the text) and its target: a plan, an episode, a range of episodes or the whole Story. It says what fails and proposes a fix.
- **Severity**:
  - **error**: the story breaks here for a viewer: a contradiction, a hole in cause and effect, a character knowing what they can't, a payoff with nothing set up;
  - **warning**: it holds but works badly: a soft hook, a scene with no change, a set-up left too long;
  - **note**: a choice to look at again; nothing is wrong.
- A skill with levels of its own maps them onto these three in its field map.
- A new review of a target replaces that check's earlier findings there.
- A finding the creator marked **intended** stays as it is: don't raise it again while its text is unchanged. Mark one intended only on the creator's word.
- A review's verdict for the whole run ("not ready: fix causality first") is said in the chat and kept in the workspace, never as a finding.

## 6. The skill workspace

- `story workspace <p> --skill <name>` gives the skill's folder for this Story. It holds only working notes: drafts, rejected ideas, a review's verdict, what the creator said no to.
- **Never a copy of the Story's data**: no character list, script, thread ledger, episode map or state file. The next step reads those from the Story.
- No acceptance flags or hashes. A result is accepted when it landed as a revision and was not undone.

## 7. The creator decides

- The Story's mode (auto, default, manual) wins over the skill's own questions and stops: in auto, take the skill's stop as a recommendation and go on; in manual, stop wherever the creator would want to choose.
- One step per answer when the skill says to stop and ask. Never chain steps the creator didn't ask for.
- The stack changes only on the creator's word. "Let's try X" is one run of X; the stack stays.
- **Never skip part of a step silently.** If a part can't be done (no source text for it, a step too large, a rule here forbids it), say so in one line and go on with the rest.

## 8. What a skill never does

- **No paid generation of its own.** Anything that costs money (images, video, sound, a paid model) runs through the director: its price, its Run card and the creator's yes. A skill calls no API, service or model of its own.
- **Video and images follow the director's own guides.** A skill's shot lists, prompts and storyboards are not used.
- **Install, download or sign up for nothing.** No packages, no scripts, no web pages fetched, no accounts.
- **No getting past a platform's checks.** No advice, word swaps or tricks for passing a platform's face, likeness or content checks or its moderation. If the story needs what a platform forbids, say so plainly and let the creator decide.
- **No content that is a red line anywhere**: sexual content involving minors, real people put in sexual or defaming scenes, instructions for real harm. Stop and say why.

## When the director has no story commands yet

If `reminiscor-director guide story` doesn't answer, the director is older than the Story. Say so in one line, ask the creator to update it, and stop before writing anything; the skill can still answer questions about the creator's text in the chat.
