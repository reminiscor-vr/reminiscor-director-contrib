"""The docx plugin's program fed a request on stdin, as the director feeds it,
with Word documents made by python-docx. Run: uv run --project plugins/docx pytest"""

from __future__ import annotations

import io
import json
import struct
import zlib
from pathlib import Path

import docx  # python-docx, dev only

from docx2md import main as plugin


def png(path: Path) -> Path:
    """A 1×1 PNG."""
    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(b"\x00\xff\x00\x00")) + chunk(b"IEND", b""))
    return path


def story(path: Path, picture: Path | None = None) -> Path:
    d = docx.Document()
    d.add_heading("Красная шапочка", level=0)
    d.add_heading("Сцена 1. Лес", level=1)
    p = d.add_paragraph("Девочка идёт ")
    p.add_run("одна").bold = True
    p.add_run(" по ")
    p.add_run("тёмному").italic = True
    p.add_run(" лесу.")
    d.add_paragraph("корзинка", style="List Bullet")
    d.add_paragraph("пирожки", style="List Bullet")
    t = d.add_table(rows=2, cols=2)
    t.cell(0, 0).text, t.cell(0, 1).text = "Кто", "Что"
    t.cell(1, 0).text, t.cell(1, 1).text = "Волк", "ждёт"
    if picture:
        d.add_picture(str(picture))
    d.save(str(path))
    return path


def run(monkeypatch, capsys, tmp_path, document: Path, command: str = "to-md"):
    out = tmp_path / "out"
    out.mkdir(exist_ok=True)
    req = {"api": 1, "plugin": "docx", "command": command, "inputs": {"document": str(document)},
           "config": {}, "out_dir": str(out)}
    monkeypatch.setattr("sys.stdin", io.StringIO(json.dumps(req)))
    code = plugin.main()
    got = capsys.readouterr()
    lines = got.out.strip().splitlines()
    return code, (json.loads(lines[-1]) if lines else None), out, got.err


def test_story_as_markdown(monkeypatch, capsys, tmp_path):
    code, answer, out, _ = run(monkeypatch, capsys, tmp_path, story(tmp_path / "Шапочка v2.docx"))
    assert code == 0, answer
    md = (out / answer["outputs"]["markdown"]).read_text(encoding="utf-8")
    assert answer["outputs"]["markdown"].endswith(".md")
    assert "# Красная шапочка" in md
    assert "# Сцена 1. Лес" in md
    assert "**одна**" in md and "*тёмному*" in md
    assert "- корзинка" in md and "- пирожки" in md
    assert "| Волк | ждёт |" in md
    assert answer["outputs"]["words"] >= 12
    assert "1 tables" in answer["note"]


def test_picture_is_a_marked_place(monkeypatch, capsys, tmp_path):
    doc = story(tmp_path / "with.docx", png(tmp_path / "dot.png"))
    code, answer, out, _ = run(monkeypatch, capsys, tmp_path, doc)
    assert code == 0, answer
    md = (out / answer["outputs"]["markdown"]).read_text(encoding="utf-8")
    assert "[picture 1" in md
    assert "base64" not in md
    assert "1 pictures not kept" in answer["note"]


def test_not_a_docx_is_refused(monkeypatch, capsys, tmp_path):
    bad = tmp_path / "old.doc"
    bad.write_bytes(b"\xd0\xcf\x11\xe0 not a zip")
    code, answer, _, err = run(monkeypatch, capsys, tmp_path, bad)
    assert code == 1
    assert "save it as .docx" in answer["error"]
    assert "save it as .docx" in err


def test_unknown_command(monkeypatch, capsys, tmp_path):
    code, answer, _, err = run(monkeypatch, capsys, tmp_path, tmp_path / "x.docx", command="to-pdf")
    assert code == 2 and answer is None
    assert "to-md" in err
