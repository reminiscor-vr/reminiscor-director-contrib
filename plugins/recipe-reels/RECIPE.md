# Reels 9:16

| step | when | hint | Claude |
|---|---|---|---|
| idea | no_script and no_shots | Next: what is the reel about — tell Claude | Ask for the idea and the creator's files; write a script of 15–30 s with a hook in the first 2 s, in scenes (`## Scene 1: Hook`; `guide script` § 2). |
| facts | no_facts and no_shots | Next: fixed facts — ask Claude | Write the fixed facts (`guide script` § 3). |
| shots | no_shots | Next: split into shots — ask Claude | 3–6 shots of 3–6 s each (`guide shots` § 1). |
| takes | shot.no_takes | Next: takes — ask Claude | Straight from text or references, no storyboard (`guide shots` § 4). |
| output | shot.no_output | Next: pick the take — tell Claude which | `guide shots` § 5. |
| music | no_asset:audio and no_gen:track | Next: music — give a track or a link, or ask Claude | The creator's file, a link (`ytdlp audio`, ask about rights), or a generated track. |
| timeline | timeline_empty | Next: assemble — ask Claude | Outputs in order, the music under them, cuts on the beat (`guide render` § 1). |
| render | no_render | Next: render — ask Claude | A preview, then the final (`guide render` § 1). |
