# recipe-music

A piece of music played from the creator's own samples by a score: a beat, a loop, a short theme. No AI, free.

## When to use it

"Сделаем бит из моих сэмплов", "a loop from these drum hits", "music for the reel from my recorded piano note".

Not for generated music from a description (a music track in a film project), or for sound under a film (the film's timeline).

## Needs

`sampler` and `mixer` from this repo. Either missing: offer `reminiscor-director plugin add reminiscor-vr/reminiscor-director-contrib/plugins/<name>` and send the creator to the plugins page to tick Trusted.

## Modes

- **auto**: ask only for the mood and the samples. Decide the tempo, the length and the parts; say what you decided. Free, so nothing to stop at: play the result.
- **default**: ask the mood, the tempo if it matters, and play the beat before the mix.
- **manual**: ask at every step; show the score before rendering it.

## Notes

- Each part (drums, melody) is one track of one score; the mix is for parts that must stay separate (a recorded voice over the beat).
- Ask which note a melodic sample was recorded at, if it isn't middle C (`plugin config sampler`).
