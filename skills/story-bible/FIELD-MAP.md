# story-bible: field map

Where each piece of story-bible's result goes in a Story change. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 0 | `story show <p>` | settings, premise and world in `facts`, characters, places, props, threads, extras of the steps before |
| step 0 | `script show <p>` | episodes already there (pilot, candidates, the creator's own) |
| coming back | `story workspace <p> --skill story-bible`, then `story revisions <p> --since N` | what changed since |

The source keeps a project folder (brief, engine, a JSONL episode map, a register of looks, places and props, an older state file with hashes and acceptances) and reads it back between steps. Here each of those is read from the Story at every step: the brief, core and engine from `facts`, the episode map from the script's episodes, the register from the subjects. No state file and no acceptance record: landed and not undone is accepted.

## Writes

| Result | Story target | Note |
|---|---|---|
| must-keep facts with their episodes, free room, tone and limits, ending, scale, what the look helps, action budget, untested risks | `facts`, "Brief" part | |
| directions offered and not picked | workspace | |
| story core (five answers and the sentence) | `facts`, "Core" part; the sentence → Story settings `logline` only if the Story has none or the creator says so | |
| engine loop, six pivots, escalation table, theme | `facts`, "Engine" part | A serial only; for one story or one moment, the theme goes in the "Core" part. |
| world rules | `facts`, "Engine" part, one line per rule with its first episode and reliability | No ids of its own: each rule is named in words. |
| pacing (speech rate, seconds per action line) | Story settings `pacing`, only if unset and only on the creator's yes | The template's or language's default otherwise. |
| rhythm defaults (first hook, gap between beats, a reversal per episode, end on a peak, voice-over share) | `extras[story-bible]` on Story settings, as **proposed** until the creator says yes | episode-scripts reads them from there. |
| a lead: eight pivots, relationships as leverage, backstory layers, arc | character subject (matched by name and `aliases`), `role`, the rest in `notes` | |
| a character's voice | character `voice` | |
| what never changes in a person, place or prop | the subject's description | |
| a look, a place's time or view, a prop's state shown for several scenes | Variant (`variant_of` the base), with what differs and when | A brief change stays a note. |
| text on a prop | the prop's description: words, layout only, blank, to decide, added later | |
| a secret or set-up: truth and cover, planted and revealed episodes, what makes it visible, the choice it rewrites | Thread: name, kind `question` / `object` / `expectation`, setup `ep N`, payoff `ep M`; truth and cover and the choice in `extras[story-bible]` on the Thread | Status is derived; never written. |
| who knows a secret, episode by episode | the Episodes' `handoff` | |
| evidence layers | `extras[story-bible]` on the Thread | |
| an act | `# Act N: title` heading at its first episode | A serial only: one story's acts are the structure step's beats. |
| an episode: title, goal, conflict, turn | `## Episode N: title`, `>` synopsis in 2–3 sentences (goal, who opposes, the turn) | Merged by number; an episode the creator wrote is changed only on their word. |
| the episode's hook | `Hook:` line | Where the format has one (story-rules § 4). |
| the cliff or soft landing | `Cliff:` line | Where the format has one (story-rules § 4). |
| peak and payoff, the reversal pattern used | `extras[story-bible]` on the Episode | |
| hand-off to the next opening | Episode `handoff` | A serial only: one story has no next opening. |
| one story or one moment: the story's goal, who opposes it, the turn | `## Episode 1: title`, `>` synopsis | No `Hook:`, `Cliff:` or `handoff` from this skill. |
| places and characters in an episode | nothing yet | They show in plans' `With:` and places once scripts exist. |
| a gap it couldn't close (a must-keep with no episode, a reveal failing a filter, a coincidence that rescues) | finding `bible.<kind>`, target the episode or the Story, `evidence` a short quote | Severity by story-rules § 5: a broken cause or a must-keep lost **error**; a weak reveal or escalation **warning**. |

Nothing is written about a paywall.

## Workspace

Directions not picked, questions asked and their answers, the escalation drafts the creator turned down. Nothing the Story holds.
