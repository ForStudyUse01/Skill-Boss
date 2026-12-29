#!/usr/bin/env python3
"""Lint an email draft before it goes in front of the user.

Draft file (JSON):
{
  "to": "careers@company.example",
  "subject": "...",
  "body": "...",
  "attachments": ["/path/resume.pdf"],
  "attachment_status": "attached" | "manual" | "none"
}

attachment_status says what is TRUE about the draft:
  attached  the file really is attached to the draft (.eml built by make_eml_drafts.py,
            or a Gmail draft whose attachment you confirmed)
  manual    the user must attach it themselves
  none      no resume goes with this email

An optional "personalization_source" (a URL you verified) allows a sentence such as
"I read your engineering blog"; without it that sentence is an ERROR.

Exit 1 only for ERRORs; WARNs are printed for the model and user to judge.

Checks: unfilled [placeholders]; subject present and sensible; the body must not
claim an attachment unless one is really attached; no unverifiable personal
claims ("I read your blog"); length; optional invented-fact check against the
master resume (--master). Optional keys "company" and "job_title" tell the
checker which names come from the job posting rather than the resume.

Usage:
  python check_draft.py draft.json [more.json ...] [--master resume_facts.json] [--keywords "Kubernetes,Go"]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claims import check_claims, parse_list  # noqa: E402
from _common import check_email  # noqa: E402

ATTACH_CLAIM = re.compile(r"\b(attached|attaching|i have attached|i've attached|enclosed|pfa|please find (?:my|the) (?:resume|cv)|find attached)\b", re.I)
PLACEHOLDER = re.compile(r"\[[^\]\n]{1,80}\]|\{\{[^}]+\}\}|<[A-Z][A-Za-z _-]{2,40}>|\bTODO\b|\bTBD\b|XXX+")
PERSONAL_CLAIM = re.compile(r"\bI (?:read|saw|watched|followed|loved|admire|noticed|heard)\b[^.]{0,60}\b(?:your|the company'?s|you)\b", re.I)
GREETING_WORDS = ("Dear Hiring Team Hello Hi Sir Madam Regards Sincerely Thanks Thank Best Warm Kind "
                  "Recruitment Recruiter Manager Talent Acquisition Team Greetings Respected")
SPAMMY = re.compile(r"\b(urgent|act now|guaranteed|100%|free money|!!+)\b|\$\$", re.I)


def lint(draft, master_text=None, confirmed=None, keywords=None):
    problems = []
    to = draft.get("to", "")
    email, errs = check_email(to)
    if not email:
        problems.append(("ERROR", f"recipient address invalid: {errs}"))
    subject = (draft.get("subject") or "").strip()
    body = draft.get("body") or ""
    if not subject:
        problems.append(("ERROR", "missing subject"))
    else:
        if len(subject) > 90:
            problems.append(("WARN", f"subject is {len(subject)} characters; aim for under 70"))
        if subject.isupper() or SPAMMY.search(subject):
            problems.append(("WARN", "subject looks spammy (all caps, hype words or repeated punctuation)"))
        for m in PLACEHOLDER.findall(subject):
            problems.append(("ERROR", f"unfilled placeholder in subject: {m}"))
    for m in PLACEHOLDER.findall(body):
        problems.append(("ERROR", f"unfilled placeholder in body: {m}"))
    status = draft.get("attachment_status", "none")
    atts = draft.get("attachments", []) or []
    if status not in ("attached", "manual", "none"):
        problems.append(("ERROR", "attachment_status must be attached, manual or none"))
    if ATTACH_CLAIM.search(body) and status != "attached":
        problems.append(("ERROR", f"body claims an attachment but attachment_status is '{status}'. Remove the claim or really attach the file."))
    if status == "attached":
        if not atts:
            problems.append(("ERROR", "attachment_status is 'attached' but no files are listed"))
        for a in atts:
            if not Path(a).exists():
                problems.append(("ERROR", f"attachment file does not exist: {a}"))
    if status == "manual" and not atts:
        problems.append(("WARN", "manual attachment: list the file the user should attach so the tracker records it"))
    words = len(body.split())
    if words > 220:
        problems.append(("WARN", f"body is {words} words; recruiters skim, aim for under 180"))
    if words < 40:
        problems.append(("WARN", f"body is only {words} words; it may be too thin to be useful"))
    for m in PERSONAL_CLAIM.finditer(body):
        if draft.get("personalization_source"):
            problems.append(("WARN", f"personal claim '{m.group(0)}' relies on {draft['personalization_source']}; confirm that page really says it."))
        else:
            problems.append(("ERROR", f"unverified personal claim '{m.group(0)}'. Add \"personalization_source\": URL after verifying it, or remove the sentence."))
    if master_text:
        # the company and job title come from the job posting, not the resume
        allowed = list(confirmed or []) + [draft.get("company", ""), draft.get("job_title", ""), GREETING_WORDS]
        for it in check_claims(master_text, [("body", body)], keywords, allowed):
            sev = "WARN" if it["type"] == "NEW_TERM" else "ERROR"
            problems.append((sev, f"{it['type']} '{it['text']}' in the email is not in the master resume or the job/company details. Remove it, or confirm it with the user."))
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("drafts", nargs="+")
    ap.add_argument("--master")
    ap.add_argument("--confirmed")
    ap.add_argument("--keywords", help="job-description keywords that must not appear unless the master supports them")
    args = ap.parse_args()
    master_text = None
    if args.master:
        p = Path(args.master)
        master_text = json.loads(p.read_text(encoding="utf-8"))["full_text"] if p.suffix == ".json" else p.read_text(encoding="utf-8")
    confirmed = parse_list(args.confirmed)
    keywords = parse_list(args.keywords)
    worst = 0
    for path in args.drafts:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        items = data if isinstance(data, list) else [data]
        for n, draft in enumerate(items, start=1):
            label = f"{path}" + (f"[{n}]" if isinstance(data, list) else "")
            problems = lint(draft, master_text, confirmed, keywords)
            if not problems:
                print(f"OK    {label}")
                continue
            has_error = any(sev == "ERROR" for sev, _ in problems)
            worst = max(worst, 1 if has_error else 0)
            print(f"{'FAIL' if has_error else 'WARN'}  {label}")
            for sev, msg in problems:
                print(f"      {sev}: {msg}")
    sys.exit(worst)


if __name__ == "__main__":
    main()
