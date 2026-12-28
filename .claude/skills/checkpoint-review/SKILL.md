---
name: checkpoint-review
description: At every checkpoint the learner reaches (✅ Checkpoint 1–3, ★ Milestone 1), review their progress and adjust the learning plan and schedule, moving it earlier or later to match their pace. The dashboard heatmap and plan follow. Run from `sync` when a checkpoint lesson is synced, or when the learner asks for a checkpoint review.
---

# Checkpoint review: review progress, adjust the plan and schedule

Standing instruction from the learner (28 Dec 2026): **at every checkpoint reached, review progress and adjust the plan and schedule. Only move the schedule at a checkpoint**, never in between. Keep the original plan for reference in `learning/2026-12-01-plan.md` (never edit its dates).

## 1. Review
Gather: the checkpoint lesson's session notes and results, `progress/tracker.md` (flagged patterns, wins, hours), the practice log, and the plan's planned date for the checkpoint (section 4 / section 10).
- **Pace** = planned date − reached date, in days (positive = ahead).
- Write `progress/<reached date>-checkpoint-<N>-review.md`: results table vs targets, pace (lessons, practice days, hours), what's strong, what to keep working on, and the plan changes made. Use [the Checkpoint 1 review](../../../progress/2026-12-27-checkpoint-1-review.md) as the template. Keep names and places out; they/them.

## 2. Decide the schedule change
- Ahead or behind by **fewer than 4 days**: no move.
- **Ahead by 4+ days:** move every later week earlier by the pace **rounded to whole weeks** (so lessons keep their weekdays), starting from the checkpoint's own week.
- **Behind by 4+ days:** use buffer first; move later only if the learner agrees (ask).
- The goal deadlines (31 Mar, 30 Jun) never move earlier. Time gained becomes buffer before them; say so.
- 📊 Monthly progress reports stay at month end.
- **Content:** put the checkpoint's weak areas into the next 1–2 weeks' warm-ups and weekly reviews. If a whole topic is shaky, add review time rather than moving ahead.

## 3. Apply it
1. Add a row to `learning/plan.md` **section 11** (Checkpoint reviews and schedule changes):
   `| ✅ Checkpoint N: … | <planned, e.g. Sat 2 Jan> | <reached, e.g. Sun 27 Dec> | <N days ahead/behind> | [Checkpoint N review](../progress/…) | Weeks W–31 moved D days earlier |`
   (or `… later`, or `No change` for no move). `dashboard/build.py` reads this table: week dates, milestone dates and the heatmap all follow it.
2. If the schedule moves: `python3 .claude/skills/checkpoint-review/move_schedule.py --from-week W --days D --dry-run`, check the renames, then run it without `--dry-run`. It renames the dated lesson, flashcard and audio files of those weeks, fixes every link, shifts the day cells in plan section 10 and rewrites all week and phase dates from section 11.
3. By hand in `learning/plan.md`:
   - Section 4: each later checkpoint and milestone date, with "(was …)"; a reached checkpoint reads "✔ Reached **<date>** (planned …)".
   - Section 3 roadmap diagram (★M1 / ★M2 dates), week titles that carry a date (W18, W31), and the 📊 markers in section 5 (each in the week that holds its month-end date).
   - Section 8 change log line; notes under the moved weeks in section 10 (e.g. holidays now inside a week).
   - Lessons whose content is tied to a date (e.g. *Día de Reyes*): add a short note.
4. `python3 dashboard/build.py`, test the page (heatmap: the reached checkpoint shows a green-ringed dot, tooltip "✅ Checkpoint N: … reached"; plan: the timeline pins, and one note under the timeline: "📍 Checkpoint N: … reached <date> (<pace>), shifting learning plan a week ahead."), then continue with `sync` step 3.

## 4. Tell the learner
Results and pace in one line, what moved (old → new dates for the next checkpoint and milestones), the content changes, and that the original plan is in `learning/2026-12-01-plan.md`.
