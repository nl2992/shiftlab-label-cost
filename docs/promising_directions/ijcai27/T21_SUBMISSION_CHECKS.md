# T21 anonymous artifact and IJCAI 2027 policy checks (2026-12-22)

Policy facts were read from the official pages on 2026-12-22: https://2027.ijcai.org/ijcai-2027-call-for-papers-main-track/ and https://2027.ijcai.org/ijcai-2027-submission-process/ (fetched by a web-fetch agent; the generative-AI policy page https://ijcai.org/generative_ai_policy/ and the reproducibility page https://2027.ijcai.org/reproducibility/ were linked but NOT read).

| Rule | Source statement | Status |
|---|---|---|
| Length | 9 pages: 7 body including figures/tables, up to 2 for references; overlength rejected | Current PDF: body and appendix end on page 6, references on page 7. One body page spare. Whether an appendix counts in the 7 pages is not stated; keep it inside 7. |
| Supplement | up to 50 MB, PDF or ZIP, anonymised, hard-coded paths barred | `t21_anon_export.py` builds a 2.2 MB zip of 149 files, no git history, `/Users/...` paths replaced by `<DATA_ROOT>`, 0 identifying-string hits (template comments in the style files excluded) |
| Anonymity | no names, affiliations, acknowledgements; self-citation in third person; PDF metadata clean | Author line is "Anonymous submission"; PDF Author/Title metadata empty; no self-citations in refs.bib |
| Dates | abstract Jan 4 2027, full paper and author information Jan 11 2027 (AoE) | noted |
| Other | ORCID for every co-author; one reciprocal reviewer designated; reproducibility checklist; up to 8 submissions per author; no dual submission | USER ACTIONS |

## Generative-AI policy: needs your decision before submission
The CFP states authors may use AI to polish text they wrote themselves but must not use AI to generate the initial text, and that AI-assisted mathematical results, experiments or analysis must be labelled where they appear and described in a Use of AI statement. In this project the manuscript text, the code, the experiments and the analysis were produced with Claude. That conflicts with the "initial text" rule as quoted. This is a question for you and the programme chairs (read https://ijcai.org/generative_ai_policy/ first); I have not resolved it and will not submit anything.

## Draft Use of AI statement (for you to approve or rewrite)
"AI assistance. Claude (Anthropic) was used throughout this work: to write and run the code for all experiments, to carry out the analyses and generate the figures and tables, to check theorem statements and proofs (the proofs were not independently verified by a human at the time of writing), and to draft and edit the manuscript text. The authors specified the research questions, preregistered protocols and decision rules, reviewed the outputs and take responsibility for all content."
Edit the middle clause to match what you actually did and reviewed.
