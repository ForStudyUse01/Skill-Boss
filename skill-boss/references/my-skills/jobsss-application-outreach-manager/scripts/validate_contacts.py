#!/usr/bin/env python3
"""Validate and organise a spreadsheet of companies and contact emails.

Reads .xlsx/.csv, maps the columns, checks every email address, finds
duplicates, screens job locations (China, North Korea and the United States
are excluded), ranks emails (careers > jobs > recruiting > hr > other) and
writes:

  contacts_clean.csv       rows that can move on (status ok or review)
  contacts_excluded.csv    rows removed, with the reason
  validation_report.json   counts, header mapping and every flag

The input file is only read, never modified. This script performs no network
lookups, so it cannot prove an address exists; it only checks the format.

Usage:
  python validate_contacts.py INPUT.xlsx --out-dir ./work [--sheet NAME]
         [--map company="Firm Name" --map email="HR Mail"]
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import (  # noqa: E402
    FREEMAIL, check_email, classify_email, classify_location, contact_id, domain_of,
    norm, norm_company, norm_key, read_table, registrable, safe_cell, sha256_file, split_emails,
)

ALIASES = {
    "company": ["company", "company name", "organization", "organisation", "employer", "firm", "org"],
    "email": ["email", "e-mail", "email address", "contact email", "hr email", "careers email", "mail", "emails"],
    "contact_name": ["contact", "contact name", "name", "recruiter", "hr name", "contact person"],
    "job_title": ["job title", "title", "role", "position", "job", "designation", "opening"],
    "job_url": ["job url", "job link", "apply link", "posting", "job posting", "careers url", "application url", "url", "link"],
    "location": ["location", "job location", "city", "office", "place", "country"],
    "website": ["website", "company website", "site", "domain", "web"],
    "linkedin": ["linkedin", "linkedin url", "linkedin page"],
    "notes": ["notes", "comments", "remarks", "note"],
}

OUT_FIELDS = [
    "contact_id", "source_row", "company", "contact_name", "email", "email_type", "email_priority",
    "job_title", "job_url", "location", "location_status", "website", "linkedin", "notes",
    "validation_status", "flags",
]


def map_headers(headers, overrides):
    mapping = {}
    used = set()
    lowered = [h.lower().strip() for h in headers]
    for field, name in overrides.items():
        if name.lower() in lowered:
            idx = lowered.index(name.lower())
            mapping[field] = idx
            used.add(idx)
        else:
            raise SystemExit(f"--map {field}={name}: no such column. Columns found: {headers}")
    for field, names in ALIASES.items():
        if field in mapping:
            continue
        for alias in names:
            if alias in lowered and lowered.index(alias) not in used:
                idx = lowered.index(alias)
                mapping[field] = idx
                used.add(idx)
                break
    return mapping, used


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--out-dir", default="./work")
    ap.add_argument("--sheet")
    ap.add_argument("--map", action="append", default=[], metavar="FIELD=COLUMN")
    args = ap.parse_args()

    overrides = {}
    for item in args.map:
        if "=" not in item:
            raise SystemExit("--map expects FIELD=COLUMN")
        k, v = item.split("=", 1)
        if k not in ALIASES:
            raise SystemExit(f"Unknown field {k}. Choose from: {', '.join(ALIASES)}")
        overrides[k] = v

    headers, rows, header_row = read_table(args.input, args.sheet)
    mapping, used = map_headers(headers, overrides)
    if "email" not in mapping or "company" not in mapping:
        raise SystemExit(
            "Could not find a company column and an email column. "
            f"Columns found: {headers}. Re-run with --map company=<col> --map email=<col>."
        )

    def cell(row, field):
        idx = mapping.get(field)
        return norm(row[idx]) if idx is not None and idx < len(row) else ""

    records = []
    for offset, row in enumerate(rows):
        source_row = header_row + 1 + offset
        company = cell(row, "company")
        raw_email = cell(row, "email")
        emails = split_emails(raw_email) or [""]
        for n, raw in enumerate(emails):
            rec = {
                "source_row": source_row, "company": company, "contact_name": cell(row, "contact_name"),
                "job_title": cell(row, "job_title"), "job_url": cell(row, "job_url"),
                "location": cell(row, "location"), "website": cell(row, "website"),
                "linkedin": cell(row, "linkedin"), "notes": cell(row, "notes"),
                "raw_email": raw, "hard": [], "warn": [],
            }
            if len(emails) > 1:
                rec["warn"].append("multiple_emails_in_cell: split into separate rows; pick one per company")
            if not company:
                rec["hard"].append("missing_company")
            email, problems = check_email(raw)
            rec["email"] = email or raw
            for p in problems:
                (rec["hard"] if p.startswith(("invalid_email", "missing_email")) else rec["warn"]).append(p)
            if email:
                prio, label = classify_email(email)
                rec["email_priority"], rec["email_type"] = prio, label
                if label == "noreply":
                    rec["hard"].append("noreply_address: nobody reads this mailbox")
                if label == "generic":
                    rec["warn"].append("generic_mailbox: low priority; look for a careers/jobs/recruiting address")
                dom = domain_of(email)
                if dom in FREEMAIL:
                    rec["warn"].append("freemail_domain: confirm this really is the company's published contact")
                if dom.endswith(".cn") or dom.endswith(".kp"):
                    rec["warn"].append("cn_or_kp_domain: company may be based in an excluded country; check the job location")
                site = rec["website"]
                if site and registrable(site) != registrable(dom) and dom not in FREEMAIL:
                    rec["warn"].append(f"domain_mismatch: email domain {dom} differs from website {registrable(site)}")
            else:
                rec["email_priority"], rec["email_type"] = "", ""
            status, reason = classify_location(rec["location"])
            rec["location_status"] = status
            if status == "excluded":
                rec["hard"].append(f"blocked_location: {reason}")
            elif status == "review":
                rec["warn"].append(f"location_review: {reason}")
            elif status == "unknown":
                rec["warn"].append("location_unknown: verify the job location before drafting")
            records.append(rec)

    # ---- duplicates -------------------------------------------------------
    first_by_key = {}
    for rec in records:
        if rec["hard"] or not rec["email"]:
            continue
        key = (rec["email"], norm_key(rec["job_title"]))
        if key in first_by_key:
            rec["hard"].append(f"duplicate_email: same address and role as source row {first_by_key[key]}")
        else:
            first_by_key[key] = rec["source_row"]
    emails_seen = defaultdict(set)
    for rec in records:
        if not rec["hard"] and rec["email"]:
            emails_seen[rec["email"]].add(norm_key(rec["job_title"]))
    for rec in records:
        if not rec["hard"] and len(emails_seen.get(rec["email"], ())) > 1:
            rec["warn"].append("same_email_multiple_roles: send one email, not one per role")
    listing_seen = {}
    for rec in records:
        if rec["hard"]:
            continue
        lkey = (norm_company(rec["company"]), norm_key(rec["job_title"]), norm_key(rec["location"]))
        if rec["job_title"] and lkey in listing_seen and listing_seen[lkey] != rec["source_row"]:
            rec["warn"].append(f"duplicate_job_listing: same company, role and location as source row {listing_seen[lkey]}")
        else:
            listing_seen.setdefault(lkey, rec["source_row"])
    per_company = defaultdict(list)
    for rec in records:
        if not rec["hard"]:
            per_company[norm_company(rec["company"])].append(rec)
    for recs in per_company.values():
        if len({r["email"] for r in recs}) > 1:
            for r in recs:
                r["warn"].append("multi_contact_company: contact one address per company unless you decide otherwise")

    # ---- outputs ----------------------------------------------------------
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    clean, excluded = [], []
    for rec in records:
        rec["contact_id"] = contact_id(rec["company"], rec["email"], rec["job_title"], rec["job_url"])
        rec["validation_status"] = "excluded" if rec["hard"] else ("review" if rec["warn"] else "ok")
        rec["flags"] = " | ".join(rec["hard"] + rec["warn"])
        (excluded if rec["hard"] else clean).append(rec)
    clean.sort(key=lambda r: (r["email_priority"] if r["email_priority"] != "" else 9, r["source_row"]))

    def write(path, recs):
        with open(path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=OUT_FIELDS, extrasaction="ignore")
            w.writeheader()
            # untrusted cells: stop spreadsheet apps from running =formulas
            w.writerows([{k: safe_cell(v) for k, v in rec.items()} for rec in recs])

    write(out_dir / "contacts_clean.csv", clean)
    write(out_dir / "contacts_excluded.csv", excluded)

    reasons = defaultdict(int)
    for rec in records:
        for flag in rec["hard"] + rec["warn"]:
            reasons[flag.split(":")[0]] += 1
    report = {
        "input": str(args.input), "input_sha256": sha256_file(args.input),
        "header_row": header_row,
        "header_mapping": {f: headers[i] for f, i in mapping.items()},
        "unmapped_columns": [h for i, h in enumerate(headers) if i not in used and h],
        "rows_read": len(rows), "records": len(records),
        "ok": sum(1 for r in clean if r["validation_status"] == "ok"),
        "review": sum(1 for r in clean if r["validation_status"] == "review"),
        "excluded": len(excluded), "flag_counts": dict(sorted(reasons.items())),
    }
    (out_dir / "validation_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"Read {len(rows)} rows -> {len(records)} contact records")
    print(f"  ok: {report['ok']}   review: {report['review']}   excluded: {report['excluded']}")
    for flag, n in report["flag_counts"].items():
        print(f"  {flag}: {n}")
    print(f"Column mapping: {report['header_mapping']}")
    if report["unmapped_columns"]:
        print(f"Unmapped columns (ignored): {report['unmapped_columns']}")
    print(f"Wrote {out_dir}/contacts_clean.csv, contacts_excluded.csv, validation_report.json")
    print("Note: format checks only. Deliverability and ownership of each address are NOT verified.")


if __name__ == "__main__":
    main()
