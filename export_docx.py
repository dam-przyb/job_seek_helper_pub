"""Export a Markdown CV (`cv.md`) to a single-column, ATS-safe DOCX file.

Styling: Calibri 11 pt, 1.27 cm margins, Title + Heading 1 + List Bullet styles,
no tables, no images, no text boxes.

Expected Markdown conventions:
  - `# Name`                          -> centered Title
  - first line after `# Name`         -> centered bold headline
  - second line after `# Name`        -> contact items separated by ` | `
                                         (split across two centered lines; optional
                                         `Phone: `, `Email: `, `Location: `,
                                         `LinkedIn: `, `GitHub: ` prefixes stripped)
  - `## Section`                      -> uppercase Heading 1
  - `### Role | Company | Loc | Date` -> bold subheading kept with next paragraph
  - `- bullet`                        -> List Bullet (`**bold**` inline supported;
                                         under `## Education`, text before ` | ` is bolded)
  - plain lines                       -> body paragraphs (`**bold**` inline supported)

Usage:
  uv run export_docx.py <src_cv.md> <dst_cv.docx>
"""

import argparse
import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt


def add_runs(p, text: str) -> None:
    """Append text runs to a paragraph, rendering **bold** segments."""
    for part in re.split(r"(\*\*[^*]+\*\*)", text):
        if part.startswith("**") and part.endswith("**"):
            p.add_run(part[2:-2]).bold = True
        elif part:
            p.add_run(part)


def centered(doc: Document, text: str, bold: bool = False):
    """Add a centered paragraph with compact trailing spacing."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run(text).bold = bold
    p.paragraph_format.space_after = Pt(2)
    return p


def export_cv(src: Path, dst: Path) -> None:
    """Convert a Markdown CV file to an ATS-safe DOCX file."""
    doc = Document()
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Cm(1.27)
    sec.top_margin = sec.bottom_margin = Cm(1.27)

    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(11)
    # Tighter than Word's default spacing so the CV stays compact.
    doc.styles["Heading 1"].paragraph_format.space_before = Pt(12)
    doc.styles["Heading 1"].paragraph_format.space_after = Pt(3)
    doc.styles["Title"].paragraph_format.space_after = Pt(8)

    section = ""
    header_lines = 0
    for line in src.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        if line.startswith("# "):
            p = doc.add_paragraph(line[2:], style="Title")
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            header_lines = 1
        elif line.startswith("## "):
            section = line[3:]
            doc.add_paragraph(section.upper(), style="Heading 1")
            header_lines = 0
        elif line.startswith("### "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            p.add_run(line[4:]).bold = True
        elif line.startswith("- "):
            text = line[2:]
            p = doc.add_paragraph(style="List Bullet")
            if section == "Education" and " | " in text:
                head, tail = text.split(" | ", 1)
                p.add_run(head).bold = True
                p.add_run(" | " + tail)
            else:
                add_runs(p, text)
        elif header_lines == 1:
            centered(doc, line, bold=True)
            header_lines = 2
        elif header_lines == 2:
            items = [
                re.sub(r"^(Phone|Email|Location|LinkedIn|GitHub): ", "", item)
                for item in line.split(" | ")
            ]
            centered(doc, " | ".join(items[:3]))
            if items[3:]:
                centered(doc, " | ".join(items[3:]))
            header_lines = 0
        else:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            add_runs(p, line)

    dst.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(dst))
    print(f"saved {dst}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Export cv.md to an ATS-safe DOCX file.")
    parser.add_argument("src", type=Path, help="Path to the input Markdown CV (cv.md)")
    parser.add_argument("dst", type=Path, help="Path to the output DOCX file")
    args = parser.parse_args()
    export_cv(args.src, args.dst)


if __name__ == "__main__":
    main()
