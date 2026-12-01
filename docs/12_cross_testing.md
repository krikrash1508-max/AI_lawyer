---
title: Cross-testing — scenario for an external tester and results
version: 0.3.1
status: draft
owner: Kristina Kogay
updated: 2026-12-01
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
Run on 2026-12-01 by **Tester 1** (another group of the course). Feedback received as a Word file (kept outside the repository in `data/private/`). The tester did the test twice: first alone, then again together with Claude AI ("It caught what I couldn't").

| # | Tester | Device / browser | Step | What they said (verbatim) | Type | Checked in the code |
|---|---|---|---|---|---|---|
| 1 | Tester 1 | laptop, Safari | Q1 | "It helps a company lawyer check an NDA against the company's rules, choose changes, and download a Word file with the changes, round by round." | understood ✅ | — |
| 2 | Tester 1 | laptop, Safari | 5 | "\"Yes — send edits to the counterparty\" doesn't send anything. It only shows download buttons." | unclear | Correct: the tool never sends anything (by design: sales / purchasing sends). The button label promises more than it does. |
| 3 | Tester 1 | laptop, Safari | 4 | "In \"Observations outside the playbook\", what happens if I accept the text without changing it?" | unclear | Works (W9): status "Accepted as it is", nothing goes into the .docx. But the button still says "Accept edit" before the click. |
| 4 | Tester 1 | laptop, Safari | 8 | "the change the AI suggested for the penalty is different from the wording in the playbook" | unclear | By design (prompt-v3+): Claude drafts over the counterparty's own text; the playbook gives the position, not the final wording. Not explained in the UI. |
| 5 | Tester 1 | laptop, Safari | 7 | "Round 2 forgets round 1." | broken | Confirmed: decisions are reset in a new round (`app/static/app.js`: `decisions = {}`); only clauses and findings of round 1 are sent (`previous`). |
| 6 | Tester 1 | laptop, Safari | 7 | "A change I rejected came back." | broken | Confirmed: same cause as #5 — round 2 does not know what the lawyer rejected. |
| 7 | Tester 1 | laptop, Safari | 7 | "We asked to delete § 6, and they did. Now the tool warns that § 6 is missing, as if that were suspicious." | broken | Confirmed in logic: a Claude observation on the numbering gap; the model does not know that the deletion was our own request. |
| 8 | Tester 1 | laptop, Safari | Q4 | "Partly. Good things: it quotes the contract exactly; it shows the law and the rule behind each point; it hides personal data; the Word file is clean. But round 2 forgets my decisions, so I would still check everything myself." | trust: partly | — |
| 9 | Tester 1 | laptop, Safari | Q5 | "In round 2, show what happened to each change we asked for (accepted, rejected or changed), and remember my decisions from round 1." | idea | Matches #5–#7. |
| 10 | Tester 1 | own phone | 9 | "I really like how the app looks on the phone: it is easy to read, and I can see everything I need." | positive ✅ | — |

**Summary:** the purpose is clear (Q1) and the phone layout works. The main problem is **memory between rounds** (#5, #6, #7, #9): it is the one thing that stops the tester from trusting the result (Q4).

## 4. What we changed after cross-testing
Proposed and made on 2026-12-01 (all four, team decision), branch `feat/cross-testing-fixes`; checked locally on the samples v1 → v2, then live on the public demo in Claude mode (merge `a5337cc`): statuses shown for all 7 requested edits, § 6 deleted at our request is not reported as missing.

| # | Comment | Change | Effort | Status |
|---|---|---|---|---|
| A | #5, #6, #7, #9 | **Round 2 remembers round 1**: the round-1 decisions go with the new version; a block "Our requested edits" shows each edit as *accepted / rejected / changed / not addressed* by the counterparty; an edit the lawyer rejected is marked "rejected in round 1"; a clause we asked to delete is not reported as missing. New requirement FR-027 (`01_requirements.md`), module `app/engine/rounds.py`, 3 autotests. | large | ✅ live |
| B | #2 | Button "Yes — **prepare** edits for the counterparty" + line "Klauzula AI does not send anything: download the report or the .docx and send it yourself." | small | ✅ live |
| C | #3 | Observation button says "Accept as it is" while the text is unchanged, "Accept edit" after a change. | small | ✅ live |
| D | #4 | On a card with an edit drafted by Claude: "Drafted over the counterparty's text from the playbook position — the playbook wording is a reference." | small | ✅ live |

Our own corrections found earlier (lawyer's review, own demo testing, security test — see `11_security_testing.md`) are listed separately on the slide "3 most important corrections" with their real source.
