---
name: novel-breakdown
description: Break a novel or long story the creator holds into what a Story can be cut from (a vertical season, a film…): chapter by chapter what changes, story units that each make one full round, payoffs ranked, characters and world rules with evidence, each unit judged for the screen, and episode candidates with what the viewer brings in and takes out. Use after source-intake has settled whose story it is and what to keep, when the creator wants the text cut into episodes.
---

# novel-breakdown

Method after [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills)@`624e9ec85be0450262d1610b43f6cf7ab4ed9337` (MIT), its novel analysis; its notice is in [NOTICE.md](NOTICE.md).

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

The second half of source adaptation. source-intake decided whose story it is, how ready the text is and what to keep; this skill reads the text closely enough to cut it into episodes, and proposes the cut. It analyses; it doesn't write the bible or the scripts.

## Ground rules

- Work only from a text the creator has and may adapt. Given only a title, ask for the text; never retell a book from memory.
- The source is read, never changed or copied whole. Notes point to it by chapter and line range, and quote only the few words a claim needs.
- Every claim about the text (a level of power, a sum, a first appearance, who said what) points to its chapter and lines. What the text doesn't say is written "not in the text", never filled in from genre habit.
- Dark material (violence, revenge, betrayal) is analysed like any other plot. A passage that can't be handled is skipped with its range noted, and the work goes on (story-rules § 7).

## 0. The Story first

Read `story show <p>`: the language and market, the format target and look, and what source-intake landed: the frame, keep / merge / cut and the real end point in `facts`, the threads-to-be in extras, the characters. This skill works inside that frame; when the text argues against it, say so as a finding and let the creator decide. Coming back, read what changed since the last landing (story-rules § 2).

## 1. Choose the path

- **Short text** (about five chapters or fewer): read it all and answer in the chat: can it be a season, its main hooks and payoffs, what is hard to adapt, a rough cut into episodes. Land the cut (step 7) only on the creator's yes.
- **Long text, no range chosen**: triage first (step 2), then stop.
- **The whole text, or a range the creator named** ("the first hundred chapters", "season one"): steps 3 to 7. With a range, the whole analysis says which range it covers.

**The chapter index.** List the text's chapters (heading, line range) once, and slice by it in every later step. Leave out a table of contents at the start; note text before the first chapter, numbers that jump or repeat, and very short chapters. Keep the index in the workspace; it is notes about the source.

## 2. Triage (long text, no range)

Read twelve chapters spread evenly, always the first and the last. The first line says how much was read ("12 of 340 chapters, 3.5%"); every judgment holds only for what was read, and the rest is "not covered by the sample". Answer:

1. the story's frame;
2. per sampled chapter, how its content would carry to the screen in this format;
3. candidates for episode 1's opening: a scene that shows who the hero is, the danger now and the goal, with the backstory it needs; a bigger scene from later, as a possible cold open;
4. how large it is to make, and three concrete risks, each tied to a chapter (how many people in frame, how many places, action and effects, text that must be read on screen);
5. a recommendation: the whole text, the first N chapters or a season, or don't adapt; with a range of episode counts, **rough**.

**Stop** and let the creator pick. No stop for a short book (about thirty chapters), a range given, or "just run it".

## 3. Chapter by chapter

For each chapter in range, in batches of five to eight, a note in the workspace:

1. **What changed**, three to five sentences: whose position, secrets or leverage moved. Not a retelling.
2. **Plot points**, one per line: the kind (action, line, information, turn, setup, payoff, state), what is seen or said with its lines, who and what is involved, and what it changed (power swapped, a secret out, a relationship turned, a card shown, leverage won or lost, a clock closing in). Only what can be seen or heard; inner thought as the key thing the character thinks.
3. **How the reader learns it**: the key information, and the channel the author used (action, dialogue, inner voice, narrator, or a dense passage that sets rules, wealth, a relationship or a deadline). Mark dense passages so they aren't cut for looking flat.
4. Optionally, up to three notes on **voice**: a character's way of speaking, the rhythm of a quick exchange, a joke's setup and its payoff, with lines.
5. **Who is there**, as the chapter names them, not merged across chapters yet.
6. **Unclear**: who "he" is, the order of events, contradictions.

A chapter that fails the shape is redone once, then listed as missing. Before going on, check that every chapter in range has its note; if some are still missing, stop here and say which.

## 4. Story units and rhythm

- **The frame of the whole**: rising through ranks, revenge, a case per episode, several strands, growing up; or say why none fits.
- **Units**: a unit has a clear goal, a concrete obstacle or rival, the core people present, and one full round of build, clash and settle. A unit of one small chapter merges into its neighbour; a vague theme over a hundred chapters is split. For each: a short title, its chapters, the situation at its start, its core conflict, the price paid, the situation at its end. Units chain by cause. What fits no unit is listed by chapter at the end.
- **Rhythm**: the chain of suspense, the emotional peaks, the flat stretches and what keeps the reader going through them.
- **Payoffs**, ranked by strength against each other (no scores): where, what kind (a humiliation turned round, spectacle, a twist, an identity revealed, a reward won, a crisis, a relationship thawing, an emotional release, a comic contrast), who causes it and on whom it lands, and whether it could open episode 1 or be a cold open, with what the viewer must know first.
- **The source's voice**: how its people talk, the rhythm of its dialogue, and jokes whose setup and payoff must be kept together or cut together.

## 5. Characters and world

Candidates only; the bible step makes them final.

- **Merge names only on evidence** in the text: a name and its nickname, a nickname the text ties to the person, a title with a surname. Never merge a description ("the woman in red") or a bare title ("the captain") that may pass to someone else. In doubt, keep them apart and note it.
- For each: the first appearance, and the chapters where they change side, drop a mask, jump a level of power, make or break an alliance.
- **The world**: rules, systems of power, factions, bound objects, each with the chapter it first appears in and the chapters where a rule changes.

## 6. Judged for the screen

Each unit, against the Story's look:

- **ready for the screen**: it works through action, reactions, lines or staging;
- **needs a carrier**: the drama holds, but the author's channel would go flat on screen. Name the original channel, the change (a pause and a close-up on the evidence, the rival's face changing, a fast inner voice with a mark on screen in a 2D look), what the change keeps and what it loses. If nothing works, cut it;
- **prose only**: the effect depends on the narration hiding something (who the narrator is). Say what is cut and what replaces it (a mystery the viewer can see).

The premise of the world (an origin, a rebirth, where a power comes from) is always **needs a carrier**, compressed into a flashback, one voice-over line, an object or a title on screen; never cut as background.

Several strands confuse most on a vertical screen: narrow the point of view.

## 7. Episode candidates

Cut by where the payoffs fall, what moves forward inside each episode, and what each ends on; never by a fixed number of chapters or words. Merge the flat linking chapters or mark them cuttable; a chapter with two big payoffs may become two episodes; a big late scene may be proposed as a cold open. Keep setup and payoff pairs whole rather than every event.

Episode 1 must let a new viewer learn who the hero is, where they come from, what makes them able, and why they must act now. It may hook first and explain after.

For each candidate: its chapters and units, how it judges for the screen, its payoffs, what the viewer **brings in** (knows already), the **promise it pays**, the **pressure it leaves** on the way out, the facts it inherits, and the carrier change if it needs one.

When a stretch can't play cause, action and consequence in the time the format gives, offer the creator the choice: more episodes, longer episodes, or leaving the rest for a later season.

**Done** when every unit that is ready or needs a carrier is in a candidate or has a reason for being left out; every level, sum, first appearance and line points back to a note; the range covered, the prose-only cuts, the chapters skipped and the main risks are written down.

**Stop.** Show the candidates as a list of episodes, the chapters covered, the episode count (**rough**) and the main cautions. Where episode 1 opens, which strand stays and the ending are the creator's: lay out the pros and cons, then land the cut on their word.

## What it fills

The script's episodes as candidates: `## Episode N: title` with its `>` synopsis (goal, who opposes, the turn), `Hook:` and `Cliff:` where the format has them; characters (`role`, `aliases` merged on evidence, `notes` with first appearance and turns), places and props that carry the story; `facts` ("World": rules, powers, factions, bound objects, with their chapters); Threads from setup and payoff pairs and the threads-to-be source-intake left, now by episode; `extras[novel-breakdown]` on each Episode (chapters, units, screen judgement, brings in, promise paid, pressure left, carrier change) and on Story settings (the range covered, the frame of the whole); findings `breakdown.*` (prose-only cuts, chapters skipped, risks, a frame the text argues against).

---

Written for reminiscor-director-contrib under Apache-2.0; method after zenstory-ai/drama-skills (short-drama-novel-analyze), written anew in our own words.
