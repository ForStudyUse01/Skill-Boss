#!/usr/bin/env python3
"""Excel application tracker: create, import, resume batches, update, report.

The workbook is the single source of truth, so any session can pick up where
the last one stopped (see the next-batch command).

Sheets: Tracker, Excluded, Resume Versions, Activity Log, Legend.

Commands:
  init FILE                          create an empty tracker
  import FILE CLEAN.csv [--excluded EXCLUDED.csv]
  next-batch FILE [--status Validated] [--size 10] [--json]
  update FILE --id ID --set "Field=Value" ... [--user-confirmed]
  add-resume FILE --type master|tailored --file PATH [--job-id ID] [--note TEXT]
  verify-master FILE --file MASTER_RESUME
  status FILE
  duplicates FILE

Nothing here sends mail. Statuses that mean "something happened outside this
session" (Sent, Replied, ...) need --user-confirmed, because only the user
can send and only the user can report what came back.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import shutil
import sys
import tempfile
from collections import Counter, defaultdict
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import FONT, norm, norm_company, norm_key, safe_cell, sha256_file  # noqa: E402

from openpyxl import Workbook, load_workbook  # noqa: E402
from openpyxl.styles import Alignment, Font  # noqa: E402
from openpyxl.utils import get_column_letter  # noqa: E402
from openpyxl.worksheet.datavalidation import DataValidation  # noqa: E402

COLUMNS = [
    "ID", "Company", "Official Website", "LinkedIn Page", "Glassdoor Rating", "Verification Notes",
    "Job Title", "Job URL", "Job Location", "Job Type", "Contact Name", "Contact Email", "Email Type",
    "Email Source URL", "Email Verified", "Resume Version", "Resume Files", "Draft Subject",
    "Draft Location", "Attachment Included", "Status", "Sent Date", "Follow-up Due", "Response",
    "Notes", "Last Updated",
]
COL = {name: i + 1 for i, name in enumerate(COLUMNS)}
STATUSES = ["New", "Validated", "Researched", "Resume Ready", "Draft Ready", "Draft Created",
            "Sent", "Replied", "Interview", "Rejected", "No Response", "Closed", "Skipped"]
USER_ONLY_STATUSES = {"Sent", "Replied", "Interview", "Rejected", "No Response"}
ATTACHMENT_VALUES = ["Yes", "No", "Manual", "N/A"]
VERIFIED_VALUES = ["Verified", "Unverified", "Conflicting"]
FOLLOWUP_DEFAULT_DAYS = 7
HEADER_FONT = Font(name=FONT, bold=True, size=11)
BODY_FONT = Font(name=FONT, size=11)

LOG_COLUMNS = ["Timestamp (UTC)", "Action", "ID", "Detail"]
RESUME_COLUMNS = ["Version ID", "Type", "Job ID", "File", "SHA-256", "Recorded (UTC)", "Note"]
EXCL_COLUMNS = ["ID", "Company", "Contact Email", "Job Title", "Job Location", "Source Row", "Reason"]


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


def style_header(ws, columns):
    for i, name in enumerate(columns, start=1):
        c = ws.cell(row=1, column=i, value=name)
        c.font = HEADER_FONT
        c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.column_dimensions[get_column_letter(i)].width = max(12, min(40, len(name) + 6))
    ws.freeze_panes = "A2"


def init_workbook(path: Path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Tracker"
    style_header(ws, COLUMNS)
    for name, width in {"Company": 28, "Verification Notes": 40, "Job Title": 28, "Job URL": 34,
                        "Contact Email": 30, "Draft Subject": 34, "Draft Location": 34,
                        "Notes": 36, "Resume Files": 30, "Official Website": 28}.items():
        ws.column_dimensions[get_column_letter(COL[name])].width = width
    dv_status = DataValidation(type="list", formula1='"' + ",".join(STATUSES) + '"', allow_blank=True)
    dv_att = DataValidation(type="list", formula1='"' + ",".join(ATTACHMENT_VALUES) + '"', allow_blank=True)
    dv_ver = DataValidation(type="list", formula1='"' + ",".join(VERIFIED_VALUES) + '"', allow_blank=True)
    for dv, col in ((dv_status, "Status"), (dv_att, "Attachment Included"), (dv_ver, "Email Verified")):
        ws.add_data_validation(dv)
        letter = get_column_letter(COL[col])
        dv.add(f"{letter}2:{letter}2000")
    ws.auto_filter.ref = f"A1:{get_column_letter(len(COLUMNS))}1"

    ex = wb.create_sheet("Excluded")
    style_header(ex, EXCL_COLUMNS)
    rv = wb.create_sheet("Resume Versions")
    style_header(rv, RESUME_COLUMNS)
    log = wb.create_sheet("Activity Log")
    style_header(log, LOG_COLUMNS)
    lg = wb.create_sheet("Legend")
    rows = [
        ("Setting / note", "Value"),
        ("Follow-up days after Sent Date", FOLLOWUP_DEFAULT_DAYS),
        ("", ""),
        ("Status meanings", ""),
        ("New / Validated", "Row imported; email format checked"),
        ("Researched", "Company, job and contact checked against sources (see Verification Notes)"),
        ("Resume Ready", "Tailored resume built and claim-checked"),
        ("Draft Ready / Draft Created", "Email drafted; Draft Location says where it is. NOT sent."),
        ("Sent", "Set only after YOU sent the email yourself and told the assistant"),
        ("Replied / Interview / Rejected / No Response", "Reported by you"),
        ("Dates", "Enter Sent Date as yyyy-mm-dd; Follow-up Due is calculated"),
        ("Email Verified", "Verified = found on an official page (see Email Source URL); otherwise Unverified"),
    ]
    for r, (a, b) in enumerate(rows, start=1):
        lg.cell(row=r, column=1, value=a)
        lg.cell(row=r, column=2, value=b)
    lg.column_dimensions["A"].width = 44
    lg.column_dimensions["B"].width = 80
    for cell in lg["A"] + lg["B"]:
        cell.font = BODY_FONT
    lg["A1"].font = HEADER_FONT
    lg["B1"].font = HEADER_FONT
    lg["A4"].font = HEADER_FONT
    save(wb, path)


def save(wb, path: Path):
    """Write atomically so an interrupted run cannot corrupt the tracker."""
    path = Path(path)
    fd, tmp = tempfile.mkstemp(suffix=".xlsx", dir=str(path.parent))
    os.close(fd)
    try:
        wb.save(tmp)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def open_wb(path: Path, backup=True):
    if not Path(path).exists():
        raise SystemExit(f"Tracker not found: {path}. Run: tracker.py init {path}")
    if backup:
        shutil.copyfile(path, str(path) + ".bak")
    wb = load_workbook(path)
    missing = [s for s in ("Tracker", "Excluded", "Resume Versions", "Activity Log", "Legend") if s not in wb.sheetnames]
    if missing:
        raise SystemExit(f"This does not look like a tracker workbook (missing sheets: {missing}).")
    return wb


def log(wb, action, item_id, detail):
    ws = wb["Activity Log"]
    ws.append([now_utc(), action, item_id, safe_cell(detail)])


def row_dict(ws, r):
    return {name: ws.cell(row=r, column=i).value for name, i in COL.items()}


def find_row(ws, item_id):
    for r in range(2, ws.max_row + 1):
        if str(ws.cell(row=r, column=COL["ID"]).value) == str(item_id):
            return r
    return None


def set_followup_formula(ws, r):
    sent = f"{get_column_letter(COL['Sent Date'])}{r}"
    status = f"{get_column_letter(COL['Status'])}{r}"
    ws.cell(row=r, column=COL["Follow-up Due"],
            value=f'=IF(AND({sent}<>"",{status}="Sent"),{sent}+Legend!$B$2,"")')
    ws.cell(row=r, column=COL["Follow-up Due"]).number_format = "yyyy-mm-dd"


def parse_date(text):
    text = norm(text)
    for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise SystemExit(f"Could not read date '{text}'. Use yyyy-mm-dd.")


def resolve_field(name):
    key = norm_key(name)
    for col in COLUMNS:
        if norm_key(col) == key:
            return col
    raise SystemExit(f"Unknown field '{name}'. Fields: {', '.join(COLUMNS)}")


# ---------------------------------------------------------------- commands


def cmd_import(args):
    wb = open_wb(Path(args.file))
    ws = wb["Tracker"]
    existing_ids = {str(ws.cell(row=r, column=COL["ID"]).value) for r in range(2, ws.max_row + 1)}
    existing_pairs = {
        (str(ws.cell(row=r, column=COL["Contact Email"]).value or "").lower(),
         norm_key(ws.cell(row=r, column=COL["Job Title"]).value or ""))
        for r in range(2, ws.max_row + 1)
    }
    added = skipped = 0
    with open(args.clean_csv, newline="", encoding="utf-8") as fh:
        for rec in csv.DictReader(fh):
            pair = (rec["email"].lower(), norm_key(rec["job_title"]))
            if rec["contact_id"] in existing_ids or pair in existing_pairs:
                skipped += 1
                continue
            r = ws.max_row + 1
            values = {
                "ID": rec["contact_id"], "Company": rec["company"], "Official Website": rec["website"],
                "LinkedIn Page": rec["linkedin"],
                "Verification Notes": "Imported from your sheet; nothing verified yet." + (f" Flags: {rec['flags']}" if rec["flags"] else ""),
                "Job Title": rec["job_title"], "Job URL": rec["job_url"], "Job Location": rec["location"],
                "Contact Name": rec["contact_name"], "Contact Email": rec["email"], "Email Type": rec["email_type"],
                "Email Verified": "Unverified", "Status": "Validated", "Notes": rec["notes"],
                "Last Updated": now_utc(),
            }
            for name, v in values.items():
                c = ws.cell(row=r, column=COL[name], value=safe_cell(v))
                c.font = BODY_FONT
            set_followup_formula(ws, r)
            existing_ids.add(rec["contact_id"])
            existing_pairs.add(pair)
            added += 1
    ex_added = 0
    if args.excluded and Path(args.excluded).exists():
        exs = wb["Excluded"]
        seen = {(str(exs.cell(row=r, column=1).value), str(exs.cell(row=r, column=7).value)) for r in range(2, exs.max_row + 1)}
        with open(args.excluded, newline="", encoding="utf-8") as fh:
            for rec in csv.DictReader(fh):
                key = (rec["contact_id"], rec["flags"])
                if key in seen:
                    continue
                exs.append([rec["contact_id"], safe_cell(rec["company"]), safe_cell(rec["email"]),
                            safe_cell(rec["job_title"]), safe_cell(rec["location"]), rec["source_row"], safe_cell(rec["flags"])])
                seen.add(key)
                ex_added += 1
    log(wb, "import", "", f"{added} added, {skipped} already present, {ex_added} excluded rows recorded")
    save(wb, Path(args.file))
    print(f"Imported {added} rows ({skipped} already in tracker). Excluded rows recorded: {ex_added}.")


def cmd_next_batch(args):
    wb = open_wb(Path(args.file), backup=False)
    ws = wb["Tracker"]
    pri = {"careers": 1, "jobs": 2, "recruiting": 3, "hr": 4, "other": 5, "generic": 6}
    rows = [row_dict(ws, r) for r in range(2, ws.max_row + 1) if ws.cell(row=r, column=COL["ID"]).value]
    rows = [r for r in rows if r["Status"] == args.status]
    rows.sort(key=lambda r: (pri.get(r["Email Type"], 9), r["Company"] or ""))
    batch = rows[: args.size]
    if args.json:
        print(json.dumps(batch, indent=2, default=str))
        return
    print(f"{len(rows)} rows with status '{args.status}'. Next batch of {len(batch)}:")
    for r in batch:
        print(f"  {r['ID']}  {r['Company']} | {r['Job Title']} | {r['Contact Email']} ({r['Email Type']})")
    if not batch:
        print("  (nothing pending at this status)")


def cmd_update(args):
    wb = open_wb(Path(args.file))
    ws = wb["Tracker"]
    r = find_row(ws, args.id)
    if not r:
        raise SystemExit(f"No row with ID {args.id}")
    changes = {}
    for item in args.set:
        if "=" not in item:
            raise SystemExit(f"--set expects Field=Value, got: {item}")
        k, v = item.split("=", 1)
        field = resolve_field(k)
        if field in ("ID", "Follow-up Due"):
            raise SystemExit(f"{field} cannot be set by hand.")
        changes[field] = v
    status = changes.get("Status")
    if status is not None:
        if status not in STATUSES:
            raise SystemExit(f"Status must be one of: {', '.join(STATUSES)}")
        if status in USER_ONLY_STATUSES and not args.user_confirmed:
            raise SystemExit(
                f"'{status}' means something happened outside this assistant (you sending or receiving mail). "
                "Only record it when the user has said so, and pass --user-confirmed."
            )
        draft_loc = changes.get("Draft Location", ws.cell(row=r, column=COL["Draft Location"]).value)
        if status in ("Draft Created", "Draft Ready") and not norm(draft_loc):
            raise SystemExit(f"Set Draft Location (file path or draft id) when moving to '{status}'.")
    if "Attachment Included" in changes and changes["Attachment Included"] not in ATTACHMENT_VALUES:
        raise SystemExit(f"Attachment Included must be one of: {', '.join(ATTACHMENT_VALUES)}")
    if "Email Verified" in changes and changes["Email Verified"] not in VERIFIED_VALUES:
        raise SystemExit(f"Email Verified must be one of: {', '.join(VERIFIED_VALUES)}")
    for field, value in changes.items():
        cell = ws.cell(row=r, column=COL[field])
        if field == "Sent Date":
            cell.value = parse_date(value) if norm(value) else None
            cell.number_format = "yyyy-mm-dd"
        else:
            cell.value = safe_cell(value)
        cell.font = BODY_FONT
    ws.cell(row=r, column=COL["Last Updated"], value=now_utc())
    set_followup_formula(ws, r)
    log(wb, "update", args.id, "; ".join(f"{k}={v}" for k, v in changes.items()))
    save(wb, Path(args.file))
    print(f"Updated {args.id}: {', '.join(changes)}")


def cmd_add_resume(args):
    path = Path(args.file_path)
    if not path.exists():
        raise SystemExit(f"File not found: {path}")
    wb = open_wb(Path(args.file))
    rv = wb["Resume Versions"]
    digest = sha256_file(path)
    if args.type == "master":
        for r in range(2, rv.max_row + 1):
            if rv.cell(row=r, column=2).value == "Master":
                raise SystemExit("A master resume is already recorded. Use verify-master to check it.")
    vid = f"{'M' if args.type == 'master' else 'T'}{rv.max_row:03d}"
    rv.append([vid, args.type.capitalize(), args.job_id or "", str(path), digest, now_utc(), safe_cell(args.note or "")])
    if args.type == "tailored" and args.job_id:
        ws = wb["Tracker"]
        r = find_row(ws, args.job_id)
        if not r:
            raise SystemExit(f"No tracker row with ID {args.job_id}")
        ws.cell(row=r, column=COL["Resume Version"], value=vid)
        existing = ws.cell(row=r, column=COL["Resume Files"]).value
        ws.cell(row=r, column=COL["Resume Files"], value=(existing + "; " if existing else "") + str(path))
        ws.cell(row=r, column=COL["Last Updated"], value=now_utc())
    log(wb, "add-resume", args.job_id or "", f"{vid} {path.name} sha256={digest[:12]}")
    save(wb, Path(args.file))
    print(f"Recorded {vid}: {path.name} (sha256 {digest[:16]}...)")


def cmd_verify_master(args):
    wb = open_wb(Path(args.file), backup=False)
    rv = wb["Resume Versions"]
    for r in range(2, rv.max_row + 1):
        if rv.cell(row=r, column=2).value == "Master":
            recorded = rv.cell(row=r, column=5).value
            current = sha256_file(args.file_path)
            if recorded == current:
                print("OK: master resume is byte-for-byte unchanged since it was recorded.")
                return
            print("CHANGED: the master resume no longer matches the recorded hash.")
            print(f"  recorded {recorded}\n  current  {current}")
            sys.exit(1)
    raise SystemExit("No master resume recorded. Run add-resume --type master first.")


def cmd_status(args):
    wb = open_wb(Path(args.file), backup=False)
    ws = wb["Tracker"]
    days = wb["Legend"]["B2"].value or FOLLOWUP_DEFAULT_DAYS
    rows = [row_dict(ws, r) for r in range(2, ws.max_row + 1) if ws.cell(row=r, column=COL["ID"]).value]
    counts = Counter(r["Status"] for r in rows)
    print(f"{len(rows)} rows in tracker")
    for s in STATUSES:
        if counts.get(s):
            print(f"  {s}: {counts[s]}")
    today = date.today()
    due = []
    for r in rows:
        if r["Status"] == "Sent" and r["Sent Date"]:
            sent = r["Sent Date"].date() if isinstance(r["Sent Date"], datetime) else r["Sent Date"]
            if isinstance(sent, date) and (today - sent).days >= int(days):
                due.append((r["ID"], r["Company"], sent))
    print(f"Follow-ups due (>= {days} days since Sent Date): {len(due)}")
    for item in due:
        print(f"  {item[0]}  {item[1]}  sent {item[2]}")
    print(f"Excluded rows recorded: {max(wb['Excluded'].max_row - 1, 0)}")


def cmd_duplicates(args):
    wb = open_wb(Path(args.file), backup=False)
    ws = wb["Tracker"]
    by_email = defaultdict(list)
    by_company = defaultdict(list)
    for r in range(2, ws.max_row + 1):
        d = row_dict(ws, r)
        if not d["ID"]:
            continue
        by_email[(norm(d["Contact Email"]).lower(), norm_key(d["Job Title"]))].append(d["ID"])
        by_company[norm_company(d["Company"])].append(d["ID"])
    found = False
    for key, ids in by_email.items():
        if len(ids) > 1:
            found = True
            print(f"DUPLICATE email+role {key}: rows {ids}")
    for key, ids in by_company.items():
        if len(ids) > 1:
            print(f"note: company '{key}' appears in {len(ids)} rows: {ids}")
    if not found:
        print("No duplicate email+role rows.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init"); p.add_argument("file")
    p = sub.add_parser("import"); p.add_argument("file"); p.add_argument("clean_csv"); p.add_argument("--excluded")
    p = sub.add_parser("next-batch"); p.add_argument("file"); p.add_argument("--status", default="Validated")
    p.add_argument("--size", type=int, default=10); p.add_argument("--json", action="store_true")
    p = sub.add_parser("update"); p.add_argument("file"); p.add_argument("--id", required=True)
    p.add_argument("--set", action="append", default=[], metavar="Field=Value"); p.add_argument("--user-confirmed", action="store_true")
    p = sub.add_parser("add-resume"); p.add_argument("file"); p.add_argument("--type", choices=["master", "tailored"], required=True)
    p.add_argument("--file", dest="file_path", required=True); p.add_argument("--job-id"); p.add_argument("--note")
    p = sub.add_parser("verify-master"); p.add_argument("file"); p.add_argument("--file", dest="file_path", required=True)
    p = sub.add_parser("status"); p.add_argument("file")
    p = sub.add_parser("duplicates"); p.add_argument("file")
    args = ap.parse_args()
    if args.cmd == "init":
        if Path(args.file).exists():
            raise SystemExit(f"{args.file} already exists; refusing to overwrite.")
        init_workbook(Path(args.file))
        print(f"Created tracker {args.file}")
        return
    {"import": cmd_import, "next-batch": cmd_next_batch, "update": cmd_update, "add-resume": cmd_add_resume,
     "verify-master": cmd_verify_master, "status": cmd_status, "duplicates": cmd_duplicates}[args.cmd](args)


if __name__ == "__main__":
    main()
