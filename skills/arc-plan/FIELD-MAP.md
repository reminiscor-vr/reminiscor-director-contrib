# arc-plan: field map

Where each piece of arc-plan's result goes in a Story change. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 1 | `story show <p>` | format and unit (`extras["story-skills"]`), `episodes`, `episode_length`, the beat sheet `beats`, acts, the arcs already planned (each with its `extras[arc-plan]`) and the episodes the script has of each, characters, threads, `facts` |
| step 1 | `script show <p>` | the episodes written so far: synopses, hooks, cliffs, whether they have scenes or plans yet (§ 6) |
| step 1, before each batch | `episode show <p> N` for the last episode written | its arc and goal, `handoff` (what the characters know and hold, open debts) and `viewer` (what the audience knows, open reveals), and whether either is stale |
| step 1 | `story findings <p>` | Story check's `arcs.*` (overlap, an episode in no arc, an arc across acts), earlier `arc.*` findings, findings marked intended |
| coming back | `story workspace <p> --skill arc-plan`, then `story revisions <p> --since N` | what changed since |

The sources keep state files of their own: oh-story a volume table, a volume outline per volume, a batch note per stretch and a JSON tracking file with each event's objective fact, the reader's knowledge and its reveal status; the series bible a landmine table and a ledger of debts. Here they are the Story: the arc records and their extras, the script's episodes, each Episode's `handoff` and `viewer`, Threads and character `notes`.

## Writes

| Result | Story target | Note |
|---|---|---|
| season size, when proposed from the engine | Story settings `episodes`, on the creator's yes | **rough** until then. |
| the plot engine and the episode it loses pressure at | Story settings `extras[arc-plan]` (`engine`, `pressure_lost_at`) | **proposed** until the creator's yes. |
| the master question and its layers | Story settings `extras[arc-plan]` (`master_question`, `layers`) | |
| an arc: name, run, goal | an arc in the Story change: `{"name", "first", "last", "goal"}`; or `arc add <p> --name … --first … --last … --goal …` | The run may name episodes not written yet. Merged by name. |
| an arc's conflict, opponent, stage, the hero's use of their power, the card it spends, how it closes | `extras[arc-plan]` on the arc (`conflict`, `opponent`, `stage`, `use`, `card`, `close`) | |
| planned whole or by function and size | `extras[arc-plan].planned` on the arc: `"whole"` or `"function"` | Only the current arc is `whole`. |
| the join from the arc before (old hook / the win's aftermath) and the debt the close leaves | `extras[arc-plan]` on the arc (`join`, `debt`: `"ep N: settled → ep M: who pays"`); the debt also as a Thread (kind `expectation`, setup `ep N`, payoff `ep M`) | A debt with no episode to pay it is not written. |
| the reveals an arc spends and holds | `extras[arc-plan]` on the arc (`spends`, `holds`) | |
| a batch: its episodes and the six checks | `extras[arc-plan].batches` on the arc: `[{"first", "last", "checks"}]` | The checks as one line each, "no gap" when none. |
| a batch's episodes | per episode, `text`: `## Episode N: title` and its `>` synopsis (2–3 sentences); `act` for a new one | No `Hook:`, `Cliff:` or scenes: the season and episodes steps write those. An episode with scenes or plans is never rewritten (§ 6). |
| the arc's first three, as planned | `extras[arc-plan].first_three` on the arc | |
| what the viewer knows by an episode's end, and its open reveals | Episode `viewer` (`episode set <p> N --viewer "…"`, or `"viewer"` on the episode in a Story change) | Only episodes the script has. Kept with its script version by the director; goes stale when the episode's text changes. The characters' side stays `handoff`. |
| each lead's landmine: what it is, the episode it goes off, the layer it opens | character `notes` | |
| the current arc's end moved later | the arc's `last` (`arc set <p> "<name>" --last N`) | Only later, never earlier past a written episode. |
| a failed planning question (hero not earning it, an asset lost for nothing, a big card spent early, an expectation not paid or not raised) | finding `arc.question`, target the arc's range (`episodes:13-24`), `evidence` a short quote from the arc's plan or the script | **warning**; the hero not earning an arc's close **error**. |
| a repeat (stage, opponent or way of winning two stretches in a row) | finding `arc.repeat`, target the range | **warning**. |
| a batch's first episode not picking up the last batch's tails | finding `arc.pickup`, target the episode | **warning**. |
| an arc's first three missing one of their marks | finding `arc.first-three`, target the episode | **warning**. |
| a reveal spent before its arc, staged as a surprise twice, or past its episode with nothing paid | finding `arc.reveal`, target the episode or range | Staged twice **warning**; never paid by the season's end **error**. |
| a reset, someone gone too long, a scale with no ground | finding `arc.reset` / `arc.absent` / `arc.scale`, target the range | **warning**; someone gone **note**. |

Story check's own `arcs.*` (two arcs sharing an episode, an episode in no arc, an arc across acts) are code checks: this skill doesn't write them, it reads them.

Nothing is written about a paywall, in the script, the settings or `extras`.

## Workspace

The working table of reveals (fact, what the viewer knows, hidden / half shown / shown, the episode), arc maps the creator turned down, alternative uses and joins not taken. Nothing the Story holds: the arcs, episodes and `viewer` texts are read from the Story each time.
