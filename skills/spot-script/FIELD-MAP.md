# spot-script: field map

Where each piece of spot-script's result goes in a Story. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 0 | `story show <p>` | the brief (`extras["ad-brief"]`), the format and unit (`extras["story-skills"]`), the language, the episode length, `pacing`, `beats`, characters (`voice`, `aliases`, `notes`), props (the product) and places |
| step 0 | `script show <p> --episode 1` | the synopsis, `Hook:`, scenes or plans already written |
| step 0 | `episode show <p> 1` | the Episode's `extras[spot-script]` from an earlier run |
| coming back | `story workspace <p> --skill spot-script`, then `story revisions <p> --since N` | what changed since |

The source hands a script package to a creator who films it: hook variants, a body of loose beats, two call-to-action variants, delivery notes, a compliance block and a measurement plan. Here the spot is one Episode of the Story's script, every line written (a generated performer says only what is written), at the brief's recommended hook and one ask; the other hooks stay in the brief, the delivery notes are the lines' delivery marks, the disclosures come from the brief's mandatory list, and the measurement plan is left out.

## Writes

| Result | Story target | Note |
|---|---|---|
| whom the spot finds, the turn, what it leaves them with | the Episode's `>` synopsis, 2–3 sentences | `## Episode 1: title` made if missing. |
| the hook: what is seen and said in the first `hook_seconds` | `Hook:` line | Always, for a spot. Never `Cliff:`. |
| a scene: heading (place) | the place of each plan Claude cuts from it; the heading itself doesn't land | A subject or Variant id with the time (`kitchen-morning`); a new one is proposed. |
| action, what the viewer sees | action lines in the plans, after Claude's cut | Present tense; the product by its prop id. |
| a performer's or presenter's line | `Speaker (delivery): "line"` | A new speaker is a proposed character. |
| the voice-over | a character (`voice-over`, `role` `support`, `voice`, `notes` "heard, never seen") speaking `Voice-over (voice): "…"` | Proposed when new; lands on the creator's yes. In `With:` never, since unseen. |
| text on screen: the hook's written layer, the proof, the call to action, disclosures, the end card | `On screen: "…"` in the plans | Held at least its characters at `pacing.chars_per_second`. |
| a sound the spot needs | `Sound:` in the plan | |
| the packshot and end card | a plan of its own at the end, with the brief's mandatory elements | |
| the shape (problem and answer, before and after, demonstration, person to camera, story, one moment), each beat's line and share, the hook used (trigger, said, seen, written) | the Episode's `extras[spot-script]` | Short. |
| another shape's beats, when the concept needs them | Story settings `beats` (name, share) | On the creator's yes; the template's sheet otherwise. |
| length estimate against the episode length | the chat | Plan lengths come from `pacing` in Claude's cut. |
| hooks and lengths the brief names that this Story doesn't hold | the chat, in one line | Not written here. |

spot-script writes no findings: the `review` step (`brief-check`) does. Nothing is written about a paywall.

## Severity

The source's failure modes are fixed while writing, before landing; the review step turns what is left into findings by its own field map.

## Workspace

Scene drafts before the cut, lines and hooks the creator turned down, the length arithmetic. Never a copy of the script, the brief or the cast.
