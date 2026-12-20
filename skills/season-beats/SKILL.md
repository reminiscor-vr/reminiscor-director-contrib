---
name: season-beats
description: Lay Save the Cat's beats over a whole season of a serial (a vertical micro-drama, a web series) and inside each episode at once - which episode carries the catalyst, the midpoint, all-is-lost; each episode's inner beats, its opening hook from seven kinds, the cliff it ends on from five forms, and the emotional debt it leaves. Use when outlining a serial's season, placing the beats, hooks and cliffs, or checking an outline's shape.
---

# season-beats

Method after [catyiqian/qianqianwriting](https://github.com/catyiqian/qianqianwriting)@`436088b3bb2ebeae5cf26663fa92525512460f5b` (no licence), on Blake Snyder's *Save the Cat*: method only, written anew, no text taken. Hooks and cliffs after [lixiaoxiao9888-create/short-drama-factory](https://github.com/lixiaoxiao9888-create/short-drama-factory)@`f679435ded588ae4739a05125fb7d36f86ed8bc9` (MIT); false cliffs, idle delays, and pressure and release method after [zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode)@`82bd19d2685729c826b91d1d85a1399632d59f4a` (MIT). Their notices are in [NOTICE.md](NOTICE.md).

Save the Cat at two scales: the season is one story with fifteen beats, and each episode is a small story with its own. On top of both, every episode opens on a hook and ends on a cliff that leaves the viewer owed something.

The theory itself (the fifteen beats, the ten genres, the logline's four marks) is Blake Snyder's, and the table below is all of it this skill needs. It adds how the beats spread over a micro-drama season, and the hooks and cliffs that hold the episodes together.

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

## 1. What it starts from

Read `story show <p>` and `script show <p>` first: the logline and characters, the episodes and threads already mapped, the format target, and the beat sheet in Story settings (`beats`), set by the Story's template. Coming back, read what changed since the last landing (story-rules § 2). This skill is for a serial, whose episodes open on a hook and end on a cliff: when the Story's unit (story-rules § 1) is one story or one moment, say so in a line (`story-beats` is the skill for one story's structure) and ask the creator before going on. The numbers below (when the hook lands, how often something changes, when an episode needs a mid hook) are the Story's `pacing` (story-rules § 1); micro-drama's are in brackets. The season's size is episodes and their length. The size may still be open (it is decided while the story is made): then propose one from the story and its length, marked **proposed**, and say what it trades (more episodes: more hooks to pay; fewer: less room for the middle).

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

Inside each episode, a short grid by its length, as shares of it:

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

**Stop.** Show the season with each episode's beat, hook, cliff and debt, and land on the creator's yes (or at once in auto mode).

## What it fills

The script's `# Act` headings; per episode, its `Hook:` and `Cliff:` lines and the beat it carries in its `>` synopsis; Story settings `beats` (the beat sheet's beats placed at their episodes and shares); characters (`notes`: primary drive, save-the-cat moment); Threads (set-ups and payoffs, the final image answering the opening one, by episode); `extras[season-beats]` on each Episode (season beat, inner grid, hook kind, cliff form, the way it is won, the debt and what the next must pick up, the mid hook, press or release); Story settings `extras[season-beats]` (the season's curve); findings `beats.*` (broken rules, a way of winning repeated too soon, a false cliff, an idle delay, pressure spinning in place or a card played too early). Nothing about a paywall.

---

Written for reminiscor-director-contrib under Apache-2.0; method after catyiqian/qianqianwriting, written anew, no text taken, short-drama-factory's hooks and cliffs, and oh-story-claudecode's checks of false hooks, idle delays and pressure and release, each written anew in our own words.
