---
name: episode-continuity
description: Review a Story's episodes - across the joins, six kinds of continuity lowest layer first (causality, the hero's goal, body and knowledge, feelings and relationships, place and time, the hand-off to the next opening), and each episode on its own (opening, cliff, lines, pacing, what is shown); for one story or one moment, no joins and no cliff - with findings by severity and evidence and the smallest fix. Use after episodes are scripted down to plans, when reviewing a range of episodes, or before making them into video.
---

# episode-continuity

Method after [Tomsawyerhu/Chinese-WebNovel-Skill](https://github.com/Tomsawyerhu/Chinese-WebNovel-Skill)@`96709f477f4b59be856ebb10bec052dd0452b846` (no licence), its chapter acceptance: method only, written anew, no text taken. The one-episode review after [lixiaoxiao9888-create/short-drama-factory](https://github.com/lixiaoxiao9888-create/short-drama-factory)@`f679435ded588ae4739a05125fb7d36f86ed8bc9` (MIT); broken promises, idle delays and false cliffs method after [zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode)@`82bd19d2685729c826b91d1d85a1399632d59f4a` (MIT). Their notices are in [NOTICE.md](NOTICE.md).

Each episode can be good alone and the season still break where two meet: a wound gone, a secret known too early, a cliffhanger nobody picks up. This skill reads across the joins, finds the **lowest** layer that fails, and fixes from there up; then it reads each episode on its own.

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

**Two roles that don't mix.** The review diagnoses; it doesn't rewrite. A fix comes after, as its own step, only for the findings the creator picks (step 7). Review first, fix second, each shown apart.

**By the unit** (story-rules § 1). A **serial** takes every step. **One story** (a short film, or each story of an anthology) has no joins and no cliff: step 1 builds the leads' state at the story's start from the bible, step 2 runs its first five kinds across the story's own scenes (the sixth, the join, is dropped), step 3 holds without the delays carried past an episode's end, step 4 reads the ending as landing the story's result, and step 8 writes no hand-off. **One moment** (a social short) takes step 4 alone, with the opening, the shape (one turn), pacing, what is shown and lines, then steps 5 to 7. The beat sheet's audits (theme, object, stakes, reversals) are the structure step's: don't repeat them here. In an anthology, each Episode is read on its own; a character who comes back keeps what never changes in them, nothing more.

**Prose is not reviewed here.** A chapter told by `prose-telling` (an Episode's `extras["prose-telling"]`) is checked by that skill's own last steps (its self-check and review), which read for a page, not a screen; this review reads the script only.

**How deep**: a **quick** review (the default) gives the three to five findings that matter most, and the strengths a fix must keep; a **focused** review takes one kind (lines, cliffs, continuity) and marks the rest "not checked"; a **full** review takes every kind. Whatever was not read is said, with how much was: never claim a full pass you didn't make.

## 1. The ledger

The Story is the ledger: read `story show <p>` (threads, props, places, characters), `script show <p> --episode N` for the episode before the range and every episode in it, each Episode's `handoff` and `viewer` (`episode show <p> N`), and `story findings <p>` (earlier findings, and those the creator marked intended). Where an Episode has no `handoff` yet, build each lead's state from the script of the episode before: goal, relationships, body, what they know. In a long serial, read the slice: the episodes of the range and the one before, and the range's arc (`episode show` names it and its goal; `story show` lists it with its `extras[arc-plan]`, which says which reveals the arc spends and which it holds). Coming back, read what changed since the last landing (story-rules § 2).

Done when every lead in the range has a state at the start of the range.

## 2. Check each episode, layers in order

For each episode, test the six kinds from the bottom up. Each is **holds** or **fails**, and a failure says where (plan, `07.04`).

1. **Causality**: each turn runs motive → why now → a choice (why not the other options) → a consequence (a position, a relationship, a resource or a risk changes) → a payoff of something planted. A coincidence never stands in for a "why now".
2. **The hero's goal**: what they want in this episode, who stands in the way, what has changed by its end. A scene with no change is a finding (cut, merge or compress it).
3. **Body and knowledge**: wounds, tiredness, what is in hand, who is alive or gone, who knows what. A character uses only what they saw, heard or were shown.
4. **Feelings and relationships**: each lead's feeling and each relationship's temperature at the opening follow from where the episode before left them, or the change is shown.
5. **Place and time**: from the plans alone a viewer can tell where and when they are; the Story's days agree with what the lines say.
6. **The join**: the episode's ending hook is picked up in the opening plans of the next. In an episodic series (Story settings `extras[season-beats].series`), whose episodes close, the join is the season's storylines picked up where the last episode left them, not a cliff.

Fix the lowest failing layer first. A style or dialogue fix waits while a structural failure below it is open: polish never covers a hole.

## 3. Threads

Against the Story's threads: a payoff with no set-up, a set-up long past its planned payoff, a prop in a character's hand who no longer has it. Each is a finding.

Also across the joins: numbers and countdowns add up from one episode to the next; someone gone stays gone (a dead or vanished character doesn't speak later); a speaker who is no character of the Story is a finding.

**A delay pays something.** An episode that carries an open question (who lied, what really happened) past its end without answering it delivers at least one of: new evidence that can be checked, a new reading of old evidence, a change in who holds the evidence or where someone stands, the hero's own choice with its cost, or the true answer to a smaller question. An episode that only says the secret goes deeper is idle: a finding. When the answer comes, the evidence shown before stays true under it, and the answer stands on what was planted, not on a new character or a new rule.

**What the viewer knows.** Each Episode's `viewer` says what the audience knows by its end that the characters may not, and the reveals still open. Against it, for a serial:

- a reveal the viewer already had (in the `viewer` of an episode before) staged as a surprise **for the viewer**: a finding. A character's surprise at it is fine: that is the gap the story plays on;
- a reveal planted with an episode to pay by, past that episode with nothing paid: an idle delay, a finding;
- a reveal the arc holds (its `extras[arc-plan]`) shown before its arc: a finding;
- a `viewer` gone stale (its episode's text changed since) is read as a hint, not as fact: check it against the script.

## 4. Each episode on its own

Then read each episode alone, as a viewer meets it. Its numbers are the Story's `pacing` (story-rules § 1); micro-drama's are in brackets. Mark each kind **holds**, **at risk**, **fails** or **not checked**.

- **The opening**: the first lines show conflict or something wrong; no waking up, idle talk, recap or narrator's backstory; no voice-over or monologue in the first seconds.
- **The cliff**, where the format has one (story-rules § 4; a serial's episode, never one story's or one moment's; in a web series, by `extras[season-beats].series`: none in an episodic one, the tag's in a hybrid): the episode ends on a cut at a peak, as its `Cliff:` line says, with no monologue just before it. It is not a false one: people gasping with no new fact and no one's standing changed; a promise of more with nothing in it ("this is only the beginning"); the same threat again with the stakes no higher; "he decided" with no act from it in the next episode; a new trouble from nowhere, not caused by the last move; backstory where evidence half opened was due. Where the format has no cliff, the end lands the story's result.
- **Acts and storylines**, where the episode has an act grid (a web series: its acts and storylines in the Episode's `extras[season-beats]`): each act-out is an event (information or power changes hands) and isn't called off right after the break; the A storyline runs through every act; each storyline the episode names moves or pays (a runner may pay only in the tag); the last act brings no new information.
- **Shape**: an episode longer than the Story's `pacing.mid_hook_after` (micro-drama: 2:30) has a mid hook; scenes are few enough for the length; two scenes in the same place in a row show time or movement between them.
- **Pacing**: the length the lines and actions need, by `pacing`, fits the episode's target; something visible changes every `pacing.change_seconds` (micro-drama: 15–30 s); no long run of lines without an action, and no long run of actions with no line; no stretch of speech longer than `pacing.speech_seconds` (micro-drama: about fifteen seconds) without a break.
- **What is shown**: actions a camera can take (not "his eyes flicker" with nothing following, not "she didn't even glance"); a person who takes something takes it from someone; slow motion and close-ups not leaned on.
- **Inner voice and narration**: few and short (one inner monologue, two in a long episode; one short narration line), never two in a row, never carrying exposition or abstract feeling. A story told by a narrator (written by `narration-script`) is the exception: there the narration carries the story, the opening's "no voice-over" doesn't hold either, and the narration is read by that skill's own four readings (§ 6 there); here, check only that its lines don't say what the picture shows.
- **Lines**: short clauses, plain words for jargon (or its stakes said plainly), no term asked about before it was introduced, no line repeated word for word from an earlier episode, delivery marks that can be played, not stock phrases.
- **The doubter**: where the hero prepares while others scoff, someone voices the audience's doubt.

**Don't over-correct.** A run of very short lines, a long stretch of action with little talk, or an episode just at its length floor is often right: note it, don't fix it.

## 5. The finding

One finding per root cause, not per symptom:

- where (plan, episode, range), and the version of the text read;
- the **evidence**: a short exact quote; with no quote, it is not a finding yet (say "to verify" in the chat, and don't pad the count);
- what the text does (only what is there), and why it may hurt (check the other ways it could be read first);
- the experience to improve, not the fix;
- the strengths a fix must keep;
- how far a fix may reach (the words, the scene, the episode, a core relationship, a whole run of episodes);
- what to recheck after the fix.

**Broken promises** are errors, each its own finding, wherever they fall: the story stops paying what it sold the viewer.

- **Stupid to lose**: the hero misses what they plainly know or would do, only so the loss can happen; or the opponent does, only so the hero can win.
- **The enemy spared**: the hero lets a deadly enemy go, or saves them, with no reason the story has given.
- **The promise not paid**: what the logline, the synopsis or a hook promised (the revenge, the reveal, the reunion) never comes, or comes as something smaller.
- **The win taken**: a side character makes the hero's key choice or lands the hero's key win.

**Severity**, as story-rules § 5: **error** when the core promise fails (the win can't be understood, the ending stands on nothing set up, the lines unclear throughout, the promised feeling never comes, a layer of continuity breaks, a broken promise above); **warning** when a stretch or a pattern clearly weakens the episode (a whole episode spinning in place, an idle delay, a false cliff, the hero not owning a lesser win); **note** for a local slip (information repeated, a way of address that drifts, a line off-voice). One critical failure can be an error; how often something happens doesn't make it one. Strengths never offset an error. No grades, scores or predictions of a hit.

## 6. Verdict

An episode with two or more failing kinds, or one error, is **not ready**: say so in the chat, with which layer to fix first. It is a verdict, not a block: the creator decides. Keep it in the workspace, never as a finding.

Feedback on an earlier finding: first check it still holds on the current text (a stale version, no quote, a taste passed off as a rule, already met), then the creator adopts it, adopts part, rejects it, or it waits to verify.

Done when every episode in the range has its six join results and its own kinds marked, and each failure a finding.

## 7. The fix (only when asked)

For the findings the creator picks: read the passage and what it depends on; invent no facts; pick the smallest level that fixes it, but don't stack patches; replace rather than add; recheck the target, the continuity and the strengths to keep, and sweep the same problem through the episode. Roll the fix back if people got flatter, humour or tension went, a feeling was resolved early, styled lines were cut into even fragments, or text was padded or cut only to pass a check. Stop after two failed tries at the same problem and say so. Land the fixed episode whole with `script set <p> --episode N --base <revision read>`, and say in the chat what changed, old to new.

## 8. Hand-off

For a serial: write each Episode's `handoff` at its end: each lead's goal, relationships, body, what they know, who holds what, open debts, and in a web series the season storylines left open. Write its `viewer` beside it: what the viewer knows by then that the characters may not, and the reveals still open, each with the episode it is due. The next run starts from both.

## What it fills

Findings (`check` `continuity.<kind>` for the six join kinds and the delays, and `review.<kind>` for one episode's, its acts and storylines, and the broken promises; `severity`; `evidence`; target plan, episode or range; what fails, the strengths to keep, the reach of a fix); each Episode's `handoff` and `viewer`; the script, only in step 7 and only on the creator's word. The verdict goes to the chat and the workspace.

---

Written for reminiscor-director-contrib under Apache-2.0; method after Tomsawyerhu/Chinese-WebNovel-Skill's chapter acceptance, written anew, no text taken, short-drama-factory's script review, and oh-story-claudecode's checks of broken promises, idle delays and false hooks, each written anew in our own words.
