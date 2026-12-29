#!/usr/bin/env python3
"""Turn approved drafts into files you open and send yourself.

For every draft this writes:
  * <id>_<company>.eml  - a real email file with the resume attached and the
    "X-Unsent: 1" header, so Outlook (and most desktop clients) open it as an
    unsent compose window. Thunderbird/Apple Mail: open it, then use
    "Edit as New" / "Send Again".
  * drafts_for_review.md - the same drafts as copy-paste text, for Gmail on the
    web (which cannot open .eml files as a compose window).

This script only writes files on disk. It does not import smtplib, does not
open a socket and cannot send anything.

Input JSON: a list of
  {"id": "...", "company": "...", "from": "(optional)", "to": "...",
   "subject": "...", "body": "...", "attachments": ["/path/resume.pdf"]}

Usage:
  python make_eml_drafts.py drafts.json --out-dir ./drafts
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
import sys
from email.message import EmailMessage
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import check_email  # noqa: E402


def slug(text):
    return re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-")[:40] or "draft"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("drafts_json")
    ap.add_argument("--out-dir", default="./drafts")
    args = ap.parse_args()

    drafts = json.loads(Path(args.drafts_json).read_text(encoding="utf-8"))
    if isinstance(drafts, dict):
        drafts = [drafts]
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    review = ["# Drafts for review (NOT SENT)", "",
              "Nothing here has been sent. Copy each draft into your mail client, attach the listed file yourself, and send only if you are happy with it.", ""]
    results = []
    for d in drafts:
        email, errs = check_email(d.get("to", ""))
        if not email:
            raise SystemExit(f"Draft {d.get('id')}: invalid recipient {d.get('to')!r}: {errs}")
        missing = [a for a in d.get("attachments", []) if not Path(a).exists()]
        if missing:
            raise SystemExit(f"Draft {d.get('id')}: attachment not found: {missing}. Not writing a draft that would claim an attachment it lacks.")
        msg = EmailMessage()
        if d.get("from"):
            msg["From"] = d["from"]
        msg["To"] = email
        msg["Subject"] = d["subject"]
        msg["X-Unsent"] = "1"
        msg.set_content(d["body"])
        for a in d.get("attachments", []):
            ctype = mimetypes.guess_type(a)[0] or "application/octet-stream"
            main_t, sub_t = ctype.split("/", 1)
            msg.add_attachment(Path(a).read_bytes(), maintype=main_t, subtype=sub_t, filename=Path(a).name)
        path = out / f"{slug(str(d.get('id', 'x')))}_{slug(d.get('company', ''))}.eml"
        path.write_bytes(bytes(msg))
        results.append(str(path))
        review += [f"## {d.get('company', '')} ({d.get('id', '')})", f"**To:** {email}", f"**Subject:** {d['subject']}",
                   f"**Attach manually:** {', '.join(Path(a).name for a in d.get('attachments', [])) or 'nothing'}", "",
                   d["body"], "", "---", ""]
    (out / "drafts_for_review.md").write_text("\n".join(review), encoding="utf-8")
    print(f"Wrote {len(results)} .eml draft(s) and drafts_for_review.md to {out}  (nothing sent)")
    for r in results:
        print("  " + r)


if __name__ == "__main__":
    main()
