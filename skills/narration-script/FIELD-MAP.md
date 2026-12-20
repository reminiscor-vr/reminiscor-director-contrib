# narration-script: field map

Where each piece of narration-script's result goes in a Story. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 0 | `story show <p>` | the format and unit (`extras["story-skills"]`), the language, `pacing`, `beats`, characters (`voice`, `aliases`, `notes`), places, props, Variants, `facts` (an earlier **Sources** part), threads, `extras[narration-script]` from an earlier run |
| step 0, per episode | `script show <p> --episode N` | the synopsis, `Hook:`, `Cliff:`, scenes or plans already written |
| step 0, per episode | `episode show <p> N` | the Episode's `extras[story-beats]` (beats, final image, Story Spine) |
| step 6 | `story findings <p>` | earlier `narration.*` findings and those the creator marked intended |
| coming back | `story workspace <p> --skill narration-script`, then `story revisions <p> --since N` | what changed since |

The source keeps a treatment, a voice direction, a shot-by-shot handoff and, for history, a claims-and-sources table as its own planning packet, and hands them to production. Here the treatment is the Story's synopsis and beats, the voice direction is the narrator's `voice`, the handoff is the script's plans, and the claims table is the facts part **Sources**. Its art, voice-synthesis, video and edit instructions are not this skill's: they follow the director's guides.

## Writes

| Result | Story target | Note |
|---|---|---|
| the kind (fiction, non-fiction, reconstruction), the listener and age, what it leaves, the narrator's place, person and tense | Story settings `extras[narration-script]` | Short. When the structure step wrote a throughline, "what it leaves" points at it, not a second sentence. |
| the narrator | a character (`id`, `role`, `voice`, `aliases`, `notes`) | Matched by name and `aliases`; a new one (`narrator`) is proposed and lands on the creator's yes. `role` `support` when unseen; `notes` "heard, never seen". |
| the narration rate | Story settings `pacing.chars_per_second` | **proposed** until the creator's yes; only that key changes. |
| a scene: heading (place) | the place of each plan Claude cuts from it; the heading itself doesn't land | The place is a subject or Variant id with the time (`ticket-booth-dusk`); a new one is proposed. |
| the narrator's line | `Narrator (voice): "…"` in the plans | By the name the Story gives the narrator. |
| the cue word of a reveal | the line's delivery mark: `(voice, reveal on "punched")` | The plan showing the discovery begins with that line. |
| what the viewer discovers | an action line in the plan, after Claude's cut | Visible terms only. |
| a character's own line | `Speaker (delivery): "line"` in the plan | A new speaker is a proposed character. |
| text the picture must show | `On screen: "…"` in the plan | Never the cue word before its line. |
| a sound the story needs | `Sound:` in the plan | Not a `Cue:` line. |
| who is seen and the props in each plan | the plans' `With:` lines, written by Claude in the cut | The narrator only where seen. |
| synopsis, hook, cliff changed by the writing | `>` synopsis, `Hook:`, `Cliff:` of the episode | Only where the format has them; a change is said in the chat. |
| the sources, each with the claims it carries (quote, plan or scene, where in the source, the source's certainty); claims still without one; staged details | facts part **Sources** (`facts: [{"part": "Sources", "text": "…"}]` in the same Story change) | `###` per source. Non-fiction and reconstructions only. Never a source the creator didn't give. |
| a person drawn without a record of their looks | the character's `notes`: "drawn as a reconstruction" | |
| an explainer's open loop (a question raised, answered later) | Thread, kind `question`: setup and payoff by plan (`ep 1` before the cut) | Status is derived; never written. |
| length estimate, timing provisional until recorded | the chat | Plan lengths come from `pacing` in Claude's cut. |
| a claim stated as fact with no source | finding `narration.unsourced`, target the plan | **error** |
| an order of events that doesn't hold, or a cause the sources don't give | finding `narration.chronology` | **error** |
| a staged detail that reads as evidence, unmarked | finding `narration.staged` | **warning** |
| a line that says what its picture shows | finding `narration.repeats-picture` | **warning** |
| a discovery no camera can show | finding `narration.invisible` | **warning** |
| a reveal shown or captioned before its word, or a cue word buried mid-sentence | finding `narration.cue` | **warning** |
| narration past `pacing.speech_seconds` with no pause | finding `narration.long-read` | **warning** |
| a question opened and never closed | finding `narration.open-loop` (and the Thread shows no payoff) | **warning** |
| words, sentence length or fear beyond the listener's age; a term used before it is explained | finding `narration.listener` | **warning** |
| a line against its picture, unmarked; a change shown only in its end state | finding `narration.picture` | **note** |

Every finding has its `evidence` (a short quote) and its fix; the target is the plan, or the episode before the cut.

## Severity

The source has no levels of its own. A claim without a source and an order of events that breaks are **error**, since the story stops being true for the viewer; everything that holds but works badly is **warning**; a choice to look at again is **note**.

## Workspace

The scene drafts before the cut, the claims list being worked through, lines the creator turned down, the four readings' notes and the run's verdict. Never a copy of the script, the sources or the cast.
