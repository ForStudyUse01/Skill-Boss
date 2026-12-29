#!/usr/bin/env python3
"""Heuristic "did this text invent anything?" checker.

Compares a candidate text (a tailored resume or an email) with the master
resume and reports:

  NEW_NUMBER           a figure/percentage/year that is not in the master
  NEW_TERM             a technology/proper-noun-looking term that is not in the master
  KEYWORD_NOT_IN_MASTER a job-description keyword that now appears in the text
                       but is not in the master (the classic keyword-stuffing slip)

This is a safety net, not proof: it cannot judge whether a reworded sentence
still means the same thing. A human read-through is always required. Terms the
user has confirmed in conversation can be passed as `confirmed` so they are
allowed (and so the confirmation is explicit and traceable).
"""
from __future__ import annotations

import re

WORD_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9+#._/&'-]*")
NUM_RE = re.compile(r"(?<![A-Za-z0-9])(\d[\d,]*(?:\.\d+)?)(\s?(?:%|\+|x|k|K|M|lakh|lakhs|crore|cr))?")
SENT_END = (".", "!", "?", ":")


def _clean(token: str) -> str:
    return token.strip(".,;:!?)('\"-/&").strip()


def vocabulary(master_text: str) -> set:
    vocab = set()
    for raw in WORD_RE.findall(master_text):
        t = _clean(raw).lower()
        if not t:
            continue
        for form in {t, t[:-1] if t.endswith("s") else t + "s"}:  # plural/singular tolerance
            vocab.add(form)
        for part in re.split(r"[/&._-]+", t):
            if part:
                vocab.add(part)
                vocab.add(part[:-1] if part.endswith("s") else part + "s")
    return vocab


def numbers(text: str) -> set:
    out = set()
    for m in NUM_RE.finditer(text):
        out.add((m.group(1).replace(",", "") + (m.group(2) or "").replace(" ", "")).lower())
        out.add(m.group(1).replace(",", ""))
    return out


def _tech_shaped(tok: str) -> bool:
    core = tok.strip()
    if len(core) < 2:
        return False
    if re.search(r"[A-Z].*[A-Z]", core) and not core.isupper():  # CamelCase: TensorFlow, MySQL
        return True
    if core.isupper() and len(core) >= 2 and core.isalpha():  # acronyms: AWS, SQL
        return True
    if re.search(r"[0-9+#]", core) and re.search(r"[A-Za-z]", core):  # Python3, C++, C#
        return True
    return False


def check_claims(master_text: str, chunks, keywords=None, confirmed=None):
    """chunks: iterable of (location_label, text). Returns a list of issue dicts."""
    vocab = vocabulary(master_text)
    for extra in (confirmed or []):
        vocab |= vocabulary(extra)
    master_nums = numbers(master_text)
    for extra in (confirmed or []):
        master_nums |= numbers(extra)
    master_lower = master_text.lower()
    confirmed_lower = " ".join(confirmed or []).lower()
    issues = []
    for label, text in chunks:
        text = text or ""
        for m in NUM_RE.finditer(text):
            variants = {(m.group(1).replace(",", "") + (m.group(2) or "").replace(" ", "")).lower(),
                        m.group(1).replace(",", "")}
            if not variants & master_nums:
                issues.append({"type": "NEW_NUMBER", "where": label, "text": m.group(0).strip(),
                               "context": text[max(0, m.start() - 30): m.end() + 30]})
        tokens = list(WORD_RE.finditer(text))
        prev_end_sentence = True
        for i, m in enumerate(tokens):
            raw = m.group(0)
            tok = _clean(raw)
            at_start = prev_end_sentence
            prev_end_sentence = raw.endswith(SENT_END) or text[m.end():m.end() + 1] in SENT_END
            if not tok or tok.isdigit():
                continue
            low = tok.lower()
            parts = [p for p in re.split(r"[/&._-]+", low) if p]
            known = low in vocab or (parts and all(p in vocab for p in parts))
            if known:
                continue
            flagged = _tech_shaped(tok) or (tok[0].isupper() and not at_start and len(tok) > 2)
            if flagged:
                issues.append({"type": "NEW_TERM", "where": label, "text": tok,
                               "context": text[max(0, m.start() - 30): m.end() + 30]})
        for kw in (keywords or []):
            kw = kw.strip()
            if not kw:
                continue
            rx = re.compile(r"(?<![A-Za-z0-9])" + re.escape(kw) + r"(?![A-Za-z0-9])", re.I)
            if rx.search(text) and not rx.search(master_lower) and not rx.search(confirmed_lower):
                issues.append({"type": "KEYWORD_NOT_IN_MASTER", "where": label, "text": kw,
                               "context": text[max(0, rx.search(text).start() - 30): rx.search(text).end() + 30]})
    seen, unique = set(), []
    for it in issues:  # one report per (type, text, location)
        key = (it["type"], it["text"].lower(), it["where"])
        if key not in seen:
            seen.add(key)
            unique.append(it)
    return unique


def parse_list(value):
    """Accept 'a,b,c' or '@path/to/file.txt' (one item per line or comma separated)."""
    if not value:
        return []
    if value.startswith("@"):
        from pathlib import Path

        value = Path(value[1:]).read_text(encoding="utf-8")
    # split on commas, semicolons or newlines, but keep thousands separators ("10,000") together
    return [v.strip() for v in re.split(r"[\n;]+|,(?!\d{3}(?!\d))", value) if v.strip()]
