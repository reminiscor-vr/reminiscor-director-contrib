# episode-scripts: field map

Where each piece of episode-scripts' result goes in a Story. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| per episode | `story show <p>` | characters (`voice`, `aliases`), places, props, Variants, `pacing`, the rhythm defaults in `extras[story-bible]` and whether accepted |
| per episode | `script show <p> --episode N` and `--episode N-1` | the map's synopsis, `Hook:`, `Cliff:`; the last episode's cliff |
| per episode | `episode show <p> N-1` | the hand-off this episode opens on |
| per episode | `story show <p>` threads | set-ups and payoffs due in this episode |
| coming back | `story workspace <p> --skill episode-scripts`, then `story revisions <p> --since N` | what changed since |

The source reads its project config, brief, engine and episode map files at each step. Here all of them are the Story: settings and `pacing`, `facts`, the script's episodes and their `handoff`.

## Writes

| Result | Story target | Note |
|---|---|---|
| a scene: heading (INT/EXT, place, time) | the place of each plan Claude cuts from it; the scene heading itself doesn't land | The place is a subject or Variant id with the time (`kitchen-night`); a new time of day is a new Variant, proposed. INT/EXT goes to the place's description if new. |
| action paragraphs | plan prose, after Claude's cut | |
| `Speaker (delivery): "line"`, `(voice)`, `(off)` | the same, in the plans | Speakers by name as the Story has them; a new speaker is a proposed character. |
| text on screen | `On screen: "…"` in the plan where its carrier appears | |
| a sound the story needs | `Sound:` in the plan | Not a `Cue:` line (those are written by an analysis's action). |
| who is in a scene, silent, and the props in it | the plans' `With:` lines, written by Claude in the cut | |
| synopsis, hook, cliff changed by the writing | `>` synopsis, `Hook:`, `Cliff:` of the episode | Only when the episode as written no longer matches the map; said in the chat. |
| what holds at the end, if the writing changed it | Episode `handoff` | |
| set-ups and payoffs written into scenes | Thread ends moved from `ep N` to plans (`06.03`), after the cut | |
| length estimate | the chat | Lengths of plans come from `pacing` in Claude's cut. |
| a structural problem (a scene with no job, an overstuffed episode, a cause missing in the map) | finding `scripts.<kind>`, target the episode, `evidence` a short quote | Severity: a cause missing **error**; an overstuffed episode **warning**; the rest **note**. |
| the before/after of a tidied draft | the chat, before writing | |

Nothing goes to `extras`. Nothing is written about a paywall.

## Workspace

The episode's scene drafts before the cut, scene drafts the creator turned down, the clash sheets (wants, fears, leverage per side) for the scenes written, notes from the tidy of a creator's draft. Never a copy of the script.
