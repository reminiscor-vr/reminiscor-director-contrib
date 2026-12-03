# SPDX-License-Identifier: Apache-2.0
"""The transcript: what the model heard, turned into segments and words with
times in seconds of the source. No model here, only the shaping, so it is
tested without weights.

A piece the model gives is one stretch of speech between pauses (the voice
activity detector cut the sound there), its text, and its tokens: pieces of
words, a token starting with a space beginning a new word, with each token's
start in seconds from the piece's start and its log-probability.
"""

from __future__ import annotations

import json
import math
import re
import unicodedata
from dataclasses import dataclass, field

# The languages Parakeet TDT 0.6B v3 is trained on (its model card), and the
# script each is written in, to tell a segment in another language.
LANGUAGES = {
    "bg": "cyrillic", "ru": "cyrillic", "uk": "cyrillic", "el": "greek",
    **{code: "latin" for code in ("cs", "da", "de", "en", "es", "et", "fi", "fr", "hr", "hu", "it", "lt",
                                  "lv", "mt", "nl", "pl", "pt", "ro", "sk", "sl", "sv")},
}
# Below this a segment is marked `unsure`: the model's own mean token
# probability. Kept in the transcript, said in the note.
UNSURE_BELOW = 0.5


@dataclass
class Piece:
    """One stretch of speech as the model gave it."""
    start: float
    end: float
    text: str
    tokens: list[str] = field(default_factory=list)
    timestamps: list[float] = field(default_factory=list)  # from `start`
    logprobs: list[float] = field(default_factory=list)


def _r(x: float) -> float:
    return round(float(x), 2)


def script_of(text: str) -> str | None:
    """The script most of a text's letters are in: latin, cyrillic, greek, or
    None for a text without letters."""
    counts: dict[str, int] = {}
    for ch in text:
        if not ch.isalpha():
            continue
        name = unicodedata.name(ch, "")
        s = "cyrillic" if "CYRILLIC" in name else "greek" if "GREEK" in name else "latin" if "LATIN" in name else "other"
        counts[s] = counts.get(s, 0) + 1
    return max(counts, key=counts.get) if counts else None


def words_of(piece: Piece) -> list[dict]:
    """The piece's words, each from its first token's start to the next word's
    start (the piece's end for the last). Punctuation stays on its word."""
    starts: list[tuple[float, str]] = []
    for tok, at in zip(piece.tokens, piece.timestamps):
        alone = tok.startswith(" ") and any(c.isalnum() for c in tok)  # a new word; " —" is not
        if alone or not starts:
            starts.append((piece.start + at, tok))
        else:
            starts[-1] = (starts[-1][0], starts[-1][1] + tok)
    words = []
    for i, (at, text) in enumerate(starts):
        text = text.strip()
        if not text:
            continue
        end = starts[i + 1][0] if i + 1 < len(starts) else piece.end
        words.append({"start": _r(at), "end": _r(max(end, at)), "text": text})
    return words


def build(pieces: list[Piece], seconds: float, *, language: str | None, source: str, model: str) -> dict:
    """The transcript JSON: kept segments in time order, and those dropped
    (no words at all: the model's answer to a noise) with why."""
    segments, dropped = [], []
    for p in sorted(pieces, key=lambda p: p.start):
        text = " ".join(p.text.split())
        if not any(c.isalpha() for c in text):
            if text or p.end - p.start > 0.5:
                dropped.append({"start": _r(p.start), "end": _r(p.end), "text": text, "why": "no words"})
            continue
        seg = {"id": len(segments), "start": _r(p.start), "end": _r(p.end), "text": text}
        if p.logprobs:
            seg["confidence"] = round(math.exp(sum(p.logprobs) / len(p.logprobs)), 3)
            if seg["confidence"] < UNSURE_BELOW:
                seg["unsure"] = True
        if language:
            heard = script_of(text)
            if heard and heard != LANGUAGES[language]:
                seg["other_language"] = True
        seg["words"] = words_of(p) if p.tokens else []
        segments.append(seg)
    return {
        "source": source,
        "seconds": _r(seconds),
        "language": language,
        "model": model,
        "segments": segments,
        "dropped": dropped,
    }


def dump(t: dict) -> str:
    """The transcript as JSON with a segment per line, so a long one still
    reads (and greps) line by line."""
    def one(v) -> str:
        return json.dumps(v, ensure_ascii=False)

    head = [f" {one(k)}: {one(v)}" for k, v in t.items() if k not in ("segments", "dropped")]
    lists = [f" {one(k)}: [" + ",".join(f"\n  {one(x)}" for x in t[k]) + ("\n ]" if t[k] else "]")
             for k in ("segments", "dropped")]
    return "{\n" + ",\n".join(head + lists) + "\n}\n"


def summary(t: dict) -> str:
    """The note: what was heard, and what to look at."""
    segs = t["segments"]
    words = sum(len(s.get("words") or []) for s in segs)
    spoken = sum(s["end"] - s["start"] for s in segs)
    parts = [f"{len(segs)} segments, {words} words, {clock(spoken)} of speech in {clock(t['seconds'])}"]
    other = [s for s in segs if s.get("other_language")]
    if other:
        lst = ", ".join(f"{clock(s['start'])} «{s['text'][:40]}»" for s in other[:5])
        parts.append(f"{len(other)} not in {t['language']} (`other_language`): {lst}")
    unsure = [s for s in segs if s.get("unsure")]
    if unsure:
        parts.append(f"{len(unsure)} unsure (`unsure`, the model's confidence under {UNSURE_BELOW}): "
                     + ", ".join(clock(s["start"]) for s in unsure[:8]))
    if t["dropped"]:
        parts.append(f"{len(t['dropped'])} stretches with no words left out (`dropped`)")
    if not segs:
        parts.append("no speech heard")
    return "; ".join(parts)


def clock(s: float) -> str:
    """Seconds as m:ss.s (h:mm:ss.s past an hour), as the director writes times."""
    s = max(0.0, float(s))
    h, rest = divmod(s, 3600)
    m, sec = divmod(rest, 60)
    return f"{int(h)}:{int(m):02d}:{sec:04.1f}" if h else f"{int(m)}:{sec:04.1f}"


_WORD = re.compile(r"[\w]+", re.UNICODE)


def norm_words(text: str) -> list[str]:
    """Words for matching: lower case, ё as е, punctuation gone."""
    return _WORD.findall(text.lower().replace("ё", "е").replace("_", " "))
