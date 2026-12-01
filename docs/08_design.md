---
title: Name, visual style and mock-ups
version: 0.7.2
status: draft
owner: TBD
updated: 2026-12-01
---

# Name, visual style and mock-ups

Interactive version (process, style, screen mock-ups, specification, observations): [`docs/mockups/klauzula-design.html`](mockups/klauzula-design.html) — open in a browser.

> **0.3.0:** the mock-ups were rebuilt around the TO-BE process ([ADR-0007](decisions/0007-scope-v0-2-to-be-process.md)): screens Upload → Report → Decision → Round 2 → Playbook; the Compare tab and the Word add-in screen were removed from the mock-ups; the logo was redrawn as SVG and is used in the prototype; the name "Klauzula AI" appears in all mock-ups and in the interface.

> **0.5.0:** analysis progress in the file card. While a file is checked — a spinner. After **Start analysis** — a ring with an **estimated** percentage, the stage ("Reading and masking names…" → "Checking against the playbook…" / "Claude is checking…" → "Preparing the report…", after 1.5× the usual time "Taking longer than usual…") and seconds passed; a thin bar on the button "Analysing… N%". The server reports no progress (one request), so the % is estimated from the last runs in this browser (per mode, default 45 s Claude / 3 s rule-based), stops at 95% and reaches 100% (green) when the answer arrives. Reduced motion: no animation, numbers stay. The sample, the pasted text and Round 2 via the sample button have no ring.
>
> **0.6.1:** the built-in samples ("Try the sample NDA", "Try sample version N") run through the same file card with the progress ring. The next-round sample button names the version that comes next: after round 1 — "Try sample version 2", after round 2 — "Try sample version 3"; after round 3 there is no sample, so the button is hidden.
>
> **0.7.2:** "Try sample version N" is shown only while the negotiation is the sample one (round 1 was "Try the sample NDA"). After the lawyer's own contract the button is hidden and only **Upload new version** remains — the sample is a different contract, and round 2 would mark every clause as changed.

> **0.6.0:** NotebookLM buttons (FR-026): "Ask NotebookLM ↗" on Red flag / Review cards, after Copy, aligned right in the accent colour (a link, not a decision); after a click — "Question copied — paste it into NotebookLM (⌘V / Ctrl+V)" under it. "Open NotebookLM ↗" next to "New contract" above the report and under the Playbook status. Hidden when no notebook link is set.

## 1. Name
**Klauzula AI** (Klauzula — Polish for "clause, contract provision"): [ADR-0006](decisions/0006-product-name-klauzula-ai.md), proposed. Supersedes "Klauzula" from ADR-0005.
- Tagline: *Your playbook, every clause.* / *Twój playbook w każdej klauzuli.*
- Logo: a contract sheet with a "§" sign and a line with a check mark, details in [section 4](#4-logo).
- ~~Logo: a "§" sign in a circle — like a seal stamp (pieczątka), no pictures or icons.~~ **Deprecated (0.2.0):** replaced by the generated logo (section 4). A sheet with a checked line shows directly what the product does: it checks contract clauses.
- Tone: calm, precise, no promises to "replace the lawyer". Verbs: check, flag, propose, decide.

## 2. Visual style
Idea: **the lawyer's desk** — the contract sheet on the left, comments on the right, the lawyer's "Any red flags?" decision on top. The contract is set in a serif font (like a document), the interface in sans-serif.

| Token | Colour | Role |
|-------|--------|------|
| `--ink` | `#16213A` | Text, logo |
| `--paper` | `#F2F4F8` | Page background (cool, not cream) |
| `--sheet` | `#FFFFFF` | Contract sheet, cards |
| `--stamp` | `#3A3D9E` | Accent: violet-blue stamp ink |
| `--risk` | `#B42318` | Red flag (semantics, not accent) |
| `--review` | `#A15C07` | Review |
| `--ok` | `#1E7A4F` | OK |
| `--brand-ok` | `#6FD3A0` | Check mark in the logo (brand only, not status) |

| Role | Font | Where |
|------|------|-------|
| Interface | IBM Plex Sans | Buttons, cards, headings |
| Document | IBM Plex Serif | Contract text, quotes, wording |
| Utility | IBM Plex Mono | Clause numbers "§ 4", rule IDs, placeholders `[NAME_1]`, `[EMAIL_1]` |

Rules: the risk colour only for risk (stripe on the left of a card and clause); the accent only for actions, brand and the lawyer's decision block; a legal provision reference is a chip in the `--stamp-soft` colour with the label "Polish law · to verify"; clauses changed since the previous round carry a `modified / added / removed` label and a word-level diff directly in the text; dark theme is supported.

## 3. Screen mock-ups
Screens follow the order of the TO-BE steps ([03_architecture.md](03_architecture.md), section 2). Everything is one "Review contract" screen and a "Playbook" tab.

| # | Screen | TO-BE step | What is on it | In v0.2 |
|---|--------|------------|---------------|---------|
| 1 | Upload | The lawyer uploads the file | "Task from sales / purchasing · round 1", drag-and-drop of several files (contract + annexes), a list with a status per file (spinner while checking, ✓ Uploaded · N clauses / ! Error, progress ring with stage while analysing, role Main contract / Annex N, Make main, ✕), **Start analysis** button with "will be analysed as one contract" hint; paste text, "Try the sample NDA" (ADR-0013) | ✅ |
| 2 | Report | Masks → analyses → generates the report | Summary (N Red flag / Review / OK, what was masked, including NAME), contract sheet with highlighting, cards: quote, explanation, playbook, **legal provision**, edit with Accept / Reject | ✅ |
| 3 | Decision | Reviews the report → "Any red flags?" | "Your decision" block: number of flags and accepted edits; "No — ready for signing" / "Yes — send edits"; report export; list of edits for the business | ✅ |
| 4 | Round 2 | New version — back to review | "Upload new version" (several files, same list and Start analysis) → "Since round 1" block (New risk / Improved), changed clauses in the text | ✅ (replaces the Compare tab) |
| 5 | Playbook | — | Rules table: standard, red flag, **legal provision**, fallback wording | ✅ (view only) |

~~Screen 5 "Word add-in"~~ **removed from the mock-ups (0.3.0):** it is not in the TO-BE diagram. The idea stays in the observations as a direction after the pilot (track changes in .docx).

## 4. Logo
Generated for the course assignment "promo image of the solution". The files are in [`docs/brand/`](brand/).

| File | Variant | Where to use |
|------|---------|--------------|
| [`klauzula-logo-full.webp`](brand/klauzula-logo-full.webp) | Full: symbol and the "Klauzula AI" wordmark | Site header, slides, poster |
| [`klauzula-symbol.png`](brand/klauzula-symbol.png) | Symbol only (244×292 px) | Avatar |
| [`klauzula-promo-16x9.webp`](brand/klauzula-promo-16x9.webp) | Promo image 16:9 (generated in ChatGPT, 2026-11-30, prompt below) | Title slide, project folder |
| [`klauzula-promo-1x1.webp`](brand/klauzula-promo-1x1.webp) | Promo image 1:1 | Social media, folder cover |
| [`klauzula-mark.svg`](brand/klauzula-mark.svg) | Symbol as a vector (redrawn by hand from the PNG) | Favicon and prototype header (`app/static/favicon.svg`, inline SVG), mock-ups; in dark theme colours come from the tokens |

### Message of the image
Klauzula AI helps in-house lawyers at Polish companies review NDAs faster against the company playbook. Every comment is backed by a quote from the contract, and the decision stays with the lawyer.

### Composition of the mark
| Element | Meaning |
|---------|---------|
| Sheet with a folded corner | The contract |
| "§" | A contract clause, legal context |
| Green line with a check mark | The clause is checked against the playbook |
| Colours | Indigo `#3A3D9E` (`--stamp`) and green `#6FD3A0` (`--ok` of the dark theme) on white |

### Prompt (full logo)
```text
Minimalist flat vector logo for "Klauzula", an AI tool that helps in-house lawyers review contracts (NDAs) faster against their company's rules.

Symbol: a simple geometric mark combining a document page with a folded corner and a section sign "§". One clause line on the page is highlighted with a small check mark, suggesting "clause reviewed". Clean, confident, trustworthy. No gavel, no scales of justice, no robot, no brain, no circuit lines.

Layout: symbol on the left, wordmark on the right, horizontally aligned, generous white space around. Centered on the canvas.

Text: exactly the word "Klauzula" — capital K, the rest lowercase, 8 letters: K-l-a-u-z-u-l-a. Modern geometric sans-serif, medium weight, slightly wide letter spacing. No other text, no slogan.

Colour scheme: deep indigo #3A3D9E as the main colour, a single accent of soft green #6FD3A0 for the check mark, on a plain white background. Maximum 2 colours plus white. No gradients, no shadows, no 3D, no texture.

Style: professional legal-tech / SaaS brand identity, Swiss design, flat vector, crisp edges, works in monochrome and at small sizes (favicon).

The logo must be completely original and must not resemble any existing company logo, trademark, app icon or artwork. Do not imitate any known brand or designer style. Avoid generic stock legal clichés.

Format: square 1:1, 1024x1024, high resolution.
```
Iterations in the same chat: the generator first produced the merged "KlauzulaAI", then "Klauzula AI" with a space. This spelling was adopted in ADR-0006.

### Prompt (symbol only)
```text
Now create a symbol-only version of this logo: just the document icon with "§" and the green check mark, no wordmark, no text. Centered in a square 1:1 canvas, filling about 70% of it, on white background. Keep the same colours and line style. It must stay clear and recognisable at 32x32 px.
```

### Prompt (promo image)
For the course assignment "promotional image" and the title slide. Used in ChatGPT together with the uploaded `klauzula-logo-full.webp`. Text in the image is kept short because image generators distort long text.

```text
Create a promotional image for "Klauzula AI", an AI assistant that helps in-house lawyers at Polish companies review NDAs against their company playbook. Use the attached logo exactly as it is: do not redraw, recolour or change its text.

Message: every comment is backed by a quote from the contract, and the decision stays with the lawyer.

Composition (landscape 16:9, 1920x1080):
- Left half: the attached logo at the top left; below it the headline and the subline (text exactly as given below), left-aligned, lots of white space.
- Right half: a clean flat illustration of a contract page (white sheet, slightly tilted, soft shadow) with a few clause lines. Three clauses are marked by thin coloured stripes on their left edge: one red, one amber, one green. Next to the page float two or three small comment cards connected to the clauses by thin lines; on the cards — only short grey lines (no readable text). Above the page, a small card with a pen icon and two buttons, suggesting that the lawyer makes the final decision.
- A section sign "§" may appear once as a subtle element on the page.

Text in the image — exactly these words, nothing else:
Headline: "Your playbook, every clause."
Subline: "AI review of NDAs for in-house lawyers. The lawyer decides."
Spell every word exactly as written. No other text, no fake words, no placeholder text, no lorem ipsum.

Colours: background cool light grey #F2F4F8, contract sheet white #FFFFFF, text and lines deep navy #16213A, accent indigo #3A3D9E (headline accent and buttons), logo green #6FD3A0 only as a small accent. Risk stripes: red #B42318, amber #A15C07, green #1E7A4F — only on the clause stripes.

Font: modern clean sans-serif similar to IBM Plex Sans for the headline and subline; the contract lines may suggest a serif document font.

Style: flat vector, professional legal-tech / SaaS, Swiss design, calm and trustworthy, crisp edges, subtle shadows only on the paper and cards. No people, no faces, no hands, no gavel, no scales of justice, no robot, no brain, no glowing circuit lines, no stock photo look, no 3D.

The image must be original and must not imitate any existing brand, product screenshot or artist's style.
```

Follow-up prompt for a square version (social media, folder cover):
```text
Now make a square 1:1 version (1080x1080) of the same image: logo at the top, headline and subline below it, the contract page with the coloured clause stripes and comment cards in the lower half. Same text, colours and style.
```

Checks before use: text letter by letter ("Klauzula AI", headline, subline), logo not changed, colours close to the tokens, no readable text on the contract page.

Result 2026-11-30 (first generation, both formats accepted): text exact ✅, logo unchanged ✅, brand colours and red / amber / green stripes ✅, no extra text ✅. The commercial-use checks below apply to the promo image too.

### Checks before use (commercial use)
| Check | How | Status |
|-------|-----|--------|
| The service's terms allow commercial use | Current Terms of Use of the service and plan; save a screenshot and the date | ⬜ Not checked (tool: TBD) |
| No similarity to other logos | Image search: Google Lens, TinEye | ⬜ |
| No similarity to registered marks | EUIPO eSearch / TMview: by image and by the words "Klauzula AI" | ⬜ |
| Text without distortions | Letter by letter: "Klauzula AI" | ✅ |
| Rights to the image | In the EU an image created by AI alone may not receive copyright protection; for a real brand the logo is better refined with a designer | ⚠️ Noted |

Similarity risk: the combination of "§" and a document sheet is common among legal brands, so an image search is mandatory.

### Open
- A square 1024×1024 symbol for the avatar (the current file is small and not square).
- ~~Variant for the dark theme (background `#11151F`).~~ Resolved in 0.3.0: the SVG symbol takes its colours from the theme tokens.
- Compare the SVG redraw with the original PNG (proportions, line thickness) when choosing the final version.
- Choose the final version by group vote.
