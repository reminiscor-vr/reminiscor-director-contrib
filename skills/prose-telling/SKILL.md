---
name: prose-telling
description: Tell a Story as prose, to be read like a novella and not watched - a chapter per Episode (a story told in one piece is one chapter), written in the Story's language from its characters, places, beats, script and facts, with the telling (point of view, tense, voice, length) agreed first, each chapter outlined, drafted, checked against the Story and line-edited, and the chapters exported as one Markdown file on the creator's word. Use when the creator wants the story as a text, a novella, a short story or chapters, whether or not it is ever filmed, or wants a chapter checked, revised or exported.
---

# prose-telling

Method after [danjdewhurst/story-skills](https://github.com/danjdewhurst/story-skills)@`66f5eabdbb39ba2864d9d7a42e21d91a6289b756` (MIT), its skills `chapter-writing`, `scene-craft`, `voice-style`, `line-editing` and `revision-continuity` with their references, adapted with their text kept where it serves; the immersion moves of § 4 (psychic distance as a rhythm, free indirect speech, interiority as what prose has and the screen hasn't) after [haowjy/creative-writing-skills](https://github.com/haowjy/creative-writing-skills)@`d9fbc565c208a4c0cef37bc022a466d8c1ae8689` (Apache-2.0), `prose-writing`, method only, in our own words. Their notices are in [NOTICE.md](NOTICE.md).

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

Another telling of the same Story: the text a reader reads, not the film a viewer watches. The Story stays the source of everything that happens; the prose adds what only prose has (a mind from inside, what a moment smells and weighs like, time slowed or skipped by a sentence) and nothing the creator didn't agree to. Each chapter lands on its Episode as `extras["prose-telling"]`, so `story undo` brings the previous chapter back, and nothing that makes video reads it. The script, the plans and the takes are never touched.

## 1. What it starts from

Read the Story before every step (story-rules § 2):

- `story show <p>`: the language (prose is written in it), the market, the format and unit (`extras["story-skills"]`), the logline, the beat sheet `beats`, the final image and throughline (`extras["story-beats"]`), the script's version ("script vN", or "no script yet"), the characters with `role`, `voice`, `aliases` and `notes`, places, props and their Variants, the `facts` (an "Adaptation" part left by `source-intake`, a "Sources" part), and `extras["prose-telling"]` from an earlier run: the telling agreed.
- `script show <p> --episode N` for each Episode a chapter is written for: its section of the script only (synopsis, `Hook:` and `Cliff:`, scenes and plans where they exist).
- `episode show <p> N` for the same Episode: its `handoff` and `viewer`, its `extras["story-beats"]` (the beats, the Story Spine), and its `extras["prose-telling"]` (the chapter written before). The chapter is read here and only here: `script show` gives the script's text, never an Episode's extras.
- `story findings <p>`: earlier `prose-telling.*` findings and those the creator marked intended.
- The source text, when the Story is an adaptation: the text the creator gave (`source-intake` named it in `facts`, part "Adaptation"; its digest is in `story workspace <p> --skill source-intake`). Read it for what happened and how people speak, never as a style to copy unless the creator asks.

**What it works from.** Where an Episode has scenes, the chapter tells those scenes. Where it has only beats (a Story that is never filmed: idea or adaptation, bible, structure, then prose), the chapter is drawn from the beats, the synopsis and the bible, and the outline (§ 3) carries more weight. Say which in a line.

**The format.** Any format can be told as prose. A serial's Episode is a chapter, and its cliff is the chapter's last beat. One story or one moment is one chapter (Episode 1), unless the creator wants it in several parts: then they are parts inside the one chapter, set off by `---`. A spot is written to a brief and to be watched: say so in a line and ask before going on. A story told by a narrator (`narration-script`) has its narrator already; ask whether that voice tells the prose too.

**Where a chapter lands.** On its Episode's `extras["prose-telling"]`. An Episode exists in the Story once its `## Episode N` heading is in the script; a Story with beats and no script section has no Episode yet, and `story apply` can't give extras to one. Then the chapters land in the Story settings' `extras["prose-telling"].chapters`, by the Episode's number (§ 7). Don't write an Episode heading into the script only to hold prose.

## 2. Agree the telling

Before the first chapter, settle with the creator how the story is told, and keep it in the Story settings' `extras["prose-telling"]`. Coming back, read it there; change it only on the creator's word.

- **Point of view.** First person (whose), close third on one character, third that moves between characters (only across a break, `---`), or an omniscient voice. Propose the one the story's knowledge needs: whoever must not know the twist until the end can't narrate it in the first person without cheating.
- **Tense.** Past, or present.
- **Distance and voice.** How close the narration sits to the mind it follows, its register, sentence and paragraph patterns, what it never does. Record only what the creator's samples or approved text establish: quote the exact form, never infer what a word means or widen an unexplained term, and ask about inconsistent usage. With no sample from the creator, write one paragraph of the opening in two or three ways and let them choose. Show the voice for approval before any further draft.
- **Length per chapter**, in words (**rough**): from the story's weight, not a target to pad to. A social short of sixty seconds holds one situation and one turn: a short story of a few thousand words, not a novella. Propose it; the creator sets it.
- **Dialogue and punctuation** in the Story's language (§ 6, "Dialogue and punctuation by language"): quotes or dashes, how a tag is set off. Agree gaps with the creator and keep one tagged example in the telling.
- **What the prose may invent.** A film shows; prose also says what a person thinks, remembers and senses, and that is invention the Story doesn't hold. List with the creator what is allowed: the POV character's inner life, sensory detail of places the bible names, unnamed passers-by, small actions between lines. Anything else (a new named person, a past event, a reason someone did what they did, a rule of the world) is the Story's to hold first: propose it as a change to the Story (a character, a fact) and write it into prose only once it has landed.

Stop here for the creator's yes. In auto mode, take the proposal as agreed and say so (story-rules § 7).

## 3. Outline each chapter

Outline purpose, POV, location, plot and structural beats, setups, state changes, outcomes (yes/no/yes-but/no-and) and hook. Draw it from the Episode: its synopsis, scenes or beats, its `Hook:` and `Cliff:`, its `handoff` (what must hold at the chapter's end) and `viewer` (what the reader may know by then), and the threads it plants or pays. The chapter's endpoint is the Episode's endpoint.

- **Start and end.** Each chapter's first beat connects to the last unresolved question of the one before, or raises another; the last chapter's last image is the Story's final image when the structure step designed one.
- **Scenes.** One card per scene: start state (situation, emotion and open question, one line each), change (fact, relationship, knowledge or emotion; cut or combine static scenes), end state and new question, and its type (goal/conflict/outcome, or reaction/dilemma/decision). Each end must cause the next start. Mark where reader and POV knowledge differ.
- **What the reader learns.** Reveal only reader-knowledge. POV may act on hidden character-knowledge without disclosure. Protect later reveals: a chapter answers only the questions its Episode answers.
- **Inventions.** List the people, relationships, objects, events and times the chapter uses from the Story separately from the inventions the telling allows (§ 2), so the draft can be checked against both lists.

Show the outline in the chat, short, and keep it in the workspace. Get outline approval before prose.

## 4. Draft the chapter

Draft only from the Story as read and the agreed outline. Respect story time. Use the Story's own words for places and objects on first mention, including materials and qualifiers. Preserve names, terms, defining details, dates and quantities exactly. Verify every state change. Style samples guide wording only. Permission to invent a payoff covers only that payoff. Stay within the requested moment and scale.

**Chapter prose.** Check prior ending, injuries, emotions, knowledge, travel, time, season and beats against the Story. Match genre and tone.

- Open with who, where, when and tension, mystery or voice. Subvert weather or wake-up clichés if used.
- Filter first person through the narrator's voice, knowledge and bias, limited third through one character's perceptions. Keep omniscient voice consistent across minds. Change POV only across `---`.
- Give even quiet scenes a goal, resistance and change. Choose two or three senses that suit place and mood. Show emotion through action and speech ("Her grip tightened.").
- Let dialogue reveal character or move plot. Match speech profiles. Avoid disguised exposition. Break speeches with action. Prefer sparse neutral tags (English "said"). Use the agreed telling for tags and punctuation.
- Vary rhythm. Short sentences and paragraphs accelerate action, longer ones slow reflection. Give important moments more space.
- End on change, revelation or tension. Try a cliffhanger for action or quiet resonance for character. Leave reason to read on.

**For a bounded scene:**

- Start at the requested action. Show the immediate consequence. Verify the last line matches the requested endpoint.
- Add texture through present action and sensory detail. Dramatize a past summary only on request. Elsewhere retain only stated facts. Omit backstory, new conversations, intervals, habits and causes unless stated.
- Verify who did what, where and when. Ownership proves neither action nor motive. Never narrow the possibilities with invented clues. Cut plausible but unsupported lore.

**From the screen to the page.** A script is written to be shot; a chapter to be read. Tell the scenes, never transcribe them:

- Plan headings, plan numbers, lengths, `With:` and `Cue:` lines don't reach the page. A plan's place and time are where the reader stands; a run of plans in one place is one passage.
- A spoken line `Speaker (delivery): "line"` becomes dialogue in the language's convention; its delivery mark becomes a beat or the way the line is heard, rarely a tag. Keep the line's words: they are the character's.
- `On screen: "…"` is something the POV character reads (a message, a sign); `Sound:` is something heard, when the POV would hear it.
- The `Hook:` is what the reader meets first; the `Cliff:` is where the chapter stops.
- What the camera only showed (a look, a pause) the prose may open from inside the POV, within what the telling allows. What the POV can't see, the chapter doesn't have; cut to another scene or leave it out.
- A sixty-second film is a few minutes of story; the chapter may slow it (one moment over a page) but not add events. Length comes from the inside of the moment, never from new plot.

**Psychic distance.** Plan one distance per scene. Move closer for action or revelations, farther for transitions and establishing shots. Change at scene breaks.

| Distance | Example |
|---|---|
| distant observer | The woman at the bar had been waiting an hour. |
| close, mild interiority | Sera had been waiting an hour, and the bartender still hadn't looked her way. |
| close, character voice | Sera checked the clock again. Still no bartender. An hour, gone. |
| deep, direct perception | The clock hadn't moved. Of course it hadn't moved. She'd counted the bottles twice. |

Default machine prose sits at one middle distance all the way through, near enough to sound personal and far enough to risk nothing. Don't settle there: the change of distance is what gives a chapter its emotional shape, so go right inside at the peak and pull out to cross time. In close third, let the narration take on the character's own words and judgments instead of reporting them ("she thought that…"): the sentence itself is hers. Interiority is what prose has that a film hasn't: a thought, an association, a memory caught by something seen. It shrinks to fragments in a fast scene and opens out in a slow one. Name a feeling and it is a label; show what the person does about it and the reader feels it.

- Ask who perceived each detail. Choose by job, history, fears and current emotion. A soldier scans exits, a botanist notices rot on roses.
- Exclude unseen, remote and future events. Cut to another scene if necessary. Plant hints in the perceived world.
- Replace mediated perception directly ("she saw the door open" → "the door swung open"). Replace thought tags with direct thought ("The clock hadn't moved. Liar.").

**Openings and introductions.** Enter as late as readers can still care about someone with a problem, and cut before the aftermath settles. Arrive mid-argument, leave mid-escape. On the first page of every chapter check, in priority order: a voice distinct to this POV; a want concrete enough to pursue now; instability (a decision pending, threat present or change imminent). Orient who, where and when by page end. Defer landscape, history and systems until they matter to someone. Show significant characters doing something characteristic under pressure. Name them within their first paragraph. Give one or two physical details through action or reactions, the ones the Story gives them. Make entrances change information, tension or decisions. Otherwise start with the character already present.

**Dialogue and subtext.** Before drafting, know for each participant what they say they want and what they want underneath, and what forces evasion (fear, pride, leverage, ignorance). Give at least one speaker a goal the other resists. Each turn probes, deflects, trades information for advantage or feigns concession. Replace exchanges that only deliver facts. Aim for at most three spoken lines between actions, sensory details or meaningful silences. Let beats carry subtext ("I'm fine" with arms crossed). In arguments interrupt, complete sentences wrongly or answer the perceived accusation. Each character's lines follow their `voice`: strip names and tags, and a reader who knows the cast should tell most lines apart.

**Exposition.** Test each passage before drafting. If the action still makes sense without it, cut or defer it. Require a reason for the POV character to encounter the fact now. Reader curiosity alone won't do. Delay: give the smallest useful piece as late as possible. Conflict: let characters with different stakes dispute the facts. Document: when facts must arrive together, use a short in-world letter, message or note that someone delivers, discovers or hides for a scene reason.

**Scene and sequel.** A scene pursues a goal through conflict to an outcome; a sequel processes the outcome and sets the next goal. Use a sequel after setbacks, revelations, before costly decisions or between action beats; skip it after a clean win with an obvious next step. Reaction: one specific involuntary physical detail before thought. Dilemma: one explicit question with two costly alternatives. Decision: the character's own commitment, its price and the next goal. Let the attempt cause the setback; coincidence can complicate but never rescue. Sequels and reactions are where prose earns its length over the film: the outline (§ 3) says where they go, and they invent no event.

**Flashbacks and time skips.** Use a present sensory trigger the POV actually perceives. Break with `---` or a sharp paragraph transition. Enter mid-action without "she remembered". Echo the trigger on return with new meaning. Never open a chapter with a flashback. A flashback shows only what the Story holds about the past. Bridge a time skip with one decisive detail ("By spring, the orchard was a field of stumps.").

## 5. Self-check against the Story

Before the line edit, read the draft against the Story you read in § 1 (read it again if the creator may have changed it). Check every sentence against both lists of § 3. Cut unsupported facts and implications, especially new clues, history, technical claims and elapsed time.

1. Read the actual chapter text. Identify who appears, who learns what, and changes to bodies, relationships, possessions, place, dates and rules. Include losses and reversals. Note a short quote for each relevant fact. Distinguish a narrator's assertion from hearsay or a character's lie.
2. Compare with the characters (`notes`, `aliases`, their looks and Variants), places and props, `facts`, the Episode's script or beats, and the chapters before it. Check when each fact takes effect. Separate reader knowledge from character knowledge.
3. Check relevant passages in both directions. If a hand was lost, check earlier injuries and later actions that require both hands. If a reveal moved, check who acts on it before the new scene.
4. **The handoff holds.** Who knows what, who holds what, looks, relations and open debts at the chapter's end are what the Episode's `handoff` says; what the reader knows is what its `viewer` says. A chapter that ends elsewhere breaks the next one.
5. **Names.** Every name in the prose is a character, place or prop of the Story, matched by its name and `aliases`. A name that matches none is a proposed new subject or alias (story-rules § 3), never written in quietly.
6. **The telling holds.** POV, tense and distance as agreed; nothing invented beyond what the telling allows.

Fix what the draft got wrong before going on. What only the Story can settle (two facts in the Story that disagree, a handoff the scenes don't reach) is a query for the creator or a finding (§ 8): quote both sides, explain the conflict and propose the smallest repair. Never change the Story to match the prose without the creator's word.

## 6. Line edit

Match the Story's language, POV, tense, quirks and the agreed telling. Quote exactly. Explain in the creator's language. Preserve format, length, names, terms, time, facts and endpoint. Ask if unsure. No invention. Work paragraph by paragraph at the agreed weight (light, medium, heavy; light by default). Voice overrides suggestions. Light edits trim clutter and repetition only. Keep deliberate richness.

**Clarity.** Find subject and verb. "The bell woke her" unless delay matters. Attach modifiers to the right actor. Resolve each pronoun to one person or thing. Repeat names where needed. Preserve sequence and cause before effect. "The door slammed. She flinched."

**Precision.** Prefer precise nouns and verbs when supported. Never turn a bird into a gull without evidence. Check near misses (*enormity* for size), era, register and world. Draw metaphors from the POV character's experience. Cut mixed figures and explanations of what the prose already shows.

**Economy.** Cut redundant gestures (*nodded her head*), stage directions between important lines, stacked hedges and emotions named after the action shows them. Cut *began to* and *started to* unless the incomplete action matters. Keep meaningful uncertainty and characteristic speech.

**Rhythm.** Use short sentences for impact, long for flow or overwhelm. End paragraphs on the turn or image. Uniform rhythm is a common marker of machine-drafted or fatigued prose. Break a run of similar sentences with a fragment or a long cumulative sentence where the moment calls for it.

**POV and distance.** Remove filters (*saw*, *heard*, *felt*) unless perception matters. Keep one when the act of perceiving is the point (*She heard nothing — and that was wrong*). Match POV and tense. Keep other minds external in limited POV. Check what the narrator could know or notice.

**Voice.** Match the telling's distance, register, rhythm and exclusions. Keep dialect, fragments, run-ons and unusual syntax. Replace stock phrases with specific perceptions grounded in the passage. Dialogue is exempt from grammar fixes that would change the voice; only fix errors the character would not make.

**Character-voice differentiation.** For interchangeable dialogue pick one or two differences per speaker from their `voice` and `notes`: sentence length, fragments, contractions, formality; trade, region, era and education in words and metaphors; questions, directness, evasions and avoided topics. Cover the tags. Can the creator identify each main speaker?

**What to look for, and when to keep it.** Read for the effect in the Story's language, never for literal translations of English word lists:

- Verbs of perceiving distance the reader from the POV character: *She saw the door open* becomes *The door opened*.
- Adverbs often prop up a weak verb: *walked slowly* becomes *trudged*. Keep adverbs that change meaning rather than intensify it.
- Fancy dialogue tags tell the reader how to hear a line the dialogue should carry. Use the plain tag or an action beat.
- Echoes are fine when the repetition is deliberate (anaphora, a motif). Otherwise vary or cut.
- Repeated phrases show a writer's tics across the chapters (*let out a breath*, *the edge of the*).
- Similar names cost readers attention: a pair of characters whose names look alike is a note for the creator, never a rename by the skill.

**Read for sound.** The ear catches what the eye skips: stumbles, accidental rhymes, a sentence too long to say in one breath, three paragraphs with the same rhythm, dialogue no one would speak. Read each sentence for breath length, stress pattern, and repeated sounds; this is weaker than listening, so offer the creator to read the key passages aloud themselves.

| Symptom | Likely cause | Fix |
|---|---|---|
| Stumble or re-read | Garden-path syntax, ambiguous modifier | Reorder so the subject and verb come early |
| Run out of breath | Sentence too long for its content | Split at the turn, or make the length earn itself |
| Sing-song | Same length and stress, sentence after sentence | Vary by intent: a fragment, a long cumulative line |
| Unintended rhyme or jingle | Sound echoes (*the light was bright tonight*) | Swap one word |
| Tongue-twister | Clustered sibilants or plosives | Rephrase, unless the tongue-twist is the effect |
| Dialogue sounds written | Complete, grammatical, speech with no interruption | Contractions, fragments, interruption, subtext |
| Same voice for everyone | Undifferentiated dialogue | The differentiation levers above |
| Drag | Scene summary or exposition between beats | Back to § 4: cut, delay, or dramatize |

**Consistency.** Character, place and term names match the Story's subjects and their `aliases`, including capitalisation. Numbers spelled out or as numerals by one rule; times and dates in one style. One rule for italics (thoughts, foreign words, emphasis). Physical details (eye colour, scars, ages, heights) match the characters' `notes` and Variants (a mismatch is a § 5 problem, not a line edit). Typos introduced by editing: doubled words, missing words, half-deleted sentences, a sentence edited in two tenses.

**Dialogue and punctuation by language.** Use the Story's language. These defaults vary by region and publisher; the creator's choice, kept in the telling, governs.

| Language | Quotes (outer, inner) | Dialogue | Spacing and other marks |
|----------|----------------------|----------|-------------------------|
| English (US) | “…”, ‘…’ | Quote marks; comma or full stop inside the closing quote | No space before punctuation |
| English (UK) | Often ‘…’, “…” (many publishers use US order) | Quote marks; punctuation inside or outside by sense, per house style | No space before punctuation |
| French | « … », “…” | Guillemets, often with an em dash (—) marking a change of speaker inside them; some books use dashes only | A no-break space inside guillemets and before `: ; ! ?` (often a narrow no-break space, U+202F, before `; ! ?`). Quebec usage often drops the space before `; ! ?` |
| Spanish | «…», “…”, then ‘…’ | An em dash (raya) opens each line and sets off the tag: `—Ya voy —dijo ella—. Espera.` | No spaces inside guillemets; `¿` and `¡` open questions and exclamations; the full stop goes after a closing dash or quote |
| Portuguese | Brazil “…”; Portugal «…» | An em dash (travessão) opens each line and sets off the tag | No space before punctuation |
| Italian | «…» or “…” | Guillemets (caporali) or an em dash, by publisher | No spaces inside guillemets or before punctuation |
| German | „…“ and ‚…‘, or »…« and ›…‹ in many books | Quote marks; a comma follows the closing quote before the tag: `„Komm“, sagte sie.` | No space before punctuation |
| Swiss German | «…», ‹…› | Quote marks | No spaces inside the guillemets |
| Polish | „…”, «…» | Usually a dash opening each line in fiction | No space before punctuation |
| Russian | «…», „…“ | An em dash opens each line and sets off the tag | No space before punctuation |
| Czech | „…“, ‚…‘ | Quote marks | No space before punctuation |
| Swedish | ”…”, ’…’ (both marks the same shape) | Quote marks or a dialogue dash, by publisher | No space before punctuation |
| Greek | «…», “…” | Guillemets or a dash | `;` is the question mark; the raised dot `·` is the semicolon |
| Japanese | 「…」, 『…』 | Each spoken line in 「」, usually its own paragraph | Full-width `、` and `。`; no spaces between words; modern fiction usually drops `。` before a closing `」`; `……` and `――` are doubled |
| Chinese (Simplified) | “…”, ‘…’ (full width) | Quote marks | Full-width `，。！？：；`; `……` (six dots) and `——` are doubled; `《》` marks titles |
| Chinese (Traditional) | 「…」, 『…』 | Corner brackets | Full-width punctuation as above |
| Korean | “…”, ‘…’ | Quote marks | Spaces between words |
| Arabic | « » or “ ”, by publisher | Quote marks or a dash, by publisher | Right to left; `،` comma, `؛` semicolon, `؟` question mark |
| Hebrew | Varies by publisher | Varies by publisher | Right to left |
| Hindi | “…”, ‘…’ | Quote marks | `।` (danda) ends a sentence |
| Thai | “…” | Quote marks | No spaces between words; a space separates phrases and sentences |

A language not in the table: ask the creator for two or three published books whose conventions they want to follow, and keep what they choose in the telling. Beyond punctuation: capitalization of titles, days and months, number separators, and forms of address between speakers (*tu/vous*, *ты/вы*, *du/Sie*, honorifics) follow the language; a shift in address is a relationship beat, check it.

**Showing the edits.** On a chapter just drafted, apply the line edit yourself and say what kind of changes you made. On a chapter the creator wrote or already approved, propose: the creator must be able to accept or reject each change in seconds. Every proposed edit shows where it is, what it was, what it becomes, and why.

```markdown
**ch 3, ¶12** · clarity
> Before: It was the sound of the bell that she heard first, ringing out over the water.
> After: The bell rang out over the water.
Why: moves the subject forward and cuts the filter verb *heard*.
```

- **Category:** one of `clarity`, `precision`, `economy`, `rhythm`, `pov`, `voice`, `dialogue`, `grammar`, `punctuation`, `consistency`, `typo`.
- **Before/After:** the smallest span that shows the change in context, usually one sentence. For a cut, After is `(cut)`.
- **Why:** one line naming the effect. Never "sounds better" or "flows better": say what is clearer, cut, or restored.
- Present edits in paragraph order, about 20 at a time, the main patterns first in a short summary; the creator replies with the numbers to accept, reject or discuss. When the fix depends on the creator's intent, ask rather than edit (a query). Note rejected edits whose reason is a rule (a deliberate fragment, a character's grammar) in the workspace, so the same edit is not proposed again.

## 7. Land the chapter

A chapter lands whole, on its Episode, as one Story revision:

```json
{"episodes": [{"n": 1, "extras": {"prose-telling": {
  "title": "…",
  "text": "…the chapter, Markdown paragraphs, `---` between parts…",
  "words": 2140,
  "script_v": 7
}}}]}
```

`story apply <p> --file change.json --base <revision read>`. `title` is the chapter's title (the Episode's title, unless the telling gives chapters their own); `text` is the chapter's prose, without its title; `words` its count of words (**rough**: whitespace-separated); `script_v` the script version it was written from ("script vN" in `story show`), or `null` when the Story had no script. An Episode's extras merge by skill, so the entry replaces the chapter there before; `story undo` brings that one back.

- The telling (§ 2) lands in the same change, as the Story settings' `extras["prose-telling"]` (`"extras": {"prose-telling": {…}}` beside `"episodes"`). The settings' entry is written whole: repeat what it holds.
- **No Episode yet** (§ 1): the chapter goes into the settings' entry as `chapters`, keyed by the Episode's number (`"chapters": {"1": {"title": …, "text": …, "words": …, "script_v": null}}`), beside the telling, every chapter already there repeated. Say so in a line. When the script later gets that Episode, move the chapter onto it in one change (onto the Episode, out of `chapters`) on the creator's word.
- "Show me first" is `--dry-run`. Landing needs no yes otherwise (story-rules § 4).
- When the script changes after a chapter was written (its `script_v` is older than the script now), say so when the creator next asks about that chapter, and offer to retell what changed; don't rewrite it unasked.

One chapter per answer: draft, check, edit and land one chapter, then stop for the creator before the next (story-rules § 7).

## 8. Review only

When the creator asks to check prose already written ("does chapter 2 hold?"), read the chapters and the Story as in § 1 and run § 5 and § 6 as a report: findings, not edits. Each finding has `check` `prose-telling.<kind>`, its `severity`, its `evidence` (a short quote from the chapter, and from the Story for a contradiction), the Episode as its target (`episode:N`), and the smallest fix in its text.

| Kind | What fails | Severity |
|---|---|---|
| `prose-telling.fact` | the chapter contradicts the Story: a name, a look, a date, who did what | error |
| `prose-telling.knowledge` | a character knows or acts on what they can't know yet; the reader is told a reveal before its Episode | error |
| `prose-telling.handoff` | the chapter ends somewhere its Episode's `handoff` or `viewer` doesn't | error |
| `prose-telling.invented` | a named person, an event, a cause or a rule of the world the Story doesn't hold and the telling didn't allow | warning |
| `prose-telling.name` | a name in the prose matches no subject or alias | warning |
| `prose-telling.pov` | the POV slips: another mind inside a limited POV, a tense shift, a change of POV without a break | warning |
| `prose-telling.voice` | a character's lines against their `voice`; speakers who can't be told apart | warning |
| `prose-telling.stale` | the script changed after the chapter (`script_v` older than the script) | note |
| `prose-telling.line` | a passage the line edit would change: filters, rhythm, echoes, stock phrases | note |

A new review of a chapter replaces this check's earlier findings on that Episode; one the creator marked intended stays. The verdict for the whole run is said in the chat and kept in the workspace.

## 9. Export

On the creator's word, and only then, join the chapters into one Markdown file in the folder they name:

```markdown
# <the Story's title>

## <chapter 1's title>

<chapter 1's text>

## <chapter 2's title>

…
```

That is the default. When the creator asks for the book as one continuous text, without chapter division, leave out the chapters' `## <title>` headings and put a scene break between chapters instead:

```markdown
# <the Story's title>

<chapter 1's text>

---

<chapter 2's text>

…
```

Without that word, export with the headings.

Read every chapter from the Story right before export (`episode show <p> N` for each Episode, its `extras["prose-telling"]`, in Episode order, then any in the settings' `chapters`), never from the workspace or from memory. Name a missing chapter in a line, and leave a gap rather than write it then. The file is a copy: the Story stays the source, and a later change to a chapter is made in the Story and exported again. Write only that one file, and say its path.

To read and edit the chapters in a document, kept in step with the Story: `reminiscor-director plugin guide prose`.

## What it fills

The Story settings' `extras["prose-telling"]` (the telling: POV, tense, distance and voice with an approved sample, length per chapter, dialogue punctuation with a tagged example, what the prose may invent; and `chapters`, by Episode number, only while an Episode has no record); each Episode's `extras["prose-telling"]` (`title`, `text`, `words`, `script_v`); findings `prose-telling.*` in review-only runs; new subjects or aliases and facts only as proposals landed on the creator's word; and, on the creator's word, one exported `.md` file outside the Story. The script, plans and takes are never touched.

---

Written for reminiscor-director-contrib under Apache-2.0; method after danjdewhurst/story-skills (`chapter-writing`, `scene-craft`, `voice-style`, `line-editing`, `revision-continuity`), adapted, its text kept under MIT where it serves (© 2026 Daniel Dewhurst); the immersion moves after haowjy/creative-writing-skills' `prose-writing` (Apache-2.0), method only, written anew in our own words.
