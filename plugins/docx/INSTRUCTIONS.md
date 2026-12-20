# docx

A Word document (.docx) as Markdown: a document asset the Canvas shows as text, as it shows any `.md`. No AI, free, nothing leaves the computer.

## When to use it

The creator gives a `.docx`: a script, a brief, a story, a synopsis, notes. The Canvas can't show a .docx (only its name), and its text is what the story skills read. Convert it first, then work from the Markdown.

Not for:

- **An old `.doc`, a `.pages`, an `.odt`, a PDF.** It reads only .docx. Ask the creator to save the file as .docx (Word, Pages, LibreOffice: File → Save As / Export) and give it again.
- **Writing a .docx.** It only reads one.

## How

```bash
reminiscor-director plugin run docx to-md --document asset:<name> --project <p>
```

- `--document`: the .docx, as a project ref (`asset:script`) when the creator has added it, so the Canvas draws a line from the document to its Markdown; a path otherwise.
- `--project <p>` adds the Markdown as a document asset named `docx_<file name>`, or `--asset-name <name>` (`--asset-name script`). The same name again is its next version: after the creator edits the .docx, convert it again under the same name.

The answer gives `words`, and its note says how many headings, tables and pictures were in it and what didn't carry over.

## What comes over

- Headings by Word's Heading styles (Heading 1 is `#`, Title too), bold, italic, bulleted and numbered lists, tables (the first row as the header), links, footnotes and endnotes.
- **Pictures are not kept.** Each is a line `[picture N: its alt text]` where it stood. When one matters (a character sketch, a location photo), ask the creator for it as an image file and add it as a reference.
- Comments and tracked changes: only the document's current text, as Word shows it with changes accepted; comments are left out.
- Fonts, colours, sizes, columns, page breaks, headers and footers are left out.

## Pitfalls

- **"No headings" in the note:** the creator typed titles as bold text, not Word's Heading styles. The text is all there; scene and chapter titles are bold lines, not `#` headings. Read them as titles anyway.
- A table used for layout (a two-column script with the picture on the left and the sound on the right) comes over as a Markdown table: read it row by row.
