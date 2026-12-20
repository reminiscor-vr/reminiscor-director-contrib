# SPDX-License-Identifier: Apache-2.0
"""The docx plugin's program: one JSON request on stdin, one JSON answer on
stdout (reminiscor-director plugin API 1), its log on stderr.

- **to-md**: a Word document (.docx) as Markdown. mammoth reads the document
  into clean HTML by its styles (Heading 1 is a heading, not big bold text),
  markdownify writes that HTML as Markdown. Pictures are not kept: each is a
  marked place with its alt text, so the Markdown stays text.
"""

from __future__ import annotations

import json
import re
import sys
import zipfile
from pathlib import Path

import mammoth
from markdownify import markdownify

# Word's own styles mammoth leaves as plain paragraphs, given their meaning.
STYLE_MAP = """
p[style-name='Title'] => h1:fresh
p[style-name='Subtitle'] => h2:fresh
p[style-name='Quote'] => blockquote > p:fresh
p[style-name='Intense Quote'] => blockquote > p:fresh
"""


class Refused(Exception):
    """Something the creator or Claude can fix; its text is the answer's error."""


def _slug(stem: str) -> str:
    s = re.sub(r"[^\w\-]+", "_", stem, flags=re.UNICODE).strip("_")
    return s or "document"


def convert(src: Path) -> tuple[str, dict]:
    """The document as Markdown, and what was in it: words, headings,
    tables, pictures and mammoth's warnings."""
    if src.suffix.lower() == ".doc" or not zipfile.is_zipfile(src):
        raise Refused(f"{src.name} is no .docx (a Word 2007+ file is a zip inside); "
                      "an old .doc or a .pages: save it as .docx in Word, Pages or LibreOffice first")
    pictures = 0

    def picture(image):
        nonlocal pictures
        pictures += 1
        alt = (image.alt_text or "").strip()
        return {"alt": f"picture {pictures}" + (f": {alt}" if alt else ""), "src": f"#picture-{pictures}"}

    try:
        with src.open("rb") as f:
            result = mammoth.convert_to_html(f, style_map=STYLE_MAP,
                                             convert_image=mammoth.images.img_element(picture))
    except (KeyError, zipfile.BadZipFile, ValueError) as e:
        raise Refused(f"{src.name} could not be read as a Word document: {e}") from None
    html = result.value
    md = markdownify(html, heading_style="ATX", bullets="-", strip=["span"], table_infer_header=True)
    # a picture as a line of text: [picture 2: a map of the town]
    md = re.sub(r"!\[([^\]]*)\]\(#picture-\d+\)", r"[\1]", md)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    facts = {
        "words": len(re.findall(r"\w+", re.sub(r"[#*_|>\[\]()-]", " ", md), flags=re.UNICODE)),
        "headings": len(re.findall(r"<h[1-6]\b", html)),
        "tables": len(re.findall(r"<table\b", html)),
        "pictures": pictures,
        "warnings": [m.message for m in result.messages if m.type == "warning"],
    }
    return md, facts


def _note(name: str, facts: dict) -> str:
    parts = [f"{name}: {facts['words']} words", f"{facts['headings']} headings"]
    if facts["tables"]:
        parts.append(f"{facts['tables']} tables")
    note = ", ".join(parts) + "."
    if facts["pictures"]:
        note += (f" {facts['pictures']} pictures not kept: each is a line [picture N: its alt text];"
                 " add the ones that matter to the project as images from the document.")
    if not facts["headings"]:
        note += " No headings: the document's titles were typed as plain bold text, not Word's Heading styles."
    if facts["warnings"]:
        shown = facts["warnings"][:5]
        note += " Not carried over: " + "; ".join(shown) + (f" (and {len(facts['warnings']) - 5} more)" if len(facts["warnings"]) > 5 else "") + "."
    return note[:2000]


def to_md(inputs: dict, out_dir: Path) -> dict:
    src = Path(inputs["document"])
    md, facts = convert(src)
    if not md.strip():
        raise Refused(f"{src.name} has no text")
    dst = out_dir / f"{_slug(src.stem)}.md"
    dst.write_text(md, encoding="utf-8")
    print(f"{src} -> {dst}: {facts}", file=sys.stderr)
    return {"outputs": {"markdown": dst.name, "words": facts["words"]}, "note": _note(src.name, facts)}


def main() -> int:
    req = json.loads(sys.stdin.read())
    out = Path(req["out_dir"])
    if req.get("command") != "to-md":
        print(f"docx: no command {req.get('command')!r}; it has: to-md", file=sys.stderr)
        return 2
    try:
        answer = to_md(req["inputs"], out)
    except Refused as e:
        print(f"docx: {e}", file=sys.stderr)
        print(json.dumps({"error": f"docx: {e}"}))
        return 1
    print(json.dumps(answer, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
