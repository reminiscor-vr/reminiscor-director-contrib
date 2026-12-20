---
name: source-intake
description: Take a text the creator brings (a novel, a chapter, a long role-play chat, a synopsis, a draft script) into a Story: whose story it is, how ready it is for the screen (graded A, B, C, D or D0), what to keep, merge or cut, before any cutting into episodes. Use when the creator starts from an existing text rather than an idea, or asks whether a text can become a vertical series, a film or another format.
---

# source-intake

Method after [zhlmi/narrative-to-screen-reader](https://github.com/zhlmi/narrative-to-screen-reader)@`35398e9072ee38d0b959149ef92a8d54c3159e94` (no licence): method only, written anew, no text taken.

A development editor's first read of someone's text, so the Story starts from what the text really carries. It decides; it does not write the series. Cutting into episodes comes after, by the skill the creator picked, with this skill's result as its input.

Follow [story-rules.md](../story-rules.md) over anything below. Where each result lands is in [FIELD-MAP.md](FIELD-MAP.md).

## 0. The Story first

Read `story show <p>`: the language and market, the logline and characters if the creator already set any, the stack (which skill cuts the text into episodes after this one). What the Story already holds is the creator's: grade the text against it, and propose changes to it, never overwrite it. Coming back to a Story this skill already worked on, read what changed since it last landed (story-rules § 2) before reading the workspace notes.

## 1. Read

Read the whole text, in parts when it is long, and keep a running ledger of the source in the workspace: when each character appears, each turn in a relationship, each object as it enters and returns, each change of place, each emotional peak, each with its place in the source (chapter, paragraph). The ledger is notes about the source, not the Story's data: what the Story takes from it lands in step 5.

- Very long (a novel of many volumes): ask which part to take first.
- Very short (a page, an idea): give a short verdict instead: is there enough for a story yet, and what to add. Stop there.

Show the creator a **digest**: the gist in one sentence, the characters, the key scenes in order. Done when the creator says the digest is right.

## 2. Frame

Before any grading, settle **whose story** it is: who acts, and who changes. The same text read as coming-of-age, love, revenge, ensemble, a profession or a thesis gives different verdicts.

- The creator named the frame: use it.
- One frame is clear and no other competes: go on, and make confirming it your first question at the stop in step 4.
- Two frames compete: show a **frame card** (the frame you assume, the alternative, how the verdict differs under each) and stop until the creator picks.

Done when the frame is named or confirmed.

## 3. Grade

Answer the eight questions under the frame:

1. Is the gist clear in one sentence: who wants what, and why can't, dare not, or may not get it?
2. Do the main characters each have a want, a fear, a defence and an action?
3. Do relationships move (people's states change), or do only events pile up?
4. Are there scenes a camera can take: a space, an action, objects, sound, light?
5. Is there subtext and are there motifs?
6. Does the ending grow out of the characters?
7. Has the story reached its point: closed, closed at a midway point (say where), or open?
8. Are there signs it is unfinished, or that it ran past its real end?

Then the grade:

| Grade | Means | Next |
|---|---|---|
| **A** | ready for a full breakdown | the full breakdown, then the adaptation reader |
| **B** | valuable, one layer short (scenes, a character's depth, physical logic, an object's line), or it runs past its real end | the adaptation reader, and the missing layer |
| **C** | no way in chosen yet (an ensemble, many leads, a coming-of-age of many chapters), or plainly unfinished | choose the way in and the format |
| **D** | no story yet: a concept without people, feeling without action, events without choices | a minimal plan to rebuild, nothing more |
| **D0** | a red line | stop the work, as the shared rules say |

**Check the frame against the grade.** Two of these four mean the frame is wrong; reframe (step 2), then grade again:

- none of the strengths sits on the hero's line;
- a character who is the world around the hero is listed as a weakness;
- a key object is read as a prop of a relationship, not as a carrier of the theme;
- the main risk points at something secondary.

## 4. Stop

Show the **diagnosis**, in this order: frame, grade, strengths, weaknesses, the main risk of developing it the wrong way, what to keep first, closure, which next step fits, one main step and one fallback. Ask which step to do. Wait for the answer: one step per answer, never a chain.

## 5. The step, and landing it

Do the one step the creator chose, by the table in step 3, with the reference below. Then land what it settled as one Story change, by the field map, with `--base` set to the revision read in step 0:

- the logline, the leads and the people around them as characters (matched to the Story's subjects by name and `aliases`, with `role`, and want, fear, defence and what is missing in `notes`), the places and props that carry the story;
- the frame, what carries it, the real end point and keep / merge / cut, as an "Adaptation" part of `facts`;
- the object lines and relationship turns as threads-to-be, in `extras`, until the next step gives them episodes;
- risks and scenes to open as findings on the whole Story.

The diagnosis itself (grade, strengths, weaknesses) is said in the chat and kept in the workspace.

## Reference

### The adaptation reader

For a vertical series, answer:

1. **Way in**: one hero, two, an ensemble, a thesis, a profession, a world.
2. **Format**: vertical micro-drama, a short season, an anthology, a short film; say why.
3. **What carries it**: the main line, the second line, the key turns, what the ending stands on, and the real end point if the text runs past it.
4. **Keep, merge, cut**: by the scene rule below.
5. **What to open into a scene**: what the text only tells.
6. **Where the inner voice goes**: into action, a scene, an object, a space, a motif, or kept as voice-over.
7. **The easiest way to spoil this adaptation.**
8. **One main next step, one fallback.**

### Keep, merge, cut

A scene passes a test when it

- carries a structural object or a turn in a relationship;
- holds up the causality after it (without it, what follows falls);
- has something no other scene has (a line, a gesture, the meeting of a place and a time).

Two or three tests passed: keep it. One: merge or compress it. None: cut it.

### Filling a thin character

When a character matters to the structure but is thin, name the dimension missing (fear, way of defending, the moment the defence breaks, their own logic) and the direction to fill it, drawn from how they behave in the text. Fill from the text, never from stock: no childhood wounds, former lovers or family dramas the text doesn't hold, and no ready-made types.

### Claims

Mark every claim **from the text**, **read from the text** or **proposed** ([story-rules.md](../story-rules.md) § 4, Marks). Say "only", "first" or "never" only after checking the text. Episode counts, lengths and budgets are **rough**.

## What it fills

Story settings `logline`; characters (`role`, `aliases`, `notes`: want, fear, defence, what is missing), places and props that carry the story; `facts` (Adaptation: frame, what carries it, the real end point, keep / merge / cut with their tests); `extras[source-intake]` on Story settings (grade, threads-to-be with their places in the source); findings `intake.*` on the whole Story (risks, scenes to open). Each item points back to its place in the source (chapter, paragraph).

---

Written for reminiscor-director-contrib under Apache-2.0; method after zhlmi/narrative-to-screen-reader, written anew, no text taken.
