#!/usr/bin/env python3
"""Convert all Markdown files in a folder to PDF files."""

import argparse
import sys
from pathlib import Path

import markdown
from weasyprint import HTML, CSS


DEFAULT_CSS = """
@page { size: A4; margin: 2cm; }
body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
    line-height: 1.6;
    color: #24292e;
    font-size: 11pt;
}
h1, h2, h3, h4, h5, h6 { font-weight: 600; margin-top: 1.2em; margin-bottom: 0.5em; }
h1 { font-size: 2em; border-bottom: 1px solid #eaecef; padding-bottom: 0.3em; }
h2 { font-size: 1.5em; border-bottom: 1px solid #eaecef; padding-bottom: 0.3em; }
h3 { font-size: 1.25em; }
code {
    background-color: rgba(27,31,35,0.05);
    padding: 0.2em 0.4em;
    border-radius: 3px;
    font-family: "SFMono-Regular", Consolas, monospace;
    font-size: 90%;
}
pre {
    background-color: #f6f8fa;
    padding: 12px;
    border-radius: 4px;
    overflow-x: auto;
}
pre code { background: transparent; padding: 0; }
blockquote {
    border-left: 4px solid #dfe2e5;
    color: #6a737d;
    padding: 0 1em;
    margin: 0;
}
table { border-collapse: collapse; margin: 1em 0; }
th, td { border: 1px solid #dfe2e5; padding: 6px 12px; }
th { background-color: #f6f8fa; }
img { max-width: 100%; }
a { color: #0366d6; }
"""


def convert_file(md_path: Path, pdf_path: Path) -> None:
    text = md_path.read_text(encoding="utf-8")
    html_body = markdown.markdown(
        text,
        extensions=["fenced_code", "tables", "toc", "codehilite", "sane_lists"],
    )
    html_doc = f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{md_path.stem}</title></head><body>{html_body}</body></html>"
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=html_doc, base_url=str(md_path.parent)).write_pdf(
        str(pdf_path), stylesheets=[CSS(string=DEFAULT_CSS)]
    )


def convert_folder(input_dir: Path, output_dir: Path) -> int:
    if not input_dir.is_dir():
        print(f"Error: input folder not found: {input_dir}", file=sys.stderr)
        return 1

    md_files = sorted(p for p in input_dir.rglob("*") if p.suffix.lower() in {".md", ".markdown"})
    if not md_files:
        print(f"No markdown files found in {input_dir}")
        return 0

    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"Converting {len(md_files)} file(s) → {output_dir}")

    failures = 0
    for md in md_files:
        rel = md.relative_to(input_dir).with_suffix(".pdf")
        out = output_dir / rel
        try:
            convert_file(md, out)
            print(f"  ✓ {md.name} → {out.relative_to(output_dir.parent)}")
        except Exception as e:
            failures += 1
            print(f"  ✗ {md.name}: {e}", file=sys.stderr)

    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert Markdown files in a folder to PDF.")
    parser.add_argument("input_folder", help="Folder containing markdown files")
    parser.add_argument(
        "-o", "--output-folder",
        help="Output folder (default: <input_folder>_pdfs)",
        default=None,
    )
    args = parser.parse_args()

    input_dir = Path(args.input_folder).expanduser().resolve()
    output_dir = (
        Path(args.output_folder).expanduser().resolve()
        if args.output_folder
        else input_dir.parent / f"{input_dir.name}_pdfs"
    )

    return convert_folder(input_dir, output_dir)


if __name__ == "__main__":
    sys.exit(main())
