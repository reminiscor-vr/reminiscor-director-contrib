# season-beats: field map

Where each piece of season-beats' result goes in a Story change. Rules for every skill: [story-rules.md](../story-rules.md).

## Reads

| When | Command | For |
|---|---|---|
| step 1 | `story show <p>` | logline, characters, format target, the beat sheet `beats`, threads |
| step 1 | `script show <p>` | acts and episodes already mapped, their synopses, hooks and cliffs |
| step 9, episodes of 5 minutes and more | `story show <p>` → `settings.extras[season-beats]`, `beats`; `episode show <p> N` | `series` and the season's storylines; the act grid (the beats without an episode); each Episode's `viewer` |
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
| how an episode ends: serial, episodic or hybrid (step 9) | Story settings `extras[season-beats]` → `series` | On the creator's yes. An episodic episode has no `Cliff:` line; a hybrid's `Cliff:` is its tag's. |
| the act grid (cold open, acts, tag) as shares | Story settings `beats` (beats with no episode), when the template has none | **proposed** until the creator's yes. |
| each act-out: its event, its storyline, its form, its tool (irony, surprise, mystery, suspense), + or − | `extras[season-beats]` on the Episode → `acts` | Shares, not seconds. |
| the cold open | `Hook:` line (or the first act's opening, with no cold open) | |
| the tag | `extras[season-beats]` on the Episode → `tag`; for a hybrid also the `Cliff:` line | |
| the episode's A, B and C storylines and runners (each a lead's subject id, a goal, what stands in the way) | the A storyline's goal and opposition in the `>` synopsis; all of them in `extras[season-beats]` on the Episode → `storylines` | The Story has no field for a storyline: it is not a set-up and payoff, so it is not a Thread. A storyline's season question that pays off at an episode may also be a Thread, as any question is. |
| the season's storylines (each a lead, its question, its run of episodes) and the short season's shape, when taken | Story settings `extras[season-beats]` → `storylines`, `shape` | |
| what the viewer knows by an episode's end, and the reveals still open | Episode `viewer` (`episode set <p> N --viewer "…"`, or `"viewer"` in a Story change) | Only episodes the script has. The characters' side stays `handoff`. |
| an act-out with no event, or danger called off right after the break; act-outs on a C storyline or all on one; no wordless act-out | finding `beats.act-out`, target the episode | No event or called off **warning**; the rest **note**. |
| new information in the last act; an act where doing nothing is an option for the lead | finding `beats.last-act` / `beats.stakes`, target the episode | **warning**. |
| a storyline with no lead or no goal; the A storyline missing from an act; a season storyline left open at the finale | finding `beats.storylines`, target the episode or the range | **warning**. |

Nothing is written about a paywall, in the script, the settings or `extras`.

## Workspace

Season maps the creator turned down, alternatives for a hook or a cliff not taken. Nothing the Story holds.
