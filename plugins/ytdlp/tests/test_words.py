"""Names, lengths, stretches and errors in words. Run: uv run --project plugins/ytdlp pytest"""

from __future__ import annotations

import math

import pytest

from ytdlp.words import Refused, clock, describe, explain, slug, stretch


@pytest.mark.parametrize("title, want", [
    ("Big Buck Bunny 60fps 4K - Official Blender Foundation Short Film", "big_buck_bunny_60fps_4k_official"),
    ("Привет, мир!", "privet_mir"),
    ("Café — déjà vu", "cafe_deja_vu"),
    ("   ", "abc123"),
    ("🎵🎵", "abc123"),
    (None, "abc123"),
])
def test_slug(title, want):
    assert slug(title, "abc123") == want


def test_slug_fallback_is_cleaned():
    assert slug(None, "aqz-KE-bpKQ") == "aqz_ke_bpkq"


def test_slug_is_short_and_ends_on_a_word():
    s = slug("word " * 30)
    assert len(s) <= 40 and not s.endswith("_") and s.endswith("word")


def test_clock():
    assert clock(12.4) == "0:12"
    assert clock(635) == "10:35"
    assert clock(3725) == "1:02:05"
    assert clock(None) == "unknown length"


def test_stretch_whole():
    assert stretch(None, None, 100) is None
    assert stretch(0, None, 100) is None


def test_stretch_clipped_to_the_length():
    assert stretch(10, 500, 100) == (10.0, 100.0)
    assert stretch(None, 20, 100) == (0.0, 20.0)


def test_stretch_open_end_without_a_length():
    start, end = stretch(10, None, None)
    assert start == 10 and math.isinf(end)


@pytest.mark.parametrize("a, b, words", [
    (20, 10, "after from_s"),
    (-1, None, "0 or more"),
    (200, None, "past the end"),
])
def test_stretch_refused(a, b, words):
    with pytest.raises(Refused, match=words):
        stretch(a, b, 100)


@pytest.mark.parametrize("raw, words", [
    ("ERROR: Unsupported URL: https://example.com/", "knows no video"),
    ("ERROR: [youtube] abc: Private video. Sign in if you've been granted access", "private"),
    ("ERROR: [youtube] abc: Sign in to confirm your age. This video may be inappropriate", "age-restricted"),
    ("ERROR: [youtube] abc: Sign in to confirm you’re not a bot. Use --cookies-from-browser", "not a bot"),
    ("ERROR: [youtube] abc: Join this channel to get access to members-only content", "members only"),
    ("ERROR: [youtube] abc: The uploader has not made this video available in your country", "geo-block"),
    ("ERROR: [youtube] abc: Video unavailable. This video has been removed by the uploader", "unavailable"),
    ("ERROR: [youtube] xxxxxxxxxxx: This video is unavailable", "unavailable"),
    ("ERROR: [youtube] abc: n challenge solving failed", "Deno"),
    ("ERROR: [youtube] abc: Requested format is not available", "no format"),
])
def test_explain(raw, words):
    assert words in explain(raw)


def test_sign_in_says_how():
    assert "cookies_from_browser" in explain("Sign in to confirm your age")


def test_unknown_error_keeps_its_last_line():
    assert explain("ERROR: [generic] abc: something odd happened.\n") == "something odd happened"


def test_safari_cookies_need_full_disk_access():
    got = explain("[Errno 1] Operation not permitted: '/Users/x/Library/Containers/com.apple.Safari/…/Cookies.binarycookies'",
                  "safari")
    assert "safari's cookies" in got and "Full Disk Access" in got


def test_cookie_words_only_with_a_browser_set():
    assert "cookies" not in explain("ERROR: Private video", "none")


def test_describe():
    assert describe({"title": "T", "channel": "C", "duration": 61}) == "«T» by C, 1:01"
    assert describe({"id": "x"}) == "«x», unknown length"
