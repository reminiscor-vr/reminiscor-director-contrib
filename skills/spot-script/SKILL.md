---
name: spot-script
description: Write a commercial, a brand film or a product video (15–60 seconds) from its brief - a hook that lands within the Story's hook seconds in what is said, seen and written, a body in the shape the concept needs (problem and answer, before and after, a demonstration, a person to camera, or a small story with its turn), the one proof, one call to action, and an end card with every mandatory element - as one Episode of scenes for Claude to cut into plans, using only the claims the brief backs. Use for the episodes step of a spot, after the brief, or when the creator wants a spot written, shortened or rewritten.
---

# spot-script

Method after [mbfinotti/advertising-skills](https://github.com/mbfinotti/advertising-skills)@`ab1eb51a249978c9b7bd24b3d589c713a6198fd3` (MIT), its `ugc-ad-scripts` skill (the spine from hook to call to action, the hook in three layers, the hook-to-body transition, problem-agitate-solve and before-after-bridge, one ask, the failures of a script) and `ad-hook-analyzer` (the opening read with the sound off, what the opening promises paid by the rest). Written anew in our own words; its notice is in [NOTICE.md](NOTICE.md). A spot told as a small story takes [story-beats](../story-beats/SKILL.md) § 5.

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

A spot is one moment with a job: in its length it makes one viewer feel the problem or the want, shows them the answer, gives them a reason to believe it, and asks one thing. Every second is paid for twice, in generation and in the viewer's patience, so the spot is built to its length on paper. This skill writes the spot's scenes from the brief, for Claude to cut into plans. It writes no shot lists, prompts or edit cues: pictures and sound follow the director's guides.

## 0. The Story first

Read `story show <p>`: `extras["ad-brief"]` (the brief), the format and unit in `extras["story-skills"]`, the language, the episode length (the spot's), `pacing`, the beat sheet `beats`, characters with their `voice`, props (the product) and places. Read `script show <p> --episode 1` for what is already written. Note the revision. Coming back, read what changed since the last landing (story-rules § 2).

**No brief, no spot.** With no `extras["ad-brief"]`, or one missing its proposition, its call to action or its audience, say in one line that the brief step comes first, and ask; in auto mode, take what the creator said as the brief, write the missing fields marked **proposed** and go on, never a claim.

**One spot, one length.** The Story is one Episode at the episode length. When the brief names several lengths or several hooks, write the spot at the Story's length with the brief's recommended hook, and say in one line that the others are not written here.

**The claims.** The spot states about the product only what the brief's `claims` and `proof` hold, in their substance. A number, a result, a review, a customer's words, an award or a comparison that is not there doesn't go in, however well it would sell: ask the creator, or leave it out. A performer shown as a customer is one only when the brief says so; otherwise they are a presenter or a dramatized customer, and any disclosure the brief names says so.

## 1. The shape

Pick the shape from the brief's concept and format, and lay it over the Story's beat sheet (`beats`, from its template): a spot's template places a hook, the problem, the turn, the proof, the ask and the end card at shares of its length. When the concept needs another shape, propose its beats at their shares and write them on the creator's yes.

- **Problem and answer** (the default): the hook; the moment the problem shows, named as the audience lives it, not as a list of features; it gets worse for a beat (what it costs them); the product as the turn; the proof; the ask.
- **Before and after**: the before state, then the after, then the bridge (how the product got them there); only with a result the brief backs, and the before must be something the picture can show.
- **Demonstration**: the hook, then the product doing what it does, in the order a viewer can follow; the proof is what we see; the ask.
- **A person to camera** (the style of a creator's own video): a presenter, the founder or a customer talking straight to us; the hook in their mouth; the middle in their own spoken words, drawn from the brief's angle and proof, never in brand language ("revolutionary formula" in a person's mouth reads as an ad and is skipped); the ask in their words.
- **A story** (a brand film): the three moves of [story-beats](../story-beats/SKILL.md) § 5, expectation, break and redefinition, with the proposition carried by the redefinition and the product arriving at the break or after it, never pitched inside the story; the ask and the end card after the last image. The hook still lands within `pacing.hook_seconds`.
- **One image or moment**: one situation and its twist, the product the twist or its answer, for spots of 15 seconds and under.

**The middle by length.** Of 15 seconds: hook, one beat of the body, the ask. Of 30: the full shape, one proof. Of 60: room for the problem to cost something and for the proof to be shown, not said; still one proposition. A story longer than `pacing.mid_hook_after` (micro-drama: 2:30) has a midpoint that raises the price; a spot rarely gets there.

**Stop.** Show the shape: each beat, its share and what happens, one line each, with the hook direction it starts from. Wait for the creator's yes.

## 2. The hook

The opening is written in its three layers, each carrying something the others don't: what is **said** (the first words), what is **seen** (the first frame and what moves in it) and what is **written** on screen. Within `pacing.hook_seconds` (micro-drama: 3 s) the viewer knows this is for them and what is in it for them.

- **It works with the sound off** when the brief says the spot plays muted: the picture and the text carry the promise alone, the words add to it.
- **It opens on something moving**: a face, a hand, the product doing its thing, the moment of the problem. A still frame or a logo card first loses the viewer, unless the brief puts the logo first.
- **It is this product's**: if a competitor could say the same first line word for word, rewrite it with the brief's own audience, problem or proof.
- **It stops the right viewer**: the brief's audience recognises themselves; attention bought from people the spot is not for is wasted.
- **The body pays its promise.** The first line after the hook carries the hook's premise on; the body delivers what the opening promised and the product delivers it. A hook that promises one thing and a body that sells another loses everyone it stopped.

## 3. The body, the ask and the end card

- **One proposition.** Every line serves the brief's one thing; a second message is a second spot.
- **The proof** is shown where it can be (the demonstration, the result on screen, the customer's words as the brief has them), said where it can't.
- **The ask**: one call to action, the brief's, said and shown, in its beat (in a 30-second spot, the last few seconds before the end card). No second ask; a deadline only when the brief's is true.
- **The end card**: the mandatory elements the brief places at the end (the logo, the packshot, the slogan, the web address, the legal line) on screen together long enough to read: at least the text's characters at the Story's `pacing.chars_per_second`, and never less than the packshot needs to be seen. A mandatory element placed elsewhere (a disclosure early, the product's name said by a beat) goes where the brief says.
- **Disclosures** the brief names are lines of the spot, plain and early where the brief says so, spoken or on screen; never in small print that can't be read in its time.
- **The never list** of the brief holds in every line, picture and text.
- **Rhythm**: something visible changes every `pacing.change_seconds` (micro-drama: 15–30 s; a spot is far faster); no stretch of speech longer than `pacing.speech_seconds` (micro-drama: 15 s) without a picture that plays alone; on-screen text short enough to read in the time it holds.

**The product** is a prop of the Story (the brief step proposed it): name it by its subject id, and show it as the brief wants it (the label to camera, the colours, where the logo sits). The packshot is a scene line of its own.

## 4. Write the spot

The spot is the Story's one Episode, under `## Episode 1: title`, with its `>` synopsis (whom the spot finds, the turn, what it leaves them with: 2–3 sentences) and a `Hook:` line (what is seen and said in the first `pacing.hook_seconds`); no `Cliff:` (story-rules § 4). Then its scenes, each opened by a heading line for Claude to cut from (`#### Scene 2 · kitchen-morning`, the place by its subject or Variant id), in the shape of [episode-scripts](../episode-scripts/SKILL.md) § 6:

```
#### Scene 1 · kitchen-morning
Mira lifts her cup: the coffee is cold, the cup still full. The laptop clock reads 11:40.
On screen: "Third cold coffee today?"
Mira (to herself, flat): "Again."
#### Scene 2 · kitchen-morning
The thermo-cup on the desk; she drinks, and steam rises from it at 15:10.
Voice-over (voice): "Still hot at three. Six hours, every cup."
On screen: "Hot for 6 hours"
```

- Action in the present tense, a new paragraph for each change; lines as `Speaker (delivery): "line"`; `On screen: "…"` for every text the picture must show; `Sound: …` only for a sound the spot needs (a click, a pour).
- **A voice-over** is a character of the Story, as a narrator is: id `voice-over` (or the brand's own speaker), `role` `support`, `voice` from the brief's tone, `notes` "heard, never seen"; proposed when new, landing on the creator's yes. Their lines are `Voice-over (voice): "…"`.
- **The length**: estimate the spot as its speech's characters at `pacing.chars_per_second`, plus its action paragraphs at `pacing.action_seconds`, plus the end card, and say it against the episode length as an estimate. A spot's length is a slot: over it, cut (a beat, a line, a second proof), never speed up the speech; under it, give the picture room, never add a message.

**The cut.** Claude cuts the scenes into plans by the director's guide, with lengths from `pacing`; the hook is the first plan or two and ends by `pacing.hook_seconds`; the end card is a plan of its own. Then land the episode with `script set <p> --episode 1 --base <revision read>`, or as one Story change with a new voice-over or presenter and the shape (`story apply <p> --file change.json --base <revision read>`). The scene drafts stay in the workspace.

**Read it once more before landing**: with the sound off (does the promise and the ask come through?), with the eyes closed (do the words stand without pointing at the picture?), and against the brief's mandatory list and claims. What fails is fixed now; the review step (`brief-check`) reads it again as findings.

Done when the spot is written and cut at its length, every line traces to the brief, and the end card holds what the brief says.

## What it fills

The script: the one Episode's `## Episode 1` with its `>` synopsis and `Hook:` line (no `Cliff:`), its scenes with action, lines, `On screen:` and `Sound:`, for Claude to cut into plans; a voice-over or presenter as a character (`role`, `voice`, `aliases`, `notes`), on the creator's yes when new; Story settings `beats`, on the creator's yes, when the concept needs another shape than the template's; the Episode's `extras[spot-script]` (the shape, each beat's line and share, the hook used with its trigger and three layers). No findings: the review step writes them. Nothing about a paywall.

---

Written for reminiscor-director-contrib under Apache-2.0; method after mbfinotti/advertising-skills' `ugc-ad-scripts` and `ad-hook-analyzer`, written anew in our own words.
