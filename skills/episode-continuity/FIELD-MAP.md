# episode-continuity: field map

Where each piece of episode-continuity's result goes in a Story. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 1 | `story show <p>` | characters (`aliases`, `role`), places, props, Variants, threads, `pacing`, format target; in a long serial the arcs, each with its `extras[arc-plan]` (the reveals it spends and holds) |
| step 1 | `script show <p> --episode N` for the episode before the range and each in it | the text reviewed, with its plans |
| step 1 | `episode show <p> N` | each Episode's `handoff` and `viewer`, the script version each was made on, and the arc it is in |
| step 1 | `story findings <p>` | code findings, earlier AI findings, findings marked intended |
| coming back | `story workspace <p> --skill episode-continuity`, then `story revisions <p> --since N` | what changed since |

The one-episode review's source keeps a ledger of set-ups, people, props and rules, and a rolling state file, read before each episode and updated after. Here they are the Story's Threads, subjects, `facts` and each Episode's `handoff`.

## Writes

| Result | Story target | Note |
|---|---|---|
| a failing join kind (a serial; one story: the first five, between its scenes) | finding: `check` `continuity.causality` / `.goal` / `.knowledge` / `.feelings` / `.place-time` / `.join`; target the plan (`07.04`) or the episode; `evidence` a short quote; what fails and the fix proposed | Severity by story-rules § 5 and step 5: a broken layer is **error**; a weak one **warning**. |
| a thread problem (payoff with no set-up, set-up long past its payoff, a prop in the wrong hand) | finding `continuity.thread`, target the plan or episode | A thread end naming a plan that no longer exists is a code check's, not this skill's. |
| a dead or gone character speaking, a speaker no character of the Story, numbers that don't add up across episodes | finding `continuity.gone` / `continuity.speaker` / `continuity.numbers` | |
| an idle delay (an open question carried with nothing paid); an answer that makes old evidence a lie or stands on nothing planted | finding `continuity.idle-delay` / `continuity.answer`, target the episode | Idle delay **warning**; an answer on nothing planted **error**. |
| a reveal the viewer already had staged as a surprise for them; a planted reveal past its episode with nothing paid; a reveal the arc holds shown before its arc | finding `continuity.viewer`, target the plan or episode, `evidence` a short quote | Staged twice or shown early **warning**; never paid by the season's end **error**. |
| a broken promise | finding `review.stupid-to-lose` / `.enemy-spared` / `.promise-unpaid` / `.win-taken`, target the plan or episode | Always **error**. |
| a failing kind of one episode | finding `review.opening` / `.cliff` / `.shape` / `.pacing` / `.shown` / `.inner-voice` / `.lines` / `.doubter`, target the plan or episode | A false cliff is `review.cliff`, **warning**. |
| an act-out with no event or called off after the break; the A storyline missing from an act; a storyline named and not moved; new information in the last act (an episode with an act grid) | finding `review.acts` / `review.storylines`, target the episode | **warning**. |
| a finding's observation, why it may hurt, the experience to improve | the finding's text | |
| the strengths a fix must keep, how far a fix may reach, what to recheck | `extras[episode-continuity]` on the Finding | |
| levels of the source (P0 / P1 / P2) | error / warning / note | |
| holds / at risk / fails / not checked per kind | the chat; the workspace | Only fails (and at-risk worth naming) become findings. |
| an over-correction risk noted | nothing, or a finding of severity **note** if the creator asks | |
| the verdict (ready / not ready, which layer first) | the chat and the workspace | Never a finding. |
| a lead's state at an episode's end | Episode `handoff` | Kept with its script version by the director. A serial only: one story and one moment get none. |
| what the viewer knows at an episode's end, and the reveals still open with the episode each is due | Episode `viewer` | Kept with its script version, as `handoff`. A serial only. |
| a fix the creator picked | the script: `script set <p> --episode N --base <revision read>` | Only in step 7. |

A new review of a target replaces this skill's earlier findings for that check there. A finding the creator marked intended isn't raised again while its text is unchanged. Nothing is written about a paywall.

## Workspace

The verdict per run, the holds / at risk / fails table, findings the creator rejected and why, fixes tried and rolled back. Nothing the Story holds.
