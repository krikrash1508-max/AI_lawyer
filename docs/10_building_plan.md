---
title: Building plan — MoSCoW backlog, RACI matrix, milestones (Project Step 4)
version: 0.3.0
status: draft
owner: Kristina Kogay
updated: 2026-12-01
---

# Building plan (Project Step 4)

Reconstructed on 2026-11-30 from `docs/01_requirements.md` (0.11.0), the ADRs, `CHANGELOG.md` and the git tags.
Status: ✅ done · 🟡 partly · ⬜ not started.

## 1. Backlog (MoSCoW)

### Must have — without it there is no product

| Feature | Req. | Status |
|---|---|---|
| Upload NDA (.docx / .txt / pasted text); main contract + annexes, "Start analysis" button | FR-001, FR-021, FR-022 | ✅ |
| Split into clauses (1., 1), § 1, paragraphs) | FR-002 | ✅ |
| Mask personal data before the LLM (e-mail, phone, PESEL, NIP, KRS, IBAN, names) | FR-003, FR-004 | ✅ / 🟡 names |
| Review against the NDA playbook: one finding per rule, level, quote, "missing" clause | FR-005, FR-007 | ✅ |
| Reference to Polish / EU law for each rule and finding | FR-014 | ✅ |
| Editable edit with Accept / Reject / Copy; Claude drafts over the counterparty's own sentence | FR-008, FR-023 | ✅ |
| "Any red flags?" decision block — the lawyer decides | FR-015, NFR-005 | ✅ |
| Report export (Word / Markdown) | FR-011 | ✅ |
| New version = next round: clause diff and risk changes | FR-016, FR-009, FR-010 | ✅ |
| Rule-based mode without an LLM (demo, tests) | FR-013 | ✅ |
| Our company in the playbook | FR-020 | ✅ |
| Public demo under a permanent link (Render, EU) | ADR-0008 | ✅ |
| NotebookLM knowledge base (course assignment) | FR-019 | 🟡 |

### Should have — important, but the product works without it

| Feature | Req. | Status |
|---|---|---|
| Highlight the clause when a finding is clicked | FR-006 | ✅ |
| "Legal sources": 2–3 verbatim excerpts under each finding (BM25) | FR-018 | ✅ |
| Contract with accepted edits as .docx with Word track changes / clean | FR-012, FR-025 | ✅ |
| Observations outside the playbook, editable | FR-024 | ✅ |
| Mask addresses of natural persons | FR-004a | ⬜ |
| Read the counterparty's track changes from .docx as revisions | FR-017 | ⬜ |

### Could have — nice to have

| Feature | Req. | Status |
|---|---|---|
| "Ask NotebookLM ↗" buttons on findings | FR-026 | ✅ |
| Analysis progress ring | `08_design.md` 0.5.0 | ✅ |
| New clause with numbered heading before the signatures | FR-025 | ✅ |

### Won't have (this time)

| Feature | Why | Source |
|---|---|---|
| Contract types other than NDA; one-way NDAs | MVP focus | ADR-0003, ADR-0011 |
| Service for non-lawyers (SMEs), law firms | Not the target segment | ADR-0002, `00_overview.md` |
| Binding legal advice / automatic sending to the counterparty | The lawyer decides | NFR-005 |
| Storing contracts on the server, user accounts | Confidentiality, prototype | NFR-001 |
| LLM processing guaranteed in the EU | Open decision | NFR-002 |
| Pilot with time measurement | After the course | NFR-006 |

## 2. RACI matrix

R — does the work · A — answers for the result (one per row) · C — consulted · I — informed.

| Team member | Role |
|---|---|
| Kristina Kogay | Product owner & developer — project lead, prototype (vibe coding with Claude), documentation |
| Nevra Kazkondu | Legal review & playbook — NDA rules, Polish law, lawyer's view on the results |
| Umay Ören | Testing & cross-testing — demo tests, cross-testing with another group, phone test |
| Alyssa Khurana | Research & market — market, users, competitors |
| Maria Kaczmarek | Presentation & design — slides, promo image, project folder |
| Claude (AI assistant) | Drafts, code, documentation under the team's review |

| Task | Kristina | Nevra | Umay | Alyssa | Maria | Claude |
|---|---|---|---|---|---|---|
| Project charter, track, ideas (Step 1) | A, R | C | C | C | C | — |
| Research: market, users, competitors (Step 2) | A | C | I | R | C | R (draft) |
| Process diagram AS-IS / TO-BE | A, R | C | I | C | C | R (draft) |
| Name, visual style, mock-ups (Step 3) | A, R | I | I | C | C | R (draft) |
| NDA playbook (rules, positions, law references) | C | A, R | I | I | I | R (draft) |
| AI instructions (prompt versions) | A, R | C | I | I | I | R (draft) |
| Prototype code v0.1 → final | A, R | I | C | I | I | R (code) |
| NotebookLM knowledge base | A, R | C | I | C | I | C |
| Public demo (Render) | A, R | I | I | I | I | C |
| Testing on test NDAs, security test | A, R | R | C | I | I | R (analysis) |
| Cross-testing with another group, phone test | R | C | A, R | I | I | — |
| Documentation, ADRs, CHANGELOG | A, R | I | I | I | I | R |
| Slides, promo image, project folder (incl. AS-IS / TO-BE diagrams) | C | C | C | C | A, R | R (draft) |
| Demo recording 1–2 min | A, R | I | C | I | C | — |
| Final presentation 2026-12-03 | A, R | R | R | R | R | — |

## 3. Milestones

| # | Milestone | Date | Result | Status |
|---|---|---|---|---|
| M1 | Project start | 2026-11-22 | Docs structure, ADR process, charter (v0.1.0) | ✅ |
| M2 | Research done | 2026-11-24 | `07_research.md`, positioning: in-house lawyers in Poland, NDA (v0.2.0, ADR-0002, ADR-0003) | ✅ |
| M3 | Design + version 0.1 | 2026-11-24 | Klauzula v0.1 skeleton, mock-ups, prompt-v1 (v0.4.0) | ✅ |
| M4 | Version 0.5: works with data + automation | 2026-11-28 | TO-BE process, masking → AI review → report, public demo (v0.5.0) | ✅ |
| M5 | Knowledge base | 2026-11-28 | RAG library, "Legal sources", NotebookLM guide (v0.6.0) | ✅ |
| M6 | Final version | 2026-11-30 | Claude Sonnet 5.5, mutual NDA scope, tested playbook (v0.7.0); prompt-v4.4, .docx track changes, NotebookLM buttons, security test (v0.8.0) | ✅ |
| M7 | Testing | by 2026-12-02 | Cross-testing notes, security check, phone test — cross-test with another group 2026-12-01 and fixes (v0.9.0) | ✅ |
| M8 | Presentation ready | 2026-12-02 | ≤ 10 slides, speech, demo recording, project folder | ⬜ |
| M9 | Final session | 2026-12-03 | Presentation and live demo | ⬜ |

## 4. After the course — roadmap (slide 9)

Built from the "Won't have" list (§1). Phases, not dates: each one starts when the previous one is done. Figures (time-saving target, price) are hypotheses to set together with the pilot teams.

| Phase | What | Before it can start | Success check | Source |
|---|---|---|---|---|
| 0. Now | MVP for mutual NDAs: playbook review, Polish law, masking, rounds, .docx with track changes; public demo on fake contracts only | — | Course demo; 73 autotests; cross-test | v0.9.0 |
| 1. Make it safe | A radca prawny checks the playbook and legal excerpts; Claude via an EU region with a data processing agreement; knowledge base off the consumer NotebookLM account; paid server instead of the free instance that sleeps | Team decision → new ADR on the LLM region (NFR-002 is open) | No client data leaves the EU; playbook signed off | NFR-002, `05_legal_compliance.md`, ADR-0008 |
| 2. Paid pilot | 2–3 in-house legal teams in Poland, each with its own playbook; buyer — head of legal (CFO signs) | Phase 1 done | Minutes per NDA and number of rounds, before / after; target agreed with each team before the start | NFR-006, `07_research.md` |
| 3. Grow | Price per team per month (hypothesis, checked in the pilot); more contract types (one-way NDA, then others); Word add-in (track changes in .docx); later other EU countries — one playbook per jurisdiction | Pilot shows a clear time saving | Teams keep paying after the pilot | ADR-0003, ADR-0011, `08_design.md` (Word add-in) |
