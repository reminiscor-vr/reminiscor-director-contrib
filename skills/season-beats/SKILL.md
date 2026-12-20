---
name: season-beats
description: Lay Save the Cat's beats over a whole season of a serial (a vertical micro-drama, a web series) and inside each episode at once - which episode carries the catalyst, the midpoint, all-is-lost; each episode's inner beats, or for longer episodes (a web or YouTube series) its act grid with a cold open, act-outs and A/B/C storylines woven across the season; its opening hook from seven kinds, the cliff it ends on from five forms (or a closed episode, by the format), and the emotional debt it leaves. Use when outlining a serial's season, placing the beats, hooks and cliffs, breaking a longer episode into acts and storylines, or checking an outline's shape.
---

# season-beats

Method after [catyiqian/qianqianwriting](https://github.com/catyiqian/qianqianwriting)@`436088b3bb2ebeae5cf26663fa92525512460f5b` (no licence), on Blake Snyder's *Save the Cat*: method only, written anew, no text taken. Hooks and cliffs after [lixiaoxiao9888-create/short-drama-factory](https://github.com/lixiaoxiao9888-create/short-drama-factory)@`f679435ded588ae4739a05125fb7d36f86ed8bc9` (MIT); false cliffs, idle delays, and pressure and release method after [zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode)@`82bd19d2685729c826b91d1d85a1399632d59f4a` (MIT); the act grid, act-outs, A/B/C storylines and the short season's shape after [jtydhr88/screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills)@`81110874ee98d4415f86efb8310e06b0e778e2d9` (MIT), its `sw-series-structure` skill: method only, written anew. Their notices are in [NOTICE.md](NOTICE.md).

Save the Cat at two scales: the season is one story with fifteen beats, and each episode is a small story with its own. On top of both, every episode opens on a hook and ends on a cliff that leaves the viewer owed something.

The theory itself (the fifteen beats, the ten genres, the logline's four marks) is Blake Snyder's, and the table below is all of it this skill needs. It adds how the beats spread over a micro-drama season, and the hooks and cliffs that hold the episodes together.

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

## 1. What it starts from

Read `story show <p>` and `script show <p>` first: the logline and characters, the episodes and threads already mapped, the format target, and the beat sheet in Story settings (`beats`), set by the Story's template. Coming back, read what changed since the last landing (story-rules § 2). This skill is for a serial, whose episodes open on a hook and end on a cliff: when the Story's unit (story-rules § 1) is one story or one moment, say so in a line (`story-beats` is the skill for one story's structure) and ask the creator before going on. The numbers below (when the hook lands, how often something changes, when an episode needs a mid hook) are the Story's `pacing` (story-rules § 1); micro-drama's are in brackets. The season's size is episodes and their length. The size may still be open (it is decided while the story is made): then propose one from the story and its length, marked **proposed**, and say what it trades (more episodes: more hooks to pay; fewer: less room for the middle). **The episode's length picks its grid**: under 5 minutes (micro-drama), the inner grid of § 3; 5 minutes and more (a web or YouTube series, horizontal episodes of 5–15 minutes), the act grid and the storylines of § 9, which also says how §§ 4–6 change for it.

Done when the logline, the leads and a size (given or proposed) are on the table.

## 2. The season

When the Story has a beat sheet (`beats`), use its beats and positions: it is the creator's template, and this skill writes to it. Without one, place the fifteen beats on the season by share of its length, then round each to an episode:

| Beat | Share of the season |
|---|---|
| Opening image | first moments |
| Theme stated | ~5% |
| Set-up | 1–10% |
| Catalyst | 10–12% |
| Debate | 12–20% |
| Break into two | 20–25% |
| B story | 22–30% |
| Fun and games | 20–50% |
| Midpoint (false win or false loss) | 50% |
| Bad guys close in | 50–68% |
| All is lost | 68–75% |
| Dark night of the soul | 75–80% |
| Break into three | 80% |
| Finale | 80–99% |
| Final image (answers the opening image) | last moments |

Give the catalyst, the midpoint, all-is-lost and the break into three each an episode of its own. Group the episodes into acts by the breaks. A conflict closes within thirty episodes at most; a longer season is a run of conflicts, each with its own close, inside the acts.

**A long serial** (more than about thirty episodes) is planned in arcs first, by `arc-plan`: the Story's arcs (`story show` lists them, each with its run and goal). Then this skill doesn't lay out the whole season at once: it places the acts at arcs' ends and works on the batch `arc-plan` laid out (at most ten episodes of the current arc), with the arc's goal as that stretch's spine and the tails the last batch left as its first episode's opening. When a long season has no arcs yet, say so in a line and propose running `arc-plan` first.

**Stop**: show the season map (beat → episodes, the acts) and wait for the creator's yes or changes before going on.

## 3. Each episode

Inside each episode under 5 minutes, a short grid by its length, as shares of it (an episode of 5 minutes or more takes the act grid of § 9 instead):

- up to 60 s: **hook, set-up, catalyst, struggle, climax, ending hook**;
- 1–3 min: **hook, set-up with the save-the-cat moment, catalyst, choice, midpoint, the villain's pressure, dark night, climax, ending hook**.

The seconds of the hook and of the cliffhanger stay the writer's: give shares, and let the script set the plans. An episode longer than the Story's `pacing.mid_hook_after` (micro-drama: 2:30) also needs a **mid hook** near its half: new information, a new threat or half a reversal that raises the price. It must not outshine the cliff.

Every `pacing.change_seconds` (micro-drama: 15–30 s) something visible changes: the stakes, the evidence, who stands where.

## 4. The hook

Each episode opens straight on a peak of conflict or on something wrong, within its first `pacing.hook_seconds` (micro-drama: three seconds). Seven kinds:

1. **Life or death**: the hero is thrown into an emergency in the first frame.
2. **Humiliation**: the opposition attacks something concrete of the hero's (their work, their place, their name) in front of others, so we know at once whom to root for.
3. **The card shown**: someone dismissed is revealed the next moment by real standing or proof; or the hero's own card is snatched away.
4. **The object that betrays**: one concrete, filmable thing breaks the calm (a paper that falls out, a card found empty).
5. **The rule broken**: an event against normal logic (a message from tomorrow).
6. **The soft contrast**: a child, an animal, an old person softens a hard scene. A child is never used as a weapon in a grown-ups' fight.
7. **The everyday emergency**: a sharp sound, a sum of money, people watching, in a job or a home the viewer knows.

**Never open on**: waking up, opening curtains, a long drive, a narrator's backstory, idle talk, a voice-over or monologue in the first seconds.

**The first episode** runs in five steps: a visual punch; the opposition's scheme said plainly, with a number or a deadline; the hero pressed into a corner; the hero's first counter-move by the middle of the episode; the opposition pays a visible price, and the cliff. **Episodes 1–3**: 1 locks the harm done and the hero's stance; 2 replays the evidence or raises the test with new information; 3 grows a private quarrel into a public one, about money or a relationship. Don't end these three on a bare question.

Write the hook in a line for each episode: its kind and what we see.

## 5. The cliff

Each episode ends on a cut at its peak. Five forms:

1. **About to be exposed**: cut the instant before a hidden identity is seen.
2. **Danger frozen**: cut just before the harm lands.
3. **The line that turns it**: at the height of the mockery, the hero says one short, everyday line; then silence.
4. **Two terrible choices**: two costs equally bad, against the clock.
5. **The held landing**: for gentle and grown-up stories, a small gesture or look held, then black; the pull is what happens between them.

Fit the form to the episode's conflict: a duel of words ends on the turning line; a hero preparing while someone scoffs ends a second before the proof; an identity gap on exposure; a relationship on the held landing; a mystery of rules on the truth half shown. A long episode prefers exposure or the two choices; with the turning line, add a silent reaction.

**The way each episode is won** rotates: power of identity, hard evidence, an ally switching sides, a higher authority (the law, the rules, frozen assets), a mask torn off, plain force, something taken away (disowned, disinherited), public shame, the opposition's trap turning on itself. The same way doesn't come back within three episodes.

Write the cliff in a line for each episode: its form and the last thing we see.

**What is not a cliff.** Each of these looks like an ending hook and owes the viewer nothing; each is a finding:

- people gasp or stare, but no new fact comes out and nobody's standing changes;
- a promise of more with nothing in it ("this is only the beginning", "they have no idea what's coming"), where a real cliff shows a corner of the card;
- the same threat or insult again, with the stakes no higher than last time;
- "she made up her mind", and the next episode shows no act that follows from it;
- a new trouble from nowhere, not caused by the last move, which breaks the chain instead of pulling it;
- a piece of backstory dropped in, where the cliff needed evidence half opened.

Each has a real twin: an act cut before it lands, a higher stake or a harder condition put to the hero, a card shown at its corner, proof opened at the place that matters, a public turn that changes how people address or stand by someone, a relationship frozen at the moment it turns, a deadline that arrives, a blow that strikes straight back from the move just made. Turn a false cliff into its twin.

## 6. The debt

Each episode ends owing the viewer one of three debts:

- **character**: I need to see what this person does now;
- **relationship**: I need to know what these two are to each other;
- **truth**: I need to know who is lying, what really happened.

Rotate the kinds across the season; the climax episode owes all three at once. For each episode, write its debt and what the next episode's opening must pick up: the next episode answers its cliff within its first lines.

**A delay must pay something.** An episode that carries a truth debt forward without answering it still delivers one of: a new piece of evidence that can be checked; a new reading of an old one; a change in who holds the evidence or where someone stands; the hero's own choice, with what it costs; or the true answer to a smaller question. An episode whose only news is that the secret goes deeper is an idle episode, and a finding. When the answer finally comes, the old evidence stays true under the new reading (the reveal changes what it meant, not what happened), and the answer comes from what was planted, not from a new character or a new rule brought in for it.

## 7. The rules

Check the season against them (the first seven are Snyder's); each broken one is a finding:

1. **Save the cat**: the hero earns sympathy by a small act early, in the first episode's first seconds.
2. **Pope in the pool**: exposition comes inside a scene that holds attention by itself.
3. **Set-up and payoff**: what is planted returns; the final image answers the opening one.
4. **The villain is stronger** than the hero, until the end.
5. **One magic**: one supernatural or improbable premise, no second.
6. **The hero changes**: there is an arc.
7. **The hero chooses**: the key choice is the hero's, not luck's.
8. **Pressure and release**: mark each episode as pressing on the hero, releasing (a counter-move, a win, a sweet moment), or both. Pressure builds the release, so it may run for several episodes, but every pressing episode still gives the hero a card held back, a small counter or a clue; a run of episodes that only hits the hero is pressure spinning in place. The other way round, the season's biggest cards (the identity revealed, the decisive proof, the full revenge) are not played before the beats that carry them: spent early, they leave the middle with nothing to build to. The run lengths follow the curve the season has, chosen by genre and agreed with the creator: **V** (pressed down, then lifted), **the staircase** (small wins growing to a big one), **the wave** (rounds of push and pull, hurt and sweetness), **build and burst** (pressure held to around the middle, then one release), **the drop** (a sudden fall: tragedy, horror), or a mix with one of them leading.

## 8. Characters

Give each lead **one primary drive** (survival, love, revenge, protection, freedom) and the hero's **save-the-cat moment** (what, in which episode).

**Stop.** Show the season with each episode's beat, hook, cliff and debt (for episodes of 5 minutes and more, also its acts with their act-outs and its storylines, § 9), and land on the creator's yes (or at once in auto mode).

## 9. Longer episodes: the act grid and the storylines

For a serial whose episodes run 5 minutes or more: a web or YouTube series, 6–10 horizontal episodes of 5–15 minutes. A micro-drama season never comes here. This section takes the place of § 3; §§ 4–6 hold with the changes at its end; §§ 2, 7 and 8 hold as they are.

**Serial, episodic or both.** Settle first, in one question to the creator, how an episode ends, and keep it in Story settings `extras[season-beats]` as `series`:

- **serial**: each episode ends on a cliff (§ 5) and leaves a debt (§ 6);
- **episodic** (a case, a job or a day per episode, as in a procedural or a sitcom): each episode closes its main storyline in its last act. What brings the viewer back is the engine (story-bible's) and the people, not a debt. No `Cliff:` line: the episode ends on a **tag**, a short button (a runner paid off, a look, one line) that lands what the episode was about;
- **hybrid**: the episode's main storyline closes, and a season storyline ends on a cliff in the tag; that cliff is its `Cliff:` line.

**The act grid.** Inside each episode, as shares of its length: the beats without an episode in Story settings `beats` when the template set them; else propose them by the length:

- the **cold open**, up to about a tenth of the episode, before the title. It is story, not information: an event, never a theme or a lecture, and it ends on a surprise or a small cliff. If it starts from later in the episode, it never answers the episode's question, and it is taken from before or inside the climax, never after it. It opens within `pacing.hook_seconds` (micro-drama: 3 s) on one of § 4's seven kinds, and its line is the episode's `Hook:`. A cold open is not a must: a short first act can do its work, and then `Hook:` is that act's opening;
- **three acts** for 5–8 minutes, **four** for 8–12, up to **five** for 12–15, each ending on an **act-out**; then the **tag**.

What each act-out does, with four acts as the model (three acts: leave out the third's; five: split the third or the fourth in two, each half with an event of its own):

1. Act one ends with the lead pushed where there is no way back, which is not yet the biggest crisis.
2. Act two's out changes **what kind of story this is**, not only how dangerous it is: a direction the viewer didn't expect. For an episode longer than `pacing.mid_hook_after` (micro-drama: 2:30), it is the episode's mid hook.
3. Act three's out turns the lead's win into a new defeat: the low point.
4. The last act pays off only, with no new information past its start; before it begins, the viewer knows which accounts are still open. Something is found in it, and not everything is paid.

For every act, the stakes test: if doing nothing were a choice the lead could make, the stakes are too low. Mark each act-out **+** or **−**: some acts end on a win. Something visible still changes every `pacing.change_seconds` (micro-drama: 15–30 s).

**Act-outs.** An act-out is an event: information or power changes hands. It grows from a person's jeopardy, risk or fear, not from shock alone, and a surprise is planted so the viewer feels they should have seen it coming. Not every act-out is a cliffhanger: one forced at every break wears the viewer out, and a turn that comes from a character serves as well. Vary the form: a question left hanging, a line that turns the scene, a feeling shown, a wordless action, an object held on, an earlier line said again with its meaning turned, a set-up cut off, a gesture that pays a plant. At least one act-out in an episode is wordless (an action or an object), and what it means is taught earlier. **Not an act-out**: danger put at the break and called off straight after it, which owes the viewer nothing, like a false cliff.

**The storylines.** An episode tells two to four stories at once, each with a lead of the Story (not a guest), a goal and what stands in its way, in one sentence:

- **A**: the episode's main story, carrying the lead's active goal; it runs through every act;
- **B**: a personal story with feeling at stake, which makes the lead open to harm;
- **C and runners**: a small conflict, a supporting character's own trouble or a running joke, in three to five beats with no full shape; a runner may pay off in the tag.

Only A and B have a beginning, a middle and an end inside the episode. Act-outs land on A or B: a C storyline that earns an act-out is really an A or a B. Give the act-outs to different storylines where the story allows, not all to A. Storylines cross best where they share a theme or a family. Lay the storylines out apart here; weaving them into scenes is the episodes step's, which follows the viewer's interest rather than taking turns, and where a cut to another storyline lets time pass. An ensemble may instead break each episode by its one event ("what is this episode about?", and each person's place in it), or by each person's own beginning, middle and end, then weave: say which with the creator.

**The storylines across the season.** Name the season's storylines, each with its lead, its question and its run of episodes, and for each episode say which is its A, its B and its C. A season's B can be one episode's A; a runner can grow into a main storyline; a serial need not visit every storyline every episode. A storyline runs at most one sequence in an episode, which closes on a success or a failure. Every storyline closes in the finale; in a serial, its close may leave the next season's debt.

**Who knows what.** Each act-out works by one of four tools: **dramatic irony** (the viewer knows what a character doesn't), **surprise**, **mystery** (the viewer knows there is something they don't know) or **suspense** (the viewer waits for what they fear). The lead never knows for long what the viewer is kept from, least of all their own motive; a mystery may hide who the threat is, never whether it is real; the season's main mystery is answered within the season. For each episode the script has, write its `viewer`: what the viewer knows by its end that the characters may not, and the reveals still open with the episode each is due.

**The shape of a season of six to ten.** § 2's beats hold. A short season can also take this shape: offer it, don't force it.

- Episode 1 lays out all the leads and the season's question at once, in one place or occasion, rather than telling how it all began; in a short season the pilot is this one episode.
- Episode 2 turns the feeling of the first into a want the viewer can follow; episode 3 plays the first big card.
- Near the middle, a **contained episode**: one place, one night, a limit used as a choice. It runs on more storylines rather than longer scenes, its act-outs may deepen one thing rather than turn, and the season uses it to push the secret it has held back.
- The episode before the last is the false high; the finale gathers everyone in one closed occasion where every storyline closes.
- Two devices: an object that changes hands every episode and, given back in the finale, reveals the truth; a finale that answers the first episode with the same number, object or line, turned the other way.
- If the story only starts in episode 3, the season starts too early: cut an episode.

**How §§ 4–6 change.** § 4: the cold open opens on one of the seven kinds, and the never-open-on list holds; the first episode's five steps and the rule for episodes 1–3 are micro-drama's, and the short season's shape above takes their place. § 5 holds for a serial's episode end and a hybrid's tag, and the way an episode is won doesn't come back in the next episode; an episodic episode has no cliff. § 6: a serial's episode owes a debt; an episodic one owes none, though its tag may leave a small one on a season storyline; a hybrid's owes it on the season storyline.

Done when each episode has its acts and their act-outs (event, storyline, form, tool, + or −), its storylines, how it ends, and its `viewer`, and the season's storylines have their runs.

## What it fills

The script's `# Act` headings; per episode, its `Hook:` and `Cliff:` lines and the beat it carries in its `>` synopsis; Story settings `beats` (the beat sheet's beats placed at their episodes and shares); characters (`notes`: primary drive, save-the-cat moment); Threads (set-ups and payoffs, the final image answering the opening one, by episode); `extras[season-beats]` on each Episode (season beat, inner grid, hook kind, cliff form, the way it is won, the debt and what the next must pick up, the mid hook, press or release); Story settings `extras[season-beats]` (the season's curve; for episodes of 5 minutes and more, `series` and the season's storylines with their runs); for episodes of 5 minutes and more, each Episode's `viewer` and, in its `extras[season-beats]`, its acts with their act-outs, its A, B and C storylines and its tag; findings `beats.*` (broken rules, a way of winning repeated too soon, a false cliff, an idle delay, pressure spinning in place or a card played too early; an act-out with no event or called off, act-outs on a C storyline or all on one, the last act bringing new information, stakes where doing nothing is an option, a storyline with no lead or goal or left open at the finale). Nothing about a paywall.

---

Written for reminiscor-director-contrib under Apache-2.0; method after catyiqian/qianqianwriting, written anew, no text taken, short-drama-factory's hooks and cliffs, oh-story-claudecode's checks of false hooks, idle delays and pressure and release, and jtydhr88/screenwriting-skills' `sw-series-structure` (the act grid, act-outs, A/B/C storylines, who knows what, the short season's shape), each written anew in our own words.
