# Edit from footage

| step | when | hint | Claude |
|---|---|---|---|
| sources | no_asset:source | Next: drop your videos, or give Claude links | The creator's files, or links (`plugin guide ytdlp`). |
| idea | no_script | Next: what should the cut say — tell Claude | Ask for the length, the format and what it is about. Write it as the script, one scene per part in order (`## Scene 1: Arrival`) and which source each comes from. |
| speech | no_made:parakeet | Next: Claude reads what is said in the footage | Transcribe the sources with speech (`plugin guide parakeet`); skip it for footage without speech. |
| cut | no_made:timeline | Next: the cut — Claude lays it out, you fix it in the editor | Lay out the cut from the script, open the editor (`plugin guide timeline`). |
| render | no_render | Next: render — ask Claude | Render the edit (`plugin guide timeline`). |
