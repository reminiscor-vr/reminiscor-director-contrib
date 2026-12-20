# ad-brief: field map

Where each piece of ad-brief's result goes in a Story. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 0 | `story show <p>` | the format, unit and platform (`extras["story-skills"]`), the language, the episode length, `pacing`, the logline, characters, props, `facts`, and `extras["ad-brief"]` from an earlier run |
| step 0 | what the creator pastes or gives as files | a client's brief, product text, notes, pictures; never a link opened |
| coming back | `story workspace <p> --skill ad-brief`, then `story revisions <p> --since N` | what changed since |

The source writes its brief as a document of its own, with a testing block, asset names and a learning log kept between briefs. Here the brief is the Story's `extras["ad-brief"]`, read by every later step from the Story; the testing block, the naming, the budgets and the media plan are left out.

## Writes

| Result | Story target | Note |
|---|---|---|
| the brief | Story settings `extras["ad-brief"]`, written whole (a change repeats what it holds) | Its own entry, apart from `extras["story-skills"]`, so a skill that rewrites the format, genre and platform can't drop it. Keys below; short values, the creator's words. |
| the format (a spot, a brand film, a product video), the unit (one moment, or one story for a brand film with a middle), the platform | Story settings `extras["story-skills"]`, repeating what it holds | As story-rules § 1. |
| the concept in a line | Story settings `logline` | Only when the Story has none, or the creator says to replace it. |
| the product | a prop subject: `id` from its name, its fixed traits (shape, colours, label, where the logo sits) | **proposed**; lands on the creator's yes. Its pictures are the bible step's and the director's. |
| concepts not picked, questions asked and answered, the reasoning of the hook ranking | the workspace | |

### The keys of `extras["ad-brief"]`

```json
{
  "product": "what it is and does, its name as written",
  "goal": "what one viewer should do or think",
  "audience": "who, in what moment of their life",
  "belief": "what they think before the spot",
  "objection": "why they haven't already",
  "awareness": "unaware | problem-aware | solution-aware | product-aware | most-aware",
  "proposition": "the one thing the spot says",
  "angle": "why this person should care, as a person would say it",
  "proof": "the one reason to believe, and where it comes from",
  "claims": [{"claim": "…", "backing": "…, as the creator states it"}],
  "cta": "the one ask, in its words; the offer",
  "mandatory": ["logo on the end card", "packshot, last 3 s", "legal line: …", "disclosure: …"],
  "tone": "…",
  "do": ["…"],
  "dont": ["…"],
  "never": ["…"],
  "references": ["a spot described, and what to take from it"],
  "plays": [{"where": "…", "ratio": "9:16", "length": "0:30", "muted": true}],
  "people": "who appears; a real person only with the creator's word on the rights",
  "concept": "the picked concept in a line",
  "format": "problem and answer | demonstration | before and after | person to camera | story | one moment",
  "hooks": [{"trigger": "pain", "said": "…", "seen": "…", "written": "…", "first": true}],
  "deleted": ["proof first: no result the creator can back"]
}
```

A key with no answer is left out, never written empty; a gap the creator left open is said in the chat. `claims` holds only what the creator backed: no key holds an invented number, review or quote.

## Severity

ad-brief writes no findings. A brief's gaps and failures (§ 4) are said in the chat and fixed with the creator before landing; `brief-check` reviews the spot against the landed brief.

## Workspace

The concepts not picked and why, the hook directions dropped, the creator's answers in their own words before they were shortened into the brief. Never a copy of the brief or of the Story.
