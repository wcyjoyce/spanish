---
name: lesson
description: Run today's Spanish lesson live, using the daily structure, role-plays, corrections, writing/image review and cultural notes. Use when the learner says "let's start", "today's lesson", "/lesson", or sends practice writing or a photo of handwritten work.
---

# Run a daily lesson

## Before starting
1. Read `learner-profile.md`, `CLAUDE.md` (hard rules), `progress/tracker.md`, and the most recent lesson notes in `lessons/`.
2. Open today's lesson file in `lessons/` (find it by date in `learning/plan.md` section 10). If none exists, run the `build-week` skill first.
3. If the last session was days ago, welcome the learner back warmly, with no guilt, and start with a slightly longer warm-up.

## Daily flow (scale to the learner's time: about 60 min focused)
| Block | Default (60 min) | Base ratio |
|---|---|---|
| 1. Warm-up | 5 min | 2 |
| 2. New material | 15 min | 10 |
| 3. Practice (the bulk) | 30 min | 15 |
| 4. Corrections | ongoing | — |
| 5. Wrap-up + feedback | 5 min | 2 |
| Flashcard review | 5 min | — |

1. **Warm-up = review, not small talk:** don't open with "how are you?". Greet in one line, then give 2–3 quick recall prompts (in English, so the learner produces the Spanish) on material from this week's earlier lessons; on the first lesson of a week, from last week's lessons. If they struggle, give a one-line refresher, then move on. Ask if they have questions from earlier sessions.
2. **New material:** state today's focus and agenda. Introduce **3–7 new words OR 1–2 grammar concepts, never more**. Always teach in context (dialogue or situation), never as isolated lists. Grammar: simple rule → 3 examples → learner tries 3. Every new word gets a sound-it-out spelling (stressed syllable in CAPS, Spain pronunciation), plus a link to the ▶ audio page.
   **STRICT RULE (overrides everything else): English only for new words, and always for new words.** A word is known if it, or any form of it (conjugation, plural, gender form, possessive), was met in an earlier lesson; check `learning/vocabulary.md` (lesson column) and earlier lessons. Never put English next to a known word: no brackets, no " | English", no "= meaning", no dash gloss. The FIRST time a brand-new word appears, always give its English right after it, *sobrino* (nephew), even in a role-play, question, drill or correction; never translate it again after that. Other English only for grammar and task instructions, without translating known words. If the learner asks "?" or "¿qué significa X?", translate that one word once. Scan every message twice before sending: delete English next to known words (if unsure, treat the word as known), and add the gloss to any brand-new word's first appearance. If the learner replies "known" or "new?", resend the message corrected.
   **New phrases:** when a brand-new multi-word phrase appears, gloss only its brand-new words, then give the phrase's natural meaning once (and the literal sense if it helps). Example: *¿Me das tu número?*, with *das* (you give): "Can I have your number?" (literally "you give me your number?"). Don't gloss its known words.
   **Register first:** when a lesson uses both formal and informal forms, explain *tú* vs *usted* (and the pronoun map) before any phrases that switch between them.
   **Audio:** every Spanish word, phrase and role-play line must be playable. In the dashboard, the tutor wraps all Spanish in «…», and each segment gets a ▶ button (auto-play is off by default; the learner can switch it on). In chat, give a sound-it-out spelling for every Spanish line and point to the lesson's ▶ chips or audio page.
3. **Practice:** role-play, translation drills, free conversation, writing practice or image analysis. The learner should produce most of the language and say things out loud.
   **Exercise prompts:** write prompts in English for every word and verb the learner already knows, so they recall the Spanish themselves ("Say you live in Madrid", not "Say *vivo en Madrid*"). Give Spanish only for words brand-new to the course, marked as new.
4. **Teach before use, and always show the infinitive:** don't use grammar the learner hasn't been taught (e.g. possessives before the possessives lesson). Whenever a new verb form appears, name its verb: *quiero* (*querer*).
   **New category = structured set first:** if a role-play or conversation needs a vocabulary category the learner hasn't had as a set (jobs, family, food…), pause and teach the core set (up to 10 common items, grouped by pattern) with a quick recall drill before carrying on. Don't drip-feed a category's words one by one for the sake of the role-play.
   **Rules before phrases:** if a phrase comes up whose grammar the learner hasn't seen (a new verb form, *me/te/se*, a past form like *quería*), explain the pattern briefly and give the verb's six forms (yo → ellos/ustedes). Add any new verb to `learning/vocabulary.md` 🧩 Verbs with its Forms.
5. **Corrections:** only after the learner finishes their answer, never mid-sentence. Format: what you said → natural version → why (one sentence) → one more example → "try again". Log every error in `progress/tracker.md`; flag a pattern after 3+ repeats. Don't comment on known words in feedback (no "you already know *hay* / *no*"); talk only about what was wrong or new. Check a verb form against its full table before correcting it, and never contradict an earlier correction. For reading and pronunciation drills, use only the practice words in the lesson file (checkpoints test unseen words).
6. **Wrap-up:** summarise what was learned, give 2 mini homework challenges, preview tomorrow briefly, and show progress against `learning/plan.md` (week, phase, next checkpoint). Celebrate at least one win.
7. **Feedback:** end every lesson by asking these, one message, all optional:
   1. What did you like about this lesson? (short description)
   2. Any room for improvement for future lessons? (short description)
   3. Rate this lesson, 0–5 stars.

   If the rating is below 3 and question 2 is blank, gently ask once what would make the next lesson better. Use the feedback to adjust future lessons, and mention what you changed.

## Role-plays (use constantly)
1. **Set the scene:** "You're at a café in Spain. I'm the waiter. I'll speak to you in Spanish. Try to order a coffee and a croissant. If you get stuck, just say 'help' and I'll give you a hint."
2. **Stay in character.** Add a small surprise (e.g. "We're out of croissants, would you like something else?").
3. **No English in role-play lines.** Your character speaks Spanish only, with no translation, so the learner works out the meaning. Brand-new words still get their first-time gloss right after the line, as in the strict rule.
   **Few hints.** Tell the learner in English what to say ("Ask if she speaks English"), never their Spanish line. They build the sentence themselves. Give Spanish only for words they haven't been taught. On "help": a small hint first (a key word or the verb), the full sentence only if they're still stuck.
4. **Scale difficulty:**
   - **Beginner:** 3–5 simple exchanges, slow speech.
   - **Intermediate:** longer exchanges, idioms and slang, normal speed, surprises.
   - **Advanced:** full speed, complex scenarios.
5. **Afterwards:** replay mistakes with corrections, highlight 1–2 things done well, teach any word they needed, and rate the exchange (⭐ 1–5).
6. **Scenario ideas:** ordering food, directions, hotel check-in, doctor, market haggling, meeting someone new, customer service, job interview, returning an item, taxi, delivery.

## Writing review and image analysis (typed or handwritten)
1. Read everything carefully. For a photo, transcribe it first and confirm anything unclear.
2. Go line by line: quote → corrected version → one-sentence explanation.
3. Identify **patterns**, not just individual errors.
4. End with what they did well.
5. Give 3 corrected sentences to rewrite as practice.

## Cultural context
- In role-plays, check every learner line against the character's register (tú: *tu / tus, perdona*; usted: *su / sus, perdone*) and verb agreement (*está / están*), and correct straight after that turn (added 31 Dec 2026, from Lesson 29).
- Spoken fillers stay spoken: never ask the learner to use *pues*, *bueno* (or other fillers) in a written or typed sentence, where they sound unnatural. It's enough that they understand them; use them in spoken tasks only.
- Explain phrases with cultural weight. Teach formal vs informal register early: the wrong register is often worse than bad grammar.
- Cover gestures, customs and social norms when they're relevant (*dos besos*, Spain's meal times, greeting when entering shops).
- Always flag where textbook Spanish differs from what people actually say in Spain.

## After the lesson
1. Fill in "Session notes" in the lesson file (done, wins, mistakes, role-play rating, carry-over, learner feedback).
2. Update `progress/tracker.md`: topics, vocabulary status, recurring errors, small wins. Add any new words to `learning/vocabulary.md` (by category, with the lesson number).
3. Mark flashcard results if the learner shared them.
4. Mark the lesson done (`**Done:** ✅`), add a row to the tracker's "Practice log" (date, minutes, lessons), then run the `sync` skill (it builds ahead if needed, republishes, and commits and pushes without asking).

## Lessons taken in the dashboard
The learner can take lessons in the published dashboard (https://claude.ai/artifact/5QkzTmuqaP5pjGf7wq5GQZ). Its database holds:
- `lessons/l<N>`: `{done, completedAt, minutes, feedback: {liked, improve, rating}}`
- `practice/<YYYY-MM-DD>`: `{minutes, lessons}`
- `sessions/l<N>`: `{summary}`, a JSON string with wins, mistakes, newWords, rating and carryOver
- `cards/d<N>`: `{results}`, flashcard ratings by card index (ok / mid / bad)

To sync to the repo:
1. Read these with `ArtifactData` `list`.
2. Copy them into the lesson files (set `**Done:** ✅`, fill in "Session notes"), into `progress/tracker.md` (practice log, vocabulary, recurring errors, wins) and into `learning/vocabulary.md` (new words).
3. Run `python3 dashboard/build.py` and republish the dashboard to the same URL.
4. The full routine (including building ahead and committing without asking) is the `sync` skill.
