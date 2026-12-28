#!/usr/bin/env python3
"""Move the learning schedule after a checkpoint review.

The schedule changes live in learning/plan.md, section 11 ("Checkpoint reviews and
schedule changes"). Each row whose last cell reads "Weeks N–31 moved D days earlier"
(or "later") shifts every week from N on. dashboard/build.py reads the same table.

Usage (run from the repo root):
  python3 .claude/skills/checkpoint-review/move_schedule.py --from-week 5 --days 7
      one-time move after adding the row: renames dated lesson, flashcard and audio
      files of those weeks, fixes every link, shifts the day cells in section 10,
      then rewrites all week and phase dates in the plan from the table.
  python3 .claude/skills/checkpoint-review/move_schedule.py --dates-only
      only rewrites the plan's week and phase dates from the table (safe to rerun).
Add --dry-run to print what would change.
"""
import argparse, datetime as dt, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[3]
PLAN = ROOT / "learning" / "plan.md"
MON = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
DAYS = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
PLAN_START = dt.date(2026, 12, 1)

def shifts(plan):
    """[(from_week, days_earlier)] from section 11 (negative = later)."""
    m = re.search(r"^## 11\..*?(?=^## |\Z)", plan, re.M | re.S)
    out = []
    for line in (m[0] if m else "").splitlines():
        sm = re.search(r"Weeks? (\d+)\D{1,3}\d*\s*moved (\d+) days? (earlier|later)", line)
        if line.startswith("|") and sm:
            out.append((int(sm[1]), int(sm[2]) * (1 if sm[3] == "earlier" else -1)))
    return out

def week_range(n, sh):
    s = PLAN_START if n == 1 else dt.date(2026, 12, 7) + dt.timedelta(days=7 * (n - 2))
    e = dt.date(2026, 12, 6) if n == 1 else s + dt.timedelta(days=6)
    d = sum(days for w, days in sh if n >= w)
    return s - dt.timedelta(days=d), e - dt.timedelta(days=d)

def fmt_range(s, e, sep="–"):
    if s.month == e.month:
        return f"{s.day}{sep}{e.day} {MON[e.month-1]}"
    return f"{s.day} {MON[s.month-1]} – {e.day} {MON[e.month-1]}"

def year_for(month):
    return 2026 if month == 12 else 2027

def rewrite_dates(plan, sh):
    # section 5 week rows: | 6 | 4–10 Jan | ...
    def wk_row(m):
        s, e = week_range(int(m[1]), sh)
        return f"| {m[1]} | {fmt_range(s, e)} |"
    plan = re.sub(r"^\| (\d{1,2}) \| [^|]+ \|", wk_row, plan, flags=re.M)
    # section 3 phase rows: | 1. Foundations | W1–W5 | 1 Dec – 3 Jan |
    def ph_row(m):
        s, _ = week_range(int(m[2]), sh); _, e = week_range(int(m[3]), sh)
        return f"{m[1]}| {s.day} {MON[s.month-1]} – {e.day} {MON[e.month-1]} |"
    plan = re.sub(r"^(\| \d\. [^|]+\| W(\d+)–W(\d+) )\| [^|]+ \|", ph_row, plan, flags=re.M)
    # section 10 headers: ### Week 6 (4–10 Jan): ...
    def hd(m):
        s, e = week_range(int(m[1]), sh)
        return f"### Week {m[1]} ({fmt_range(s, e)}):"
    return re.sub(r"^### Week (\d+) \([^)]*\):", hd, plan, flags=re.M)

def shift_day_cells(plan, from_week, days):
    """Shift '| Mon 28 Dec |' and '(or Sun 3)' cells under ### Week N headers, N >= from_week."""
    out, cur = [], 0
    for line in plan.splitlines(keepends=True):
        hm = re.match(r"^### Week (\d+) ", line)
        if hm: cur = int(hm[1])
        elif line.startswith("## "): cur = 0
        if cur >= from_week and line.startswith("| "):
            def cell(m):
                d = dt.date(year_for(MON.index(m[3]) + 1), MON.index(m[3]) + 1, int(m[2])) - dt.timedelta(days=days)
                txt = f"| {DAYS[d.weekday()]} {d.day} {MON[d.month-1]}"
                if m[4]:
                    d2 = d + dt.timedelta(days=1)
                    txt += f" (or {DAYS[d2.weekday()]} {d2.day})"
                return txt + " |"
            line = re.sub(r"^\| (\w{3}) (\d{1,2}) (\w{3})( \(or \w{3} \d{1,2}\))? \|", cell, line)
        out.append(line)
    return "".join(out)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-week", type=int); ap.add_argument("--days", type=int)
    ap.add_argument("--dates-only", action="store_true"); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    plan = PLAN.read_text(encoding="utf-8")
    sh = shifts(plan)
    renames = {}
    if not a.dates_only:
        assert a.from_week and a.days, "--from-week and --days are required"
        assert (a.from_week, a.days) in sh, "add the row to plan.md section 11 first"
        delta = dt.timedelta(days=a.days)
        newd = lambda iso: (dt.date.fromisoformat(iso) - delta).isoformat()
        for f in sorted((ROOT / "lessons").glob("*_lesson-*.md")):
            t = f.read_text(encoding="utf-8")
            wk = re.search(r"\*\*Week (\d+)\*\*", t)
            if not wk or int(wk[1]) < a.from_week: continue
            renames[f] = f.with_name(newd(f.name[:10]) + f.name[10:])
            for link in re.findall(r"\(\.\./(flashcards/[^)]+)\)", t):
                p = ROOT / link
                if p.exists() and re.match(r"\d{4}-\d\d-\d\d", p.name):
                    renames[p] = p.with_name(newd(p.name[:10]) + p.name[10:])
        stems = {o.stem: n.stem for o, n in renames.items()}
        for o, n in renames.items(): print(f"rename {o.relative_to(ROOT)} -> {n.name}")
        if not a.dry_run:
            for o, n in renames.items(): o.rename(n)
            moved = set(renames.values())
            for f in ROOT.rglob("*"):
                if f.suffix not in {".md", ".html"} or any(x in f.parts for x in (".git", "resources")) or f.name == "index.html":
                    continue
                t = f.read_text(encoding="utf-8"); t0 = t
                for o, n in stems.items(): t = t.replace(o, n)
                if f in moved and f.parent.name == "flashcards":
                    t = re.sub(r"(\*\*Date:\*\* )(\d{4}-\d\d-\d\d)", lambda m: m[1] + newd(m[2]), t)
                if t != t0: f.write_text(t, encoding="utf-8")
            plan = PLAN.read_text(encoding="utf-8")
            plan = shift_day_cells(plan, a.from_week, a.days)
    new = rewrite_dates(plan, sh)
    if a.dry_run:
        print("plan dates would change" if new != plan else "plan dates unchanged")
    else:
        PLAN.write_text(new, encoding="utf-8"); print("plan dates rewritten from section 11")

if __name__ == "__main__":
    main()
