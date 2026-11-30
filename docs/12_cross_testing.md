---
title: Cross-testing — scenario for an external tester and results
version: 0.1.0
status: draft
owner: Kristina Kogay
updated: 2026-11-30
---

# Cross-testing (grading criterion 5)

An external person (not from our team) tests the public demo on their own and tells us honestly what was unclear or broken. Their real comments go into section 3; what we change because of them goes into section 4.

Owner: Umay Ören (RACI, `10_building_plan.md`); Kristina Kogay finds the tester.

## 1. Text to send to the tester

Copy everything from "Hi!" to the end of the questions.

```text
Hi! Thank you for testing our course project Klauzula AI. It takes about 15–20 minutes.

What it is: a web tool that helps an in-house lawyer at a Polish company review an NDA (non-disclosure agreement) against the company's rules ("playbook"). The AI marks each topic as Red flag / Review / OK, proposes edits, and the lawyer decides.

Link: https://klauzula-ai.onrender.com
The free server sleeps: the first opening can take up to 1 minute. Please use only the sample contracts in the app — do not upload real contracts or personal data.

Please be honest — we need to know what is unclear or broken, not compliments. Write down anything that surprises you, even small things.

Steps (on a computer):
1. Open the link. Without reading any help, try to understand what the tool does. What do you think it is for?
2. Click "Try the sample NDA" and wait for the report.
3. Look at the result: Red flag / Review / OK cards, the quotes from the contract, the proposed wording. Click on a card — does the contract text on the left react?
4. Make decisions: accept some proposed edits, reject one, and change the wording of one edit yourself. Do the same with one item in "Observations outside the playbook".
5. In "Any red flags?" choose an answer.
6. Click "Download .docx · track changes" and open the file (Word, Google Docs or Pages). Can you see the changes?
7. Click "Try sample version 2" (the counterparty's answer). What changed between the rounds? What does the button say after that?
8. Open the "Playbook" tab. Is it clear where the AI's rules come from?

Then on a phone:
9. Open the same link on your phone and repeat steps 2–4. What is hard to use on a small screen?

Questions (short answers are fine):
Q1. In one sentence: what does this tool do and for whom?
Q2. What was confusing or unclear? (a word, a button, a step)
Q3. What did not work or looked broken? Which step, what did you see?
Q4. Would you trust the result? Why / why not?
Q5. If you could change one thing, what would it be?
Q6. Computer / phone and browser you used:
```

## 2. How we run it
| Step | Who | When |
|---|---|---|
| Find the tester (outside the team, ideally another group of the course) | Kristina | 2026-12-01 |
| Send the text from section 1, open the demo 2–3 min before so it is awake | Umay | 2026-12-01 |
| Copy the answers **word for word** into section 3 (no real names in the repository — "Tester 1", course group, date) | Umay | same day |
| Pick 1–2 fixes we can make before 2026-12-03; the rest goes to "next steps" | team + Claude | 2026-12-01 |

## 3. Results
Not run yet.

| # | Tester | Device / browser | Step | What they said (verbatim) | Type |
|---|---|---|---|---|---|
| | | | | | unclear / broken / idea |

## 4. What we changed after cross-testing
| Comment | Change | Status |
|---|---|---|
| | | |

Our own corrections found earlier (lawyer's review, own demo testing, security test — see `11_security_testing.md`) are listed separately on the slide "3 most important corrections" with their real source.
