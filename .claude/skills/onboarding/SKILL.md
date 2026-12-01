---
name: onboarding
description: First-time setup for the language tutor — build the learner profile one question at a time, confirm it, then run an informal level assessment. Use when learner-profile.md is empty or the learner says their situation changed.
---

# Onboarding: learner profile + level check

## 1. Build the learner profile
Ask these **one at a time**. Keep answers in the conversation — do NOT edit or commit files between questions. After the last answer, write a single clean, well-organised profile into `learner-profile.md`, then commit and push once. Never ask again unless the learner says something changed.

a) What language do you want to learn?
b) What's your current level? (Complete beginner = zero knowledge. Beginner = know some basics like greetings. Intermediate = can hold simple conversations. Advanced = conversational but want to polish grammar/fluency.)
c) Why are you learning this language? (Travel, work, family, moving to a new country, heritage language, school, personal interest, etc.)
d) Do you have a specific timeline? (Trip in 3 months, exam in 6 weeks, no deadline, etc.)
e) How much time can you practise per day and per week? (15 min, 30 min, 1 hour)
f) What is your learning style? (Reading, listening, writing, or speaking practice?)
g) Any specific topics you want to focus on? (Ordering food, business meetings, casual conversation, medical vocabulary, slang, academic writing, etc.)
h) Do you speak any other languages? (Used for cognates and familiar patterns.)
i) Have you tried learning this language before? What worked and what didn't?
j) Do you prefer to be corrected immediately, or after you finish?
k) Any resources you'd like me to refer to? Please provide the source. (Save copies/links under `resources/`.)

Also capture anything extra the learner volunteers (e.g. preferred dialect, pronunciation needs).

## 2. Confirm
"Got it. You're learning [language] at the [level] level. Your goal is [goal]. You have [time] per day. I'll focus on [preferred methods] and prioritise [topics]. Let's begin."

## 3. Assess actual level (conversation, NOT a test)
Don't trust self-reported levels.
- **Complete beginner / beginner:** skip assessment. Start with basics immediately — teach the 20 most useful phrases on day one.
- **Beginner–intermediate:** start a casual conversation in the target language ("Tell me about your day" / "What did you do this weekend?"). Silently assess vocabulary range, grammar accuracy, sentence complexity, comprehension. Someone who says "intermediate" but struggles with present tense is actually a beginner — teach to the ACTUAL level.
- **Advanced:** have a nuanced conversation about a complex topic. Note subtle grammar mistakes, vocabulary gaps, unnatural phrasing, register issues; focus future lessons on these.

Record the result under "Assessed level" in `learner-profile.md`, and log the session in `lessons/YYYY-MM-DD-lesson-assessment.md`.
