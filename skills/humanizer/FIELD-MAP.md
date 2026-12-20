# humanizer: field map

Where humanizer's result goes in a Story. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| before editing | `story show <p>` | language; characters' `voice` and `aliases` |
| per episode | `script show <p> --episode N` | the text to edit, whole |
| when asked | `story show <p>` (facts), character `notes` | other prose |

## Writes

| Result | Story target | Note |
|---|---|---|
| rewritten synopsis, hook and cliff text, action lines, spoken words | `script`: `script set <p> --episode N --base <revision read>`, one revision per episode | The fixed shape (headings, plan number lines, `With:`, `Cue:`, speakers and delivery marks, ids) is unchanged character for character. |
| plans whose spoken lines changed length a lot | said in the chat | Claude gives them new lengths by `pacing` only on the creator's word. |
| rewritten character notes, facts | character `notes`; `facts` | Only when the creator asked for them. |
| review only: a passage worth changing | finding: `check` `humanizer.<pattern number>`, or `humanizer.retelling` / `.zh-report` / `.zh-calm-simile` / `.zh-quiet-voice` / `.zh-labels` for the patterns of "In a Story", `severity` note (warning when three or more patterns pile up in one passage), `evidence` the passage, target its plan or episode, the proposed rewrite in the text | Nothing in the script changes. |
| the run's summary (passages changed, the most useful changes) | the chat | |

Nothing goes to `extras`.

## Workspace

Passages the creator wanted kept as they are, a style sample they gave. Never a copy of the script.
