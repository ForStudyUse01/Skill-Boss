# Jobsss Application & Outreach Manager

A Claude skill for a draft-only job hunt. It cleans your list of companies and HR emails, keeps an Excel tracker, reads your master resume, builds ATS-friendly tailored resumes, helps verify companies and openings, and writes personalised job-inquiry emails. **It never sends anything.** You review and send every email yourself.

## Install

Upload `jobsss-application-outreach-manager.zip` (or the `.skill` file, which is the same package) in Claude under Settings > Capabilities > Skills (wording may differ by version). Alternatively unzip it into your skills folder so that `jobsss-application-outreach-manager/SKILL.md` exists.

Then check the installation works on your machine (offline, uses only synthetic data, takes a few seconds to a minute depending on whether LibreOffice is installed):

```
python3 jobsss-application-outreach-manager/scripts/selftest.py
```

Requirements for the scripts: Python 3 (tested on 3.13 only), `openpyxl`, `python-docx`, and `pdfplumber` or `pypdf`. LibreOffice is optional and only needed to export resume PDFs.

## How to use it

Say things like:

- "Clean this contact sheet and tell me which rows have problems." (attach the XLSX/CSV)
- "Read my master resume and tell me what you found." (attach PDF or DOCX)
- "Tailor my resume for this job description." (paste or link the posting)
- "Draft emails for the first 10 validated companies in my tracker."
- "Where did we stop?" (it reads the tracker and resumes)

Nothing starts automatically. Research on new companies only begins when you ask for it, in small batches.

## What it does

| Area | What happens | Output |
|---|---|---|
| Excel management | Reads XLSX/CSV, maps columns, checks email format, removes duplicates, flags typos/freemail/noreply, screens job locations, ranks emails (careers > jobs > recruiting > HR > other) | `contacts_clean.csv`, `contacts_excluded.csv`, `validation_report.json` |
| Resume analysis | Reads PDF/DOCX read-only, splits into sections, records a hash so you can prove the original is unchanged | `resume_facts.json`, `resume_text.txt` |
| Tailored resumes | Job keyword analysis, fit decision, one plain ATS-friendly resume per suitable job, checked against the master for invented content | DOCX and PDF |
| Research | Web-sourced company/job/contact verification with a source URL per fact, or marked Unverified; China, North Korea and the United States job locations excluded | Rows in the tracker |
| Email drafts | Short personalised emails with the right resume; linted for placeholders, false attachment claims and invented facts | `.eml` files with the resume attached, a copy-paste review file, or Gmail drafts |
| Tracking | Workbook with companies, jobs, contacts, resume versions, drafts, status, responses, follow-up dates; safe to resume | `tracker.xlsx` |

## Draft-only guarantee, and its limits

- The scripts contain no code that sends mail or opens a network connection; `selftest.py` checks this by inspecting their imports.
- The skill instructions forbid send/reply/forward/schedule/submit actions and require explicit consent before creating even an unsent Gmail draft.
- `tracker.py` will not mark a row `Sent` (or Replied, Interview, ...) unless you told the assistant so.
- What the scripts cannot enforce is the behaviour of a connector you attach. The skill tells Claude to use only a create-draft tool and to stop if it cannot tell a route is draft-only. Review what Claude asks permission for.

## What needs extra access

| Feature | Needs | Without it |
|---|---|---|
| Everything under scripts/ except PDF export | Python and the files | n/a |
| Resume PDF | LibreOffice | DOCX only; open in Word and Save As PDF |
| Company/job research | Claude's web search/fetch | You supply the data |
| LinkedIn and Glassdoor details | Pages that allow automated reading (often blocked) | Fields stay Unverified until you check them |
| Gmail drafts | Gmail connector with a create-draft tool; attachments only if the tool supports them | Use the `.eml` files or the review document |
| Files on your computer | Attach them to the chat, or connect a folder | Attach files |

## Assumptions worth knowing

- The location exclusion applies to the **job's location**, not where the company is headquartered. Hong Kong, Macau and Taiwan are flagged for your decision, not auto-excluded. Remote and multi-location listings are flagged.
- One email per company per role by default.
- A "fresher/entry-level" job means graduate trainee, associate, junior or similar; internships-only listings are skipped unless you ask.
- Resume text uses the master's facts only. Anything new must be confirmed by you with specifics.
- Email "verified" means found on a page the company publishes, with the URL recorded. Format validation alone never counts as verification.

## Test status (honest summary)

Tested in this build, on synthetic data only (`scripts/selftest.py`, 41 checks, all passing on Linux with Python 3.13):

- Contact cleaning: invalid/duplicate/noreply rows, excluded locations, review flags, email ranking, multi-email cells, formula-injection text
- Tracker: create, idempotent import, batch resume, guarded status changes, master-resume hash check, follow-up formula (recalculated in LibreOffice)
- Resume reading from DOCX and PDF, ATS resume build to DOCX and a one-page PDF (viewed as an image)
- Claim check catching planted fake skills, metrics and scale; draft linting; `.eml` creation with a real attachment; refusal when an attachment is missing
- Static check that no script imports a network or mail library

**Not tested** (do not assume these work until you have tried them):

- Creating drafts through the Gmail connector (deliberately not touched, since it changes your mailbox), including whether it supports attachments
- Live web research, LinkedIn or Glassdoor access, and real company verification
- Real-world resumes (multi-column, scanned, heavily designed) and large real contact sheets
- Opening the `.eml` drafts in Outlook, Thunderbird or Apple Mail, and opening the tracker in Microsoft Excel (the formula was verified with LibreOffice)
- macOS or Windows; the description-trigger optimiser from the skill-creator toolkit
- How often the claim check misses a reworded invention (it is a heuristic; always read the resume against the master)

## Limitations

- Email checks are format-only: no mailbox existence test, no DNS lookup.
- Role classification of addresses (careers, jobs, hr) is by keyword and can be wrong for unusual names.
- Scanned PDFs have no text; OCR is not included.
- Spreadsheet text is stored as plain text, so a cell starting with `=`, `+`, `-` or `@` gets a leading apostrophe.

## Files

```
SKILL.md                      instructions Claude follows
README.md                     this file
references/                   safety, resume/ATS, research, email, tracker details
scripts/                      validate_contacts, tracker, extract_resume, build_resume,
                              check_resume_claims, check_draft, make_eml_drafts, selftest
assets/sample-data/           synthetic contacts, resume, job description (fictional)
```

## Privacy

Your resume and contact sheet stay in your working folder. The scripts never upload anything. Research searches use company names and job titles only, not your personal details.
