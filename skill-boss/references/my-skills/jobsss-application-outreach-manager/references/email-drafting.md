# Email drafting

One honest, short email per company per role. The goal is to be easy to answer and easy to trust.

## Structure (about 90-160 words)

1. **Greeting**: use the contact's name only if it came from a verified source; otherwise "Dear Hiring Team,".
2. **Who and why**: one sentence: the user's degree/stage and the exact role they are asking about (with the job URL or reference number if there is one).
3. **Proof**: two sentences using only facts from the master resume that match the role (an internship task, a project, a skill the posting asks for). No numbers unless the master has them.
4. **Specific interest**: one sentence about the company, **only if** you verified it on an official page and recorded the URL. If you have nothing verified, skip it. A generic but honest email beats a personalised sentence that might be false.
5. **Ask + attachment line**: one clear ask ("I would be grateful to be considered") and, if and only if the resume is really attached, "My resume is attached." Otherwise do not mention an attachment; if a link is available (portfolio/GitHub) use that.
6. **Sign-off**: full name, email, phone, links from the master.

## Subject lines

Plain and searchable, under about 70 characters:
- `Application: Software Engineer (Fresher) - Full Name`
- `Entry-level opportunity: Data Analyst - Full Name`
- With a reference: `Ref 1234 - Graduate Engineer Trainee - Full Name`

No ALL CAPS, no hype, no exclamation marks.

## Personalization rules

- A sentence like "I read your blog / admire your recent launch" needs a source URL recorded in the draft's `personalization_source`. Without it `check_draft.py` fails the draft.
- Use the job title and location exactly as the posting states them.
- Never imply a relationship, referral or prior contact that does not exist.
- Never mention compensation, guarantees or "urgent" requirements.

## Attachments

Set `attachment_status` truthfully:
- `attached`: the file is actually inside the draft (`.eml` made by `make_eml_drafts.py`, or a Gmail draft whose attachment you confirmed)
- `manual`: the user must attach it; the body must not say "attached"
- `none`: no resume goes with this email

The tailored resume in the draft must be the one built for that job (tracker `Resume Files`). Check the file name in the draft matches the company and role.

## Template (adapt, do not paste blindly)

```
Subject: Application: {job_title} - {full_name}

Dear {contact_or_Hiring Team},

I am a {final-year/graduating} {degree} student at {institute}, writing to ask about the {job_title} opening at {company}{ (job link)}.

{One or two sentences of matching, master-resume-backed experience.}

{Optional: one verified company-specific sentence.}

{My resume is attached. / Resume omitted if not attached.} I would be grateful for the chance to be considered and am happy to share anything else you need.

Thank you for your time.

Regards,
{full_name}
{email} | {phone} | {links}
```

## Follow-ups

Only when the user asks, and only after the tracker shows `Sent` plus the follow-up interval (default 7 days). Draft one short, polite nudge (2-3 sentences) that restates the role and offers to resend the resume. Never more than two follow-ups per contact. Follow-ups are drafts too.

## Before showing the user

Run `check_draft.py` on every draft and fix ERRORs. Then show: recipient and why that address, subject, body, attachment status. Present the first draft alone for approval of tone before batching the rest.
