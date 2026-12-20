---
name: greenlight
description: Take a creator's idea (or a few) for a story to a go or no-go - a serial such as a vertical short-drama season, one complete story such as a short film, or a single moment such as a social short: where it will play, the engine and its fresh twist, eight axes scored 0–5 with GO, REVISE or STOP, the biggest risk and the cheapest test, then a premise and, for a serial, a three-episode pilot that proves it. Use when the creator starts from an idea rather than a text, asks which of several ideas to make, or wants to know if an idea can carry a season or a film.
---

# greenlight

Method after [Hao0321/ai-short-drama](https://github.com/Hao0321/ai-short-drama)@`a1a00d3949fedd74edb6830a79d189a2c76920db` (MIT); its notice is in [NOTICE.md](NOTICE.md).

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

A producer's first pass over an idea: is there a season (or a film, or a moment) in it, what makes it this one and not the hundred like it, and what is the cheapest way to find out. It decides and proves; the bible, the structure and the scripts come after, by the next steps of the stack.

## 0. The Story first

Read `story show <p>`: language and market, format target if set, any logline or characters the creator already wrote. What is there is the creator's starting point, not something to replace. Coming back to this step, read what changed since it last landed (story-rules § 2).

## 1. Where it plays

Settle these before any concept work, because they change what a good concept is:

- the **market** and **platform** (the Story's, or ask);
- the **look**: filmed-looking AI, 2D motion comic, 3D, animals or objects as people;
- **episode length and count**: they follow the platform's way of earning; a hundred episodes is not a default;
- the **unit**: a serial (each episode makes you watch the next), one complete story (a short film), or a single moment made to travel (a social short). They don't share one rhythm. It follows from the Story's format (story-rules § 1); ask only when that leaves it open.

When the creator gives none of this, assume the least that lets you go on, mark it **proposed**, and go on. Done when the four are named.

**A spot** (a commercial, a brand film, a product video) starts from a brief, not an idea: what it must make one viewer do, and what it may claim. Say so in a line and offer `ad-brief`, which settles the brief and offers concepts to pick from. Run greenlight on a spot only when the creator asks, scoring a concept as one moment, after the brief and against it.

**The unit changes the steps below.** What is written for a serial holds for the others except:

| | one story | one moment |
|---|---|---|
| the verdict | "is there one film here, with one final image?", not "can it carry a season" | "is there one turn here someone would send on?" |
| length and count | one piece, its length | one piece, 15–90 s |
| kill questions 2 and 3 | 2: the first small payoff, by which beat; 3: what does the final image say that the opening didn't? | 2: what the viewer understands in the first seconds; 3: what the turn leaves them with |
| three axes (§ 3) | **Room to escalate** → **One arc**: one want that climbs to one climax and closes; **Room to reveal** → **The turn**: a reversal the viewer doesn't see coming and accepts; **Repeatable** → **Final image**: one image that lands the story, findable now | **Room to escalate** → **One turn**: one situation and one break of what we expected; **Room to reveal** → **The image that stays**: the frame or line someone keeps or sends on; **Repeatable** → **Travels**: understood without the rest of the account, without sound, without context |
| GO needs 3 or more in | Fresh, One arc, Final image | Legible at once, One turn, The image that stays |
| the premise (§ 4) | the story's dramatic question in place of the season question; no runs of episodes | the three moves (expectation, break, redefinition) in a line each, in place of the engine and the season question |
| the pilot (§ 5) | none; the cheapest test is the Story Spine in eight lines, read to someone cold | none; the cheapest test is the three moves in three lines, told to someone in ten seconds |

The decision is **GO** (not GO PILOT) for one story and one moment.

## 2. The concept

Each concept is a **familiar promise** times a **fresh variable**, with an **AI advantage**:

- **Familiar promise**: within a second the viewer knows which pleasure they'll get (justice, rescue, a love that wins, a rise). Build it from one **main engine** and at most two helpers: one that drives the escalation, one that brings a fresh feeling or world.
- **Fresh variable**: what this one has that its genre doesn't: a job, a rule (with a cooldown, a cost, an error rate, a moral limit), a relationship, a world, a point of view, a feeling.
- **AI advantage**: something the season needs that would cost a fortune to film and that generation does steadily (a world, a transformation, a scale). Decoration doesn't count.
- **One main imbalance** between the hero and the world: of identity, information, rules, resources, ability, morals or time. Two at most; more makes the hero a menu of cheats.

A good premise holds three tensions at once: outside (the world against the hero), between people, and inside the hero.

**The kill questions.** Ask them of every concept. Two with no answer, and the concept is dropped:

1. Without its genre label, is the hero's concrete choice still interesting?
2. What is the first small payoff, and by which episode at the latest?
3. Once the secret is out, what is left?
4. When the antagonist learns the hero's move, how do they answer it?
5. Which image or world makes generation the right way to make it?
6. How exactly does it differ from what the creator has already seen in this genre?

**Without market data.** This skill reads nothing from the web. For what is saturated and what is missing, ask the creator what they watch, what they have seen too much of, why people around them stop watching, and why this idea now; mark all of it **creator's view, unchecked**.

## 3. The greenlight sheet

Score each surviving concept on eight axes, 0–5, each with one line of evidence or the open question. 0 is absent, 1 weak or generic, 3 workable, 5 strong and specific.

| Axis | The question | 5 | 0–1 |
|---|---|---|---|
| Legible at once | In three seconds, does the viewer see what holds the hero down and what card they hide? | one image or line does it | it needs a paragraph |
| Charge | Is the humiliation, danger, desire or injustice felt at once? | felt | abstract |
| Room to escalate | Can the antagonist, the truth and the cost each climb four steps or more? | four or more, each a new kind of problem | one fight |
| Room to reveal | Can the secret come out in stages? | four to six separate reveals | one twist |
| Fresh | Against its genre, what makes it irreplaceable? | a concrete mechanism | a new name or job on an old story |
| Made for generation | Does generation add substance, not decoration? | yes | no |
| Repeatable | Can people, places and voices be used again and again? | few, recurring | every scene new |
| Rights and risk | Is it original, free of real people's likeness and of what the platform forbids? | original, low risk | derivative, a real face, a forbidden subject |

Total out of 40, then the decision:

- **GO PILOT**: 30 or more, and Fresh, Room to escalate and Repeatable each 3 or more.
- **REVISE**: one of those three under 3, or under 30 but fixable; say what to fix.
- **STOP**: two kill questions unanswered, or a risk under Rights and risk the creator can't remove.

These thresholds are a working rule, not any platform's measure; say so when you show them.

Under each sheet: the **biggest risk** in one line, and the **cheapest test** that would show it.

**Stop.** Show the sheets side by side, one recommendation and why, and wait for the creator to pick a concept (or to revise one). One step per answer.

## 4. The premise

For the concept picked, draft the premise:

- title; market, platform, look; episode length and count (one story or one moment: its length);
- the hero: who they seem to be, what is true underneath, what they want, what they fear (or the false belief), and what stops them solving it now;
- the engine; the **first injustice** (the first debt the story must repay); what each run of episodes gives the viewer;
- the **season question**; the fresh twist; the AI advantage;
- the **ending promise**: what the season must pay, which choices the hero may not betray, no rescue by coincidence.

Mark what the creator said as theirs, the rest **proposed**. The bible step locks it.

## 5. The pilot

For a serial only: for one story or one moment, skip to the stop below with the cheapest test of the table in § 1 in its place, and write the one `## Episode 1: title` with its `>` synopsis (the story in two or three sentences), no `Hook:` or `Cliff:` (the structure step writes them where the format has them).

Three episodes that test the idea before a season is built on it:

- **Episode 1 proves the premise**: the hero held down in public, a sign that they are more than they seem, an event that can't be taken back. It tests: is the premise clear?
- **Episode 2 proves the pleasure**: the first small debt is repaid, and the risk grows. It tests: does the world hold, does the hero's way of winning please?
- **Episode 3 proves the serial**: the first public reversal, and a new enemy or a deeper layer of the truth. It tests: does the viewer want the next one?

For a serial of longer episodes (5 minutes and more: a web or YouTube series), three episodes cost too much to test with: the pilot is episode 1 alone, which proves the premise, the pleasure and the engine at once; episodes 2 and 3 get a synopsis only. Add a fourth or fifth only when the genre needs more of its world shown first. For each: the opening (what grabs in the first seconds), the pressure and the hero's choice, the main turn, the payoff, the cliffhanger, what is permanently different after it, and what it tests.

Keep the first debt honest: one debt opened in episode 1 is repaid in episode 2 or 3. Don't build the season past the pilot here.

**Stop.** Show the premise and the pilot (or the one episode and its test), and land them on the creator's yes (or at once in auto mode).

## What it fills

Story settings: `logline` (engine and promise in one sentence), market, format target, pilot length; `facts` ("Premise": the hero's truth and limit, the engine, the first injustice, the twist, the AI advantage, the ending promise); the hero as a character (`role` lead, `notes`); Threads for the season question, or the story's dramatic question (payoff: the last episode), and the first debt (setup ep 1, payoff ep 2 or 3; for one story, at a beat of ep 1); Episodes 1–3 in the script, each `## Episode N: title` with its `>` synopsis, `Hook:` and `Cliff:` (for one story or one moment, the one Episode with its synopsis only); `extras[greenlight]` on Story settings (the unit, the sheets, the decision, biggest risk, cheapest test) and on Episodes 1–3 (what each tests).

---

Written for reminiscor-director-contrib under Apache-2.0; method after Hao0321/ai-short-drama, written anew in our own words.
