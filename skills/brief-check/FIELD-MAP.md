# brief-check: field map

Where each piece of brief-check's result goes in a Story. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 0 | `story show <p>` | the brief (`extras["ad-brief"]`: proposition, claims, proof, call to action, mandatory, never, do's and don'ts, audience, awareness, where it plays and whether muted), the format (`extras["story-skills"]`), the language, the episode length, `pacing`, characters, props |
| step 0 | `script show <p> --episode 1` | the spot: synopsis, `Hook:`, scenes or plans, `On screen:` lines |
| step 0 | `episode show <p> 1` | the Episode's `extras[spot-script]` |
| step 0 | `story findings <p>` | earlier `brief.*` findings, those the creator marked intended, the program's own checks |
| coming back | `story workspace <p> --skill brief-check`, then `story revisions <p> --since N` | what changed since |

The source scores a batch of openings into a scorecard of its own and keeps a calibration log against measured results. Here there is one spot and its brief in the Story; the findings are the Story's, the calibration against results and every performance figure are left out.

## Writes

| Result | Story target | Note |
|---|---|---|
| a mandatory element missing or out of its place | finding `brief.mandatory`, target the plan where it belongs (the end card) or the Episode | **error** |
| a claim the brief doesn't back, or stronger than its backing; a performer shown as a customer the brief doesn't say is one; a deadline that isn't true | finding `brief.claim`, target the plan | **error** |
| no call to action, two asks, the ask not shown or not said | finding `brief.cta` | **error** |
| something the brief's never list rules out | finding `brief.never` | **error** |
| a different message than the brief's; a second message competing | finding `brief.proposition` | different **error**; competing **warning** |
| a hook that lands after `hook_seconds`, layers repeating each other, a still or logo-card first frame, a line any competitor could say | finding `brief.hook`, target the first plan | **warning** |
| the promise or the ask lost with the sound off (the brief says muted) | finding `brief.sound-off` | **warning** |
| an opening the body doesn't pay | finding `brief.payoff` | **error** when the spot sells something else; **warning** when the first line after the hook drops the premise |
| an opening that speaks to everyone, or to another awareness level | finding `brief.audience` | **warning** |
| a brand don't broken; a do missing | finding `brief.brand` | don't **error**; do **note** |
| the end card's elements not together, or not held long enough to read | finding `brief.end-card`, target the end card's plan | **warning** |
| the spot over its slot; well under it | finding `brief.length`, target the Episode | over **error**; under **note** |
| nothing visible changes within `change_seconds`; speech past `speech_seconds`; a text too long for its time | finding `brief.pacing`, target the plan | **warning** |
| a gap in the brief itself | the chat | Never filled by guessing. |
| several openings compared in pairs, the order and a reason per pair | the chat and the workspace | Never a score; nothing written into the script. |
| the verdict for the run | the chat and the workspace | Never a finding. |
| a fix the creator picked | the script: `script set <p> --episode 1 --base <revision read>` | Only in step 5. |

Every finding has its `evidence` (a short quote, or "missing: …") and its fix, cheapest first. A new review replaces this skill's earlier findings on the spot; a finding the creator marked intended isn't raised again while its text is unchanged. Nothing is written about a paywall.

## Severity

The source's gates are pass or fail and its dimensions are strong, adequate or weak. Here a failed gate is **error**; a judgement that breaks the brief is **error**, one that works badly **warning**; a weak band worth a look again is **note**.

## Workspace

The gate table and the bands of each run, the verdict, the pairwise comparisons, fixes the creator turned down and why. Never a copy of the brief or the script.
