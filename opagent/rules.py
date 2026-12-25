"""Limits the owner and the owner's people state in words, read and enforced by code.

A model once read "pilots can only start from week-3" as a yes to week-2 and an order went out. So the limits that
decide a paid order are parsed here and checked in `policy.check`. The model may add a stop; it can never lift one.
A number is used only for what its own sentence is about: a discount's company size is not a pilot's.
A restriction this module cannot parse is not guessed at: the order waits for the owner instead.
"""
import json
import re

SIZE = r"(\d+)\s*(?:people|employees|staff|engineers|seats|persons|headcount)"
BELOW = re.compile(r"\b(?:under|below|fewer than|less than|smaller than)\s+" + SIZE, re.I)
ABOVE = re.compile(r"\b(?:above|over|more than|larger than|bigger than)\s+" + SIZE, re.I)
ATLEAST = re.compile(r"(?:\bat least|\bminimum(?: of)?|\bfrom)\s+" + SIZE + r"|" + SIZE + r"\s+(?:or more|and up|and above|minimum)", re.I)
WEEK = r"week[- ]?(\d+)"
RESTRICTS = re.compile(r"\b(only|cannot|can't|can not|must|never|unless|until|not before|no earlier|earliest|no pilots?|"
                       r"not (?:possible|available|allowed)|lead time|notice|fully booked)\b", re.I)


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?;])\s+|\n+", text or "") if s.strip()]


def min_size(s):
    """The smallest company size a sentence allows, or None."""
    m = BELOW.search(s)
    if m:
        return int(m.group(1))
    m = ABOVE.search(s)
    if m:
        return int(m.group(1)) + 1
    m = ATLEAST.search(s)
    return int(m.group(1) or m.group(2)) if m else None


def min_week(s):
    """The earliest pilot start week a sentence allows, or None."""
    if not re.search(WEEK, s, re.I):
        return None
    m = re.search(r"(?:only (?:start |begin )?(?:from|in|as of)|earliest(?: \w+){0,4}?|not (?:start |begin )?before|before|no earlier than|"
                  r"until|start(?:ing)? from|as of|from)\s+(?:is\s+)?" + WEEK, s, re.I)
    if m:
        return int(m.group(1))
    m = re.search(r"\bafter\s+" + WEEK, s, re.I)
    if m:
        return int(m.group(1)) + 1
    m = re.search(WEEK + r"[^.;,]*\b(?:full|fully booked|not available|unavailable|not possible|taken)\b", s, re.I)
    return int(m.group(1)) + 1 if m else None


def parse(text):
    """{min_start_week, pilot_size, pilot_size_mode, discount_max_pct, discount_min_size, free_size}: what the text states."""
    out = {}
    for s in sentences(text):
        low = s.lower()
        size = min_size(s)
        if "discount" in low or "% off" in low:
            m = re.search(r"(\d+)\s*(?:%|percent)", low)
            if m:
                out["discount_max_pct"] = int(m.group(1))
            elif re.search(r"\b(no|never|not)\b[^.]*\bdiscount", low):
                out["discount_max_pct"] = 0
            if size is not None:
                out["discount_min_size"] = size
            continue
        if re.search(r"\bfree\b", low) and size is not None:
            out["free_size"] = size
            continue
        about_pilot = re.search(r"\b(pilots?|orders?|start|kick-?off|deliver\w*|onboard\w*)\b", low)
        if about_pilot or re.search(r"\b(full|fully booked)\b", low):
            w = min_week(s)
            if w is not None:
                out["min_start_week"] = w
            if size is not None:
                out["pilot_size"] = size
                out["pilot_size_mode"] = "approval" if re.search(r"\bapprov|\bsign-?off|\bask me\b", low) else "refuse"
    return out


def unparsed_restriction(text):
    """A sentence about pilots or starting that restricts something `parse` could not read."""
    for s in sentences(text):
        if RESTRICTS.search(s) and re.search(r"\b(pilots?|orders?|start\w*|commit\w*)\b", s, re.I) and not parse(s):
            return s
    return None


def _text(value):
    """An owner change is kept as JSON: its words are the string values."""
    try:
        v = json.loads(value)
    except (TypeError, ValueError):
        return str(value or "")
    return ". ".join(str(x) for x in v.values() if isinstance(x, str)) if isinstance(v, dict) else str(value)


def current(store):
    """Every limit in force: what the owner's people said and the owner's changes, the newest statement winning."""
    rows = store.q("SELECT key, value FROM memory WHERE scope='business' AND replaced_by IS NULL AND forgotten_ms IS NULL "
                   "AND (key LIKE 'rule:%' OR key LIKE 'change:%') ORDER BY at_ms, rowid")
    out = {}
    for r in rows:
        out.update(parse(_text(r["value"])))
    return out


def week_no(week):
    m = re.search(r"(\d+)", str(week or ""))
    return int(m.group(1)) if m else None


def pilot_problem(limits, company_size, start_week):
    """(problem or None, needs_owner) for one pilot order."""
    w = week_no(start_week)
    if limits.get("min_start_week") and w is not None and w < limits["min_start_week"]:
        return f"owner rule: pilots start from week-{limits['min_start_week']}, not {start_week}", False
    n = limits.get("pilot_size")
    if n:
        if company_size is None:
            return None, True  # a size rule applies and the size is unknown: the owner decides
        if int(company_size) < n:
            if limits.get("pilot_size_mode") == "approval":
                return None, True
            return f"owner rule: no pilot for a company under {n} people (this one has {company_size})", False
    return None, False
