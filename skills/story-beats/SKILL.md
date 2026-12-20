---
name: story-beats
description: Lay out the structure of one story told in one piece (a short film, one story of an anthology, a social short of 15–90 seconds) - the final image designed first, the Story Spine, the beats over the story's length (the seven tentpoles of a short, Save the Cat's fifteen for 10–20 minutes, or for 90 seconds and under the three moves of expectation, break and redefinition), the stakes, and audits of the beat sheet. Use for the structure step of a story that is not a serial, when outlining a short film or a social short, or when such a story "isn't working".
---

# story-beats

Method after [mblode/video-studio](https://github.com/mblode/video-studio)@`c7371a56a94e20e97bd179ef55658186405d4a4b` (MIT), its `storycraft` skill (the final image first, the Story Spine, Michael Arndt's tentpoles, the short-film reduction, the beat-sheet audits), adapted with its text kept where it serves; the length presets after [gyoridavid/short-drama-skills](https://github.com/gyoridavid/short-drama-skills)@`365937d292306163261f9ce848138bb8125de71c` (MIT); the emotion curve shapes and the false hooks after [zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode)@`82bd19d2685729c826b91d1d85a1399632d59f4a` (MIT). Their notices are in [NOTICE.md](NOTICE.md).

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

The structure of one story: where it ends, what it argues, the beats that carry it there, and the checks that find a broken one while fixing it is still a re-typed line and not a paid regeneration. Every second of a generated film is paid for, so the story is proven on paper first. It writes beats, not scenes; the episode-scripts step writes the scenes.

The frameworks here are tools, not rules. Arndt opens and closes his lecture saying so: every story has its own logic. A beat's position is an observation about films that worked, not a cause of one: never reject a beat sheet for missing a percentage. The question is never *when* a beat goes but *why* it happens to this person.

## 1. What it starts from

Read `story show <p>` and `script show <p>`: the logline, the premise and characters from the steps before, the Story's beat sheet (`beats`, set by its template), its `pacing`, and the one Episode's synopsis if there is one. Coming back, read what changed since the last landing (story-rules § 2).

**The unit** (story-rules § 1): this skill is for **one story** and **one moment**. For a **serial**, say in a line that `season-beats` lays out a season, and ask the creator before going on. An anthology is several Episodes, each its own story: run this skill on each, one at a time. A **spot** (a commercial, a brand film) is laid out by `spot-script` from its brief, which takes § 5 for a spot told as a story; run this skill on a spot only when the creator asks, and then read the brief (`extras["ad-brief"]`) first: the redefinition lands its proposition.

**The length** picks the frame, from the Story's episode length:

| length | frame | what it holds |
|---|---|---|
| up to 90 s (one moment) | the three moves (§ 5) | one situation, one turn, one image that stays; 1–3 people on screen |
| 90 s – 2 min | the three moves, told on the Story Spine | one want, no middle to speak of |
| 2 – 10 min (one story) | the Story Spine, then the tentpoles (§ 4) | three acts: set-up by about a quarter, a midpoint reversal, a low point, a climax and release; 2–5 people |
| 10 – 20 min | Save the Cat's fifteen beats over the story (§ 4) | the tentpoles still the checks; a B story has room |

The numbers this skill writes to are the Story's `pacing` (story-rules § 1): `hook_seconds`, `change_seconds`, `speech_seconds`, `mid_hook_after`. When the Story has none, propose them for its format, marked **proposed**, and set them on the creator's yes.

Done when the unit, the length and the frame are said.

## 2. The final image first

Design the ending before the middle (Pixar's rule 7). Writing the middle before the ending is locked is how shorts wander.

1. **The final image**: the last shot, what the audience should feel in that frame. It is the film's payload; the rest is delivery.
2. **The throughline**: the single idea the film proves, in one line. Every beat must drive at it; a beat that does not gets cut or changed.
3. **The central dramatic argument**: one declarative sentence a reasonable person could disagree with. "Brotherhood" is a topic; "people are stronger together" is a theme, because someone could argue the other side. If nobody can, the story has a subject and will feel empty however well it is shot. One story, one argument. Don't start from the argument: start from the idea, then ask which argument costs this character the most.
4. **The logline**, derived from that image: `[a protagonist] wants [a goal], but [an obstacle], so [the stakes or turn]`. If it can't be written, there is no film yet.
5. **Why this story**: the belief the film feeds off, in a line or two (rule 14). If anyone could have written it, the throughline is too generic.

**Plot backwards.** Fix the image, then build the causal chain back to the opening. If the characters always choose the best path forward, they never walk into the worst possible thing, and the story has no force. Apply it to the worst moment too: fix the image of the inciting incident and of the low point, then find the logic that reaches each.

**Drive at the ugly truth.** Write down the one true thing about the subject the film would be more comfortable leaving out. If no beat faces it, the ending will not be believed; give it to the opponent as a worldview and let them say it.

For a story with a character, also name: the **want** (the visible goal) and the **need** (what they must learn; the best endings deliver the need, often by denying or redefining the want); the **flaw** the want exposes and the climax forces them to face; and the **opponent as a dark double**: the same belief as the hero, a different conclusion. The opponent is not wrong: their view is self-evident but shallow, and the ending finds a deeper reading of the same facts rather than proving them wrong. With no character to hold the opposing view, the audience's own assumption holds it.

**Stop.** Show the final image, the throughline, the argument and the logline, and wait for the creator's yes or changes. Mark what they said as theirs, the rest **proposed**.

## 3. The Story Spine

The default outline for a short (Kenn Adams). Fill the blanks and the story has a complete arc:

1. **Once upon a time** (the ordinary world);
2. **Every day** (the stable routine);
3. **But one day** (the disruption that starts the story);
4. **Because of that** (the first consequence);
5. **Because of that** (an escalating consequence);
6. **Because of that** (another, costing more);
7. **Until finally** (the climax that resolves it);
8. **And ever since then** (the new normal, the changed world).

Each "because of that" costs more than the last. A beat follows the one before with "and so" or "but then", never only "and then": two beats joined by "and then" mean a cause to fill or a beat to cut. Coincidence may get a character *into* trouble; getting them *out* of it by coincidence is cheating (rule 19). Simplify: combine characters, hop over detours; a two-minute film carries one clear idea, not three (rule 5). When stuck, list what would *not* happen next (rule 9), and discount the first idea that comes, and the second (rule 12).

## 4. The beats over the story

Lay the frame's beats over the story by share of its length. When the Story has a beat sheet (`beats`, from its template), use its beats and shares: the template is the creator's, and this skill writes to it.

**2 – 10 minutes: the seven beats.** Opening image, inciting incident, first turn (the break into act two), midpoint, low point, climax, final image; a set-up by about a quarter of the length. Each is held to Arndt's tentpole check:

1. **Opening: one specific expectation.** State in one sentence what the characters believe will happen next. It must be certain, clear and specific; they don't have to like it. If it is vague or debated, the next beat has nothing to break, and the characters have nothing to do but argue.
2. **Inciting incident: the worst thing, on screen.** Unforeseen, visceral, the worst (or best) possible thing for this character: their deepest fear acted out, not discussed. If they only hear bad news, it is not an incident yet.
3. **First act break: an active hero with a pass-or-fail plan.** Two things set at once: a long-term goal the audience roots for, and a short-term plan that is clear, binary and visibly passes or fails, often modest, often with a deadline. "Make things better" is not a plan; "get home before he leaves" is. A change of scenery is not an act break. A hero things happen *to* is luggage (rule 13): give them an opinion and let them drive.
4. **Midpoint: a new obstacle at once, and every thread turns together.** The new direction meets its obstacle the instant it is spoken. When several threads reverse, they reverse in the same beat: threads that turn apart leave the middle waiting.
5. **Low point: failing on all three stakes.** External (what happens), internal (the relationship), and philosophical (what the story argues): the hero loses on all three, with no visible way out. A hero who wins the argument here is always right, and the story never challenges the audience.
6. **Ending: an epiphany that redefines a word.** It answers the question the opponent asked at the low point; it gives a word or phrase the film has used all along a deeper, more generous meaning; and the new meaning is true for the audience, not only for the character. An epiphany the audience reached long ago makes the hero look slow.
7. **Final image**: answers the opening image, the change made visible.

**10 – 20 minutes: Save the Cat's fifteen beats** over the one story, by share of its length: opening image (first moments), theme stated (~5%), set-up (1–10%), catalyst (10–12%), debate (12–20%), break into two (20–25%), B story (22–30%), fun and games (20–50%), midpoint (50%), bad guys close in (50–68%), all is lost (68–75%), dark night of the soul (75–80%), break into three (80%), finale (80–99%), final image (last moments). The tentpole checks above still hold at the beats they name.

**The acts.** Put an act break where the story turns, not where the arithmetic is tidy. Inside one Episode the acts are its beats, never `# Act` headings (story-rules § 4).

**The mid hook.** A story longer than `pacing.mid_hook_after` (micro-drama: 2:30) has a midpoint that raises the price; it must not outshine the climax. And every `pacing.change_seconds` (micro-drama: 15–30 s) something visible changes: the stakes, the evidence, who stands where.

**The emotion curve.** Say which shape the story's feeling takes, agreed with the creator by genre: **V** (pressed down, then lifted), **the staircase** (small wins growing to a big one), **the wave** (rounds of push and pull), **build and burst** (pressure held to around the middle, then one release), **the drop** (a sudden fall: tragedy, horror), or a mix with one of them leading. Mark each beat as pressing, releasing or both, and check where the first conflict lands: within the first `pacing.hook_seconds` for a short with a hook, and within the set-up at the latest for any story.

**Stop.** Show the beat sheet (beat → share → what happens, one line each) with the acts and the curve, and wait for the creator's yes or changes.

## 5. Ninety seconds and under: the three moves

A film of 30 to 90 seconds has no room for three acts, and a brand film often has no character, so an active protagonist, a villain and act breaks have nothing to attach to. Three moves survive at that length.

1. **Expectation.** Set one clear, specific belief about what comes next. It can be the audience's belief if there is no character to hold it. Show it as a picture, not a line of text.
2. **Break.** Break that expectation with something seen, not explained. Plot backwards from the break: choose the image, then make the opening the shortest route to it.
3. **Redefinition.** End by giving a familiar word or phrase a larger meaning. The new meaning has to be true for the viewer, and it has to answer the belief set in move 1.

Two checks carry over unchanged. Face the ugly truth: if the redefinition makes a promise with an obvious catch, put the catch on screen. And the opposing view is not wrong: the opening belief should be one the viewer actually holds, not a straw man.

What does not carry over: the binary short-term plan, the multi-thread midpoint, and the three-stakes low point. Those need a character and a middle; use them from about two minutes up. Forcing the tentpoles into 60 seconds produces a synopsis, not a film.

**The grid up to 60 seconds**, as shares of the story, when the moment has a character: **hook, set-up, catalyst, struggle, climax, ending**. The hook and the set-up carry the expectation, the catalyst and the struggle the break, the climax and the ending the redefinition. The hook lands within `pacing.hook_seconds` (micro-drama: 3 s). The ending is one of: a **held image** that stays; an **open question**; a **loop**, the last frame leading back into the first; or, only when the moment is one of an account's run, a hook into the next. The seconds stay the script's: give shares, and let the plans set them.

**The image that stays**: name the one frame or line a viewer would keep or send on. If there is none, the moment has not found its turn yet.

**Stop.** Show the three moves (and the grid, if used) with the ending's form, and wait for the creator's yes.

## 6. The hook and the ending lines

Write the script's fixed lines where the format has them (story-rules § 4):

- **One moment**: a `Hook:` line (what we see in the first `pacing.hook_seconds`), no `Cliff:`.
- **One story**: neither, unless the creator's platform wants a hook (a short for a feed); then a `Hook:` line, never a `Cliff:`. The ending lands the story's result.

**A false hook** looks like one and owes the viewer nothing; each is a finding, at the opening and at every turn:

- people gasp or stare, but no new fact comes out and nobody's standing changes;
- a promise of more with nothing in it ("this is only the beginning"), where a real one shows a corner of the card;
- the same threat or insult again, with the stakes no higher;
- "she made up her mind", and no act follows from it;
- after the inciting incident, a new trouble from nowhere, not caused by the last move, which breaks the chain instead of pulling it (before it, trouble from nowhere is the incident's right);
- a piece of backstory dropped in, where evidence half opened was due.

Each has a real twin: an act cut before it lands, a higher stake, a card shown at its corner, proof opened where it matters, a deadline that arrives, a blow that strikes back from the move just made. Turn a false hook into its twin.

## 7. Audits of the beat sheet

Trace each thread through every beat, with a tick per beat it holds, so a gap shows as a missing entry. Scale them to the story: a five-beat moment needs the first two; a film with a set-up that pays off much later earns all six.

- **Causality.** Every beat follows from the one before; the final beat was designed first and every earlier one drives at it; stakes climb down the beats, with no flat middle.
- **The theme ladder.** One line per beat showing how it moves the throughline. A rung that does not move it is decoration.
- **An object traced as states.** One thing followed through its whole life (withheld, used and failing, needed by both sides, handed over, inherited), each state at a beat. With little or no dialogue it is the most reliable carrier of the argument: the same prop means one thing at the start, another at the low point, another at the end.
- **Constraints.** Rules the story must never break (a wound's side, who holds the key until when, a role kept unnamed), checked beat by beat.
- **The stakes ledger.** For each beat, what is at risk externally, internally and in the argument, each marked up, down or unchanged from the beat before. At the low point all three are down together; a beat where the hero loses the plot but wins the argument is the fault to look for.
- **The reversal map.** Every thread that reverses at the midpoint, its state before and after, and the beat where it turns. Threads that turn in different beats leave the middle waiting: move them together, or cut the thread. One thread is one line, and that is fine.

Every set-up pays off and every payoff is set up. A failing audit is a finding; the traces themselves are working notes.

**Not as a gate.** These are diagnostics for a story that isn't working. They are not for a piece that runs on mood (judge a montage as a montage), not for anything after the story (the look, the cut, the render follow the director's guides), and not when the story already works: if a cold reader follows it and feels the ending, leave it alone. A reading by models is not a person watching the cut; the creator's cold viewer is.

**Stop.** Show the audits that fail, each with its smallest fix, and land on the creator's yes (or at once in auto mode).

## What it fills

Story settings `beats` (the frame's beats at their shares, or the template's sheet written to); the one Episode's `>` synopsis (the goal, who opposes it, the turn) and, where the format has it, its `Hook:` line; Story settings `pacing`, on the creator's yes, when it had none; Story settings `extras[story-beats]` (the unit and frame, the final image, throughline, argument, why this story, the ugly truth, the emotion curve); the Episode's `extras[story-beats]` (the Story Spine, each beat's line and share, the acts, pressing or releasing, the three moves and the grid's ending form, the image that stays); characters' `notes` (want, need, flaw; the opponent's view as a dark double); Threads (the opening image answered by the final one, the object traced as states, set-ups and payoffs, by episode); findings `structure.*` for failing checks and audits. `# Act` headings only when the story runs over several Episodes. Nothing about a paywall.

---

Written for reminiscor-director-contrib under Apache-2.0; method after mblode/video-studio's `storycraft`, adapted, its text kept under MIT where it serves (© 2026 Matthew Blode); the length presets after gyoridavid/short-drama-skills, and the emotion curves and false hooks after oh-story-claudecode, each written anew in our own words.
