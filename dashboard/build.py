#!/usr/bin/env python3
"""Embed real learning data into dashboard/index.html from the repo's real learning files.

Run from anywhere:  python3 dashboard/build.py
Reads: learner-profile.md, learning/plan.md, lessons/*.md, flashcards/*.md, progress/tracker.md
"""
import datetime as dt
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLAN_START = dt.date(2026, 12, 1)
MONTHS = {m: i for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def read(rel):
    p = ROOT / rel
    return p.read_text(encoding="utf-8") if p.exists() else ""


def strip_md(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    return re.sub(r"[*_`]", "", s).strip()


def week_start(n):
    return PLAN_START if n == 1 else dt.date(2026, 12, 7) + dt.timedelta(days=7 * (n - 2))


def week_end(n):
    return dt.date(2026, 12, 6) if n == 1 else week_start(n) + dt.timedelta(days=6)


def table_rows(section):
    """Markdown table rows (excluding header/separator) as lists of cells."""
    rows = []
    for line in section.splitlines():
        if line.startswith("|") and not re.match(r"^\|\s*-", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows[1:] if rows else rows


def section(text, start_pat, end_pat=r"^## "):
    m = re.search(start_pat, text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    e = re.search(end_pat, rest, re.M)
    return rest[: e.start()] if e else rest


# ---------- profile ----------
profile = read("learner-profile.md")
m = re.search(r"\*\*Assessed level\*\*\s*\|\s*([^|]+)\|", profile)
assessed = strip_md(m.group(1)) if m else "Not assessed"
m = re.search(r"\*\*Language\*\*\s*\|\s*([^|]+)\|", profile)
language = strip_md(m.group(1)) if m else "Spanish"

# ---------- plan: phases + weeks ----------
plan = read("learning/plan.md")
weekly = section(plan, r"^## 5\.")
phases, weeks = [], []
for block in re.split(r"^### ", weekly, flags=re.M)[1:]:
    head = block.splitlines()[0]
    pm = re.match(r"Phase (\d+): ([^(]+)\(W(\d+)–W(\d+)\)", head)
    if not pm:
        continue
    num, name, w0, w1 = int(pm[1]), pm[2].strip(), int(pm[3]), int(pm[4])
    phases.append({"num": num, "name": name, "w0": w0, "w1": w1,
                   "start": week_start(w0).isoformat(), "end": week_end(w1).isoformat()})
    for r in table_rows(block):
        if not r or not r[0].isdigit():
            continue
        n = int(r[0])
        weeks.append({"n": n, "phase": num, "dates": r[1],
                      "start": week_start(n).isoformat(), "end": week_end(n).isoformat(),
                      "theme": strip_md(r[2].split("·")[0]), "grammar": strip_md(r[3]),
                      "vocab": strip_md(r[4]), "check": strip_md(r[5]) if len(r) > 5 else ""})

# ---------- milestones ----------
ms_rows = table_rows(section(plan, r"^## 4\."))
milestones = []
for r in ms_rows:
    name = strip_md(r[0])
    cm = re.search(r"(Checkpoint|Milestone) (\d)", name)
    if not cm:
        continue
    kind, k = cm[1], cm[2]
    code = ("CP" if kind == "Checkpoint" else "M") + k
    wk = next((w for w in weeks if re.search(rf"\b{code}\b", w["check"] + " " + w["theme"])), None)
    date = None
    dm = re.search(r"\((\d+) (\w{3})\)", strip_md(r[1]))
    if dm:  # explicit date e.g. "W18 (31 Mar)"
        mo = MONTHS[dm[2]]
        date = dt.date(2026 if mo == 12 else 2027, mo, int(dm[1]))
    elif wk:
        date = dt.date.fromisoformat(wk["end"])
    milestones.append({"code": code, "kind": kind, "name": re.sub(r"^[✅★]\s*", "", name),
                       "date": date.isoformat() if date else None, "criteria": strip_md(r[2]),
                       "week": wk["n"] if wk else None})
milestones.sort(key=lambda x: x["date"] or "9999")

# ---------- lessons + flashcards ----------
lessons = []
for f in sorted((ROOT / "lessons").glob("*_lesson-*.md")):
    t = f.read_text(encoding="utf-8")
    lm = re.match(r"(\d{4}-\d{2}-\d{2})_lesson-(\d+)_", f.name)
    title = strip_md(t.splitlines()[0].lstrip("# "))
    wkm = re.search(r"\*\*Week (\d+)\*\*", t)
    done_m = re.search(r"\*\*Done:\*\*\s*(\S+)", t)
    done = bool(done_m and done_m.group(1) in ("☑", "✅", "[x]", "✔", "✓"))
    fc = re.search(r"\*\*Flashcards:\*\*\s*\[[^\]]*\]\(\.\./(flashcards/[^)]+)\)", t)
    au = re.search(r"\*\*▶ Audio:\*\*\s*\[[^\]]*\]\(\.\./(flashcards/[^)]+)\)", t)
    load = re.search(r"\*\*Today's load:\*\*\s*(.+)", t)
    cards = 0
    deck_title = ""
    if fc and (ROOT / fc[1]).exists():
        ft = (ROOT / fc[1]).read_text(encoding="utf-8")
        cards = len(re.findall(r"^\|\s*\d+\s*\|", ft, re.M))
        deck_title = strip_md(ft.splitlines()[0].lstrip("# ").replace("Flashcards:", ""))
    lessons.append({"n": int(lm[2]), "date": lm[1], "title": title, "week": int(wkm[1]) if wkm else None,
                    "done": done, "file": f"lessons/{f.name}", "load": strip_md(load[1]) if load else "",
                    "flashcards": fc[1] if fc else None, "deckTitle": deck_title, "cards": cards,
                    "audio": au[1] if au else None})
lessons.sort(key=lambda x: x["n"])

# ---------- tracker: practice log + vocabulary ----------
tracker = read("progress/tracker.md")
practice = []
for r in table_rows(section(tracker, r"^## Practice log")):
    if r and re.match(r"\d{4}-\d{2}-\d{2}", r[0]):
        try:
            practice.append({"date": r[0], "minutes": int(re.sub(r"\D", "", r[1]) or 0),
                             "lessons": int(re.sub(r"\D", "", r[2]) or 0) if len(r) > 2 else 0})
        except ValueError:
            pass
vocab = [r for r in table_rows(section(tracker, r"^## Vocabulary")) if r and r[0]]
vocab_solid = sum(1 for r in vocab if len(r) > 4 and "solid" in r[4].lower())

data = {
    "generated": dt.datetime.now().isoformat(timespec="minutes"),
    "today": dt.date.today().isoformat(),
    "planStart": PLAN_START.isoformat(),
    "planEnd": weeks[-1]["end"] if weeks else None,
    "language": language,
    "assessed": assessed,
    "phases": phases,
    "weeks": weeks,
    "milestones": milestones,
    "lessons": lessons,
    "practice": practice,
    "vocab": {"total": len(vocab), "solid": vocab_solid},
}
out = ROOT / "dashboard" / "index.html"
html = out.read_text(encoding="utf-8")
blob = ("// <<DATA (generated by dashboard/build.py — do not edit by hand)\nwindow.DASH = "
        + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";\n// DATA>>")
html, n = re.subn(r"// <<DATA.*?// DATA>>", lambda _: blob, html, count=1, flags=re.S)
if n != 1:
    raise SystemExit("Data markers not found in dashboard/index.html")
out.write_text(html, encoding="utf-8")
print(f"Updated {out.relative_to(ROOT)}: {len(weeks)} weeks, {len(milestones)} milestones, "
      f"{len(lessons)} lessons, {len(practice)} practice days, {len(vocab)} vocab")
