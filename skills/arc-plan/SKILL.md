---
name: arc-plan
description: Plan a long serial (60 episodes and more, or a season too long to outline at once) in arcs of 10–20 episodes - the current arc planned whole and the next ones only by what they do and their size, what is written never replanned, only continued; the arc's episodes laid out in batches of at most ten, each checked for a repeated opponent, place or way of winning and for the last batch's loose ends; a strong first three episodes for every arc; what the viewer knows by each episode and which reveals each arc spends or holds. Use for the arcs step of a long serial, when a season is too long for one outline, when starting the next arc, or when a long season sags.
---

# arc-plan

Method after [zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode)@`82bd19d2685729c826b91d1d85a1399632d59f4a` (MIT), its `story-long-write` skill (the volume plan, batches of the detailed outline, the first three chapters, the long-run checks, and the tracking of what the reader knows); and [jtydhr88/screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills)@`81110874ee98d4415f86efb8310e06b0e778e2d9` (MIT), its `sw-series-engine-bible` skill (arcs cut by how the hero uses the same power, the debt each close leaves, landmines under one master question, the engine losing pressure). Method only, written anew in our own words. Their notices are in [NOTICE.md](NOTICE.md).

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

A season of eighty episodes can't be outlined in one sitting and kept alive: its middle repeats itself, its secrets get spent early, and the next stretch starts from a stranger passing by. This skill cuts the season into **arcs** (runs of 10–20 episodes, each with its own conflict and close), plans only the arc in front of the writer in full, and lays out its episodes ten at a time, each batch checked against the one before. The Story keeps the arcs as records (`arc add`, or `arcs` in a Story change): an arc is a name, its run of episodes, and its goal.

It writes arcs and the episode map of one batch, not scenes. The beats, hooks and cliffs of the batch's episodes are the season step's (`season-beats`); the scenes are the episodes step's.

## 1. What it starts from

Read `story show <p>`: the format and unit (`extras["story-skills"]`), the season's size (`episodes`, `episode_length`), the beat sheet (`beats`, the season's tentpoles at their episodes), the acts, the arcs already planned (with what this skill wrote of each in its `extras`) and the episodes the script has of each, characters, threads and `facts` from the bible step. Read `script show <p>` for the episodes written so far, and `episode show <p> N` for the last episode written: its arc, its `handoff` (what the characters know and hold) and its `viewer` (what the audience knows, and the reveals still open). Read `story findings <p>`. Coming back, read what changed since the last landing (story-rules § 2).

**The unit** (story-rules § 1): this skill is for a **serial**, and only a long one. A season of up to about 30 episodes needs no arcs: say so in a line and let `season-beats` lay it out whole. For one story or one moment, say in a line that `story-beats` is the skill, and ask before going on.

**The size.** When the season's size is open, work it out from the engine, not from a number the platform likes: name the plot engine (what keeps producing trouble: a contract, an inheritance, a rank to climb, a case file) and ask at which episode it would lose pressure. That episode is where the season ends, so its length is argued, not assumed. Mark it **proposed**, and say what it trades (more arcs: more closes to earn; fewer: a longer middle per arc).

Done when the unit, the size (given or proposed) and the engine are said.

## 2. The arc map

Cut the season into arcs, in order. Each arc gets:

- **a name** (short, the creator's language) and **its run**, `first`–`last`, 10–20 episodes; the runs follow each other with no gap and no overlap;
- **its goal**: what this arc does in the season, in one sentence ("Sasha wins her place at school back");
- **its conflict and close**: who opposes the hero here, what is at stake, how it closes. Every arc closes its own conflict; the season's main conflict runs above them all.

**Cut arcs by use, not by calendar.** The hero's skill, position or secret stays the same; what changes from arc to arc is **how they use it**: learning to win with it; winning with it while digging into something; turning it on a private aim; turning it the other way and paying a bigger price; giving up the first goal and using it to change the rules. Each new use is a new arc, and each arc's climax is that use striking back. If you can't say how the hero's use of it in this arc differs from the last one, the arc is padding.

**Rotate the arcs.** No two arcs in a row share their stage, their main opponent or the way their climax is won. A new stage doesn't wipe the slate: old enemies, old debts and old friends come along, a level up.

**Each close leaves a debt.** What an arc settles (a deal signed, a person saved, a scandal smothered) leaves a bill that a named later episode pays: write it as `episode N: what was settled → episode M: who pays`, with M a real number. The next arc starts from one of two joins, never from a chance passer-by or a task out of nowhere:

- **an old hook into a new line**: a debt not yet paid, a trap not yet sprung or a secret half shown from the last arc opens the next;
- **the win's aftermath**: the enemy the last win made, the money it showed, the standing it gave brings the bigger trouble.

**Four questions** for the map, each answered before going on; a failure is fixed in the map first:

1. Does the hero earn each arc's result by their own choice, not by a rescuer's?
2. Is anything core the hero gives up traded for more control, never lost for nothing?
3. Are the big cards held back? At most one of the season's biggest cards per arc (the true enemy, the hidden truth, the ceiling of the hero's power), and the arcs times their spend add up to the whole season.
4. Does each arc pay an old expectation and raise a longer one?

**Plan the current arc whole, the rest by function and size.** The arc about to be written gets everything above; the arcs after it get only a name, a run, a goal and a line on their use and their card. They are a promise of shape, free to change until they are written.

**Fit the acts and the tentpoles.** Each arc sits inside one act: put the act breaks of the season (`# Act` headings, the season step's) at arcs' ends. An arc that has to cross an act is allowed; say so, and Story check will note it. The season's tentpoles in `beats` (catalyst, midpoint, all is lost…) fall inside arcs; an arc that holds one is built around it.

**Stop**: show the arc map (name, run, goal, use, card, close and the debt it leaves; the current arc in full, the rest in a line), and land it on the creator's yes (or at once in auto mode).

## 3. What the viewer knows

The characters' knowledge is each Episode's `handoff`. The audience's is apart, and a long serial lives on the gap between them: the viewer seeing the trap the hero walks into, or the hero holding a card the viewer only half sees.

**One master question, its layers, and landmines under it.** Name the season's one master question (what the viewer keeps watching to learn). Give each lead a landmine: a fear, a want or a contradiction they don't say, set to go off at a named episode. Hang every landmine under the master question as one of its layers, so the viewer always follows one question while the story still has many charges to set off: each goes off in its episode, reveals one layer, and at once sets a new question with a deadline. Write two numbers for each: the episode it goes off, and which layer of the master question it opens. A plot fact ("she's the detective's daughter") is not a landmine; it has to be in the person.

**Think in reveals.** For each fact that matters: what is true; what the viewer knows of it, and from when; whether it is **hidden**, **half shown** or **shown** to the viewer, and in which episode; who of the characters knows. This is your working table, kept in the workspace only as notes; the Story keeps what comes of it:

- **per arc**, which reveals it **spends** and which it **holds**: the arc's `extras`;
- **per episode the script has**, the Episode's `viewer`: a short text of what the viewer knows by that episode's end that the characters may not, and the reveals still open (planted, half shown, not shown yet), with the episode each is planned to pay. `episode set <p> N --viewer "…"`, or `"viewer"` on the episode in a Story change. Leave the characters' side to `handoff`.

**Rules of reveals**, each broken one a finding:

- a reveal the viewer already had is never staged as a surprise **for the viewer** (a character's surprise at it is fine: that is the gap working);
- every planted reveal has an episode it pays by; past it with nothing paid is an idle delay;
- a held card is not spent by an earlier arc;
- when a reveal comes, what the viewer saw before stays true under it, and it stands on what was planted.

Done when the master question, the landmines and the current arc's spend and hold are said.

## 4. The batch

Lay out the current arc's episodes in **batches of at most ten**: one batch is about one stretch of the arc (a round of pressure, a counter, a payoff), never more than ten episodes, and never more than the creator asked for.

**Before each batch, check six things**, and say each in a line (or "no gap"):

1. **The opponent** of this batch: the pressure doesn't drop between batches.
2. **New people** in the next three episodes are subjects of the Story, or proposed as new ones (story-rules § 3).
3. **The rules** of the hero's power, the world and the money hold with what came before.
4. **The scale** (sums of money, ranks, distances, time) has a ground the viewer can feel, or a question to the creator.
5. **No repeat**: no two stretches in a row on the same stage, with the same opponent, or won the same way (season-beats' ways of winning).
6. **The tails picked up**: the batch's first episode picks up what the last batch left unlanded: the last episode's `Cliff:`, the open debts of its `handoff`, the open reveals of its `viewer`, threads whose payoff is due. The opening of a new arc or a new batch is never an empty one after a win.

**Then lay out the batch**: for each episode, its `## Episode N: title` and its `>` synopsis (2–3 sentences: the goal, who opposes it, the turn), from the arc's plan. Each episode stages one main scene of the arc, not two big ones: a batch that squeezes two climaxes into one episode is a batch to rethink. Leave `Hook:` and `Cliff:` and the beats to the season step, which runs on this batch next.

**Stop**: show the batch (the six checks, then each episode in a line) and land it on the creator's yes (or at once in auto mode).

## 5. An arc's first three

Every arc's first three episodes are its own pilot, and many viewers arrive here:

- the first opens straight into the arc's trouble, picking up the last arc's tail (§ 2's joins); no recap, no new stage described before the conflict;
- the arc's opponent, its stakes and the hero's use of their power are shown within the three;
- each of the three ends on a strong cliff (the season step's five forms);
- each holds one main scene, not two;
- by the third, the hero's first counter or small win lands, with a hint of the bigger stage.

A first three that misses one of these is a finding on the arc.

## 6. Written is never replanned

Once an episode's text is in the script past its synopsis (scenes or plans), its part of the arc plan is fixed: this skill doesn't move it, rename it or change what happens in it. A plan grows only at its end: the current arc's `last` may move later (`arc set <p> "<name>" --last N`) and the next arcs change freely. A change to written episodes is the creator's word and another step's work (a rewrite in the episodes step, a fix in review). A planned arc whose episodes aren't written yet may be replanned whole.

## 7. The long run

From about episode 50, or at every new arc, check the season as a run; each failure is a finding:

- **no reset**: a new stage keeps the old enemies, debts and friends; the hero doesn't start from the bottom again;
- **a fresh face for fatigue**: a side character carries a comic or a hidden turn now and then, so the leads aren't the only ones moving;
- **gone too long**: a lead or a support absent for many episodes, with no reason the story gave, comes back or leaves on screen;
- **a reveal held too long**: a planted reveal well past its episode, with nothing paid on the way;
- **the scale**: powers and money have a ceiling, a cost and a felt size; a run of hard episodes gets a lighter one between.

## What it fills

Arcs (name, `first`–`last`, `goal`; `extras[arc-plan]`: conflict and opponent, stage, the hero's use, the card spent, how it closes, the debt it leaves and who pays it, the join from the arc before, the reveals spent and held, whether it is planned whole or by function, its batches with their six checks, the first three); each Episode's `viewer` (for the episodes the script has); per episode of a batch, its `## Episode N: title` and `>` synopsis; Story settings `extras[arc-plan]` (the engine and where it loses pressure, the master question and its layers); character `notes` (each lead's landmine and its episode); Threads (the debts left by a close, setup and payoff by episode); findings `arc.*` (a failed planning question, a repeat, an unpicked tail, a weak first three, a reveal spent early, staged twice or never paid, a reset, someone gone too long). Nothing about a paywall.

---

Written for reminiscor-director-contrib under Apache-2.0; method after oh-story-claudecode's `story-long-write` (the volume plan, batches and their checks, the first three chapters, the long-run checks, the reader's knowledge) and jtydhr88/screenwriting-skills' `sw-series-engine-bible` (arcs by use, the debt of a close, landmines under one question, the engine losing pressure), each written anew in our own words, no text taken.
