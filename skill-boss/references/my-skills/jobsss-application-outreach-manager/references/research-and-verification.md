# Company and job research, and how to verify it

Start only when the user asks. Work in batches of about 5 companies, show results, then continue if the user wants more. Accuracy over volume: five verified rows beat fifty guesses.

## What to find for each company

| Field | Acceptable source | If it cannot be verified |
|---|---|---|
| Official website | Search results confirmed by the site itself (about page, matching company name, real product/careers content); a link from the company's LinkedIn page | Mark Unverified |
| LinkedIn company page | The page itself; or a link to it from the official website | Unverified; do not guess a URL |
| Glassdoor rating | The company's Glassdoor page, with the retrieval date and number of reviews | "Not verified" (these pages often block automated reading; ask the user to check) |
| Job posting and URL | The company's careers page or an established job board that links back to it | Skip the job |
| Job location | The posting itself | Unverified; do not draft until clarified |
| Contact email | An address **published by the company** (careers/contact page, job posting, official PDF) or supplied by the user | Leave blank. Never guess `first.last@`, never infer from a pattern |

Record the source URL for every verified item in the tracker (`Verification Notes`, `Email Source URL`) and set `Email Verified` to Verified, Unverified or Conflicting.

## Choosing the contact address

Prefer, in order: careers, jobs, recruiting/talent/campus, HR/people, then any other address the company publishes for this purpose. Generic addresses (info@, contact@) are a last resort and should be marked low priority. Never use `noreply` addresses. One contact per company per role unless the user decides otherwise: several people at one company receiving the same pitch looks like spam and damages the user's reputation.

## Legitimacy checks

Flag (do not silently drop) a company or posting that shows:
- Asks the candidate to pay any fee, deposit or "training cost"
- Recruiter contact only via free-mail domains (gmail/yahoo) for a company that has its own domain
- No findable company footprint: no site history, no staff on LinkedIn, template-looking posting, salary promises that are too good
- Email domain that does not match the website domain
- Pressure to move to WhatsApp/Telegram immediately

Say which signs you saw and let the user decide.

## Role scope

Full-time fresher / entry-level roles only (graduate trainee, associate, junior, SDE-1, new grad), unless the user says otherwise. Skip internships-only listings unless asked. Skip roles requiring clear experience far beyond the user's.

## Location exclusions

Exclude any job located in **China, North Korea or the United States** (the job's location, not the company's headquarters; a US company hiring in India is fine). Ambiguous cases are flagged, not guessed:
- Hong Kong, Macau, Taiwan: ask the user whether to treat as China
- "Remote" without countries: confirm which countries are eligible
- Listings with several locations: continue only if an allowed location exists, and use that one in the email

## Reporting

For each batch present a compact table: company, role, location, contact + source, verification status. Put what you could not verify in plain words ("Glassdoor rating not verified: page blocked"). Add the rows to the tracker with `Status=Researched` once the user is happy.

## Conflicting sources

If two sources disagree (e.g. different careers emails), record both with URLs, mark `Conflicting`, and ask the user which to use. Do not choose silently.
