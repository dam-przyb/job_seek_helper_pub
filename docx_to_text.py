"""Extract paragraphs from a DOCX file to verify ATS reading order and encoding.

Usage:
  uv run docx_to_text.py <file.docx>
"""

import argparse
import sys
from pathlib import Path

from docx import Document


def extract_text(path: Path) -> None:
    """Print each non-empty paragraph, prefixing Title and Heading styles."""
    doc = Document(str(path))
    for p in doc.paragraphs:
        text = p.text.strip()
        if not text:
            continue
        style_name = p.style.name if p.style else ""
        if style_name == "Title" or style_name.startswith("Heading"):
            print(f"[{style_name}] {text}")
        else:
            print(text)


def main() -> None:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(
        description="Print paragraphs from a DOCX file to verify ATS parse order."
    )
    parser.add_argument("docx_file", type=Path, help="Path to the DOCX file to inspect")
    args = parser.parse_args()
    extract_text(args.docx_file)


if __name__ == "__main__":
    main()
