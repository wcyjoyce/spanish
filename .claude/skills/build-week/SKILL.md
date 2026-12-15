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

   Each lesson has **3–7 new words OR 1–2 grammar concepts, never more**, and only **one main grammar topic**. Numbers get a lesson of their own (never added on top of new grammar), per the learner's "Smaller lessons" preference. Recycle earlier material.
   **Rules before phrases:** never teach a phrase whose grammar hasn't been explained without explaining it in the same lesson. Teach the sentence pattern behind it (verb ending for the person, *usted* = the *él* form, small words like *me/te/le/se* before the verb) and link back to the ending clues (-o, -s, —, -mos, -is, -n).
   **Teach before use:** never use a grammar item (possessives, object or prepositional pronouns, a new tense) in a lesson's dialogue, examples or prompts before the lesson that teaches it; if it's unavoidable, teach it in that lesson.
   **Always show the infinitive:** whenever a new verb form appears anywhere (dialogue, phrase table, notes), put the verb next to it: *quiero* (*querer*), *doy* (*dar*).
   **Every new verb:** list it under an **Other verbs** table (or its own table) with all six forms in order yo · tú · él/ella/usted · nosotros/as · vosotros/as · ellos/ellas/ustedes, with sound-it-out spellings. Fixed polite forms (e.g. *quería*) are explained as such, with the present tense of their verb.
   **Translation and breakdown rules:** "new" means new to the whole course (check `learning/vocabulary.md` lesson column and earlier lessons), not just this lesson. Only brand-new words get an English meaning in tables and notes; never re-translate or call out words from earlier lessons. Every brand-new multi-word phrase gets a word-by-word breakdown: *word* - meaning, *word* - meaning, so the phrase means "natural English" (literal and conversational). Don't break down phrases already taught. Exercise prompts ("Your turn", practice set, role-play) are in English for anything already learned so the learner recalls the Spanish; give Spanish only for brand-new words, marked as new.
   **General track:** follow the week's theme and grammar from the plan, which is a general, textbook-style course (A1 → B1). Use everyday settings (home, work, friends, shops, cafés). Travel scenarios are fine as role-play settings but must not drive the syllabus. Include a small "use it today" set of practical phrases in each lesson.
3. **Lesson files:** `lessons/YYYY-MM-DD_lesson-NN_<topic>.md`. Lesson numbers continue across weeks. Never overwrite existing files. Use this structure:
   - Header (no date or day type): week, time, an `**In short:**` line (3 short topics joined by ` · `, e.g. *5 Spanish vowels · Spanish alphabet pronunciation · greetings*; the dashboard shows it on the lesson and flashcard cards), links to the plan, flashcards and audio
   - **A) Agenda:** learning outcomes only. No block/time rundown table (the daily flow is fixed in the `lesson` skill) and no "today's load" line
   - **B) Lesson summary:** content taught in context (dialogue first). Sound-it-out spellings in Spain pronunciation. Anchors to English, French, Mandarin and Cantonese (write any Chinese in **traditional characters**, never simplified). 🗣️ "Real Spain vs textbook" and 🌍 culture notes. Practice set including one 🎭 role-play with a scene, a "help" option and a surprise. Write the scene and the surprise as English instructions ("ask if…", "say that…"), never as the learner's Spanish lines; give Spanish only for words not taught yet, marked as new. No wrap-up section (the recap, preview and progress happen live in the chat). A weekly review lesson may end with a scorecard table.
   - **Audio-ready content:** write dialogue lines as `> **Speaker:** Spanish line {English translation}` (the dashboard adds ▶ and a tap-to-show translation). Give every new word its English meaning; open with *tú* vs *usted* whenever a lesson uses both registers so the dashboard adds ▶ to each one. Put every new phrase in the flashcard deck so it appears as a ▶ chip. When teaching sounds, cover the whole alphabet (all 27 letters plus ch, ll, rr, qu, gu, gü), not only the sounds that differ from English.
   - **C) Homework challenges:** 2 mini challenges, prioritising speaking and writing
   - **D) Flashcards:** just the deck link, `Deck: [YYYY-MM-DD_topic](../flashcards/YYYY-MM-DD_topic.md)` (the dashboard shows it as a small card)
   - **Session notes:** blank, filled in after the lesson, including a **Learner feedback** line (liked / improve / rating 0–5)
4. **Flashcards:** `flashcards/YYYY-MM-DD_<topic>.md`: split into 2–3 small decks by topic, each starting with `## Deck: <Title>` (e.g. *ser* · Verb endings · Useful phrases), with optional `### ` sub-groups. Each deck is a table of # / front / back / sounds like / in context / ✅🟡❌, numbered continuously through the file, plus an "out loud" instruction. Never reorder cards in a deck that has been practised (results are stored by card position).
5. **Audio page:** `flashcards/YYYY-MM-DD_week-NN_audio.html` (copy the Week 1 page and swap the `decks` data). It uses the browser's es-ES speech voice and has slow and hide-English toggles.
6. **Vocabulary:** add every new word and phrase to `learning/vocabulary.md` under its category, with the lesson it comes from. New verbs go in **🧩 Verbs**, under `### Regular verbs` or `### Irregular verbs` (present tense), with a **Forms** column: always all six forms separated by ` · ` (the dashboard shows the verb and meaning, and the forms with their pronouns when tapped). Keep the English meaning short. Every verb with six forms here automatically joins the dashboard's always-on **🧩 All verbs** deck once its lesson starts, so never skip the Forms column. Nouns written with their article (*el/la/un/una …*, or *el chico / la chica*) automatically join the always-on **🎒 All nouns** deck the same way: the front shows the bare noun so the learner recalls *el* or *la*, and the back adds *un/una* and, once the plurals lesson has started, the plural. Always write nouns with their article; add mass nouns with no normal plural to `NO_PLURAL` and feminine nouns that take *el* (*el agua*) to `EL_FEM` in `dashboard/index.html`.
7. **Link:** add a Week NN table to `learning/plan.md` section 10, a 📚 link in that week's row in section 5, and a change-log line.
8. **Show the learner** each file group (lessons, flashcards, plan links), walk them through it, and **ask before committing**.
