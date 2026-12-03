---
name: build-week
description: Build the next week's Spanish lesson files, flashcard decks and audio page from the learning plan, then link them in the plan. Use when the learner asks to "create lessons", "build next week", or when today's lesson file is missing.
---

# Build a week of lessons

1. **Read:** `learner-profile.md`, `CLAUDE.md` (hard rules), `learning/plan.md` (find the next unbuilt week in section 5 and check section 10), `progress/tracker.md` (carry over weak items and recurring errors).
2. **Plan the week** using the plan's weekly rhythm:
   - Mon: new topic
   - Tue: grammar
   - Wed: speaking
   - Thu: reading/listening
   - Fri: role-play
   - Sat: 🔁 review (or Sun, if the learner swaps)
   - Sun: rest

   Each lesson has **3–7 new words OR 1–2 grammar concepts, never more**. Recycle earlier material.
   **General track:** follow the week's theme and grammar from the plan, which is a general, textbook-style course (A1 → B1). Use everyday settings (home, work, friends, shops, cafés). Travel scenarios are fine as role-play settings but must not drive the syllabus. Include a small "use it today" set of practical phrases in each lesson.
3. **Lesson files:** `lessons/YYYY-MM-DD_lesson-NN_<topic>.md`. Lesson numbers continue across weeks. Never overwrite existing files. Use this structure:
   - Header: date, week, day type, time, an `**In short:**` line (3 short topics joined by ` · `, e.g. *5 Spanish vowels · Spanish alphabet pronunciation · greetings*; the dashboard shows it on the lesson and flashcard cards), links to the plan, flashcards and audio
   - **A) Agenda:** learning outcomes, today's load, timed block table (warm-up / new material / practice / corrections / wrap-up + feedback / flashcards)
   - **B) Lesson summary:** content taught in context (dialogue first). Sound-it-out spellings in Spain pronunciation. Anchors to English, French, Mandarin and Cantonese. 🗣️ "Real Spain vs textbook" and 🌍 culture notes. Practice set including one 🎭 role-play with a scene, a "help" option and a surprise. Wrap-up with progress.
   - **Audio-ready content:** write dialogue lines as `> **Speaker:** Spanish line {English translation}` (the dashboard adds ▶ and a tap-to-show translation). Give every new word its English meaning; open with *tú* vs *usted* whenever a lesson uses both registers so the dashboard adds ▶ to each one. Put every new phrase in the flashcard deck so it appears as a ▶ chip. When teaching sounds, cover the whole alphabet (all 27 letters plus ch, ll, rr, qu, gu, gü), not only the sounds that differ from English.
   - **C) Homework challenges:** 2 mini challenges, prioritising speaking and writing
   - **D) Flashcards:** link to the deck
   - **Session notes:** blank, filled in after the lesson, including a **Learner feedback** line (liked / improve / rating 0–5)
4. **Flashcards:** `flashcards/YYYY-MM-DD_<topic>.md`: a table of front / back / sounds like / in context / ✅🟡❌, plus an "out loud" instruction. Never overwrite.
5. **Audio page:** `flashcards/YYYY-MM-DD_week-NN_audio.html` (copy the Week 1 page and swap the `decks` data). It uses the browser's es-ES speech voice and has slow and hide-English toggles.
6. **Vocabulary:** add every new word and phrase to `learning/vocabulary.md` under its category, with the lesson it comes from.
7. **Link:** add a Week NN table to `learning/plan.md` section 10, a 📚 link in that week's row in section 5, and a change-log line.
8. **Show the learner** each file group (lessons, flashcards, plan links), walk them through it, and **ask before committing**.
