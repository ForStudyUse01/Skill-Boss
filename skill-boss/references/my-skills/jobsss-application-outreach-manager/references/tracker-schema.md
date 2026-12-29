# Tracker workbook

Created by `scripts/tracker.py init`. The workbook is the memory of the job hunt: any session can resume from it. A `.bak` copy is made before each change, and saves are atomic.

## Sheets

- **Tracker**: one row per company + role + contact
- **Excluded**: rows removed during validation, with the reason (invalid email, duplicate, noreply, blocked location)
- **Resume Versions**: the master (with SHA-256) and every tailored resume (with hash, job ID)
- **Activity Log**: timestamped record of imports and updates
- **Legend**: follow-up interval (cell B2, default 7 days) and status meanings

## Tracker columns

ID, Company, Official Website, LinkedIn Page, Glassdoor Rating, Verification Notes, Job Title, Job URL, Job Location, Job Type, Contact Name, Contact Email, Email Type, Email Source URL, Email Verified, Resume Version, Resume Files, Draft Subject, Draft Location, Attachment Included, Status, Sent Date, Follow-up Due (formula), Response, Notes, Last Updated

- `ID` is a stable 10-character hash of company + email + job title + job URL, so re-importing the same sheet never duplicates rows.
- `Email Verified`: Verified (found on an official page, URL in `Email Source URL`), Unverified, or Conflicting.
- `Attachment Included`: Yes (really attached), Manual (user must attach), No, N/A.
- `Follow-up Due` is a formula: Sent Date + Legend!B2, shown only when Status is Sent.

## Statuses and who sets them

| Status | Meaning | Set by |
|---|---|---|
| New / Validated | Imported, email format checked | assistant |
| Researched | Company, job and contact verified (or marked Unverified) | assistant, after the user reviews |
| Resume Ready | Tailored resume built and claim-checked | assistant |
| Draft Ready | Draft written; `Draft Location` filled | assistant |
| Draft Created | Unsent draft exists (`.eml` or Gmail draft ID in `Draft Location`) | assistant |
| Sent | The user sent it themselves | user reports it; `--user-confirmed` |
| Replied / Interview / Rejected / No Response | What came back | user reports it; `--user-confirmed` |
| Closed / Skipped | Finished or deliberately not pursued | assistant or user |

## Commands

```
tracker.py init FILE
tracker.py import FILE CLEAN.csv [--excluded EXCLUDED.csv]
tracker.py next-batch FILE [--status Validated] [--size 10] [--json]
tracker.py update FILE --id ID --set "Field=Value" [--set ...] [--user-confirmed]
tracker.py add-resume FILE --type master|tailored --file PATH [--job-id ID] [--note TEXT]
tracker.py verify-master FILE --file MASTER
tracker.py status FILE
tracker.py duplicates FILE
```

`update` refuses: unknown statuses; `Sent`/`Replied`/`Interview`/`Rejected`/`No Response` without `--user-confirmed`; `Draft Ready`/`Draft Created` without a `Draft Location`; invalid dropdown values.

Text from untrusted sheets is stored as plain text (a leading `'` is added to anything that would otherwise run as a spreadsheet formula).

## Resuming

At the start of any session: `status`, then `next-batch --status <the stage you are working on>`. Work the batch, update each row as you go, stop at the end of the batch.
