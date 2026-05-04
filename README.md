# markdown_to_pdf

Convert a folder of Markdown files into PDFs, preserving subdirectory structure.

Uses [`markdown`](https://python-markdown.github.io/) to render HTML and [WeasyPrint](https://weasyprint.org/) to produce PDFs with GitHub-flavored styling (headings, tables, fenced code blocks, blockquotes, images).

## Requirements

- Python 3.9+
- WeasyPrint system libraries (macOS): `brew install pango`

## Setup

```bash
cd markdown_to_pdf
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Usage

```bash
# Default: writes PDFs to <input_folder>_pdfs (sibling of the input folder)
.venv/bin/python md_to_pdf.py <input_folder>

# Custom output folder
.venv/bin/python md_to_pdf.py <input_folder> -o <output_folder>
```

Or activate the venv once per shell session:

```bash
source .venv/bin/activate
python md_to_pdf.py notes
python md_to_pdf.py notes -o ./out
```

### Examples

```bash
# notes/ -> notes_pdfs/
python md_to_pdf.py notes

# Recursively converts notes/sub/file.md -> out/sub/file.pdf
python md_to_pdf.py notes -o out
```

## Behavior

- Recursively finds `.md` and `.markdown` files in the input folder.
- Mirrors the input folder's directory tree in the output folder.
- Skips nothing — every Markdown file becomes a PDF with the same relative path.
- Per-file errors are reported but do not stop the run; the script exits non-zero if any file failed.

## Markdown features

Enabled extensions: `fenced_code`, `tables`, `toc`, `codehilite`, `sane_lists`.

## Styling

The PDF stylesheet is embedded in `md_to_pdf.py` as `DEFAULT_CSS`. Edit that constant to change fonts, margins, colors, page size, etc.

## Files

- `md_to_pdf.py` — CLI script
- `requirements.txt` — Python dependencies
- `.venv/` — local virtualenv (gitignored)
