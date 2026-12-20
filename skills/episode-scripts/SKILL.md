---
name: episode-scripts
description: Write a Story's episodes as scenes from its episode map (a serial's season, or a story told in one episode) - each scene a job only it can do, conflict as moves with resistance, inner life shown through action and objects, lines that are moves in a game of leverage, an opening that grabs on its own and an end that lands the episode's result - ready for Claude to cut into plans. Use when the Story's episodes are mapped and the creator wants one, several or all of them written, or wants a draft of theirs tidied without losing its voice.
---

# episode-scripts

Method after [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills)@`624e9ec85be0450262d1610b43f6cf7ab4ed9337` (MIT), its writing step; its notice is in [NOTICE.md](NOTICE.md).

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

From the episode map to scenes a camera can take and actors can play. It writes **scenes**, with action and lines; Claude then cuts each scene into plans by the director's guide and the Story's `pacing`. It never changes the bible or the map: a structural problem goes back to that step.

## 0. The Story first

For each episode to write, read `story show <p>` (characters with their `voice` and `aliases`, places, props and their Variants, `pacing`, the rhythm defaults the bible step proposed and whether the creator accepted them), `script show <p> --episode N` and the episode before it (its `Cliff:`; its `handoff` from `episode show <p> N`), and the threads whose ends fall in this episode. Note the revision. Coming back, read what changed since the last landing (story-rules § 2).

## 1. Which way in

- **A mapped episode** (synopsis, hook, cliff, hand-off): write it.
- **Only a rough idea**: settle the causality with the creator in the chat first, then write.
- **A draft of the creator's**: keep their voice; change only what they asked for. Tidying the draft (or taking the de-AI out of it) must not flatten it.
- **A story told by a narrator** (a tale, an explainer, a documentary short, where the voice over the pictures carries it): that is `narration-script`'s; say so in a line and ask before going on.
- **A spot** (a commercial, a brand film, a product video, written to a brief): that is `spot-script`'s; say so in a line and ask before going on.
- **A messy draft**: keep the words as they are and fix only the shape. Show the creator what changed, the pure shape changes apart from anything that changes meaning (a speaker, the order, a fact, a cause, an attitude, the subtext). Write only after they say yes.

Ask before any turn that would rewrite the core plot. Never invent exact numbers, records, procedures or mechanisms the Story doesn't hold.

## 2. Write the episode

1. Fix the episode's core payoff, the state it opens on (the last episode's hand-off), its result, and where it stops.
2. Work out each scene's job and the change it ends on. Write the whole episode in one go when asked.
3. Read it through. Check it against what must and must not happen. Cut lines that explain background to the audience, say again what was just shown, or go in circles. Never cut the creator's own lines.

## 3. The scene

**A scene earns its place** when someone, in one time and place, does what only that scene can do: a want meets resistance; evidence is got, checked or changes hands; a relationship turns; a costly choice; a consequence blocks the way; a sight or sound the story needs. A scene of mood, ritual or aftermath needs no fight, only movement: in what is known, in a relationship, in tension, a breath, or continuity. One scene is one continuous time and place. If scenes shrink to one or two actions each, the episode is overstuffed: send it back to the map, don't patch it with transitions.

**Conflict in four parts**: the want can be acted now ("make him admit the ledger was changed"); the resistance is more than "no" (change the subject, trade, cut off a resource, attack where the proof came from, make going public cost more, bring in a third person, agree and choke the terms); the change forces a new action; arrive late, leave early.

Coincidence only adds trouble, needs setting up, and never chains. A misunderstanding needs a hard reason for silence and forces real consequences. A dilemma, only where the map makes it central: what each path keeps and loses, why both can't be had, and which visible cost the choice itself makes.

**Show, don't tell inside the action.** A turn is shown through behaviour, evidence, distance, or a voice-over that says it is one. Thoughts nobody says never ride inside action lines. Action in short paragraphs of one or two filmable acts, with verbs that move people, objects or closeness; fewer blinks and frowns. For generated video, a big clear movement over fine hand work. A reaction lands something: it confirms the hit, leaks a tell, forces a change of move, or leaves a change to carry. A voice-over never repeats what is on screen.

**Space and objects.** Who blocks the door, who can reach the object, who can read it and who only hears. An object is used when it first appears and returns sealed, broken, handed over, turned round, or failing; reuse one object rather than bring in a new one. Disputed evidence: the claim matches what it proves, and its changing state drives action. Main supporting people have plans of their own; extras stay simple. In a crowd, two sides clash first, then others join; guide the eye with a name, a turned head, a handed object. A scene without the hero stays tied to the hero's stakes.

**Pace.** Speed up by acting while talking and by turning arguments into tasks against time. Hold after a big choice, let evidence be read, let the winner swallow the cost. A countdown only when its number is on screen and can be checked, and the actions fit the time. With the rhythm defaults accepted: the hook within its seconds (else the Story's `pacing.hook_seconds`; micro-drama: 3 s), no gap between beats longer than allowed, at least one reversal against opposition (if none fits, say so; don't invent a villain), end on a peak, and from episode 2 open by replaying the last beat of the episode before. A new person gets one beat that tells who they are (a title, a task, a badge); time skipped gets one beat that bridges it (a line, a card on screen, a cut). Sound only where the story needs it: a sound from off that breaks a stalemate, a sound heard from inside someone, a sound that bridges two scenes; no mixing notes.

## 4. Open and close

**The first beat grabs on its own**: an action, something wrong, a loaded still, a text or a sound. No one recaps. Episode 1 also lands the core premise.

**The end** lands this episode's result or its open question, as the map's `Cliff:` says where the format has one (story-rules § 4). Hard costs carry over. Leave right after the attitude shows. Before stopping, check the hand-off against the map's: positions, what each knows, who holds which object, relationships, wounds and looks.

## 5. Lines

Before a clash, for each side: what I want them to do, what I'm afraid gets exposed, my leverage, what I can't say and why, my first move and my fallback, where I break. (Warm and comic scenes have other aims.)

- **A line is a move**: the same fact said as urging, distancing, probing, threat or shield. Demand, trade, bait, test, reframe, admit a small fault to hide a big one, call on a third person or a rule, stall, dodge, throw the choice back, show you'll pay, drop the intimate name, go silent.
- A blocked move must change, give way or leave; no ping-pong.
- **Subtext** only when there is a reason not to say it: the literal words, the intent, the restraint. Give the viewer a visible tell: a dodged word, a hidden object, a changed way of address, a shift when someone walks in.
- Background only as leverage. No "as you know". Don't voice what the action just showed.
- **Voice** comes from the character's `voice` and five pivots: what they watch for, what they press with, how they address people and when that shifts, how they dodge, how they explode. Swap two people's lines: if nothing changes, they lack an agenda.
- **Status** follows leverage, not volume; confirm it with an act.
- A pause between lines only for an act that moves leverage, distance, a tell or a state. Silence needs content.
- A long speech splits where the tactic changes, with a visible act; trim a speech that has no change.
- A scene in one room: objects to anchor it, and each round climbs (probe → terms → proof → counter).
- A light tone: keep the quick back-and-forth and the interruptions, the sharp put-downs; don't explain the joke.
- Write in the Story's language directly, never through a translation, with its own word order and forms of address.

## 6. The shape on the page

Each episode under its own `## Episode N: title`, keeping the synopsis, `Hook:` and `Cliff:` lines the map gave (change them only when the episode as written no longer matches, and say so). Then its scenes, each opened by a heading line for Claude to cut from:

```
#### Scene 3 · INT · kitchen-night
```

with the place by its subject or Variant id (time of day is part of the place). Under it:

- action in the present tense, concrete verbs, a new paragraph for each key act, reveal or change of position;
- lines as `Speaker (delivery): "line"`, the delivery playable with the line; `(voice)` for a voice from outside the scene (inner voice, narration), `(off)` for speech in the scene from off screen;
- `On screen: "…"` for text the camera must show, on the beat its carrier appears;
- `Sound: …` only for a sound the story needs.

Claude cuts these scenes into plans (`### 03.07 · 0:04 · kitchen-night`, `With:`) under the director's rule and the Story's `pacing`; the scene headings don't stay in the script.

## 7. Length and landing

Estimate each episode's length from `pacing` (words ÷ speech rate, plus action paragraphs × seconds each) and say it as an estimate, against the format target; never write to a word count. Far over or under: say so, and offer to move material between episodes on the map.

Claude cuts the episode's scenes into plans, then lands it with `script set <p> --episode N --base <revision read>`, one revision per episode; the scene drafts stay in the workspace. Done when the episodes asked for are written, the causality runs, it can be played, and each ends where the map planned.

## What it fills

The script: each episode's scenes with action, lines, `On screen:` and `Sound:`, under its `## Episode N` with synopsis, `Hook:` and `Cliff:`, for Claude to cut into plans; the Episode's `handoff` when the episode as written changes it; Threads' setup, echo and payoff ends moved from `ep N` to the episode's plans once Claude has cut them; findings `scripts.*` for structural problems sent back to the map.

---

Written for reminiscor-director-contrib under Apache-2.0; method after zenstory-ai/drama-skills (short-drama-write), written anew in our own words.
