---
name: brief-check
description: Review a commercial, brand film or product video against its brief - every mandatory element in its place, the one proposition said and nothing competing with it, one call to action said and shown, every claim about the product backed by the brief, nothing the brand rules out, a hook that lands within the Story's hook seconds with the sound off and is paid by the rest, the end card readable, and the spot at its length - as findings with evidence and the smallest fix. Use for the review step of a spot, or when the creator asks whether a spot does what its brief asks.
---

# brief-check

Method after [mbfinotti/advertising-skills](https://github.com/mbfinotti/advertising-skills)@`ab1eb51a249978c9b7bd24b3d589c713a6198fd3` (MIT), its `ad-hook-analyzer` skill (hard gates before any judgement, bands instead of scores, openings compared two at a time, the cheapest fix that removes the failure) and the failure modes of its `ad-creative-brief` and `ugc-ad-scripts`. Written anew in our own words; its notice is in [NOTICE.md](NOTICE.md).

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

A spot can be well made and still fail its brief: the logo missing from the end card, a second message crowding the first, a number nobody can back, an ask said but never shown. Each costs a regeneration once the pictures exist, and a claim costs more than that. This skill reads the spot against its brief before the paid work, and says what fails, where, and the smallest fix. It judges the spot against the brief, not the brief's wisdom, and it predicts no performance: no scores, no hook rates, no "this will convert".

It checks the spot against the brief, never against a platform's ad review: it never suggests wording to get past one. A claim or a picture a platform may refuse is the creator's question (story-rules § 8).

## 0. The Story first

Read `story show <p>` (the brief in `extras["ad-brief"]`, the format in `extras["story-skills"]`, the language, the episode length, `pacing`, characters, props), `script show <p> --episode 1` (the spot, with its plans if cut, its synopsis and `Hook:`), `episode show <p> 1` (its `extras[spot-script]`), and `story findings <p>` (earlier `brief.*` findings, the ones marked intended, and the program's own checks). Note the revision. Coming back, read what changed since the last landing (story-rules § 2).

**No brief.** Without `extras["ad-brief"]`, there is nothing to check against: say so in one line and offer the brief step. A brief missing its proposition, its call to action or its mandatory list is checked for what it has; the gap is said in the chat, never filled by guessing.

**Plans or scenes.** Check the plans when the spot is cut (a finding's target is the plan); before the cut, the scenes, targeting the Episode.

## 1. The gates

Each is pass or fail, with a one-line reason and the place in the spot. A spot that fails one is not ready, however good the rest.

1. **Every mandatory element**, in the place the brief gives it: the logo, the packshot, the product's name said, the slogan, the legal or disclaimer line, the price, the address, each disclosure. For each, the plan (or scene) where it is, or "missing".
2. **Every claim backed.** List every statement about the product the spot makes, in words, on screen or in a picture that reads as one (a number, a result, a before and after, a comparison, "the first", "the only", a customer's words, an award, a health or money benefit). Each traces to the brief's `claims` or `proof` in substance; a claim stronger than its backing ("cuts the time in half" from "faster") fails. A performer shown as a real customer when the brief doesn't say they are fails; so does a deadline or scarcity the brief doesn't hold as true.
3. **One call to action**: the brief's, said and shown, in its beat; not two asks.
4. **The never list**: nothing the brief rules out, in a line, a picture or a text.

## 2. The judgements

Each in three bands, **holds**, **weak**, **fails**, with an anchor from the spot (a quote, a plan), never a number or a score:

- **The proposition**: the spot says the brief's one thing, and the viewer would say it back after one viewing; a second message competing with it is weak; a different message fails.
- **The hook**: within `pacing.hook_seconds` (micro-drama: 3 s) the viewer knows it is for them and what is in it for them; its three layers (said, seen, written) each carry something; it opens on movement, not a still frame or a logo card, unless the brief asks for the logo first; a competitor could not say the same first line word for word.
- **The sound off**, when the brief says it plays muted: the promise and the ask come through from the picture and the text alone.
- **The promise paid**: the first line after the hook carries its premise on, and the body and the product deliver what the opening promised. An opening that stops viewers for something the spot never gives fails, however striking.
- **The right viewer**: the opening speaks to the brief's audience at its awareness level, not to everyone.
- **The brand**: the tone and the do's hold; a don't broken fails.
- **The end card**: its elements on screen together long enough to read (their characters at `pacing.chars_per_second`, at least), the packshot shown as the brief wants the product.
- **The length**: the spot's estimate (speech at `pacing.chars_per_second`, action at `pacing.action_seconds`, the end card) against the episode length. Over the slot fails; well under is weak.
- **The rhythm**: something visible changes every `pacing.change_seconds` (micro-drama: 15–30 s; a spot's are far shorter); no speech past `pacing.speech_seconds` (micro-drama: 15 s) without a picture that plays alone; each on-screen text readable in the time it holds.

## 3. Several openings

When the creator brings two or more openings to choose between (hooks over the same body), run the gates on each, then compare them **two at a time**: "which of these two would I make first, and why", grounded in the gates and bands above, the winner against the next. Two openings that differ only in their words, with the same first picture, are one opening: say so. Give the order with one reason per pair; never add bands into a score. The others are not written into the script here.

## 4. Findings and fixes

Each failure is a finding `brief.<kind>` with its `evidence` (a short quote from the spot, or "missing: the legal line") and its target (the plan, or the Episode before the cut), and the **smallest fix** that removes it, cheapest first: change an on-screen text; add or move a line; move or hold a plan longer; open on another plan already in the spot; write a new opening beat; rethink the concept (the brief step again). A claim with no backing is fixed by taking it out or by the creator giving its backing, never by softening its words until it reads as something else.

Severities are in the field map: a gate that fails is an **error**; a judgement that fails is an **error** when it breaks the brief (another message, over the slot) and a **warning** otherwise; a weak band is a **warning** or a **note**. A new review replaces this check's earlier findings on the spot; a finding the creator marked intended stays (story-rules § 5).

The verdict for the run ("not ready: two mandatory elements missing and one claim unbacked") is said in the chat and kept in the workspace, never a finding. Done when every gate and judgement has a result, and every failure is a finding with its fix.

## 5. Fixing

Only on the creator's word: they pick which fixes to make. Make each in the script (`script set <p> --episode 1 --base <revision read>`), recut what it touches, and run the gates again on what changed.

## What it fills

Findings `brief.mandatory`, `brief.claim`, `brief.cta`, `brief.never`, `brief.proposition`, `brief.hook`, `brief.sound-off`, `brief.payoff`, `brief.audience`, `brief.brand`, `brief.end-card`, `brief.length` and `brief.pacing`, each with `check`, `severity`, `evidence`, a target and the fix; the script, only for a fix the creator picked. Nothing about a paywall.

---

Written for reminiscor-director-contrib under Apache-2.0; method after mbfinotti/advertising-skills' `ad-hook-analyzer` and the failure modes of its `ad-creative-brief` and `ugc-ad-scripts`, written anew in our own words.
