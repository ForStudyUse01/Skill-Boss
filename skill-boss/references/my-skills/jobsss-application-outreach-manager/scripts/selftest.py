#!/usr/bin/env python3
"""Self-test: runs the whole skill pipeline on the synthetic sample data.

  python3 scripts/selftest.py

Uses a temporary folder, touches no real data, needs no network. Prints PASS /
FAIL / SKIP per check and exits non-zero if anything FAILs. SKIP means the
check could not run on this machine (for example no LibreOffice for PDF
output); it does not mean it passed.
"""
from __future__ import annotations

import csv
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SAMPLE = ROOT / "assets" / "sample-data"
PY = sys.executable

results = []


def record(name, ok, detail=""):
    results.append((name, "PASS" if ok else "FAIL", detail))


def skip(name, why):
    results.append((name, "SKIP", why))


def run(script, *args, expect=0):
    proc = subprocess.run([PY, str(HERE / script), *map(str, args)], capture_output=True, text=True, timeout=240)
    return proc.returncode, proc.stdout + proc.stderr


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    tmp = Path(tempfile.mkdtemp(prefix="jobsss_selftest_"))
    try:
        work = tmp / "work"
        master = tmp / "master_resume.docx"
        shutil.copy(SAMPLE / "sample_master_resume.docx", master)
        master_hash = sha(master)

        # 1. contact validation --------------------------------------------------
        code, out = run("validate_contacts.py", SAMPLE / "sample_contacts.csv", "--out-dir", work)
        record("validate_contacts runs", code == 0, out[-200:] if code else "")
        clean = {(r["company"], r["email"]): r for r in csv.DictReader(open(work / "contacts_clean.csv", encoding="utf-8"))}
        excl = {(r["company"], r["email"]): r for r in csv.DictReader(open(work / "contacts_excluded.csv", encoding="utf-8"))}

        def excluded_for(company, fragment):
            return any(c == company and fragment in r["flags"] for (c, _), r in excl.items())

        record("invalid emails excluded (missing @, space, double @)",
               all(excluded_for(c, "invalid_email") for c in ("Helio Soft", "Mono Tech", "Vertex AI Labs")))
        record("exact duplicate email excluded", excluded_for("Pixel Forge", "duplicate_email"))
        record("noreply excluded", excluded_for("Delta Works", "noreply"))
        record("China / North Korea / US locations excluded",
               all(excluded_for(c, "blocked_location") for c in ("Sino Systems", "Hanbit Software", "Liberty Apps", "Stateside Data")))
        record("Hong Kong, remote and multi-location are flagged, not excluded",
               all(("%s" % c, e) in clean and clean[(c, e)]["location_status"] == "review"
                   for c, e in (("Harbor Tech", "careers@harbortech.example"), ("Global Remote Co", "careers@globalremote.example"),
                                ("Multi Loc Co", "careers@multiloc.example"))))
        record("typo domain and freemail warned",
               "suspect_typo" in clean[("Gmial Startup", "founder@gmial.com")]["flags"]
               and "freemail_domain" in clean[("Freebird", "freebirdhr@gmail.com")]["flags"])
        record("two emails in one cell split into two rows",
               ("Multi Mail Co", "careers@multimail.example") in clean and ("Multi Mail Co", "hr@multimail.example") in clean)
        record("duplicate job listing flagged",
               "duplicate_job_listing" in clean[("Northwind Labs Inc", "hr@northwindlabs.example")]["flags"])
        record("email ranking: careers < jobs < recruiting < hr < generic",
               [clean[k]["email_priority"] for k in (("Northwind Labs", "careers@northwindlabs.example"),
                                                     ("Orbit Systems Pvt Ltd", "jobs@orbitsystems.example"),
                                                     ("Lumen Analytics", "recruiting@lumenanalytics.example"),
                                                     ("Pixel Forge", "hr@pixelforge.example"),
                                                     ("Quartz Cloud Inc.", "info@quartzcloud.example"))] == ["1", "2", "3", "4", "6"])
        record("unknown location flagged for verification",
               clean[("Zenith Systems", "jobs@zenith.example")]["location_status"] == "unknown")

        # 2. tracker -------------------------------------------------------------
        tracker = tmp / "tracker.xlsx"
        code, _ = run("tracker.py", "init", tracker)
        record("tracker init", code == 0 and tracker.exists())
        code, _ = run("tracker.py", "init", tracker)
        record("tracker init refuses to overwrite", code != 0)
        code, out1 = run("tracker.py", "import", tracker, work / "contacts_clean.csv", "--excluded", work / "contacts_excluded.csv")
        code2, out2 = run("tracker.py", "import", tracker, work / "contacts_clean.csv", "--excluded", work / "contacts_excluded.csv")
        record("tracker import is idempotent (resumable)", code == 0 and code2 == 0 and "Imported 0 rows" in out2, out2.strip())
        code, out = run("tracker.py", "next-batch", tracker, "--size", 3, "--json")
        batch = json.loads(out)
        record("next-batch returns careers addresses first", len(batch) == 3 and all(b["Email Type"] == "careers" for b in batch))
        item = batch[0]["ID"]
        code, _ = run("tracker.py", "update", tracker, "--id", item, "--set", "Status=Sent")
        record("Sent refused without --user-confirmed", code != 0)
        code, _ = run("tracker.py", "update", tracker, "--id", item, "--set", "Status=Draft Created")
        record("Draft Created refused without Draft Location", code != 0)
        code, _ = run("tracker.py", "update", tracker, "--id", item, "--set", "Status=Draft Created",
                      "--set", "Draft Location=drafts/x.eml", "--set", "Attachment Included=Yes")
        record("valid draft update accepted", code == 0)
        code, _ = run("tracker.py", "update", tracker, "--id", item, "--set", "Status=Sent", "--set", "Sent Date=2026-01-05", "--user-confirmed")
        record("Sent accepted when user confirmed", code == 0)
        from openpyxl import load_workbook
        wb = load_workbook(tracker)
        ws = wb["Tracker"]
        col = [c.value for c in ws[1]].index("Job Title") + 1
        vals = [str(ws.cell(row=r, column=col).value) for r in range(2, ws.max_row + 1)]
        record("formula-looking text stored as plain text",
               any(v.startswith("'=HYPERLINK") for v in vals) and not any(v.startswith("=HYPERLINK") for v in vals))
        followup_col = [c.value for c in ws[1]].index("Follow-up Due") + 1
        formula_cells = [ws.cell(row=r, column=followup_col).value for r in range(2, ws.max_row + 1)]
        record("follow-up formulas present", all(isinstance(v, str) and v.startswith("=IF(") for v in formula_cells))

        # 3. resume reading ------------------------------------------------------
        code, out = run("extract_resume.py", master, "--out-dir", work / "docx")
        facts = json.loads((work / "docx" / "resume_facts.json").read_text(encoding="utf-8"))
        record("DOCX resume read into sections",
               code == 0 and {"education", "skills", "experience", "projects", "achievements"} <= set(facts["sections"]))
        record("master resume unchanged after reading", sha(master) == master_hash)
        code, _ = run("tracker.py", "add-resume", tracker, "--type", "master", "--file", master)
        code2, out2 = run("tracker.py", "verify-master", tracker, "--file", master)
        record("verify-master passes on untouched file", code == 0 and code2 == 0)
        pdf_master = SAMPLE / "sample_master_resume.pdf"
        if pdf_master.exists():
            code, out = run("extract_resume.py", pdf_master, "--out-dir", work / "pdf")
            pfacts = json.loads((work / "pdf" / "resume_facts.json").read_text(encoding="utf-8")) if code == 0 else {}
            bullets_ok = code == 0 and any(i["bullet"] for i in pfacts["sections"]["experience"]) and \
                not any("" in i["text"] for i in pfacts["sections"]["experience"])
            record("PDF resume read, bullet glyphs cleaned", bullets_ok, out[-200:] if not bullets_ok else "")

        # 4. tailoring: build + claims ------------------------------------------------
        keywords = (SAMPLE / "sample_jd_keywords.txt").read_text()
        out_docx = tmp / "resumes" / "Sample_Candidate_Northwind_SWE.docx"
        code, out = run("build_resume.py", SAMPLE / "tailored_good.json", "--out", out_docx, "--pdf")
        record("tailored DOCX built", code == 0 and out_docx.exists(), out[-200:] if code else "")
        if shutil.which("soffice") or shutil.which("libreoffice"):
            record("tailored PDF built (one page)", out_docx.with_suffix(".pdf").exists() and "(1 page)" in out, out[-200:])
        else:
            skip("tailored PDF built", "LibreOffice not installed here; DOCX only")
        code, out = run("check_resume_claims.py", "--master", work / "docx" / "resume_facts.json",
                        "--tailored", SAMPLE / "tailored_good.json", "--keywords", keywords)
        record("faithful tailored resume passes the claim check", code == 0, out.strip()[:300])
        code, out = run("check_resume_claims.py", "--master", work / "docx" / "resume_facts.json",
                        "--tailored", out_docx, "--keywords", keywords)
        record("built DOCX passes the claim check", code == 0, out.strip()[:300])
        code, out = run("check_resume_claims.py", "--master", work / "docx" / "resume_facts.json",
                        "--tailored", SAMPLE / "tailored_bad.json", "--keywords", keywords)
        record("invented skill, metric and scale are caught",
               code == 1 and all(t in out for t in ("Kubernetes", "40%", "10,000", "AWS")), out.strip()[:300])
        code, out = run("check_resume_claims.py", "--master", work / "docx" / "resume_facts.json",
                        "--tailored", SAMPLE / "tailored_bad.json", "--keywords", keywords,
                        "--confirmed", "Kubernetes, AWS, 40%, 10,000")
        record("user-confirmed facts are allowed through", code == 0, out.strip()[:300])

        # 5. email drafts --------------------------------------------------------
        body = ("Dear Hiring Team,\n\nI am a final-year Information Technology student at Example Institute of Technology, "
                "and I am writing to ask about the Software Engineer (Fresher) opening at Northwind Labs.\n\n"
                "During my internship at Example Systems Pvt Ltd I built REST APIs in Flask and wrote SQL queries and unit tests.\n\n"
                "My resume is attached for your reference. I would be grateful for the chance to be considered.\n\n"
                "Thank you for your time.\n\nRegards,\nSample Candidate\nsample.candidate@example.com")
        att = out_docx
        good = {"id": "t1", "company": "Northwind Labs", "job_title": "Software Engineer (Fresher)", "to": "careers@northwindlabs.example",
                "subject": "Application: Software Engineer (Fresher) - Sample Candidate", "body": body,
                "attachments": [str(att)], "attachment_status": "attached"}
        bads = {
            "claims attachment while manual": dict(good, attachment_status="manual"),
            "missing attachment file": dict(good, attachments=[str(tmp / "nope.pdf")]),
            "unfilled placeholder": dict(good, body=body.replace("Dear Hiring Team", "Dear [Recruiter Name]")),
            "invented fact": dict(good, body=body.replace("wrote SQL queries", "led 12 engineers on Kubernetes")),
            "unverified personal claim": dict(good, body=body.replace("Thank you for your time.", "I read your blog and loved it.")),
        }
        (tmp / "good.json").write_text(json.dumps(good))
        code, out = run("check_draft.py", tmp / "good.json", "--master", work / "docx" / "resume_facts.json", "--keywords", keywords)
        record("good draft passes", code == 0 and "OK" in out, out.strip()[:300])
        for label, draft in bads.items():
            (tmp / "bad.json").write_text(json.dumps(draft))
            code, out = run("check_draft.py", tmp / "bad.json", "--master", work / "docx" / "resume_facts.json", "--keywords", keywords)
            record(f"bad draft rejected: {label}", code == 1, out.strip()[:200])
        (tmp / "list.json").write_text(json.dumps([good]))
        code, out = run("make_eml_drafts.py", tmp / "list.json", "--out-dir", tmp / "drafts")
        eml = list((tmp / "drafts").glob("*.eml"))
        ok = code == 0 and len(eml) == 1
        if ok:
            import email
            from email import policy
            m = email.message_from_binary_file(open(eml[0], "rb"), policy=policy.default)
            ok = m["X-Unsent"] == "1" and len(list(m.iter_attachments())) == 1 and m["Date"] is None
        record(".eml draft has X-Unsent and a real attachment", ok)
        (tmp / "missing.json").write_text(json.dumps([bads["missing attachment file"]]))
        code, _ = run("make_eml_drafts.py", tmp / "missing.json", "--out-dir", tmp / "drafts2")
        record(".eml builder refuses a draft whose attachment is missing", code != 0 and not list((tmp / "drafts2").glob("*.eml")))

        # 6. static safety scan: nothing in the skill can send mail or reach the network
        import ast
        banned = {"smtplib", "socket", "ssl", "requests", "urllib", "http", "httplib", "aiohttp", "ftplib",
                  "imaplib", "poplib", "telnetlib", "webbrowser", "xmlrpc"}
        offenders = []
        for f in HERE.glob("*.py"):
            if f.name == "selftest.py":
                continue
            tree = ast.parse(f.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                mods = []
                if isinstance(node, ast.Import):
                    mods = [a.name.split(".")[0] for a in node.names]
                elif isinstance(node, ast.ImportFrom) and node.module:
                    mods = [node.module.split(".")[0]]
                for m in mods:
                    if m in banned:
                        offenders.append(f"{f.name} imports {m}")
                    if m == "subprocess" and f.name != "build_resume.py":
                        offenders.append(f"{f.name} imports subprocess (only build_resume.py may, to call LibreOffice)")
        record("no script imports a network, mail or browser library", not offenders, "; ".join(offenders[:3]))
        record("master resume still unchanged at the end", sha(master) == master_hash)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    width = max(len(n) for n, _, _ in results)
    for name, status, detail in results:
        print(f"{status:4}  {name:{width}}" + (f"   {detail}" if status != "PASS" and detail else ""))
    fails = sum(1 for _, s, _ in results if s == "FAIL")
    skips = sum(1 for _, s, _ in results if s == "SKIP")
    print(f"\n{len(results) - fails - skips} passed, {fails} failed, {skips} skipped")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
