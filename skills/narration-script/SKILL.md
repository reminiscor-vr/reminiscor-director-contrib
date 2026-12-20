---
name: narration-script
description: Write a story told by a voice over pictures (a children's tale, a fable, an explainer, a history or documentary short, a "faceless" channel's video) - the narrator's words beside what the viewer discovers, line by line, the voice never repeating the picture, a reveal timed to its word, the read paced by the Story's pacing, and for non-fiction every claim tied to a source the creator gave, with fact kept apart from what the picture stages. Use for the episodes step of a narrated story, after its structure is laid out, or when the creator wants narration written, tightened or checked.
---

# narration-script

Method after [byteplus-sa/seed-cinema-studio](https://github.com/byteplus-sa/seed-cinema-studio)@`bf97eada55080f2ba9cc5569be834e399bf3f4fc` (MIT), its `illustrated-story-short` skill and `references/historical-reconstruction.md` (what the narrator says beside what the viewer discovers, the cue word a reveal lands on, timing provisional until the read is recorded, every claim tied to a source passage, fact kept apart from staging); the explainer's opening, open loops and returns to the point after [AgriciDaniel/claude-youtube](https://github.com/AgriciDaniel/claude-youtube)@`6b4b9d94c3b2c0f07058610a7d241fb2cea53c1e` (MIT), `references/retention-scripting-guide.md`. Both written anew in our own words; their notices are in [NOTICE.md](NOTICE.md).

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

In a narrated story the narrator's words carry the story and the pictures open up what the words name. Neither is an illustration of the other: the voice says what a picture can't (time, a cause, a thought, a number, what it means, what is coming), and the picture shows what words can't (how it looks, a reaction, the scale, the detail that makes it true). This skill writes the narrator's lines beside what the viewer sees, scene by scene, for Claude to cut into plans. It writes no art directions, prompts, voice settings or edit cues: pictures and sound follow the director's guides.

## 0. The Story first

Read `story show <p>` (the format and unit in `extras["story-skills"]`, the language, `pacing`, the beat sheet `beats`, characters with their `voice`, places, props, `facts`, threads) and `script show <p> --episode N` (the synopsis, `Hook:` where there is one), `episode show <p> N` (the Episode's `extras[story-beats]`: the beats, the final image, the Story Spine). Note the revision. Coming back, read what changed since the last landing (story-rules § 2).

**The unit** (story-rules § 1): a narrated story is mostly **one story** (a tale, an explainer of a few minutes), sometimes **one moment** (a 30-second fact or fable). A channel's run of such stories is several Episodes, each its own story: write one at a time. A serial told by a narrator takes this skill per episode, with the season's hook and cliff from its map.

**The structure** is the step before (`story-beats` lays out one story: the final image, the throughline, the beats over the length). With no beats and no synopsis, say in one line that the structure step comes first, and ask; in auto mode, take the Story Spine of the beats in a line each and go on, marked **proposed**.

## 1. The telling

Settle what is missing, all in one message; what the creator or an earlier step already said is not asked again.

- **What kind of story**: **fiction** (a tale, a fable, a made-up story), **non-fiction** (an explainer, a history, a documentary, a true story) or **a reconstruction** (a true event with invented detail: faces, words, weather). The kind decides § 4.
- **Who listens**: the audience in a few words; for children, the age (under 5, 5–8, 9–12), which sets the words, the length of a sentence and how much fear the story holds.
- **What it leaves**: one sentence. The moral of a tale, the answer of an explainer, the claim of a history. When the structure step wrote a throughline, it is this; don't write a second one.
- **The narrator**: who tells (an unseen storyteller, a character of the story telling it, a guide who talks to the viewer); where they stand (knows the ending and may hint at it, finds things out with us, was there as a witness); person and tense, kept the whole way; their voice in a line (warm and unhurried, dry, conspiratorial). The voice of a recording is the director's: this is a description, never a voice to synthesise.
- **The sources**, for non-fiction and a reconstruction: what the creator brings (a book, an article, an archive, an interview, a video with times). Never find, guess or invent one.

**The narrator is a character of the Story.** Match them to a subject by name and `aliases`; with none, propose one: id `narrator` (or the telling character's own id), `role` `support` for an unseen storyteller (their own role when they are also in the story), `voice` the line above, `notes` "heard, never seen" (or what of them we see). Their lines are `Narrator (voice): "…"`, by the name the Story gives them. They go into `With:` only where the picture shows them.

**The read.** A narrator reads slower than characters talk. Take the Story's `pacing.chars_per_second` (the language's rate for spoken lines) and propose a narration rate: about nine tenths of it for an explainer, about four fifths for a children's tale, **proposed** and **rough**; set it on the creator's yes (`story set <p> --pacing '{"chars_per_second": 13}'`). Nearly every line of a narrated story is the narrator's, so this is the rate the plans are measured by.

**Stop.** Show the kind, the listener, what it leaves, the narrator and the rate, and wait for the creator's yes or changes.

## 2. Words and picture: two jobs

For each beat, write the narrator's line and, beside it, **what the viewer discovers**, in visible terms: "daylight shows through the hole in the ticket", never "a feeling of loss". A discovery no camera can show (a thought, a mood, "the town held its breath") is not one yet: find the object, the act or the change of place that shows it, or give it to the words.

- **Never the same thing twice.** When the line says "she opened the door" over a picture of her opening the door, one of them is wasted. Words over a picture do one of three things: **add** (what it means, what we can't see, what came before, what is coming), **name after** (the picture lands first, the words give it its name a beat later), or **hold back** (the picture stands alone). Each line is one of the three.
- **Against the picture**, on purpose only: the voice says "everything was fine" over a broken plate. Irony, or a narrator who can't be trusted. Mark it in the line's delivery so nobody "fixes" it.
- **The cue word.** When a discovery must land on a word, name the word in the delivery mark: `Narrator (voice, reveal on "punched"): "The last ticket was already punched."` Put the word at the end of its sentence or before a pause, so the picture can hold on both sides of it; the word and its reveal don't appear earlier, in the narration or in an `On screen:` text.
- **A change is shown happening.** When the line says something changed (the river rose, the wall came down), the picture shows the change, not an object already in its end state, which leaves the claim invisible.
- **Room for the picture.** No stretch of narration longer than `pacing.speech_seconds` (micro-drama: 15 s) without a pause where the picture plays alone; a big reveal gets its pause. Something visible changes every `pacing.change_seconds` (micro-drama: 15–30 s), and in a narrated story usually more often: the words move on, the picture must too.
- **Voices inside the story** are few and short: the cry, the line everyone remembers, what only that person can say. The narrator doesn't say it again.

## 3. The narrator's lines

Write for the ear, in the Story's language, never through a translation.

- One thought a sentence; short sentences, varied in length; each ends on its strongest word, which is where a cue word goes.
- Spoken, not written: no brackets, no lists of adjectives, numbers as they are said ("nearly four hundred years"), no words the listener can't spell back from sound alone.
- Concrete before abstract: a thing the eye can find in the picture before the idea it stands for.
- The narrator's place holds: one who knows the ending may hint ("she didn't know it yet, but…"); one who finds out with us never does.
- **A children's tale**: the words of the age; repetition with change (the third try that works) and a refrain, by design; danger named, then held within the age, and the child safe at the end unless the creator chooses otherwise. The moral is said once at most, or only shown.
- **An explainer**: the opening in three moves, the first within `pacing.hook_seconds` (micro-drama: 3 s): something that grabs (a picture that is wrong, a claim that surprises, a question), then what the viewer will get, then why it matters to them. No greeting, no channel's name, no "today we'll talk about". A question opened is answered later, and every one is closed (an **open loop**). At each turn between parts, come back to the one point in a line, so a viewer who drifted finds it again. A pause before the key point. Each part ends on the next question, not on a summary.
- **A history or documentary**: dates and names only where the story needs them, once, said plainly; a person introduced by what they did before their title.
- **The middle**: a story longer than `pacing.mid_hook_after` (micro-drama: 2:30) raises a new question or a price at its midpoint (the structure step's), so the second half is not a list.
- **The end**: the structure step's final image, and a last line that lands what the story leaves, or no last line at all and the picture alone. Never "and that's how…" over the moral already shown.

## 4. Where each claim comes from

For **non-fiction** and **a reconstruction**. Fiction skips it, with its kind kept (§ 1); a made-up story is never told as a true one ("based on a true story" only with a source).

1. **List the claims**: every line that states a fact (a date, a number, a name, a place, a cause, a quote, who was there, what came first), and every picture that would look like one (a person shown at an event, words put in a mouth, a seat at a table).
2. **Tie each to a source the creator gave**, with where in it (a page, a chapter, a time, an archive entry), keeping the source's certainty: "probably" stays probably, and one source's account is said as theirs ("according to his diary"). Never invent a source, a quote, a number or a locator.
3. **A claim with no source** is the creator's to settle: they give one, or the line is said as what it is (a legend, a guess, one account), or it goes. Until then it is a finding (§ 6). Never quietly soften it into a vaguer claim the narration still states as fact.
4. **The order of events**: check it before a line says "after", "because", "meanwhile" or "so". Two things the sources only place in the same year are not cause and effect.
5. **Fact and staging apart.** A picture invents faces, gestures, weather, rooms, spoken words. For each scene, say what the sources establish and what the picture stages. A staged detail that would read as evidence is either kept within the record (an unnamed figure where presence is unknown, a held wide shot where the record says little) or marked as staged. A person whose looks no record gives is drawn as a reconstruction: say so in their `notes`.

The claims land in the Story's facts, part **Sources** (see the field map): each source once, with the claims it carries and the plan or scene of each; then the claims still without one, and the details that are staged. Nothing here is checked on the web: the creator's sources are the only ones.

## 5. Write the episode

Each episode under its own `## Episode N: title`, keeping the synopsis and the `Hook:` and `Cliff:` lines the format has (story-rules § 4). Then its scenes, each opened by a heading line for Claude to cut from (`#### Scene 2 · ticket-booth-dusk`, the place by its subject or Variant id), and under it, in order, the narrator's line and then what the viewer discovers, as an action line:

```
#### Scene 2 · ticket-booth-dusk
Narrator (voice): "At closing time, Mira counted the day's tickets."
Her hand stacks the stubs on the counter, one by one, until one is left.
Narrator (voice, reveal on "punched"): "The last one was already punched."
She lifts it to the window: daylight shows through a small triangular hole.
```

- Characters' lines as `Speaker (delivery): "line"`, `On screen: "…"` for text the picture must show, `Sound: …` only for a sound the story needs.
- **The opening**: the first line and the first picture land together within `pacing.hook_seconds` (micro-drama: 3 s). A tale may open on its formula ("Once upon a time…") when the first picture already holds something specific.
- **Length**: estimate it as the narration's characters at the narration rate, plus the pauses, plus the action lines at `pacing.action_seconds`, and say it as an estimate against the episode's length, never written to a word count. Far over or under: say so, and offer what to cut or open up.
- **Timing is provisional** until the narration is recorded: the plans' lengths are estimates from `pacing`. Once a recording exists, its read sets the picture, by the director's guides; say so to the creator when the plans are cut.

**The cut.** Claude cuts the scenes into plans by the director's guide: a plan for each discovery; the plan that shows a discovery begins with the line that carries its cue word; a narration line runs across two plans only when split at a pause into two lines. Then land the episode, one revision per episode: with sources, as one Story change holding the episode's `text`, the facts part **Sources** and any new character or thread (`story apply <p> --file change.json --base <revision read>`); without, `script set <p> --episode N --base <revision read>` will do. The scene drafts stay in the workspace.

## 6. Check the telling

Read the episode four ways before it lands, and again whenever the creator asks for a review of the narration:

1. **Ears only**: the narration read alone, no pictures. It runs and makes sense; where it leans on the picture ("look at this"), the picture is there to lean on.
2. **Eyes only**: the action lines alone, no sound. Each discovery is visible, something changes every `pacing.change_seconds`, and the final image says what the story leaves.
3. **Together**: no line says again what its picture shows; each cue word lands with its discovery; nothing is shown or captioned before its word; no stretch of narration runs past `pacing.speech_seconds` without a pause.
4. **The listener**: words, sentence length and fear fit the age; in an explainer every term is explained the first time it comes, and every question opened is closed.

For non-fiction and a reconstruction, also **the facts** (§ 4): each claim has its source, the order of events holds, the staging is marked.

Each failure is a finding `narration.<kind>` with its evidence (a short quote) and target (the plan, or the episode before the cut), and the smallest fix; severities in the field map. The verdict for the whole run is said in the chat and kept in the workspace. Done when the episodes asked for are written and cut, every claim is sourced or named as a finding, and each episode ends on its final image.

## What it fills

The script: each episode's scenes with the narrator's lines (cue words in their delivery marks), the action lines of what the viewer discovers, characters' lines, `On screen:` and `Sound:`, under its `## Episode N` with the synopsis and, where the format has them, `Hook:` and `Cliff:`, for Claude to cut into plans; the narrator as a character (`role`, `voice`, `aliases`, `notes`), on the creator's yes when new; people drawn as reconstructions noted in their `notes`; Story settings `pacing.chars_per_second` (the narration rate) on the creator's yes; Story settings `extras[narration-script]` (the kind, the listener, what it leaves, the narrator's place, person and tense); the Story's facts part **Sources**, for non-fiction and a reconstruction; Threads of kind `question` for an explainer's open loops, opened and closed by plan; findings `narration.*`. Nothing about a paywall.

---

Written for reminiscor-director-contrib under Apache-2.0; method after byteplus-sa/seed-cinema-studio's `illustrated-story-short` and its historical reconstruction reference, and after AgriciDaniel/claude-youtube's retention and scripting guide, each written anew in our own words.
