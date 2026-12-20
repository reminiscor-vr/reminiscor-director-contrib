# greenlight: field map

Where each piece of greenlight's result goes in a Story change. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 0 | `story show <p>` | language, market, format target, logline and characters already there |
| coming back | `story workspace <p> --skill greenlight`, then `story revisions <p> --since N` | what the creator changed since |

The source skill keeps the approved series in a file of its own (`series-<slug>.md`) and reads it back as read-only. Here the Story is that record: what the creator approved is what landed and wasn't undone.

## Writes

| Result | Story target | Note |
|---|---|---|
| market, platform | Story settings market; platform → `extras[greenlight]` | |
| look | `facts`, "Premise" part | The director's aspect ratio is set apart, on the creator's word. |
| episode length × count | Story settings format target | **rough** until the creator confirms. |
| unit (serial / one story / one moment) | `extras[greenlight]` on Story settings; `extras["story-skills"].unit` when the format left it open | It picks the axes, the decision and whether there is a pilot (SKILL.md § 1). |
| concepts not picked, kill-question answers | workspace | |
| greenlight sheet per concept, decision, biggest risk, cheapest test | `extras[greenlight]` on Story settings, for the picked concept; the others in the workspace | The decision is also said in the chat. |
| market view (saturation, gaps, why now) | workspace | Marked creator's view, unchecked. |
| title | the project's name, only on the creator's word | |
| engine and promise in a sentence | Story settings `logline` | Only when the Story has none, or the creator says to replace it. |
| hero: seeming, truth, want, fear, limit | character subject (matched by name and `aliases`, else new), `role` lead, the five in `notes` | |
| engine, first injustice, what each run gives, twist, AI advantage, ending promise | `facts`, "Premise" part | |
| season question (one story: its dramatic question) | Thread, kind `question`, setup ep 1, payoff the last episode | One story or one moment: setup and payoff both `ep 1` until plans exist. |
| first debt | Thread, kind `expectation`, setup ep 1, payoff ep 2 or 3 | |
| pilot episode: opening, pressure and choice, turn, payoff | `script`: `## Episode N: title`, `>` synopsis (goal, who opposes, the turn) | Merged by episode number; an episode the creator already wrote is proposed in the chat, not overwritten. |
| pilot episode: opening hook | `Hook:` line | |
| pilot episode: cliffhanger | `Cliff:` line | |
| pilot episode: what is different after it | Episode `handoff` | Short: who knows what, who holds what, relations, open debts. |
| pilot episode: what it tests | `extras[greenlight]` on the Episode | |
| pilot length | Story settings pilot length | One story or one moment: its length. |
| one story or one moment: the story in two or three sentences | `script`: `## Episode 1: title`, `>` synopsis | No pilot, no `Hook:` or `Cliff:`: the structure step writes them where the format has them. |
| one story or one moment: the cheapest test | `extras[greenlight]` on Story settings | |

Nothing is written about a paywall.

## Workspace

The concepts not picked, their sheets, the kill-question answers, the creator's market view, the revisions they asked for. Nothing the Story holds.
