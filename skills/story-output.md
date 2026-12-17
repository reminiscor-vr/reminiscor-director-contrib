# Handing results to the Story

Shared by the story skills in this folder. A skill's result goes into the **Story**: the project of reminiscor-director that holds a season (logline, characters, places, props, acts, episodes, threads, paywall, findings). Each skill names below which of these it fills.

## Where it goes

- The director has story commands (`reminiscor-director guide story` answers): write through them, as that guide says.
- It has none yet: write one Markdown document, `<skill>-<date>.md`, in the project's folder, with a `##` heading per field the skill fills, in the order below. Claude moves it into the Story once the commands exist.

Either way the skill's own document (its diagnosis, its reader, its report) is kept beside the Story as the source of what it wrote.

## Fields

| Field | Holds |
|---|---|
| `logline` | the story in one sentence: who wants what, and why they can't get it |
| `characters` | per character: what they want, fear, how they defend, what is missing; marks below |
| `places`, `props` | the ones that carry the story: where first seen, what they come to mean, where they return |
| `acts` | the season's acts and its beats, each with its episode numbers |
| `episodes` | per episode: its beat in the season, its inner beats as shares of its length, `ending_hook` and what the next episode must pick up |
| `threads` | setup → payoff, with the episode (and plan, `01.16`) of each, and status: paid, unpaid, open on purpose |
| `paywall` | the episode it follows, and why there |
| `handoff` | per character, at the end of an episode: goal, relationships, body, what they know |
| `findings` | one per problem: where (episode, plan), what fails, a proposed fix |

## Marks

Every claim a skill writes carries one mark:

- **from the text**: stated in the source or the script;
- **read from the text**: a strong reading of it;
- **proposed**: the skill's suggestion, for the creator to accept.

Numbers about budget, length or episode count are marked **rough**.
