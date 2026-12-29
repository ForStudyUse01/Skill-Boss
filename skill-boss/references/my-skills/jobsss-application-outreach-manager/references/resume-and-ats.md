# Resume analysis, tailoring and ATS rules

## Contents
1. Reading the master resume
2. Analysing a job description
3. Fit decision
4. What tailoring may and may not change
5. Tailored JSON schema
6. ATS layout rules
7. Verification before delivery

## 1. Reading the master resume

Run `extract_resume.py`. It opens the file read-only, splits it into sections, and records a SHA-256 so `tracker.py verify-master` can later prove the original is untouched. Read the result back to the user in a few lines (education, skills, projects, experience, achievements) and let them correct mistakes. If sections are missing or scrambled (two-column PDFs), ask for the DOCX. Scanned PDFs yield no text; OCR is out of scope, so ask for another format.

Never write to, rename, or re-save the master. Tailored resumes are new files named `Name_Company_Role.docx/pdf` in `resumes/`.

## 2. Analysing a job description

Read the posting (a URL the user supplied, or pasted text). Produce:
- **Required** skills/qualifications (must-haves: "requirements", "you will need", repeated terms)
- **Nice-to-have** skills
- Role signals: entry-level/fresher, eligible degree and graduation year, location, contract type
- A flat keyword list for the claim check (tools, languages, frameworks, concepts)

Mark each keyword **Supported** (in the fact bank), **Adjacent** (related but not the same, e.g. posting says PostgreSQL, resume says MySQL), or **Missing**. Adjacent and Missing keywords never go into the resume as if the user had them.

## 3. Fit decision

Tailor only for suitable jobs: entry-level or fresher, a location the user allows, and most required skills Supported. If it is a poor fit, say so with the reason and skip it; a tailored resume for a role the user does not match wastes the recruiter's time and the user's credibility. If a keyword is Missing but plausible, ask: "The posting wants Docker. Have you used it? If so, where?" Add it only if the user answers with specifics, and pass it to the claim check with `--confirmed`. Report any confirmed additions in the final summary so the user knows they are on the page.

## 4. What tailoring may and may not change

May:
- Reorder sections and bullets so the most relevant come first
- Select which projects/bullets to include; drop the least relevant
- Tighten wording without changing the meaning
- Use the posting's term for something the resume already states (resume "REST APIs", posting "RESTful services")
- Adjust the order inside the Skills lines to match the posting's priorities

May not:
- Add a skill, tool, framework, certification, employer, title, date, grade or number that is not in the master or confirmed by the user
- Turn a team activity into a leadership claim, a class project into production work, or "used" into "expert"
- Invent metrics ("reduced latency by 40%"), scale ("serving 10,000 users"), or outcomes
- Change dates, CGPA/percentages, degree names or institutions
- Pad with the posting's keywords in a hidden or white-text block (ATS keyword stuffing is detectable and dishonest)

When something would make a bullet stronger but the facts are not there, ask the user for the real number or outcome, or leave a bracketed placeholder like `[team size]` and tell the user. Never fill it in yourself.

## 5. Tailored JSON schema

```json
{
  "header": {"name": "", "email": "", "phone": "", "location": "", "links": ["linkedin.com/in/...", "github.com/..."]},
  "summary": "optional; omit if the master has none",
  "sections": [
    {"title": "Skills", "lines": ["Languages: Python, SQL"]},
    {"title": "Experience", "entries": [
      {"heading": "Role, Organisation", "date": "Jun 2025 – Aug 2025", "bullets": ["..."]}]},
    {"title": "Projects", "entries": [{"heading": "Name (stack)", "bullets": ["..."]}]},
    {"title": "Education", "entries": [{"heading": "Institute, Degree", "date": "2022 – 2026", "bullets": ["CGPA: ..."]}]}
  ]
}
```

Header details (name, email, phone, links) are copied exactly from the master. A `summary` is only written if the master has one or the user asks, and it may only restate master facts. For freshers, Education usually goes first; if the user has an internship, Experience can lead. Follow the master's own order unless the posting clearly favours another.

## 6. ATS layout rules (what `build_resume.py` does)

- Single column; no tables, text boxes, columns, images, icons, headers/footers holding content
- Standard section titles: Summary, Skills, Experience (or Internships), Projects, Education, Achievements, Certifications
- One plain font (Times New Roman by default), black text, no decorative colours or graphics
- Real Word bullets, standard margins (1 inch by default), consistent date format
- Contact details in the body (not in a header/footer, which some parsers skip)
- Searchable text PDF (exported from the DOCX, never a scanned image)
- File names without spaces or odd characters
- One page for a fresher unless the content truly needs two; the build script reports page count

## 7. Verification before delivery

1. `check_resume_claims.py` on the tailored JSON, and again on the final DOCX/PDF
2. Read the tailored resume against the master yourself: every bullet traceable to a master line
3. Open the PDF as an image if you can, to confirm nothing is cut off
4. `tracker.py add-resume` records the tailored file and its hash against the job ID
5. `tracker.py verify-master` confirms the original is unchanged

The claim check catches new numbers, new technology-looking terms, and posting keywords that are not in the master. It cannot judge reworded meaning, so step 2 is not optional.
