#!/usr/bin/env python3
"""Shared helpers for the Jobsss Application & Outreach Manager scripts.

Everything here is offline. No script in this skill opens a network
connection or sends email; selftest.py checks that by scanning the sources.
"""
from __future__ import annotations

import csv
import hashlib
import io
import re
import sys
from pathlib import Path

FONT = "Times New Roman"

# --------------------------------------------------------------------------
# Generic text helpers
# --------------------------------------------------------------------------


def norm(value) -> str:
    """Collapse whitespace; None becomes an empty string."""
    return re.sub(r"\s+", " ", str(value if value is not None else "")).strip()


COMPANY_SUFFIXES = {
    "inc", "incorporated", "llc", "ltd", "limited", "pvt", "private", "llp",
    "corp", "corporation", "co", "company", "gmbh", "plc", "pte", "sa",
}


def norm_company(name: str) -> str:
    text = re.sub(r"[^a-z0-9 ]+", " ", norm(name).lower())
    words = [w for w in text.split() if w not in COMPANY_SUFFIXES]
    return " ".join(words)


def norm_key(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", norm(text).lower()).strip()


def sha256_file(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:  # read-only: originals are never modified
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def contact_id(company: str, email: str, job_title: str, job_url: str) -> str:
    key = "|".join([norm_company(company), email.lower(), norm_key(job_title), norm(job_url).lower()])
    return hashlib.sha1(key.encode("utf-8")).hexdigest()[:10]


_FORMULA_START = ("=", "+", "@", "\t", "\r")


def safe_cell(value):
    """Neutralise spreadsheet-formula injection in untrusted text.

    Contact sheets come from third parties; a cell like =HYPERLINK(...) would
    run when the tracker is opened in Excel. Prefix such text with an
    apostrophe so it is stored as plain text.
    """
    if isinstance(value, str):
        v = value
        if v.startswith(_FORMULA_START) or (v.startswith("-") and len(v) > 1 and not re.match(r"^-?[\d.,\s]+$", v)):
            return "'" + v
    return value


# --------------------------------------------------------------------------
# Table reading (CSV / XLSX)
# --------------------------------------------------------------------------


def read_table(path, sheet=None):
    """Return (headers, rows, header_row_number). Rows are lists of strings."""
    p = Path(path)
    suffix = p.suffix.lower()
    if suffix in (".csv", ".tsv", ".txt"):
        raw = p.read_bytes()
        for enc in ("utf-8-sig", "utf-16", "cp1252", "latin-1"):
            try:
                text = raw.decode(enc)
                break
            except UnicodeError:
                continue
        delimiter = "\t" if suffix == ".tsv" else None
        if delimiter is None:
            try:
                delimiter = csv.Sniffer().sniff(text[:4096], delimiters=",;\t|").delimiter
            except csv.Error:
                delimiter = ","
        reader = csv.reader(io.StringIO(text), delimiter=delimiter)
        data = [[norm(c) for c in row] for row in reader]
    elif suffix in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook

        wb = load_workbook(p, read_only=True, data_only=True)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        data = [[norm(c) for c in row] for row in ws.iter_rows(values_only=True)]
        wb.close()
    else:
        raise ValueError(f"Unsupported file type: {suffix} (use .csv, .tsv, .xlsx or .xlsm)")

    data = [row for row in data if any(row)]
    if not data:
        raise ValueError("The file has no data rows.")
    # The header row is the first row with at least two non-empty cells.
    header_idx = next((i for i, r in enumerate(data) if sum(1 for c in r if c) >= 2), 0)
    headers = data[header_idx]
    rows = data[header_idx + 1:]
    return headers, rows, header_idx + 1


# --------------------------------------------------------------------------
# Email validation and classification
# --------------------------------------------------------------------------

EMAIL_RE = re.compile(
    r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@"
    r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+$"
)

FREEMAIL = {
    "gmail.com", "yahoo.com", "yahoo.in", "yahoo.co.in", "hotmail.com", "outlook.com",
    "rediffmail.com", "proton.me", "protonmail.com", "icloud.com", "aol.com", "live.com",
    "ymail.com", "gmx.com", "zoho.com", "mail.com",
}

DOMAIN_TYPOS = {
    "gmial.com": "gmail.com", "gamil.com": "gmail.com", "gmai.com": "gmail.com",
    "gmail.co": "gmail.com", "gmail.con": "gmail.com", "gmal.com": "gmail.com",
    "yahooo.com": "yahoo.com", "yaho.com": "yahoo.com", "yahoo.con": "yahoo.com",
    "hotmial.com": "hotmail.com", "hotmai.com": "hotmail.com", "outlok.com": "outlook.com",
    "outllok.com": "outlook.com", "outlook.con": "outlook.com",
}


def split_emails(cell: str):
    """Split a cell that may hold several addresses. Returns a list of strings."""
    cell = norm(cell)
    if not cell:
        return []
    pieces = [p.strip() for p in re.split(r"[;,|\n]+|\s+/\s+|\s+(?:or|and)\s+", cell) if p.strip()]
    out = []
    for piece in pieces:
        piece = re.sub(r"^mailto:", "", piece, flags=re.I).strip("<>() ")
        if re.search(r"\s", piece):
            parts = piece.split()
            if all("@" in p for p in parts):
                out.extend(p.strip("<>()") for p in parts)
                continue
        out.append(piece)
    return out


def check_email(raw: str):
    """Return (normalised_email_or_None, [problems])."""
    email = norm(raw)
    problems = []
    if not email:
        return None, ["missing_email"]
    if re.search(r"\s", email):
        return None, ["invalid_email: contains whitespace"]
    if email.count("@") != 1:
        return None, ["invalid_email: needs exactly one @"]
    local, domain = email.split("@")
    if not local or not domain:
        return None, ["invalid_email: empty local part or domain"]
    if len(local) > 64 or len(email) > 254:
        return None, ["invalid_email: too long"]
    if local.startswith(".") or local.endswith(".") or ".." in local or ".." in domain:
        return None, ["invalid_email: misplaced dots"]
    if not EMAIL_RE.match(email):
        return None, ["invalid_email: bad characters or domain format"]
    tld = domain.rsplit(".", 1)[1].lower()
    if not (tld.isalpha() or tld.startswith("xn--")) or len(tld) < 2:
        return None, ["invalid_email: bad top-level domain"]
    email = email.lower()
    domain = domain.lower()
    if domain in DOMAIN_TYPOS:
        problems.append(f"suspect_typo: did you mean @{DOMAIN_TYPOS[domain]}?")
    return email, problems


ROLE_TIERS = [
    (1, "careers", {"careers", "career", "careersindia"}),
    (2, "jobs", {"jobs", "job", "openings", "vacancies"}),
    (3, "recruiting", {"recruit", "recruiting", "recruitment", "recruiter", "recruiters", "talent",
                       "talentacquisition", "hiring", "apply", "applications", "application",
                       "campus", "freshers", "university", "earlycareers"}),
    (4, "hr", {"hr", "humanresources", "people", "peopleops", "peopleandculture", "hrd"}),
]
GENERIC_LOCALS = {"info", "contact", "hello", "hi", "support", "sales", "admin", "office", "enquiry",
                  "inquiry", "mail", "team", "help", "marketing", "press", "media", "service",
                  "services", "accounts", "billing", "enquiries", "inquiries"}
NOREPLY_LOCALS = {"noreply", "donotreply", "mailerdaemon", "postmaster", "bounce", "bounces",
                  "notifications", "notification", "newsletter", "unsubscribe"}


def classify_email(email: str):
    """Return (priority_number, label). Lower is better; 9 means do not use."""
    local = email.split("@")[0].lower()
    squashed = re.sub(r"[^a-z]", "", local)
    if squashed in NOREPLY_LOCALS:
        return 9, "noreply"
    tokens = [t for t in re.split(r"[._+\-]+", local) if t]
    for tier, label, words in ROLE_TIERS:
        if squashed in words or any(t in words for t in tokens):
            return tier, label
    if squashed in GENERIC_LOCALS or (tokens and all(t in GENERIC_LOCALS for t in tokens)):
        return 6, "generic"
    return 5, "other"


def domain_of(email: str) -> str:
    return email.split("@")[-1].lower()


def registrable(domain: str) -> str:
    """Rough registrable-domain guess (last two labels; three for co.xx style)."""
    domain = re.sub(r"^https?://", "", domain.strip().lower()).split("/")[0]
    domain = re.sub(r"^www\.", "", domain)
    labels = domain.split(".")
    if len(labels) >= 3 and labels[-2] in {"co", "com", "org", "net", "ac", "gov", "edu"} and len(labels[-1]) == 2:
        return ".".join(labels[-3:])
    return ".".join(labels[-2:])


# --------------------------------------------------------------------------
# Job-location screening: exclude China, North Korea and the United States
# --------------------------------------------------------------------------

_CHINA_CITIES = ("beijing", "shanghai", "shenzhen", "guangzhou", "chengdu", "hangzhou", "wuhan",
                 "nanjing", "tianjin", "chongqing", "xi'an", "xian", "suzhou", "dongguan", "qingdao")
_US_CITIES = ("new york", "san francisco", "seattle", "austin", "boston", "chicago", "los angeles",
              "san jose", "mountain view", "palo alto", "sunnyvale", "redmond", "cupertino",
              "menlo park", "atlanta", "denver", "dallas", "houston", "washington, dc",
              "washington d.c.", "san diego", "santa clara", "san mateo", "raleigh", "pittsburgh")
_US_STATES = ("alabama", "alaska", "arizona", "arkansas", "california", "colorado", "connecticut",
              "delaware", "florida", "georgia", "hawaii", "idaho", "illinois", "indiana", "iowa",
              "kansas", "kentucky", "louisiana", "maine", "maryland", "massachusetts", "michigan",
              "minnesota", "mississippi", "missouri", "montana", "nebraska", "nevada",
              "new hampshire", "new jersey", "new mexico", "north carolina", "north dakota", "ohio",
              "oklahoma", "oregon", "pennsylvania", "rhode island", "south carolina", "south dakota",
              "tennessee", "texas", "utah", "vermont", "virginia", "washington state",
              "west virginia", "wisconsin", "wyoming")

_EXPLICIT = [
    ("China", re.compile(r"\bchina\b|\bprc\b|people'?s republic of china|mainland china", re.I)),
    ("North Korea", re.compile(r"north korea|\bdprk\b|pyongyang|democratic people'?s republic of korea", re.I)),
    ("United States", re.compile(r"\busa\b|\bu\.s\.a?\.?(?=\W|$)|united states", re.I)),
]
_US_UPPER = re.compile(r"(?<![A-Za-z])US(?![A-Za-z])")  # only the capitalised token "US"
_REVIEW_REGIONS = re.compile(r"hong kong|macau|macao|taiwan", re.I)


def classify_location(text: str):
    """Return (status, reason). status: excluded | review | ok | unknown."""
    text = norm(text)
    if not text:
        return "unknown", "no location given"
    parts = [p.strip() for p in re.split(r"[;|]+|\s/\s|\bor\b", text) if p.strip()]
    results = [_classify_part(p) for p in parts]
    excluded = [r for r in results if r[0] == "excluded"]
    if excluded and len(excluded) == len(results):
        return "excluded", excluded[0][1]
    if excluded:
        return "review", "multi-location listing includes " + excluded[0][1].replace("job location in ", "") + "; confirm an allowed location exists"
    reviews = [r for r in results if r[0] == "review"]
    if reviews:
        return "review", reviews[0][1]
    return "ok", ""


def _classify_part(part: str):
    for country, rx in _EXPLICIT:
        if rx.search(part):
            return "excluded", f"job location in {country}"
    if _US_UPPER.search(part):
        return "excluded", "job location in United States"
    low = part.lower()
    if any(city in low for city in _CHINA_CITIES):
        return "excluded", "job location in China (city name)"
    if _REVIEW_REGIONS.search(part):
        return "review", "Hong Kong/Macau/Taiwan: not auto-excluded; you decide whether to treat as China"
    if any(re.search(rf"\b{re.escape(c)}\b", low) for c in _US_CITIES):
        return "review", "likely a US city; confirm the job is not US-based"
    if any(re.search(rf"\b{re.escape(s)}\b", low) for s in _US_STATES):
        return "review", "possible US state name; confirm the job is not US-based"
    if re.search(r"\bremote\b|work from home|\bwfh\b|anywhere", low):
        return "review", "remote listing; confirm the eligible countries"
    return "ok", ""


def eprint(*args):
    print(*args, file=sys.stderr)
