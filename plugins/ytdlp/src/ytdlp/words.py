# SPDX-License-Identifier: Apache-2.0
"""What the creator reads: yt-dlp's errors in words, a file name from a title,
lengths as m:ss, and the note of a run. No yt-dlp here, so it tests alone."""

from __future__ import annotations

import re
import unicodedata

# Transliteration of Cyrillic for names, so a Russian title still gives a
# readable asset name rather than the video's id.
_CYR = dict(zip("абвгдеёжзийклмнопрстуфхцчшщъыьэюяіїєґ",
                ["a", "b", "v", "g", "d", "e", "e", "zh", "z", "i", "y", "k", "l", "m", "n", "o", "p", "r",
                 "s", "t", "u", "f", "kh", "ts", "ch", "sh", "shch", "", "y", "", "e", "yu", "ya", "i", "yi",
                 "ye", "g"]))

SIGN_IN_HINT = ("set the plugin's `cookies_from_browser` to the browser the creator is signed in to "
                "YouTube with (`reminiscor-director plugin config ytdlp cookies_from_browser=safari`), "
                "or give it a cookies.txt")


class Refused(Exception):
    """Something the creator or Claude can fix; its text is the run's error."""


def slug(title: str | None, fallback: str = "video", limit: int = 40) -> str:
    """A lowercase name of letters, digits and _ from a title."""
    text = (title or "").lower()
    text = "".join(_CYR.get(c, c) for c in text)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-z0-9]+", "_", text).strip("_")
    if len(text) > limit:
        text = text[:limit].rsplit("_", 1)[0] if "_" in text[:limit] else text[:limit]
    text = text.strip("_")
    if not text:
        text = re.sub(r"[^a-z0-9]+", "_", (fallback or "video").lower()).strip("_") or "video"
    return text


def clock(seconds: float | None) -> str:
    """12.5 → 0:12, 3725 → 1:02:05."""
    if seconds is None:
        return "unknown length"
    s = int(round(seconds))
    h, rest = divmod(s, 3600)
    m, s = divmod(rest, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def stretch(from_s: float | None, to_s: float | None, duration: float | None) -> tuple[float, float] | None:
    """The stretch asked for, checked against the video's length; None for the whole."""
    if from_s is None and to_s is None:
        return None
    start = float(from_s or 0.0)
    end = float(to_s) if to_s is not None else float("inf")
    if start < 0 or end < 0:
        raise Refused("from_s and to_s are seconds from the start, 0 or more")
    if end <= start:
        raise Refused(f"to_s ({to_s}) must be after from_s ({start:g})")
    if duration:
        if start >= duration:
            raise Refused(f"from_s ({start:g} s) is past the end: the video is {clock(duration)} ({duration:g} s)")
        end = min(end, float(duration))
        if start == 0 and end >= duration:
            return None
    if start == 0 and end == float("inf"):
        return None
    return start, end


# yt-dlp's error text → what to tell the creator. First match wins.
_ERRORS = [
    (r"Unsupported URL|is not a valid URL|no suitable InfoExtractor",
     "yt-dlp knows no video at this link (an unsupported site, or not a link to a video or sound)"),
    (r"Private video", "the video is private: only its owner's account sees it"),
    (r"confirm your age|age[- ]restricted|inappropriate for some users",
     "the video is age-restricted and needs a signed-in account: " + SIGN_IN_HINT),
    (r"not a bot", "YouTube asks to sign in to prove this is not a bot: " + SIGN_IN_HINT),
    (r"members[- ]only|Join this channel|available to this channel's members",
     "the video is for the channel's members only: " + SIGN_IN_HINT + " (of an account that is a member)"),
    (r"available in your country|geo[- ]?restrict|blocked it in your country|from your location",
     "the video is blocked in this country (geo-block); nothing in the plugin gets around it"),
    (r"Video unavailable|video is unavailable|has been removed|no longer available|account associated with this video has been terminated|"
     r"This video has been removed|HTTP Error 404",
     "the video is unavailable: removed, or the link is wrong"),
    (r"Requested format is not available", "the site offers no format to download for this link"),
    (r"n challenge|nsig|[Ss]ignature (solving|extraction)|JS runtime|JavaScript runtime|EJS",
     "YouTube's player puzzle wasn't solved: the plugin's JavaScript runtime (Deno) is missing or failed, "
     "or this yt-dlp is too old for today's YouTube; add the plugin again to reinstall it, and if it "
     "still fails, yt-dlp needs a newer version"),
    (r"HTTP Error 429|Too Many Requests", "the site refuses for now (too many requests): try again later, "
     "or sign in: " + SIGN_IN_HINT),
]


def explain(message: str, browser: str | None = None) -> str:
    """yt-dlp's exception text as a sentence for the creator."""
    text = re.sub(r"\x1b\[[0-9;]*m", "", str(message)).strip()
    text = re.sub(r"^(ERROR:\s*)+", "", text)
    if browser and browser != "none" and re.search(
            r"cookie|Operation not permitted|Permission denied|keyring|keychain|decrypt", text, re.I):
        hint = ""
        if browser == "safari":
            hint = (" On a Mac, Safari's cookies are behind Full Disk Access: give it to the director's app "
                    "(System Settings → Privacy & Security → Full Disk Access), or use another browser or a cookies.txt.")
        elif browser in {"chrome", "edge", "brave", "chromium", "opera", "vivaldi"}:
            hint = (" A Chromium browser may need to be closed while its cookies are read, and on a Mac asks "
                    "for the Keychain once (allow it).")
        return f"couldn't read {browser}'s cookies: {_last_line(text)}.{hint}"
    for pattern, words in _ERRORS:
        if re.search(pattern, text, re.I):
            return words
    return _last_line(text) or "yt-dlp failed without saying why"


def _last_line(text: str) -> str:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    line = lines[-1] if lines else ""
    line = re.sub(r"^\[[\w:]+\]\s*[\w-]+:\s*", "", line)  # "[youtube] abc: …"
    return line.rstrip(".")[:400]


def describe(info: dict) -> str:
    """'Title' by Channel, 3:12"""
    title = info.get("title") or info.get("id") or "untitled"
    who = info.get("channel") or info.get("uploader")
    out = f"«{title}»"
    if who:
        out += f" by {who}"
    return out + f", {clock(info.get('duration'))}"
