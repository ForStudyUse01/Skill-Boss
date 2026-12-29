#!/usr/bin/env python3
"""Read a master resume (PDF, DOCX, TXT) into a structured, source-faithful fact bank.

The master file is opened read-only and never written. Output:

  resume_facts.json   header/contact info, sections split into items, full text,
                      SHA-256 of the master (so tracker.py can prove it is unchanged)
  resume_text.txt     plain text, for quick searching

Everything downstream (tailoring, claim checks) works from this fact bank, so
if a fact is not here, it must be asked about, not invented.

Usage:
  python extract_resume.py MASTER.pdf|MASTER.docx --out-dir ./work
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import norm, sha256_file  # noqa: E402

SECTION_ALIASES = {
    "summary": ["summary", "professional summary", "profile", "objective", "career objective", "about me"],
    "education": ["education", "academic background", "academics", "educational qualification",
                  "educational qualifications", "academic qualifications"],
    "skills": ["skills", "technical skills", "key skills", "core competencies", "skills and tools",
               "technologies", "tools and technologies", "skills summary"],
    "experience": ["experience", "work experience", "professional experience", "internships",
                   "internship", "internship experience", "employment", "work history"],
    "projects": ["projects", "academic projects", "personal projects", "key projects", "project work"],
    "achievements": ["achievements", "awards", "honors", "honours", "accomplishments",
                     "awards and achievements", "achievements and awards", "extracurricular",
                     "extracurricular activities", "positions of responsibility", "leadership"],
    "certifications": ["certifications", "certificates", "courses", "licenses", "training",
                       "courses and certifications"],
    "publications": ["publications", "research", "papers"],
}
HEADING_LOOKUP = {a: key for key, names in SECTION_ALIASES.items() for a in names}
BULLET_RE = re.compile("^\\s*[•●▪■‣⁃∙·-*\\-–—]+\\s*")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?<!\d)(?:\+?\d{1,3}[\s-]?)?(?:\(?\d{3,5}\)?[\s-]?)?\d{3,5}[\s-]?\d{4,6}(?!\d)")
LINK_RE = re.compile(r"(?:https?://|www\.)\S+|(?:linkedin\.com|github\.com)/\S+", re.I)


def read_docx(path):
    from docx import Document
    from docx.oxml.ns import qn
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    doc = Document(str(path))
    lines = []
    for sec in doc.sections[:1]:  # contact details sometimes live in the page header
        for p in sec.header.paragraphs:
            if norm(p.text):
                lines.append(norm(p.text))
    for child in doc.element.body.iterchildren():
        if child.tag == qn("w:p"):
            text = Paragraph(child, doc).text
            if norm(text):
                lines.append(text.strip())
        elif child.tag == qn("w:tbl"):
            for row in Table(child, doc).rows:
                seen, cells = set(), []
                for cell in row.cells:
                    t = norm(cell.text)
                    if t and id(cell._tc) not in seen:
                        seen.add(id(cell._tc))
                        cells.append(t)
                if cells:
                    lines.append(" | ".join(cells))
    return lines, []


def read_pdf(path):
    warnings = []
    text = ""
    try:
        import pdfplumber

        with pdfplumber.open(str(path)) as pdf:
            text = "\n".join((page.extract_text() or "") for page in pdf.pages)
    except Exception as exc:  # fall back to pypdf
        warnings.append(f"pdfplumber failed ({exc}); trying pypdf")
    if not norm(text):
        try:
            from pypdf import PdfReader

            text = "\n".join((page.extract_text() or "") for page in PdfReader(str(path)).pages)
        except Exception as exc:
            warnings.append(f"pypdf failed ({exc})")
    if not norm(text):
        raise SystemExit(
            "No text could be extracted. This looks like a scanned/image PDF. OCR is not part of this skill; "
            "please provide the DOCX version or paste the text."
        )
    lines = [ln.rstrip() for ln in text.splitlines() if norm(ln)]
    return lines, warnings


def heading_key(line):
    cleaned = re.sub(r"[^a-z& ]+", " ", line.lower()).replace("&", "and")
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    if len(line) <= 45 and cleaned in HEADING_LOOKUP:
        return HEADING_LOOKUP[cleaned]
    return None


def merge_wrapped(lines):
    """Join PDF-wrapped continuation lines onto the bullet they belong to."""
    merged = []
    for ln in lines:
        is_bullet = bool(BULLET_RE.match(ln))
        if merged and not is_bullet and not heading_key(ln):
            prev = merged[-1]
            continuation = ln[:1].islower() or prev.rstrip().endswith((",", "and", "with", "using", "of", "to", "for", "in", "&"))
            if continuation and BULLET_RE.match(prev) or (continuation and len(prev) > 60 and not prev.rstrip().endswith(".")):
                merged[-1] = prev.rstrip() + " " + ln.strip()
                continue
        merged.append(ln)
    return merged


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("resume")
    ap.add_argument("--out-dir", default="./work")
    args = ap.parse_args()

    path = Path(args.resume)
    if not path.exists():
        raise SystemExit(f"File not found: {path}")
    suffix = path.suffix.lower()
    if suffix == ".docx":
        lines, warnings = read_docx(path)
    elif suffix == ".pdf":
        lines, warnings = read_pdf(path)
    elif suffix in (".txt", ".md"):
        lines, warnings = [ln for ln in path.read_text(encoding="utf-8", errors="replace").splitlines() if norm(ln)], []
    else:
        raise SystemExit("Supported formats: .pdf, .docx, .txt")

    lines = merge_wrapped(lines)
    full_text = "\n".join(lines)

    header, sections, current = [], {}, None
    for ln in lines:
        key = heading_key(ln)
        if key:
            current = key
            sections.setdefault(current, [])
            continue
        if current is None:
            header.append(ln)
        else:
            sections[current].append(ln)

    items = {}
    for key, content in sections.items():
        items[key] = [{"id": f"{key}-{i}", "text": BULLET_RE.sub("", ln).strip(), "bullet": bool(BULLET_RE.match(ln))}
                      for i, ln in enumerate(content, start=1)]

    if len(items) < 2:
        warnings.append("Fewer than 2 standard sections detected; the layout may be multi-column or unusual. Review resume_text.txt by eye.")
    if "education" not in items:
        warnings.append("No Education section detected.")
    contact = {
        "emails": sorted(set(EMAIL_RE.findall(full_text))),
        "phones": sorted({norm(p) for p in PHONE_RE.findall("\n".join(header[:6])) if len(re.sub(r"\D", "", p)) >= 10}),
        "links": sorted(set(m.rstrip(".,;)") for m in LINK_RE.findall(full_text))),
    }
    out = {
        "source": str(path), "format": suffix.lstrip("."), "sha256": sha256_file(path),
        "extracted_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
        "name_guess": header[0] if header else "", "header_lines": header, "contact": contact,
        "sections": items, "full_text": full_text, "warnings": warnings,
    }
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "resume_facts.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    (out_dir / "resume_text.txt").write_text(full_text, encoding="utf-8")

    print(f"Read {path.name} ({suffix.lstrip('.')}), sha256 {out['sha256'][:16]}...  (file untouched)")
    print("Sections found: " + (", ".join(f"{k} ({len(v)} lines)" for k, v in items.items()) or "none"))
    print(f"Name guess: {out['name_guess']!r}   emails: {contact['emails']}   phones: {contact['phones']}")
    for w in warnings:
        print(f"WARNING: {w}")
    print(f"Wrote {out_dir}/resume_facts.json and resume_text.txt")


if __name__ == "__main__":
    main()
