# recipe-edit

A video cut together from footage the creator already has: an interview cut down, a vlog, a recap of a trip, a reel from old clips. Nothing generated unless asked.

## When to use it

"Смонтируй из этих видео", "cut the interview to two minutes", "a recap from these clips".

Not for a video made of generated takes (`recipe-reels`, or a film).

## Needs

`timeline`; `parakeet` for footage with speech; `ytdlp` for links. Missing: offer `reminiscor-director plugin add reminiscor-vr/reminiscor-director-contrib/plugins/<name>` and send the creator to the plugins page to tick Trusted. Without `parakeet`, ask the creator where the lines they want are.

## Modes

- **auto**: ask only what it is about and the length. Find the moments, lay out the cut, render a preview; say what you chose.
- **default**: ask what it is about, the length and the format; show the cut in the editor before the render.
- **manual**: ask at every step; the creator cuts in the editor, you prepare it.

## Notes

- Speech is a means to find places, not captions: cut on word boundaries from the transcript.
- Footage the creator didn't shoot: ask about the rights before it goes into the render.
- The speech step is skipped by the creator saying so, or when the sources have no speech: tell them once, then go on.
