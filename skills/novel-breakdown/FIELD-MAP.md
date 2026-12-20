# novel-breakdown: field map

Where each piece of novel-breakdown's result goes in a Story change. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 0 | `story show <p>` | language, format target, look; source-intake's frame, keep / merge / cut and end point in `facts`; its threads-to-be in `extras[source-intake]`; characters |
| before landing episodes | `script show <p>` | episodes the creator or greenlight already wrote, so they are merged, not replaced |
| coming back | `story workspace <p> --skill novel-breakdown`, then `story revisions <p> --since N` | what changed since |

The source skill keeps a folder of its own (an index, progress, chapter extracts, units, candidates) that its next step reads back. Here the chapter notes stay in the workspace as notes about the source; everything a later step needs lands in the Story, and the next step reads it there.

## Writes

| Result | Story target | Note |
|---|---|---|
| chapter index, triage, chapter notes, units, rhythm, payoff ranking, the source's voice | workspace | Notes about the source. |
| triage recommendation, episode-count range | the chat; `extras[novel-breakdown]` on Story settings | **rough**. |
| frame of the whole, range covered | `extras[novel-breakdown]` on Story settings | |
| episode candidate | `script`: `## Episode N: title`, `>` synopsis (goal, who opposes, the turn) | Candidates are **proposed**; the bible step refines them. |
| candidate's opening grab | `Hook:` line | Where the format has one (story-rules § 4). |
| pressure it leaves | `Cliff:` line | Where the format has one (story-rules § 4). |
| chapters, units, screen judgement, payoffs, brings in, promise paid, facts inherited, carrier change | `extras[novel-breakdown]` on the Episode | |
| what holds at the end of a candidate | Episode `handoff` | Only when the chapters make it clear: who knows what, who holds what, relations, open debts. |
| character candidate | character subject: matched by name and `aliases`, else new; `role`; first appearance and turns (side, mask, power, alliance) with chapters in `notes` | Aliases merged only on evidence in the text. |
| a voice note for a character | character `voice` | Short: how they sound and speak. |
| places, props, bound objects that carry the story | place and prop subjects; a look or state shown on screen is a Variant | |
| world rules, powers, factions | `facts`, "World" part, with chapters | |
| setup and payoff pairs (a planted object, a promise, a joke and its return) | Threads: name, kind (object / sound / expectation / question), ends by episode (`ep 6`) | source-intake's threads-to-be become Threads here; then the extras entry is removed in the same change. |
| prose-only cuts, chapters skipped, the main risks, a frame the text argues against | findings: `check` `breakdown.prose-only` / `breakdown.skipped` / `breakdown.risk` / `breakdown.frame`, target the Story or an episode, `evidence` a short quote with its chapter | Severity: a frame the text argues against **warning**; a skipped chapter **warning**; the rest **note**. |

Nothing is written about a paywall.

## Workspace

The chapter index, triage, chapter notes, units, rhythm, payoff ranking, voice notes on the source, the candidates the creator turned down. Nothing the Story holds.
