# source-intake: field map

Where each piece of source-intake's result goes in a Story change. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 0 | `story show <p>` | language, market, logline, characters already there, the stack |
| coming back | `story workspace <p> --skill source-intake`, then `story revisions <p> --since N` | what the creator changed since the last landing |

## Writes

| Result | Story target | Note |
|---|---|---|
| the gist in one sentence, under the frame | Story settings `logline` | Only when the Story has none, or the creator says to replace it; otherwise proposed in the chat. |
| frame (whose story it is) | `facts`, "Adaptation" part | One line. |
| grade A–D0 | `extras[source-intake]` on Story settings | With the date of the source read. The diagnosis goes to the chat and workspace. |
| main characters (want, fear, defence, action, what is missing) | character subjects: matched by name and `aliases`, else new; `role` lead / support / minor; the four in `notes` | Names the source uses for them (nicknames, titles) go to `aliases`. Marks (from the text / read / proposed) stay in the text of `notes`. |
| a character filled where thin | character `notes`, marked **proposed** | |
| places and props that carry the story | place and prop subjects; first seen, what they come to mean, where they return in `notes` | A look the camera must show (a dress, the kitchen at night) is a Variant. |
| what carries it (main line, second line, key turns, what the ending stands on, the real end point) | `facts`, "Adaptation" part | |
| keep / merge / cut, with the tests passed | `facts`, "Adaptation" part | Short: the scene, its place in the source, the verdict. |
| each object's line, each turn in a relationship | `extras[source-intake]` on Story settings, as threads-to-be: name, kind (object / sound / expectation / question), places in the source | They become Threads when the next step has episodes to pin them to. |
| main risk, scenes to open into a scene, where the inner voice goes | findings on the whole Story: `check` `intake.risk` / `intake.open-scene` / `intake.inner-voice` | Severity: the main risk **warning**, the rest **note**. Evidence: a short quote from the source. |
| way in and format (adaptation reader) | `facts`, "Adaptation" part; format → Story settings format target only on the creator's yes | Episode counts are **rough**. |
| digest, source ledger, frame card, diagnosis | workspace | Notes about the source, not the Story's data. |

## Workspace

The digest, the running ledger of the source (with chapter and paragraph), the frame card, the diagnosis, and the steps the creator didn't take. Nothing the Story holds.
