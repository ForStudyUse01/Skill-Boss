#!/usr/bin/env python3
"""Check that a tailored resume adds nothing the master resume does not support.

Usage:
  python check_resume_claims.py --master work/resume_facts.json \
      --tailored work/tailored/acme_sde.json \
      [--keywords "Kubernetes,Go,GraphQL"] [--confirmed "Docker"]

--tailored may be the tailored JSON (build_resume.py input) or the finished
.docx/.pdf/.txt. --keywords is the keyword list taken from the job
description; any of them that appear in the tailored text but not in the
master are reported. --confirmed lists extra facts the user has explicitly
confirmed in conversation (comma separated or @file).

Exit code 0 = no flags, 1 = flags to review, 2 = usage problem.
A clean run is not proof of honesty; read the resume against the master.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claims import check_claims, parse_list  # noqa: E402


def master_text_from(path: Path) -> str:
    if path.suffix.lower() == ".json":
        return json.loads(path.read_text(encoding="utf-8"))["full_text"]
    return path.read_text(encoding="utf-8")


def chunks_from_json(data):
    header = data.get("header", {})
    yield "header", " ".join(str(v) if not isinstance(v, list) else " ".join(v) for v in header.values())
    if data.get("summary"):
        yield "summary", data["summary"]
    for sec in data.get("sections", []):
        title = sec.get("title", "section")
        for n, line in enumerate(sec.get("lines", []), start=1):
            yield f"{title} line {n}", line
        for e_i, entry in enumerate(sec.get("entries", []), start=1):
            head = " ".join(filter(None, [entry.get("heading"), entry.get("subheading"), entry.get("date")]))
            if head:
                yield f"{title} entry {e_i} heading", head
            for b_i, bullet in enumerate(entry.get("bullets", []), start=1):
                yield f"{title} entry {e_i} bullet {b_i}", bullet


def chunks_from_file(path: Path):
    suffix = path.suffix.lower()
    if suffix == ".json":
        yield from chunks_from_json(json.loads(path.read_text(encoding="utf-8")))
        return
    if suffix in (".docx", ".pdf"):
        import extract_resume  # reuse readers

        lines, _ = (extract_resume.read_docx if suffix == ".docx" else extract_resume.read_pdf)(path)
    else:
        lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    for n, ln in enumerate(lines, start=1):
        yield f"line {n}", ln


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--master", required=True, help="resume_facts.json or a text file of the master resume")
    ap.add_argument("--tailored", required=True)
    ap.add_argument("--keywords", help="job-description keywords, comma separated or @file")
    ap.add_argument("--confirmed", help="facts the user confirmed, comma separated or @file")
    args = ap.parse_args()

    master, tailored = Path(args.master), Path(args.tailored)
    for p in (master, tailored):
        if not p.exists():
            print(f"File not found: {p}")
            sys.exit(2)
    issues = check_claims(master_text_from(master), list(chunks_from_file(tailored)),
                          parse_list(args.keywords), parse_list(args.confirmed))
    if not issues:
        print("No unsupported numbers, terms or keywords found. (Heuristic check; still read it against the master.)")
        return
    print(f"{len(issues)} item(s) to review. Remove them, or ask the user to confirm each one:")
    for it in issues:
        print(f"  [{it['type']}] {it['text']!r}  in {it['where']}  ...{it['context'].strip()}...")
    sys.exit(1)


if __name__ == "__main__":
    main()
