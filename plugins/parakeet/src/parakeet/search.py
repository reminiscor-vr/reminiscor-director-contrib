# SPDX-License-Identifier: Apache-2.0
"""A phrase found in a transcript: its words matched against the transcript's
words in order, across segment breaks, exactly or nearly (the model mishears
a word, the creator remembers it differently). Each place is a stretch from
its first word's start to its last word's end, padded, as `project cut
--stretches` takes it."""

from __future__ import annotations

from dataclasses import dataclass
from difflib import SequenceMatcher

from .transcript import clock, norm_words

NEAR = 0.8   # a near match's least likeness, 0 to 1
MOST = 20    # places returned at most, best first then by time
PAD_S = 0.2  # default padding before and after a place


class Refused(Exception):
    """The input can't be searched; said back as the answer's error."""


@dataclass
class Word:
    start: float
    end: float
    key: str      # normalised, for matching
    segment: int  # its segment's index in the transcript


@dataclass
class Match:
    first: int    # index of its first word
    last: int     # and its last
    score: float  # 1: the phrase's words exactly


def words(t: dict) -> list[Word]:
    """Every word of the transcript in order. A segment without word times
    (a hand-written one) has its words spread evenly over it."""
    if not isinstance(t, dict) or not isinstance(t.get("segments"), list):
        raise Refused("not a transcript: no `segments` (make one with `parakeet transcribe`)")
    out: list[Word] = []
    for i, seg in enumerate(t["segments"]):
        try:
            start, end = float(seg["start"]), float(seg["end"])
        except (KeyError, TypeError, ValueError):
            raise Refused(f"segment {i} has no start and end in seconds") from None
        timed = seg.get("words") or []
        if timed:
            for w in timed:
                for key in norm_words(str(w.get("text", ""))):
                    out.append(Word(float(w["start"]), float(w["end"]), key, i))
            continue
        keys = norm_words(str(seg.get("text", "")))
        step = (end - start) / max(1, len(keys))
        out += [Word(start + k * step, start + (k + 1) * step, key, i) for k, key in enumerate(keys)]
    return out


def find(ws: list[Word], phrase: str) -> list[Match]:
    """Places the phrase is said, best first, none overlapping another."""
    want = norm_words(phrase)
    if not want:
        raise Refused("the phrase has no words")
    n, target = len(want), " ".join(want)
    keys = [w.key for w in ws]
    found: list[Match] = []
    for i in range(len(ws)):
        best = None
        for size in sorted({n, max(1, n - 1), n + 1}):
            if i + size > len(ws):
                continue
            got = keys[i:i + size]
            score = 1.0 if got == want else SequenceMatcher(None, " ".join(got), target).ratio()
            if score >= NEAR and (best is None or score > best.score):
                best = Match(i, i + size - 1, score)
        if best:
            found.append(best)
    found.sort(key=lambda m: (-m.score, m.first))
    kept: list[Match] = []
    for m in found:
        if all(m.last < k.first or m.first > k.last for k in kept):
            kept.append(m)
    return kept[:MOST]


def stretch(ws: list[Word], m: Match, pad: float, seconds: float | None) -> tuple[float, float]:
    a = max(0.0, ws[m.first].start - pad)
    b = ws[m.last].end + pad
    if seconds:
        b = min(b, float(seconds))
    return round(a, 2), round(b, 2)


def answer(t: dict, phrase: str, pad: float | None) -> dict:
    """The command's answer: stretches in time order, a line per place."""
    pad = PAD_S if pad is None else float(pad)
    if pad < 0:
        raise Refused("pad is seconds of margin: 0 or more")
    ws = words(t)
    hits = sorted(find(ws, phrase), key=lambda m: m.first)
    stretches, lines = [], []
    for m in hits:
        a, b = stretch(ws, m, pad, t.get("seconds"))
        seg = t["segments"][ws[m.first].segment]
        how = "exact" if m.score == 1.0 else f"near {m.score:.2f}"
        stretches.append(f"{a:g}-{b:g}")
        lines.append(f"{a:g}-{b:g} ({clock(a)}–{clock(b)}, {how}) in segment {seg.get('id', ws[m.first].segment)} "
                     f"{float(seg['start']):g}-{float(seg['end']):g}: «{seg.get('text', '')}»")
    src = t.get("source") or "the source"
    if hits:
        note = f"«{phrase}» in {src}: {len(hits)} place(s):\n" + "\n".join(lines)
    else:
        note = f"«{phrase}» is not in {src}'s transcript, not even nearly"
    return {"outputs": {"stretches": stretches, "matches": lines, "found": len(hits)}, "note": note[:2000]}
