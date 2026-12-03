# SPDX-License-Identifier: Apache-2.0
"""The parakeet plugin's program: one JSON request on stdin, one JSON answer
on stdout (reminiscor-director plugin API 1), its log on stderr.

- **transcribe**: a video's or sound file's speech as `transcript.json`:
  segments (start, end, text, words with start and end) in seconds of the
  source, and its length.
- **find**: where a phrase is said in such a transcript, as IN-OUT stretches.
"""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

from . import model, search, transcript

OUT = "transcript.json"


def transcribe(inputs: dict, out_dir: Path) -> dict:
    media = Path(inputs["media"])
    language = inputs.get("language")
    if language is not None:
        language = str(language).strip().lower() or None
    if language and language not in transcript.LANGUAGES:
        raise model.Refused(f"the model doesn't know language {language!r}; it knows "
                            + ", ".join(sorted(transcript.LANGUAGES)))
    with tempfile.TemporaryDirectory(prefix="parakeet-") as tmp:
        wav = Path(tmp) / "sound.wav"
        seconds = model.to_wav(media, wav)
        pieces = model.hear(wav, model.cache_dir(out_dir))
    t = transcript.build(pieces, seconds, language=language, source=media.name, model=model.MODEL)
    (out_dir / OUT).write_text(transcript.dump(t), encoding="utf-8")
    return {"outputs": {"transcript": OUT, "seconds": t["seconds"], "segments": len(t["segments"])},
            "note": transcript.summary(t)[:2000]}


def find(inputs: dict) -> dict:
    path = Path(inputs["transcript"])
    try:
        t = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
        raise search.Refused(f"{path.name} is not a transcript JSON: {e}") from None
    return search.answer(t, str(inputs["phrase"]), inputs.get("pad"))


def main() -> int:
    try:
        req = json.loads(sys.stdin.read())
        command, inputs, out_dir = req["command"], req["inputs"], Path(req["out_dir"])
    except (json.JSONDecodeError, KeyError, TypeError) as e:
        print(f"parakeet: a bad request on stdin: {e}", file=sys.stderr)
        return 2
    try:
        if command == "transcribe":
            got = transcribe(inputs, out_dir)
        elif command == "find":
            got = find(inputs)
        else:
            print(f"parakeet: no command {command!r} (transcribe, find)", file=sys.stderr)
            return 2
    except (model.Refused, search.Refused) as e:
        print(f"parakeet: {e}", file=sys.stderr)
        print(json.dumps({"error": f"parakeet {command}: {e}"}, ensure_ascii=False))
        return 1
    print(json.dumps(got, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
