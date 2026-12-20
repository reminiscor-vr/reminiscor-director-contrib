# season-beats: field map

Where each piece of season-beats' result goes in a Story change. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 1 | `story show <p>` | logline, characters, format target, the beat sheet `beats`, threads |
| step 1 | `script show <p>` | acts and episodes already mapped, their synopses, hooks and cliffs |
| step 2, a long serial | `story show <p>` → `arcs`; `episode show <p> N` | the arcs `arc-plan` planned, the current arc's goal and batch, the last episode's `handoff` and `viewer` |
| coming back | `story workspace <p> --skill season-beats`, then `story revisions <p> --since N` | what changed since |

The hook and cliff method's source keeps a ledger file of its own (set-ups, people, props, rounds, the ways each episode is won) and a rolling state file, read before every episode. Here they are the Story: Threads, subjects, each Episode's `handoff` and `extras[season-beats]`.

## Writes

| Result | Story target | Note |
|---|---|---|
| season size, when proposed | Story settings format target, on the creator's yes | **rough** until then. |
| the fifteen beats (or the template's) at their episodes | Story settings `beats` | Writes to the sheet the template set; with no sheet, the fifteen beats as one. |
| acts by the breaks | `# Act N: title` headings at their first episodes | |
| an episode's season beat | the `>` synopsis names it in prose; `extras[season-beats]` on the Episode | |
| the inner grid (shares of the episode) | `extras[season-beats]` on the Episode | Shares, not seconds: the plans set the seconds. |
| hook: kind and what we see | `Hook:` line; the kind → `extras[season-beats]` | |
| mid hook (long episodes) | `extras[season-beats]` on the Episode | |
| cliff: form and the last thing we see | `Cliff:` line; the form → `extras[season-beats]` | |
| the debt (character / relationship / truth) and what the next opening must pick up | `extras[season-beats]` on the Episode; what is owed also in the Episode's `handoff` ("open debts") | |
| the way the episode is won | `extras[season-beats]` on the Episode | |
| a lead's primary drive, the hero's save-the-cat moment | character `notes` | |
| set-ups and payoffs, the final image answering the opening one | Threads, ends by episode (`ep 1`, `ep 12`) | |
| an episode pressing, releasing or both | `extras[season-beats]` on the Episode | |
| the season's curve (V, staircase, wave, build and burst, drop, mix) | Story settings `extras[season-beats]` | On the creator's yes; **proposed** until then. |
| a broken rule of the eight; a way of winning back within three episodes; a cliff the next episode doesn't pick up | finding `beats.<rule>` / `beats.rotation` / `beats.pickup`, target the episode or range, `evidence` a short quote | Severity: the hero not choosing, no change, an unpicked cliff **warning**; a repeat too soon **note**. |
| a false cliff; an idle delay (a truth debt carried with nothing paid); an answer that makes old evidence a lie or comes from nowhere | finding `beats.false-cliff` / `beats.idle-delay` / `beats.answer`, target the episode | **warning**; an answer from nowhere at the season's main question **error**. |
| pressure spinning in place; a big card played before its beat | finding `beats.pressure` / `beats.early-card`, target the range | **warning**. |

Nothing is written about a paywall, in the script, the settings or `extras`.

## Workspace

Season maps the creator turned down, alternatives for a hook or a cliff not taken. Nothing the Story holds.
