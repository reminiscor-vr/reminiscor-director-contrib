# parakeet

Speech in a video or sound file, written out with the second each segment and each word starts and ends, and a phrase found in it as a stretch to cut. NVIDIA's Parakeet TDT 0.6B v3 on this computer's CPU: free, nothing leaves the computer. It knows 25 European languages, Russian, Ukrainian and English among them.

## When to use it

- **A long source and a line in it.** The creator says "the bit where she says «…»" about a long interview, a vlog, hours of footage: transcribe it once, `find` the phrase, cut the stretch.
- **Cutting on words.** Footage-only scenes timed on the speech: the words' times give each cut's in and out, so a cut doesn't clip a word.
- **What is said where**, to plan scenes from footage: read the transcript's segments.

Not for:

- **Short clips you can just watch.** A contact sheet (`project contact-sheet`) shows pictures; for a few seconds of speech ask the creator what is said.
- **Captions on the film.** Captions are the timeline's (`guide render`), written from the script; this plugin's text is a means to find places, not subtitles.
- **Languages outside its 25** (Chinese, Japanese, Arabic, Turkish and the like): it writes something wrong rather than nothing.

## How

Transcribe once per source; the transcript is a document asset of the project, and every later search reads it:

```bash
reminiscor-director plugin run parakeet transcribe --media asset:interview --language ru --asset-name interview-speech --project <p>
```

- `--media`: any video or sound of the project (`asset:…`, `take:3/2`, `render:r7`, a name), or a path. Only its first sound track is heard.
- `--language`: the language spoken, a two-letter code (`ru`, `uk`, `en`, `de`, `fr`, `es`, `it`, `pl`, …). Always give it when you know it: ask the creator if you don't. The model hears the language by itself and can't be told one; with `--language` every segment in another script (Latin where Russian was expected) is marked `other_language` and the note lists them. Without it nothing is checked.
- `--asset-name <source>-speech`, always: the source's own name and `-speech` (`interview-speech`). Without it the asset is named after the file the director hands the plugin, often a content hash (`parakeet_5ee338df…`), and the creator can't tell on the Canvas which source it belongs to. Transcribing the same source again under the same name makes its next version; don't, unless the source changed.
- On the Canvas the transcript's card shows the speech at a glance, not its words: how much of the source is speech, segments, words, the language, a strip of where speech, other-language and unsure stretches are, and the longest pause. The words are in the file and in `find`.
- The first run fetches the weights (about 0.7 GB) before it starts: tell the creator it takes a few minutes once. After that an hour of sound takes a few minutes.

The note says how many segments and words, how long the speech, and lists what to look at (below).

### The transcript (`transcript.json`)

```json
{
 "source": "interview.mp4", "seconds": 1834.2, "language": "ru", "model": "…",
 "segments": [
  {"id": 0, "start": 1.47, "end": 4.06, "text": "Привет, это проверка.", "confidence": 0.96,
   "words": [{"start": 1.47, "end": 2.11, "text": "Привет,"}, {"start": 2.11, "end": 2.35, "text": "это"}, …]}
 ],
 "dropped": []
}
```

Times are seconds of the source. A segment is a stretch of speech between pauses; a word ends where the next starts. One segment per line: to read a stretch, read the lines whose `start` falls in it.

### Finding a phrase

```bash
reminiscor-director plugin run parakeet find --transcript asset:interview-speech --phrase "ну вот и всё" --project <p>
```

- Case, punctuation and ё/е don't matter; a near match counts (a misheard word, a phrase remembered a little differently), marked `near 0.87` against `exact`.
- `--pad`: seconds added before and after (0.2 by default): more for a breath before a line, 0 for a hard cut.
- `outputs.stretches`: each place as `IN-OUT` seconds, in time order; `outputs.matches` (and the note): the same with m:ss times, how well it matched, and the whole segment it is in, to show the creator.
- Nothing found: try fewer words, or the words in the creator's other phrasing; then read the transcript around where they think it is.

### From a place to a cut

Each stretch goes straight into the director's cuts:

```bash
reminiscor-director project cut <p> --source asset:interview --stretches 734.12-741.9 --name goodbye
```

or into a plan of cuts as `["interview", 734.12, 741.9]` (`guide shots`, footage). To take the whole sentence instead of the phrase, use the segment's start and end from `matches`. `project cut` is a stream copy and may start at the keyframe before the in-point: say so when its line says it did. To cut between two lines, take the out-point of the first's last word and the in-point of the next's first word.

## Pitfalls

- **Another language in the source.** With `--language` such segments are marked `other_language`: their text is what the model heard in that language, not a translation. Tell the creator; the times are still right.
- **`unsure` segments**: the model's own confidence was low (mumbling, music under the voice, far from the mic). Check them by listening before cutting on them.
- **`dropped`**: stretches that sounded like speech but gave no words (a laugh, a cough, noise). They are only listed, never in `segments`.
- **Overlapping voices** come out as one text; words of a second speaker may be missing.
- **Names and rare words** are often misspelt: search by the words around them, or a near match.
- **No sound** in the file: the run fails with "has no sound".
- The weights (about 0.7 GB) live in the plugin's own data folder, so they survive updates and count in the size on the plugin's card; `plugin remove` deletes them.

The model is NVIDIA's Parakeet TDT 0.6B v3, under CC-BY-4.0 (`NOTICE.md` beside this file).
