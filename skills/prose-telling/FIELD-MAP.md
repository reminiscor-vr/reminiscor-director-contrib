# prose-telling: field map

Where each piece of prose-telling's result goes in a Story. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| every step | `story show <p>` | the language (the prose is written in it), the market, the format and unit (`extras["story-skills"]`), logline, `beats`, the final image and throughline (`extras["story-beats"]`), the script's version ("script vN" / "no script yet"), characters (`role`, `voice`, `aliases`, `notes`), places, props and Variants, `facts` (the "Adaptation" and "Sources" parts), the telling and any `chapters` (`extras["prose-telling"]`) |
| outline, draft, self-check | `script show <p> --episode N` | the Episode's section of the script only: synopsis, `Hook:`, `Cliff:`, scenes and plans where they exist (beats only where they don't); the Episode before it, for where the chapter starts |
| outline, draft, self-check | `episode show <p> N` | the Episode's `handoff`, `viewer`, `extras["story-beats"]` and the chapter already there (`extras["prose-telling"]`): `script show` doesn't give an Episode's extras |
| an adaptation | `story show <p>` (facts, part "Adaptation"); `story workspace <p> --skill source-intake` | the source text the creator gave and its digest: what happened and how people speak |
| review | `story findings <p>` | earlier `prose-telling.*` findings and those marked intended |
| export | `story show <p>`, then `episode show <p> N` for each Episode | the Story's title and every chapter, in Episode order, read right before writing the file |
| coming back | `story workspace <p> --skill prose-telling`, then `story revisions <p> --since N` | what changed since the last landing |

The source keeps a book as its own files (`story.md`, `style-sheet.md`, `characters/`, `chapters/`, `scenes/`, `plot/`, `continuity/state.md`, the manuscript bible) and reads them through its `story` program's packed context. Here the Story replaces all of them: `story.md` and the style sheet are the Story settings (language, format) and the telling in `extras["prose-telling"]`; character, place and term files are the Story's subjects with their `aliases` and Variants; the plot and arc files are the beats, synopses and scenes; `continuity/state.md` is each Episode's `handoff` and `viewer`; chapter files are each Episode's `extras["prose-telling"]`; snapshots and tags are Story revisions and `story undo`; pass tracking and review hashes are not kept (a chapter landed and not undone is accepted).

## Writes

| Result | Story target | Note |
|---|---|---|
| the telling: point of view (whose), tense, distance and voice with the approved sample, length per chapter (**rough**), dialogue punctuation with one tagged example, what the prose may invent | Story settings `extras["prose-telling"]` | Written whole, with `chapters` when it holds any. Changed only on the creator's word. |
| a chapter: `title`, `text` (Markdown paragraphs, `---` between parts, no title line), `words` (**rough**), `script_v` (the script version read, or `null`) | the Episode's `extras["prose-telling"]`, through `story apply` (`"episodes": [{"n": N, "extras": {"prose-telling": {…}}}]`) | One Story revision per chapter, so `story undo` brings the chapter before back. A Story told in one piece is Episode 1. |
| a chapter for an Episode the Story has no record of yet (beats, no `## Episode N` in the script) | Story settings `extras["prose-telling"].chapters["N"]`, the same four keys | Said in the chat. Moved onto the Episode, in one change, once the script has it and the creator agrees. No Episode heading is written into the script to hold prose. |
| a name in the prose that matches no subject or alias | a new subject or alias, proposed in the Story change | Lands on the creator's yes (story-rules § 3). |
| an invention beyond what the telling allows (a named person, a past event, a cause, a rule of the world) | proposed as a character, a fact or a note; written into prose only after it lands | On the creator's word. |
| the outline of a chapter | the chat; the workspace | Approved before prose; never a Story field. |
| line edits on text the creator wrote or approved | the chat, as edit notes (place, category, before, after, why) | Applied, and landed as the chapter's next revision, only once accepted. |
| a contradiction with the Story; a character knowing too early; a reveal told before its Episode | finding `prose-telling.fact` / `prose-telling.knowledge` | **error** |
| a chapter ending where its Episode's `handoff` or `viewer` doesn't | finding `prose-telling.handoff` | **error** |
| an unallowed invention; a name matching nothing; a POV or tense slip; a character's lines against their `voice` | finding `prose-telling.invented` / `.name` / `.pov` / `.voice` | **warning** |
| a chapter older than the script (`script_v` behind); a passage the line edit would change | finding `prose-telling.stale` / `.line` | **note** |
| the whole review's verdict | the chat; the workspace | Never a finding. |
| the exported book (`# title`, then `## chapter title` and text per chapter, in Episode order; or, when the creator asks for continuous text, the chapters' texts with `---` between them and no chapter headings) | one `.md` file in the folder the creator names | Only on the creator's word; a copy, never read back. |

Every finding has its `evidence` (a short quote from the chapter, and from the Story for a contradiction), the Episode as target (`episode:N`), and the smallest fix in its text. Nothing goes into the script, plans, takes or the settings' `beats`; nothing is written about a paywall.

## Severity

The source sorts conflicts by severity without naming levels, and its line-edit notes are suggestions. Here: what breaks the story for a reader (a contradiction, knowledge too early, a chapter that ends where the next can't begin) is **error**; what holds but works badly or goes beyond what was agreed is **warning**; a stale chapter and a line-level passage are **note**.

## Workspace

Chapter outlines, drafts before landing, the voice samples not chosen, line edits the creator rejected with the rule behind each (a deliberate fragment, a character's grammar), queries waiting for the creator, and a review's verdict. Never a copy of a chapter, the telling, the cast or the script.
