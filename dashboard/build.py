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


SHIFTS = []  # [(from_week, days_earlier)] from plan.md section 11, filled in below


def shift_days(n):
    return sum(d for w, d in SHIFTS if n >= w)


def week_start(n, orig=False):
    s = PLAN_START if n == 1 else dt.date(2026, 12, 7) + dt.timedelta(days=7 * (n - 2))
    return s if orig else s - dt.timedelta(days=shift_days(n))


def week_end(n, orig=False):
    if n == 1:
        return dt.date(2026, 12, 6) - (dt.timedelta(0) if orig else dt.timedelta(days=shift_days(1)))
    return week_start(n, orig) + dt.timedelta(days=6)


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




# ---------- tiny markdown renderer (for our own lesson files) ----------
import html as _html
ALLOWED_TAGS = ("details", "summary", "b", "br")


def _inline(t):
    t = _html.escape(t, quote=False)
    for tag in ALLOWED_TAGS:
        t = t.replace(f"&lt;{tag}&gt;", f"<{tag}>").replace(f"&lt;/{tag}&gt;", f"</{tag}>")
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\[([^\]]+)\]\((https://[^)\s]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"<span class='lnk'>\1</span>", t)
    t = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])", r"<em>\1</em>", t)
    return t


def render_md(text):
    lines = text.splitlines()
    out, i = [], 0
    rp_section = False  # inside a 🎭 role-play section: character lines get one ▶ for the whole line
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1
            continue
        if re.match(r"^-{3,}$", s):
            out.append("<hr>"); i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)", s)
        if m:
            lvl = min(4, len(m[1]) + 1)
            rp_section = bool(re.search(r"role-play|🎭", m[2], re.I))
            out.append(f"<h{lvl}>{_inline(m[2])}</h{lvl}>"); i += 1; continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                r = lines[i].strip()
                if not re.match(r"^\|\s*:?-", r):
                    rows.append([c.strip() for c in r.strip("|").split("|")])
                i += 1
            head, body = rows[0], rows[1:]
            h = "".join(f"<th>{_inline(c)}</th>" for c in head)
            b = "".join("<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(f"<div class='tbl'><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>")
            continue
        if s.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            def _bq(x):
                en = ""
                tm = re.search(r"\s*\{([^}]+)\}\s*$", x)
                if tm:
                    en, x = tm[1].strip(), x[:tm.start()]
                m2 = re.match(r"^\*\*([^*]{1,30}):\*\*\s*(.+)$", x)
                if not m2:
                    return _inline(x)
                tr = f' <button class="tr-btn" data-tr aria-label="Show English">EN</button><span class="tr">{_html.escape(en)}</span>' if en else ""
                label = x[:len(x) - len(m2[2])]
                # one ▶ per sentence, so a single sentence can be replayed on its own
                parts = [p for p in re.split(r"(?<=[.!?…])\s+(?=[¿¡\"*_(]*[A-ZÁÉÍÓÚÑ¿¡])", m2[2].strip()) if p.strip()]
                if len(strip_md(m2[2]).split()) <= 8:  # short lines (e.g. ¡Hola! ¿Qué tal?) keep a single ▶
                    parts = [m2[2].strip()]
                merged = []  # a tiny sentence (Sí. / ¡Hola!) rides along with its neighbour
                for part in parts:
                    if merged and len(strip_md(merged[-1]).split()) <= 2:
                        merged[-1] += " " + part
                    else:
                        merged.append(part)
                if len(merged) > 1 and len(strip_md(merged[-1]).split()) <= 2:
                    last = merged.pop()  # pop first: merged[-2] would point past the end after the pop
                    merged[-1] += " " + last
                parts = merged
                html_parts = []
                spoken_all = []
                for part in parts:
                    spoken = re.sub(r"\([^)]*\)", "", strip_md(part)).strip()
                    spoken_all.append(spoken)
                    btn = f' <button class="say" data-say="{_html.escape(spoken, quote=True)}" aria-label="Play">▶</button>' if spoken else ""
                    html_parts.append(_inline(part) + btn)  # ▶ at the end of each sentence
                who = strip_md(m2[1]).strip().lower()
                if rp_section and who not in ("tú", "tu", "you"):
                    # role-play character line: one ▶ for the whole line first (listen before reading),
                    # then the words, with a ▶ after each sentence (none when it's a single sentence)
                    whole = " ".join(x for x in spoken_all if x)
                    big = f'<button class="say say-line" data-say="{_html.escape(whole, quote=True)}" aria-label="Play the whole line" title="Play the whole line"><svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M2 1l7 4-7 4z" fill="currentColor"/></svg></button>'
                    if len(parts) > 1:
                        words = " ".join(_inline(part) + (f' <button class="say sm" data-say="{_html.escape(sp, quote=True)}" aria-label="Play">▶</button>' if sp else "")
                                         for part, sp in zip(parts, spoken_all))
                    else:
                        words = _inline(parts[0]) if parts else ""
                    return f'<span class="rp-line">{_inline(label)}{big}<span class="rp-words">{words}{tr}</span></span>'
                return _inline(label) + " " + " ".join(html_parts) + tr
            out.append("<blockquote>" + "<br>".join(_bq(x) for x in buf if x) + "</blockquote>")
            continue
        if re.match(r"^([-*]|\d+\.)\s", s):
            ordered = bool(re.match(r"^\d+\.", s))
            items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s", lines[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i])); i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{_inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        if s.startswith("<details") or s.startswith("</details"):
            buf = []
            while i < len(lines) and lines[i].strip():
                buf.append(lines[i].strip()); i += 1
                if buf[-1].endswith("</details>"):
                    break
            out.append(_inline(" ".join(buf)).replace("</summary>", "</summary><div class='ans'>").replace("</details>", "</div></details>"))
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|[-*]\s|\d+\.\s|<details|-{3,}$)", lines[i].strip()):
            buf.append(lines[i].strip()); i += 1
        out.append("<p>" + "<br>".join(_inline(x) for x in buf) + "</p>")
    return "\n".join(out)


def parse_deck(text):
    cards, header = [], None
    for line in text.splitlines():
        if not line.startswith("|"):
            header = None if not line.strip() else header
            continue
        if re.match(r"^\|\s*:?-", line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and cells[0] == "#":
            header = [c.lower() for c in cells]
            continue
        if not header or not cells[0].isdigit():
            continue
        col = lambda key: next((cells[j] for j, h in enumerate(header) if key in h and j < len(cells)), "")
        front, back = col("front"), col("back")
        example, sounds, ctx = col("example"), col("sounds like"), col("in context")
        say = example if example else (back if "spanish" in next((h for h in header if "back" in h), "") else "")
        is_letter = "letter" in next((h for h in header if "front" in h), "")
        cards.append({"letter": strip_md(front) if is_letter else "", "front": strip_md(front), "back": strip_md(back), "sounds": strip_md(sounds),
                      "context": strip_md(ctx or example), "say": strip_md(say)})
    return cards


# ---------- profile ----------
profile = read("learner-profile.md")
m = re.search(r"\*\*Assessed level\*\*\s*\|\s*([^|]+)\|", profile)
assessed = strip_md(m.group(1)) if m else "Not assessed"
m = re.search(r"\*\*Language\*\*\s*\|\s*([^|]+)\|", profile)
language = strip_md(m.group(1)) if m else "Spanish"

m = re.search(r"~\s*(\d+(?:\.\d+)?)\s*(hr|hour|h|min)\w*\s+focused", profile)
daily_goal = (round(float(m[1]) * 60) if m[2].startswith("h") else int(float(m[1]))) if m else 60

# ---------- plan: phases + weeks ----------
plan = read("learning/plan.md")
# ---------- checkpoint reviews: schedule changes (section 11) ----------
changes = []
for r in table_rows(section(plan, r"^## 11\.")):
    cm = re.search(r"(Checkpoint|Milestone) (\d)", r[0]) if r else None
    sm = re.search(r"Weeks? (\d+)\D{1,3}\d*\s*moved (\d+) days? (earlier|later)", r[-1]) if r else None
    rm = re.search(r"(\d{1,2}) (\w{3})", r[2]) if cm and len(r) > 2 else None
    if not cm:
        continue
    code = ("CP" if cm[1] == "Checkpoint" else "M") + cm[2]
    reached = dt.date(2026 if MONTHS[rm[2]] == 12 else 2027, MONTHS[rm[2]], int(rm[1])).isoformat() if rm else None
    days = (int(sm[2]) * (1 if sm[3] == "earlier" else -1)) if sm else 0
    if sm:
        SHIFTS.append((int(sm[1]), days))
    changes.append({"code": code, "reached": reached, "pace": strip_md(r[3]) if len(r) > 3 else "",
                    "change": strip_md(r[-1]), "fromWeek": int(sm[1]) if sm else None, "days": days})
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
                      "origStart": week_start(n, True).isoformat(), "origEnd": week_end(n, True).isoformat(),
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
    ch = next((c for c in changes if c["code"] == code and c["reached"]), None)
    if ch:  # reached: show it on the day it was reached
        date = dt.date.fromisoformat(ch["reached"])
    milestones.append({"code": code, "kind": kind, "name": re.sub(r"^[✅★]\s*", "", name),
                       "date": date.isoformat() if date else None, "criteria": strip_md(r[2]),
                       "week": wk["n"] if wk else None, "reached": bool(ch),
                       "change": ch["change"] if ch else "", "days": ch["days"] if ch else 0})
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
    short = re.search(r"\*\*In short:\*\*\s*(.+)", t)
    ag = re.search(r"\*\*By the end of today you can:\*\*\s*\n((?:\d+\..*\n?)+)", t)
    outcomes = [strip_md(re.sub(r"^\d+\.\s*", "", x)) for x in ag[1].strip().splitlines()] if ag else []
    cards = 0
    deck_title = ""
    if fc and (ROOT / fc[1]).exists():
        ft = (ROOT / fc[1]).read_text(encoding="utf-8")
        cards = len(re.findall(r"^\|\s*\d+\s*\|", ft, re.M))
        deck_title = strip_md(ft.splitlines()[0].lstrip("# ").replace("Flashcards:", ""))
    body = "\n".join(l for l in t.splitlines()[1:] if not l.startswith("**Plan:**"))
    body = body.split("## Session notes")[0]
    deck_cards, decks = [], []
    if fc and (ROOT / fc[1]).exists():
        ftext = (ROOT / fc[1]).read_text(encoding="utf-8")
        chunks = re.split(r"(?m)^## Deck:\s*", ftext)
        if len(chunks) == 1:
            deck_cards = parse_deck(ftext)
        else:
            for ch in chunks[1:]:
                dtitle, _, rest = ch.partition("\n")
                cards_ = parse_deck(rest)
                if cards_:
                    decks.append({"title": strip_md(dtitle), "start": len(deck_cards), "count": len(cards_)})
                    deck_cards += cards_
    lessons.append({"html": render_md(body), "md": body, "deck": deck_cards, "n": int(lm[2]), "date": lm[1], "title": title, "week": int(wkm[1]) if wkm else None,
                    "done": done, "file": f"lessons/{f.name}", "load": strip_md(load[1]) if load else "", "outcomes": outcomes, "short": strip_md(short[1]) if short else "",
                    "flashcards": fc[1] if fc else None, "deckTitle": deck_title, "decks": decks or [{"title": deck_title, "start": 0, "count": len(deck_cards)}], "cards": cards,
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

# ---------- vocabulary by category (learning/vocabulary.md) ----------
status_by = {}
for r in vocab:
    if len(r) > 4:
        for part in strip_md(r[0]).split("/"):
            status_by[part.strip().lower()] = r[4].strip().lower()
vocabulary = []
for block in re.split(r"^## ", read("learning/vocabulary.md"), flags=re.M)[1:]:
    head = block.splitlines()[0].strip()
    note = re.search(r"^_(.+)_\s*$", block, re.M)
    items = []
    group_notes = {}
    # optional "### Sub-group" headings split a category (e.g. regular / irregular verbs)
    parts = re.split(r"^### ", block, flags=re.M)
    chunks = [("", parts[0])] + [(x.splitlines()[0].strip(), x) for x in parts[1:]]
    for group, chunk in chunks:
        rows = [l for l in chunk.splitlines() if l.startswith("|") and not re.match(r"^\|\s*:?-", l)]
        gnote = re.search(r"^_(.+)_\s*$", chunk, re.M)
        if group and gnote:
            group_notes[strip_md(group)] = strip_md(gnote[1])
        if not rows:
            continue
        hdr = [c.strip().lower() for c in rows[0].strip("|").split("|")]
        for l in rows[1:]:
            c = [strip_md(x) for x in l.strip().strip("|").split("|")]
            get = lambda k: next((c[j] for j, h in enumerate(hdr) if h.startswith(k) and j < len(c)), "")
            lesson = int(re.sub(r"\D", "", get("lesson")) or 0)
            if "letter" in hdr:
                items.append({"es": get("letter"), "en": get("spain sound"), "say": get("example"), "example": get("example"),
                              "sounds": get("sounds"), "lesson": lesson, "status": ""})
            else:
                es = get("spanish")
                st = status_by.get(es.lower(), "") or next((status_by[k] for k in (x.strip().lower() for x in es.split("/")) if k in status_by), "")
                forms = [f.strip() for f in get("forms").split("·") if f.strip()]
                items.append({"es": es, "en": get("english"), "say": es, "sounds": get("sounds"), "lesson": lesson, **({"forms": forms} if forms else {}),
                              **({"group": strip_md(group)} if group else {}),
                              **({"tag": get("also")} if get("also") else {}),
                              "status": "solid" if "solid" in st else "shaky" if "shaky" in st else ""})
    if not items:
        continue
    vocabulary.append({"cat": head, "note": strip_md(note[1]) if note and not note[1].startswith("Everything") else "", "items": items, **({"groupNotes": group_notes} if group_notes else {})})

# language profiles (one per learner-profile file; more can be added later)
FLAGS = {"spanish": ("es", "Español", "🇪🇸", "¡Hola")}
lang_key = language.split()[0].lower()
code, label, flag, hello = FLAGS.get(lang_key, (lang_key[:2], language.split()[0], "🌍", "Hello"))
profiles = [{"code": code, "label": label, "language": language.split()[0], "flag": flag, "hello": hello, "current": True}]

claude_md = read("CLAUDE.md")
rules = section(claude_md, r"^## Hard rules")
tutor_context = "LEARNER PROFILE:\n" + profile + "\n\nTUTOR HARD RULES:\n" + rules

vocab_known = [strip_md(r[0]) for r in vocab]

data = {
    "vocabKnown": vocab_known,
    "tutorContext": tutor_context,
    "generated": dt.datetime.now().isoformat(timespec="minutes"),
    "today": dt.date.today().isoformat(),
    "planStart": PLAN_START.isoformat(),
    "planEnd": weeks[-1]["end"] if weeks else None,
    "scheduleChanges": changes,
    "language": language,
    "assessed": assessed,
    "vocabulary": vocabulary,
    "dailyGoal": daily_goal,
    "profiles": profiles,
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
      f"{len(lessons)} lessons, {len(practice)} practice days, {len(vocab)} vocab, "
      f"{sum(len(c['items']) for c in vocabulary)} vocabulary items in {len(vocabulary)} categories")
