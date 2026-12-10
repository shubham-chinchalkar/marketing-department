"""Deterministic scorecard maths for the Weekly Marketing Review.

Mirrors the scorecard workbook: the latest week is the last row where
'Audience reached' is filled in; the baseline is the average of the 4 weeks
before it; status is On track / Watch / Off track against target.
No third-party packages are needed for CSV input; .xlsx input needs openpyxl.
"""
from __future__ import annotations

import csv
import io
import json
from dataclasses import dataclass, field

# key, label prefix used to find the target row, column offset in the log, lower-is-better
METRICS = [
    ("reach", "Audience reached", 1, False),
    ("followers", "New followers", 2, False),
    ("leads", "New leads", 3, False),
    ("conversations", "Sales conversations", 4, False),
    ("customers", "New customers", 5, False),
    ("cpl", "Cost per lead", 6, True),
    ("content", "Pieces of content", 7, False),
]
FUNNEL = [
    ("Reach to new followers", "followers", "reach"),
    ("Followers to leads", "leads", "followers"),
    ("Leads to conversations", "conversations", "leads"),
    ("Conversations to customers", "customers", "conversations"),
]
SMALL_BASELINE = 10      # below this, don't talk in percentages
UNUSUAL = 0.25           # change vs baseline that counts as unusual
FUNNEL_WEAK = 0.80       # a step below 80% of its own usual rate is weak


def _num(v):
    if v is None or v == "":
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).replace(",", "").replace("£", "").replace("$", "").replace("€", "").replace("₹", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


def rows_from_csv_text(text: str):
    return [row for row in csv.reader(io.StringIO(text))]


def rows_from_xlsx(path: str, sheet: str = "Weekly scorecard"):
    import openpyxl  # imported lazily so CSV use needs nothing installed
    ws = openpyxl.load_workbook(path, data_only=True)[sheet]
    return [[c.value for c in row] for row in ws.iter_rows()]


@dataclass
class Report:
    weeks_logged: int
    latest_week: str
    metrics: dict = field(default_factory=dict)
    funnel: list = field(default_factory=list)
    weakest_step: str | None = None
    notes: list = field(default_factory=list)

    def to_json(self):
        return json.dumps(self.__dict__, indent=2, default=str)


def parse(rows):
    """Return (targets, log) where log is a list of dicts keyed by metric, in week order."""
    header_idx = next((i for i, r in enumerate(rows) if r and str(r[0]).strip().startswith("Week commencing")), None)
    if header_idx is None:
        raise ValueError("Couldn't find the weekly log (a header row starting 'Week commencing').")
    targets = {}
    for r in rows[:header_idx]:
        if not r:
            continue
        label = str(r[0] or "").strip()
        for key, prefix, _, _ in METRICS:
            if label.startswith(prefix) and len(r) > 1 and _num(r[1]) is not None:
                targets[key] = _num(r[1])
    log = []
    for r in rows[header_idx + 1:]:
        if not r or len(r) < 2:
            continue
        entry = {"week": r[0]}
        for key, _, off, _ in METRICS:
            entry[key] = _num(r[off]) if len(r) > off else None
        log.append(entry)
    # The latest week is the last row where 'Audience reached' is filled in.
    last = max((i for i, e in enumerate(log) if e["reach"] is not None), default=-1)
    return targets, log[: last + 1]


def _avg(vals):
    vals = [v for v in vals if v is not None]
    return sum(vals) / len(vals) if vals else None


def _status(value, target, lower_better):
    if value is None or target is None:
        return ""
    if lower_better:
        return "On track" if value <= target else ("Watch" if value <= target * 1.2 else "Off track")
    return "On track" if value >= target else ("Watch" if value >= target * 0.8 else "Off track")


def _wrong_way_three_weeks(series, lower_better):
    pts = [v for v in series[-4:]]
    if len(pts) < 4 or any(v is None for v in pts):
        return False
    diffs = [pts[i + 1] - pts[i] for i in range(3)]
    return all(d > 0 for d in diffs) if lower_better else all(d < 0 for d in diffs)


def analyse(rows) -> Report:
    targets, log = parse(rows)
    n = len(log)
    rep = Report(weeks_logged=n, latest_week=str(log[-1]["week"]) if n else "")
    if n == 0:
        rep.notes.append("No weeks logged yet.")
        return rep
    for key, _, _, lower in METRICS:
        series = [e[key] for e in log]
        latest = series[-1]
        last = series[-2] if n >= 2 else None
        baseline = _avg(series[-5:-1]) if n >= 5 else None
        m = {"latest": latest, "last_week": last, "baseline": baseline, "target": targets.get(key),
             "status": _status(latest, targets.get(key), lower), "flag": ""}
        if latest is not None and baseline:
            if key != "cpl" and baseline < SMALL_BASELINE:
                m["flag"] = "Small numbers: read as counts"
            elif abs(latest / baseline - 1) >= UNUSUAL:
                m["flag"] = "Up 25%+" if latest > baseline else "Down 25%+"
        if _wrong_way_three_weeks(series, lower):
            m["flag"] = (m["flag"] + "; " if m["flag"] else "") + "Wrong way 3 weeks running"
        if latest == 0 and baseline and baseline >= 1:
            m["flag"] = (m["flag"] + "; " if m["flag"] else "") + "Zero: check tracking before trusting"
        rep.metrics[key] = m
    worst = None
    for label, num, den in FUNNEL:
        ln, ld = rep.metrics[num], rep.metrics[den]
        latest = ln["latest"] / ld["latest"] if ln["latest"] is not None and ld["latest"] else None
        usual = ln["baseline"] / ld["baseline"] if ln["baseline"] is not None and ld["baseline"] else None
        ratio = latest / usual if latest is not None and usual else None
        weak = ratio is not None and ratio < FUNNEL_WEAK
        rep.funnel.append({"step": label, "latest_rate": latest, "usual_rate": usual,
                           "vs_usual": ratio, "weak": weak})
        if ratio is not None and (worst is None or ratio < worst[0]):
            worst = (ratio, label)
    if worst and worst[0] < FUNNEL_WEAK:
        rep.weakest_step = worst[1]
    if n < 5:
        rep.notes.append("Fewer than 5 weeks logged: no baseline or trend yet.")
    return rep


def _fmt(v, pct=False):
    if v is None:
        return "-"
    return f"{v:.1%}" if pct else (f"{v:,.0f}" if abs(v) >= 100 else f"{v:,.2f}".rstrip("0").rstrip("."))


def to_markdown(rep: Report) -> str:
    out = [f"## Numbers report (calculated by code, not by the model)",
           f"Weeks logged: {rep.weeks_logged}. Latest week: {rep.latest_week}.", "",
           "| Metric | Latest | Last week | 4-week baseline | Target | Status | Flag |", "|---|---|---|---|---|---|---|"]
    names = {k: p for k, p, _, _ in METRICS}
    for key, m in rep.metrics.items():
        out.append(f"| {names[key]} | {_fmt(m['latest'])} | {_fmt(m['last_week'])} | {_fmt(m['baseline'])} | "
                   f"{_fmt(m['target'])} | {m['status'] or '-'} | {m['flag'] or '-'} |")
    out += ["", "| Funnel step | Latest rate | Usual rate | Latest vs usual |", "|---|---|---|---|"]
    for f in rep.funnel:
        out.append(f"| {f['step']} | {_fmt(f['latest_rate'], True)} | {_fmt(f['usual_rate'], True)} | "
                   f"{_fmt(f['vs_usual'], True)}{' (weak)' if f['weak'] else ''} |")
    out.append("")
    out.append(f"Weakest funnel step: {rep.weakest_step or 'none below 80% of its usual rate'}")
    out += [f"Note: {n}" for n in rep.notes]
    return "\n".join(out)
