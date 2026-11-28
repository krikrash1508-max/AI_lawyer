---
title: Official sources — where to download the full legal texts
version: 0.1.0
status: draft
owner: TBD
updated: 2026-11-28
search: false
---

# Official sources — where to download the full legal texts

The excerpts in this library are short and marked **to verify**. The full, current texts must be taken only from the official databases below and checked by a radca prawny before any pilot.

- **ISAP** (Internetowy System Aktów Prawnych, Sejm RP) — Polish acts. Open the act and download the **tekst jednolity** (consolidated text) as PDF.
- **EUR-Lex** (Publications Office of the EU) — EU regulations and directives. Choose language **PL** or **EN**, then download the PDF or use the consolidated version if there is one.

| # | Act | Used in the playbook | Official page | Our excerpt file |
|---|-----|----------------------|---------------|------------------|
| 1 | Kodeks cywilny (KC) — Polish Civil Code, Dz.U. 1964 nr 16 poz. 93 | NDA-03, 06, 07, 09 | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19640160093 | `02_kodeks_cywilny.md` |
| 2 | Ustawa o zwalczaniu nieuczciwej konkurencji (UZNK) — trade secrets, Dz.U. 1993 nr 47 poz. 211 | NDA-03, 04, 08 | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19930470211 | `03_uznk.md` |
| 3 | Directive (EU) 2016/943 — protection of trade secrets | NDA-03, 04 | https://eur-lex.europa.eu/eli/dir/2016/943/oj | `04_directive_2016_943.md` |
| 4 | Regulation (EC) 593/2008 — Rome I (law applicable to contracts) | NDA-01 | https://eur-lex.europa.eu/eli/reg/2008/593/oj | `05_rome_i.md` |
| 5 | Regulation (EU) 1215/2012 — Brussels I bis (jurisdiction) | NDA-02 | https://eur-lex.europa.eu/eli/reg/2012/1215/oj | `06_brussels_i_bis.md` |
| 6 | Regulation (EU) 2016/679 — GDPR (RODO) | NDA-10 | https://eur-lex.europa.eu/eli/reg/2016/679/oj | `07_gdpr.md` |
| 7 | Ustawa o ochronie danych osobowych (Polish Personal Data Protection Act), Dz.U. 2018 poz. 1000 | NDA-10 | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20180001000 | `07_gdpr.md` |
| 8 | Kodeks postępowania cywilnego (KPC), Dz.U. 1964 nr 43 poz. 296 | NDA-02, 05 | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19640430296 | `08_other_polish_acts.md` |
| 9 | Kodeks pracy (KP), Dz.U. 1974 nr 24 poz. 141 | NDA-08 | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19740240141 | `08_other_polish_acts.md` |
| 10 | Ustawa o rachunkowości (Accounting Act), Dz.U. 1994 nr 121 poz. 591 | NDA-09 | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19941210591 | `08_other_polish_acts.md` |

## How to use these files
- **NotebookLM:** upload our excerpt files **and** the official PDFs you downloaded (see `docs/rag/README.md`). Do not upload anything else.
- **Klauzula AI (BM25 search):** searches only our excerpt files and the playbook in this folder. The official PDFs are **not** added to the repository (size, and they change — always take the current version from ISAP / EUR-Lex).
- If a link does not open, search the act by its name on the same site; the Dz.U. / CELEX number identifies it.
