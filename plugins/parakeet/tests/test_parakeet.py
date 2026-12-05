# SPDX-License-Identifier: Apache-2.0
"""The parakeet plugin without the model: the transcript built from what a
model would give, the search, and the program fed a request on stdin as the
director feeds it (the model replaced). Run: uv run --project plugins/parakeet pytest"""

from __future__ import annotations

import io
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from parakeet import main as program
from parakeet import model, search, transcript
from parakeet.transcript import Piece


def ru_piece() -> Piece:
    return Piece(start=1.5, end=4.0, text="Привет, это проверка.",
                 tokens=[" При", "вет", ",", " это", " про", "вер", "ка", "."],
                 timestamps=[0.0, 0.3, 0.6, 0.7, 1.0, 1.2, 1.5, 1.9],
                 logprobs=[-0.01] * 8)


def en_piece() -> Piece:
    return Piece(start=8.0, end=10.5, text="The quick brown fox.",
                 tokens=[" The", " qu", "ick", " bro", "wn", " fox", "."],
                 timestamps=[0.0, 0.2, 0.3, 0.6, 0.8, 1.2, 1.6],
                 logprobs=[-0.02] * 7)


def built(language="ru", pieces=None) -> dict:
    return transcript.build(pieces if pieces is not None else [en_piece(), ru_piece()], 12.0,
                            language=language, source="talk.mp4", model="test")


def test_words_join_tokens_and_keep_punctuation():
    ws = transcript.words_of(ru_piece())
    assert [w["text"] for w in ws] == ["Привет,", "это", "проверка."]
    assert [(w["start"], w["end"]) for w in ws] == [(1.5, 2.2), (2.2, 2.5), (2.5, 4.0)]


def test_dash_between_words_is_not_a_word():
    p = Piece(0, 2, "да — нет", tokens=[" да", " —", " нет"], timestamps=[0, 0.5, 1.0])
    assert [w["text"] for w in transcript.words_of(p)] == ["да —", "нет"]


def test_segments_in_time_order_with_language_marked():
    t = built()
    assert [s["id"] for s in t["segments"]] == [0, 1]
    ru, en = t["segments"]
    assert (ru["start"], ru["end"], ru["text"]) == (1.5, 4.0, "Привет, это проверка.")
    assert "other_language" not in ru and en["other_language"] is True
    assert ru["confidence"] == pytest.approx(0.99, abs=0.01) and "unsure" not in ru
    assert t["seconds"] == 12.0 and t["language"] == "ru" and t["dropped"] == []
    assert "1 not in ru" in transcript.summary(t)


def test_without_language_nothing_is_marked():
    assert not any("other_language" in s for s in built(language=None)["segments"])


def test_noise_is_dropped_and_low_confidence_marked():
    noise = Piece(5.0, 6.5, " . ", tokens=[" ."], timestamps=[0.0], logprobs=[-3.0])
    mumble = Piece(7.0, 7.6, "эм", tokens=[" эм"], timestamps=[0.0], logprobs=[-2.0])
    t = built(pieces=[ru_piece(), noise, mumble])
    assert [s["text"] for s in t["segments"]] == ["Привет, это проверка.", "эм"]
    assert t["segments"][1]["unsure"] is True
    assert t["dropped"] == [{"start": 5.0, "end": 6.5, "text": ".", "why": "no words"}]
    note = transcript.summary(t)
    assert "1 unsure" in note and "1 stretches with no words" in note


def test_dump_is_json_with_a_segment_per_line():
    t = built()
    text = transcript.dump(t)
    assert json.loads(text) == t
    assert sum(1 for line in text.splitlines() if line.lstrip().startswith('{"id"')) == 2


def test_script_of():
    assert transcript.script_of("Привет, hi") == "cyrillic"
    assert transcript.script_of("Γειά σου") == "greek"
    assert transcript.script_of("...") is None


def test_clock():
    assert transcript.clock(734.12) == "12:14.1"
    assert transcript.clock(3725) == "1:02:05.0"


# --- find --------------------------------------------------------------------------------

def test_find_exact_across_case_punctuation_and_yo():
    out = search.answer(built(), "привет ЭТО", pad=0)["outputs"]
    assert out["found"] == 1 and out["stretches"] == ["1.5-2.5"]
    t = built(pieces=[Piece(0, 2, "Всё хорошо", tokens=[" Всё", " хорошо"], timestamps=[0, 1])])
    assert search.answer(t, "все хорошо", pad=0)["outputs"]["stretches"] == ["0-2"]


def test_find_pads_and_clamps_to_the_source():
    out = search.answer(built(), "brown fox", pad=0.2)["outputs"]
    assert out["stretches"] == ["8.4-10.7"]
    assert search.answer(built(), "привет", pad=5)["outputs"]["stretches"] == ["0-7.2"]
    t = built()
    t["seconds"] = 10.6
    assert search.answer(t, "fox", pad=1)["outputs"]["stretches"] == ["8.2-10.6"]


def test_find_near_and_not_at_all():
    got = search.answer(built(), "quick brown box", pad=0)
    assert got["outputs"]["found"] == 1 and "near" in got["outputs"]["matches"][0]
    assert "segment 1 8-10.5" in got["outputs"]["matches"][0]
    none = search.answer(built(), "совсем другое", pad=0)
    assert none["outputs"] == {"stretches": [], "matches": [], "found": 0}
    assert "not in talk.mp4" in none["note"]


def test_find_spans_segments_and_lists_every_place():
    a = Piece(0, 2, "раз два", tokens=[" раз", " два"], timestamps=[0, 1])
    b = Piece(3, 5, "три раз два", tokens=[" три", " раз", " два"], timestamps=[0, 0.5, 1.2])
    t = built(pieces=[a, b])
    assert search.answer(t, "два три", pad=0)["outputs"]["stretches"] == ["1-3.5"]
    assert search.answer(t, "раз два", pad=0)["outputs"]["stretches"] == ["0-2", "3.5-5"]


def test_find_in_a_hand_written_transcript_without_words():
    t = {"segments": [{"start": 10, "end": 14, "text": "one two three four"}]}
    assert search.answer(t, "three four", pad=0)["outputs"]["stretches"] == ["12-14"]


def test_find_refuses_what_it_cant_search():
    with pytest.raises(search.Refused, match="not a transcript"):
        search.answer({"text": "x"}, "x", None)
    with pytest.raises(search.Refused, match="no words"):
        search.answer(built(), " ... ", None)
    with pytest.raises(search.Refused, match="0 or more"):
        search.answer(built(), "fox", -1)


# --- the program, as the director runs it --------------------------------------------------

def run(monkeypatch, capsys, tmp_path, command, inputs):
    out = tmp_path / "out"
    out.mkdir(exist_ok=True)
    req = {"api": 1, "plugin": "parakeet", "command": command, "inputs": inputs, "config": {}, "out_dir": str(out)}
    monkeypatch.setattr("sys.stdin", io.StringIO(json.dumps(req)))
    code = program.main()
    got = capsys.readouterr()
    return code, json.loads(got.out.strip().splitlines()[-1]) if got.out.strip() else None, got.err, out


need_ffmpeg = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="needs ffmpeg on PATH")


@need_ffmpeg
def test_transcribe_then_find_through_stdin(monkeypatch, capsys, tmp_path):
    clip = tmp_path / "talk.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=64x64:d=12",
                    "-f", "lavfi", "-i", "sine=f=300:d=12", "-shortest", str(clip)], check=True)
    heard = []
    monkeypatch.setattr(model, "hear", lambda wav, cache: heard.append(wav.stat().st_size) or [ru_piece(), en_piece()])
    code, answer, _, out = run(monkeypatch, capsys, tmp_path, "transcribe", {"media": str(clip), "language": "RU"})
    assert code == 0, answer
    assert heard and heard[0] > 12 * model.RATE * 2 * 0.9  # 16 kHz mono 16-bit, about 12 s
    assert answer["outputs"] == {"transcript": "transcript.json", "seconds": pytest.approx(12, abs=0.1), "segments": 2}
    t = json.loads((out / "transcript.json").read_text(encoding="utf-8"))
    assert t["source"] == "talk.mp4" and t["language"] == "ru"
    code, found, _, _ = run(monkeypatch, capsys, tmp_path, "find",
                            {"transcript": str(out / "transcript.json"), "phrase": "это проверка", "pad": 0.1})
    assert code == 0 and found["outputs"]["stretches"] == ["2.1-4.1"]


@need_ffmpeg
def test_a_file_without_sound_is_refused(monkeypatch, capsys, tmp_path):
    clip = tmp_path / "mute.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=64x64:d=1", str(clip)],
                   check=True)
    code, answer, err, _ = run(monkeypatch, capsys, tmp_path, "transcribe", {"media": str(clip)})
    assert code == 1 and "mute.mp4 has no sound" in answer["error"] and "no sound" in err


def test_an_unknown_language_is_refused(monkeypatch, capsys, tmp_path):
    code, answer, _, _ = run(monkeypatch, capsys, tmp_path, "transcribe", {"media": "x.wav", "language": "zh"})
    assert code == 1 and "doesn't know language 'zh'" in answer["error"] and "ru" in answer["error"]


def test_a_bad_transcript_is_refused(monkeypatch, capsys, tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text("{nope")
    code, answer, _, _ = run(monkeypatch, capsys, tmp_path, "find", {"transcript": str(bad), "phrase": "x"})
    assert code == 1 and "bad.json is not a transcript JSON" in answer["error"]


def test_the_weights_go_to_the_plugin_s_data_folder(tmp_path, monkeypatch):
    monkeypatch.delenv(model.CACHE_ENV, raising=False)
    monkeypatch.setenv(model.DATA_ENV, str(tmp_path / "data" / "plugins" / ".data" / "parakeet"))
    assert model.cache_dir() == tmp_path / "data" / "plugins" / ".data" / "parakeet" / "weights"
    monkeypatch.setenv(model.CACHE_ENV, str(tmp_path / "c"))
    assert model.cache_dir() == tmp_path / "c"


def test_by_hand_the_weights_go_to_the_hugging_face_cache(tmp_path, monkeypatch):
    for name in (model.CACHE_ENV, model.DATA_ENV, "HF_HUB_CACHE"):
        monkeypatch.delenv(name, raising=False)
    assert model.cache_dir() == Path.home() / ".cache" / "huggingface" / "hub"
    monkeypatch.setenv("HF_HUB_CACHE", str(tmp_path / "hf"))
    assert model.cache_dir() == tmp_path / "hf"


def test_the_director_s_ffmpeg_comes_first(tmp_path, monkeypatch):
    fake = tmp_path / "ffmpeg"
    fake.write_text("")
    monkeypatch.setenv("REMINISCOR_FFMPEG", str(fake))
    assert model.ffmpeg() == str(fake)


def test_the_manifest_names_what_the_program_answers():
    import tomllib
    m = tomllib.loads((Path(__file__).resolve().parents[1] / "plugin.toml").read_text())
    cmds = {c["name"]: c for c in m["commands"]}
    assert set(cmds) == {"transcribe", "find"}
    assert set(cmds["transcribe"]["returns"]) == {"transcript", "seconds", "segments"}
    assert set(cmds["find"]["returns"]) == set(search.answer(built(), "fox", None)["outputs"])
    assert "price" not in cmds["transcribe"] and "price" not in cmds["find"]
    view, = m["views"]
    assert (Path(__file__).resolve().parents[1] / view["file"]).is_file()
    assert set(view["keys"]) <= set(built())  # the view applies to the transcripts it draws
