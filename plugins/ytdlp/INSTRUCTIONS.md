# ytdlp

A video or only its sound from a link (YouTube and the [other sites yt-dlp knows](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md)) straight into the project, so the creator doesn't download and drag it in by hand. yt-dlp and Deno (the JavaScript runtime YouTube needs) come with the plugin; ffmpeg is the director's. Free; the file comes from the site to this computer and nowhere else.

## When to use it

The creator gives a link and says to get it: "скачай это видео", "download this", "grab the sound of this", "возьми музыку отсюда". Typical: a reference clip for a shot, a trailer to study the pacing of, music or a voice the creator has the rights to, a piece of their own old video.

- **The sound only** ("как аудио", "only the music", "the voice", "mp3") → `audio`. Prefer it whenever the picture isn't needed.
- **The picture** (a reference, a source to cut, a take) → `video`.
- **What is it / how long / may I use it** → `info`, which downloads nothing.

Not for:

- **Material the creator has no rights to put in a film.** A reference to study is fine. Before someone else's video or music goes into a shot, a track or the render, ask the creator whether they have the right to use it; `info` and the note give the licence (YouTube marks Creative Commons videos). It is the creator's call and responsibility, not the plugin's.
- **Playlists and channels.** One link is one file; for several, run it once per video link.
- **A live stream** still going: it is refused; download it after it ends.
- **A file already on the computer**: add it to the project as it is, no download needed.

## How

```bash
reminiscor-director plugin run ytdlp video --url "https://www.youtube.com/watch?v=…" --project <p> --asset-name <name>
reminiscor-director plugin run ytdlp audio --url "https://youtu.be/…" --from_s 62 --to_s 95 --project <p> --asset-name <name>
reminiscor-director plugin run ytdlp info  --url "https://…"
```

- Quote the URL: links have `&` and `?` the shell would eat.
- `--from_s`, `--to_s` (seconds, optional): only that stretch is downloaded and cut on exact frames. "From 1:02 to 1:35" is `--from_s 62 --to_s 95`; either one alone runs to the end or from the start. Prefer a stretch to the whole when the creator wants a part.
- `--max_height 720` (video only) overrides the setting for one run.
- `--asset-name`: a short name for the asset. Without it the asset is named `ytdlp`, so give one: what the creator calls it (`--asset-name ref_chase`), or the `Name:` from `info`'s note (the title made into a name, Cyrillic transliterated). A run under the same name again is its next version.
- `--take <shot>` with `video` makes the download that shot's next take (one off the project's ratio is taken with a warning).
- Without `--project`, the file stays in the run's folder (`<data>/outputs/plugins/ytdlp/<time>/`), named after the title.

What comes out:

- `video`: an MP4, H.264 (yuv420p) and AAC, the tallest picture up to `max_height`. A download in another codec (VP9, AV1) is re-encoded to H.264; the note says so.
- `audio`: WAV (16-bit) or M4A, as the `audio_format` setting says.
- `info`: `info.json` with `title`, `channel`, `seconds`, `length`, `license`, `heights` (picture sizes on offer), `has_audio`, `upload_date`, `availability`, `age_limit`, `thumbnail`, the start of the `description`, and `name` (for `--asset-name`).

The answer's note gives the title, channel, length, the stretch, the size and codecs, the link and the licence; tell the creator what came, briefly.

**Long videos:** when the length isn't known and the link may be long (a film, a stream recording, a podcast), run `info` first and say the length before downloading the whole; offer a stretch or the sound only.

## Settings (`plugin config ytdlp`)

- `max_height`: `720`, `1080` (default), `1440`, `2160`. Ask only if the creator wants it sharper or smaller; 2160 files are large and may take minutes.
- `audio_format`: `wav` (default; for the timeline and other plugins) or `m4a` (smaller).
- `cookies_from_browser`: `none` (default), or `safari`, `chrome`, `firefox`, `edge`, `brave`, `chromium`, `opera`, `vivaldi`. For videos that need a sign-in: age-restricted, members-only, and YouTube's "confirm you're not a bot". Each run then reads that browser's cookies (the creator's signed-in account). Set it only after a run fails asking for a sign-in, and ask the creator which browser they're signed in to YouTube with:
  `reminiscor-director plugin config ytdlp cookies_from_browser=safari`
- `cookies`: a cookies.txt (Netscape format) instead of a browser; set on the plugins page. The file is only read, never changed.

## Pitfalls

- **"needs a signed-in account" / "not a bot"**: the fix is `cookies_from_browser` (above). On a Mac, Safari's cookies are behind Full Disk Access: if reading them fails with "Operation not permitted", the director's app needs Full Disk Access (System Settings → Privacy & Security), or use Chrome/Firefox. A Chromium browser on a Mac asks for the Keychain once.
- **"player puzzle wasn't solved" / format errors on YouTube that worked before**: YouTube changed and the pinned yt-dlp is too old. Adding the plugin again reinstalls it; if that doesn't help, the plugin needs a newer yt-dlp (a new commit of this repo). Tell the creator so instead of retrying.
- **Geo-blocked, private, removed**: said in words; nothing in the plugin gets around them.
- **A playlist link** (`/playlist?list=…`) is refused; a video link that also carries `&list=` downloads just that video.
- A stretch is cut on exact frames, so a video stretch is re-encoded by yt-dlp; that is expected and takes a little longer than the whole would per second.
