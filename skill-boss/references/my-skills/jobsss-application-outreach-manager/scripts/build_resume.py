#!/usr/bin/env python3
"""Build a plain, ATS-friendly resume (DOCX, optionally PDF) from tailored JSON.

Layout rules that keep parsers happy: one column, no tables, no text boxes,
no images or icons, real Word bullets, standard section titles, one font
(Times New Roman by default), black text, standard margins.

Input JSON:
{
  "header": {"name": "...", "email": "...", "phone": "...", "location": "...", "links": ["..."]},
  "summary": "optional, 2 lines max",
  "sections": [
    {"title": "Education", "entries": [
        {"heading": "Institute, Degree", "subheading": "optional", "date": "optional", "bullets": ["..."]}]},
    {"title": "Skills", "lines": ["Languages: ...", "Tools: ..."]}
  ]
}

Usage:
  python build_resume.py tailored.json --out resume_acme.docx [--pdf]
         [--font "Times New Roman"] [--size 11] [--margin 1.0]

PDF needs LibreOffice (soffice) on this machine; if it is missing the DOCX is
still written and you are told how to export the PDF yourself. The master
resume is never an input or output of this script.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx import Document  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT  # noqa: E402
from docx.oxml import OxmlElement  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402
from docx.shared import Inches, Pt, RGBColor  # noqa: E402

STANDARD_TITLES = {"summary", "education", "skills", "technical skills", "experience", "work experience",
                   "internships", "internship experience", "projects", "achievements", "certifications",
                   "awards", "publications", "extracurricular activities", "positions of responsibility"}


def set_font(run, font, size, bold=False, italic=False):
    run.font.name = font
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)


def bottom_border(paragraph):
    ppr = paragraph._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "1"), ("w:color", "000000")):
        bottom.set(qn(k), v)
    borders.append(bottom)
    ppr.append(borders)


def build(data, out_path, font, size, margin):
    doc = Document()
    for s in doc.sections:
        s.left_margin = s.right_margin = Inches(margin)
        s.top_margin = s.bottom_margin = Inches(margin)
    normal = doc.styles["Normal"]
    normal.font.name = font
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), font)
    normal.font.size = Pt(size)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.space_before = Pt(0)

    header = data.get("header", {})
    name = header.get("name", "").strip()
    if not name:
        raise SystemExit("header.name is required")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(p.add_run(name), font, size + 5, bold=True)
    contact_bits = [header.get(k, "") for k in ("email", "phone", "location")] + list(header.get("links", []))
    contact_bits = [c for c in contact_bits if c]
    if contact_bits:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_font(p.add_run(" | ".join(contact_bits)), font, size - 1)

    usable_width = doc.sections[0].page_width - doc.sections[0].left_margin - doc.sections[0].right_margin

    def section_title(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(9)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        set_font(p.add_run(title.upper()), font, size, bold=True)
        bottom_border(p)

    if data.get("summary"):
        section_title("Summary")
        p = doc.add_paragraph()
        set_font(p.add_run(data["summary"]), font, size)

    warnings = []
    for sec in data.get("sections", []):
        title = sec["title"]
        if title.strip().lower() not in STANDARD_TITLES:
            warnings.append(f"Non-standard section title '{title}': ATS parsers recognise Education, Skills, Experience, Projects, Achievements, Certifications.")
        section_title(title)
        for line in sec.get("lines", []):
            p = doc.add_paragraph()
            if ":" in line and len(line.split(":", 1)[0]) <= 30:
                label, rest = line.split(":", 1)
                set_font(p.add_run(label + ":"), font, size, bold=True)
                set_font(p.add_run(rest), font, size)
            else:
                set_font(p.add_run(line), font, size)
        for entry in sec.get("entries", []):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.keep_with_next = bool(entry.get("bullets"))
            set_font(p.add_run(entry.get("heading", "")), font, size, bold=True)
            if entry.get("date"):
                p.paragraph_format.tab_stops.add_tab_stop(usable_width, WD_TAB_ALIGNMENT.RIGHT)
                set_font(p.add_run("\t" + entry["date"]), font, size)
            if entry.get("subheading"):
                p2 = doc.add_paragraph()
                set_font(p2.add_run(entry["subheading"]), font, size, italic=True)
            for bullet in entry.get("bullets", []):
                bp = doc.add_paragraph(style="List Bullet")
                bp.paragraph_format.left_indent = Inches(0.25)
                bp.paragraph_format.first_line_indent = Inches(-0.2)
                set_font(bp.add_run(bullet), font, size)

    cp = doc.core_properties
    cp.author = name
    cp.last_modified_by = name
    cp.title = f"{name} - Resume"
    cp.comments = ""
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))
    return warnings


def to_pdf(docx_path: Path):
    """Return (pdf_path or None, message)."""
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    if not exe:
        return None, "LibreOffice not found: open the DOCX in Word and use Save As > PDF."
    with tempfile.TemporaryDirectory() as profile:
        cmd = [exe, f"-env:UserInstallation=file://{profile}", "--headless", "--convert-to", "pdf",
               "--outdir", str(docx_path.parent), str(docx_path)]
        try:
            subprocess.run(cmd, check=True, capture_output=True, timeout=120)
        except Exception as exc:
            return None, f"PDF conversion failed ({exc}). Open the DOCX in Word and Save As PDF."
    pdf = docx_path.with_suffix(".pdf")
    return (pdf, "ok") if pdf.exists() else (None, "PDF conversion produced no file.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tailored_json")
    ap.add_argument("--out", required=True, help="output .docx path")
    ap.add_argument("--pdf", action="store_true")
    ap.add_argument("--font", default="Times New Roman")
    ap.add_argument("--size", type=float, default=11)
    ap.add_argument("--margin", type=float, default=1.0, help="inches")
    args = ap.parse_args()

    data = json.loads(Path(args.tailored_json).read_text(encoding="utf-8"))
    warnings = build(data, args.out, args.font, args.size, args.margin)
    print(f"Wrote {args.out}")
    for w in warnings:
        print(f"WARNING: {w}")
    if args.pdf:
        pdf, msg = to_pdf(Path(args.out))
        if pdf:
            try:
                from pypdf import PdfReader

                pages = len(PdfReader(str(pdf)).pages)
                print(f"Wrote {pdf} ({pages} page{'s' if pages != 1 else ''})")
                if pages > 1:
                    print("NOTE: more than one page. For a fresher resume, one page is usually best; trim or ask the user what to cut.")
            except Exception:
                print(f"Wrote {pdf}")
        else:
            print(f"PDF not created: {msg}")


if __name__ == "__main__":
    main()
