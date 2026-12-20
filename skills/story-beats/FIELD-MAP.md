# story-beats: field map

Where each piece of story-beats' result goes in a Story change. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 1 | `story show <p>` | the format and unit (`extras["story-skills"]`), the template, episode length, `pacing`, the beat sheet `beats`, logline, characters, threads, `facts` from the steps before |
| step 1 | `script show <p>` | the one Episode (or each story of an anthology): its synopsis, hook, any scenes already written |
| coming back | `story workspace <p> --skill story-beats`, then `story revisions <p> --since N` | what changed since |

The source writes a treatment, a style bible and a beat sheet as files of its own and reads each back to write the next. Here they are the Story: the logline and `facts`, the subjects, the beat sheet in settings, and the Episode's synopsis and extras. Its style bible (look, palette, character and prop blocks) and its shot list are not this skill's: subjects come from the bible step, and video follows the director's guides.

## Writes

| Result | Story target | Note |
|---|---|---|
| unit and frame (one story / one moment; spine, seven beats, fifteen beats, three moves) | Story settings `extras[story-beats]`; the unit also in `extras["story-skills"]` when it was open | Written whole, as story-rules § 1 says. |
| format numbers, when the Story had none | Story settings `pacing` (`hook_seconds`, `change_seconds`, `speech_seconds`, `mid_hook_after`) | **proposed** until the creator's yes. |
| final image, throughline, central argument, why this story, the ugly truth | Story settings `extras[story-beats]` | The final image also opens a Thread (below). |
| logline | Story settings `logline` | Only when the Story has none, or the creator says to replace it. |
| want, need, flaw; the opponent's view (dark double) | character `notes` (matched by name and `aliases`) | No new character without the creator's yes. |
| the frame's beats at their shares | Story settings `beats` (name, share; no episode for one story) | Writes to the sheet the template set; with no sheet, the frame's beats as one. |
| what happens at each beat, one line; the Story Spine's eight lines | `extras[story-beats]` on the Episode | Beats, not scenes: episode-scripts writes the scenes. |
| the acts | `extras[story-beats]` on the Episode (each act's title and share span) | `# Act N: title` headings only when the story runs over several Episodes: an act heading ends the episode above it. |
| the story's goal, who opposes it, the turn | the Episode's `>` synopsis, 2–3 sentences | `## Episode 1: title` made if missing; an episode the creator wrote is changed only on their word. |
| the hook: what we see in the first `hook_seconds` | `Hook:` line | One moment always; one story only when its platform wants one. Never `Cliff:`. |
| the three moves; the grid up to 60 s; the ending's form (held image, open question, loop, hook into the next); the image that stays | `extras[story-beats]` on the Episode | Shares, not seconds: the plans set the seconds. |
| the emotion curve | Story settings `extras[story-beats]` | On the creator's yes; **proposed** until then. |
| a beat pressing, releasing or both | `extras[story-beats]` on the Episode | |
| opening image answered by the final one; the object traced as states; set-ups and payoffs | Threads: kind `expectation` (images), `object` (the object), `question` or `expectation` (set-ups); ends by episode (`ep 1`) until plans exist | Status is derived; never written. |
| a failing tentpole check | finding `structure.expectation` / `.incident` / `.plan` / `.midpoint` / `.low-point` / `.ending`, target the Episode, `evidence` a short quote | **warning**; an ending that answers nothing set up **error**. |
| "and then" between beats; a coincidence that rescues; a passive hero; a flat middle | finding `structure.causality` / `.coincidence` / `.passive` / `.flat-middle` | A rescue by coincidence **error**; the rest **warning**. |
| a false hook | finding `structure.false-hook`, target the Episode or the plan | **warning**. |
| a failing audit: a rung that doesn't move the theme, an object state missing, a broken constraint, three stakes not down at the low point, threads reversing apart, a set-up with no payoff | finding `structure.theme` / `.object` / `.constraint` / `.stakes` / `.reversal` / `.payoff` | A broken constraint or a payoff with nothing set up **error**; a rung or a reversal apart **warning**; a lone missing state **note**. |

Nothing is written about a paywall.

## Workspace

The audit traces (theme ladder, object states, stakes ledger, reversal map) as working notes, final images and arguments the creator turned down, the "what would not happen next" lists. Nothing the Story holds.
