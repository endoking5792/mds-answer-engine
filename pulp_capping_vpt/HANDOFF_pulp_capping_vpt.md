# HANDOFF — pulp_capping_vpt (Pulp Capping and Vital Pulp Therapy)

## Progress
Second-reader check of every ledger row done 2026-12-23: see `audit/AUDIT_2026-12-23.md`. Next: Niranjan's review.

All 15 answers drafted, each with a sidecar. The drafting agent committed and published nothing. Checkpoint commit cd3e8be (made elsewhere) holds the drafts up to Q06; Q02 and Q06 changed after it, and Q07-Q14 and P1 are uncommitted. canonical/QNN_Template_CANONICAL.md is the blank template: do not publish it.

## Files (canonical/ and audit/)
| ID | Question | Marks | Words | Range | In range |
|---|---|---|---|---|---|
| Q01 | Pulpal response to caries, procedures and materials | 100 | 3483 | 3200-3500 | yes |
| Q02 | Current concepts in vital pulp therapy | 50 | 1902 | 1700-2000 | yes |
| Q03 | VPT for mature teeth: effectiveness and guidelines | 50 | 1953 | 1700-2000 | yes |
| Q04 | Pulpal reactions to materials and procedures | 50 | 1893 | 1700-2000 | yes |
| Q05 | Discuss vital pulp therapy | 25 | 908 | 850-1000 | yes |
| Q06 | Materials used for pulp protection | 25 | 919 | 850-1000 | yes |
| Q07 | Response to materials and pulp therapy procedures | 20 | 769 | 680-800 | yes |
| Q08 | Deep caries management and pulp capping agents | 20 | 729 | 680-800 | yes |
| Q09 | Calcium hydroxide v. recent materials | 15 | 594 | 510-600 | yes |
| Q10 | Newer pulp capping agents | 10 | 400 | 320-400 | yes, at the limit |
| Q11 | Present day status of pulp capping and pulpotomy | 10 | 386 | 320-400 | yes |
| Q12 | Dynamics of indirect pulp capping | 10 | 398 | 320-400 | yes |
| Q13 | Pulp protective measures | 10 | 372 | 320-400 | yes |
| Q14 | Vitality of the endangered pulp | [10] | 375 | 320-400 | yes |
| P1 | Direct v. indirect pulp capping (PREDICTED) | 10 | 389 | 320-400 | yes |

## Checks
- `python3 locators.py`: checked 463 missing 0.
- `build_audit.py`, all 15: missing 0, quotes not found 0, cited surnames not in references: none.
- "Numbers without a locator" are years, marks or list numbers, except the PubMed figures in Q03 and Q10 (listed in those sidecars).

## Sources and page offsets (printed page = PDF page minus offset; None = PDF page cited)
Cohen 12e Ch.14 and 24 (None); Seltzer & Bender 2e Ch.13 and 14 (None); Harty 7e Ch.5 (16); Guidebook to Molar Endodontics 2025 Ch.5 (16); Vital Pulp Treatment 2024 Ch.4 (18), Ch.5 (19), Ch.6 (19), Ch.7 (20), Ch.10 (21); Summitt 4e Ch.6 (None); Sikri 2020 (19); Marzouk 1985 (4); Sturdevant 2nd SA ed Ch.6 (19); Phillips 12e Ch.14 (16). Second-pass books: Grossman 14e Ch.11 (25), Sikri Essentials 2019 Ch.25 (21), Ingle 7e Ch.27 (-100, consulted, not cited).

## Conflicts between sources (shown in the answers unless marked *)
1. Deep caries: AAE complete removal v. ESE, ICCC and Cochrane selective removal.
2. Indirect capping: definition varies (Cohen, Fransson, Grossman, Sikri).
3. Re-entry interval: 3-8 weeks, 3-6 months, 6-12 months; 6-8 weeks and 3-9 months also printed*.
4. Bleeding time: 5, 5-10, or up to 25 minutes.
5. Cement thickness: 1.5-3 mm v. at least 2-3 mm.
6. Odontoblast-like cells and nature of the bridge.
7. Biodentine: radiopacity low v. excellent; setting 10, 12, 15 or up to 45 minutes*.
8. Heat threshold: 5.5 C v. no change at 11 C.
9. Hard-setting calcium hydroxide: rejected by Cohen Ch.24, still used as a liner in Sturdevant and Summitt.
10. Glass ionomer, lasers, critical bacterial distance (Q01, Q04).
11. *Five-year result of the Bjorndal trial: Cohen Ch.24 prints 60% / 6% / 11%; Fransson and Bjorndal print 60% v. 46%. The second pair is used in Q03.
12. *Cohen Ch.14 prints tubule densities the wrong way round; Seltzer & Bender values used.

## Unverified or open
- PubMed items were read as ABSTRACTS ONLY: Duncan 2019, Duncan 2023, Taha 2025, Mishra 2026, Alhajeri 2026, Silva 2025, Holme 2025 (Q03); Gehlot 2026 (Q10). The AAE 2021 statement has no abstract in PubMed; its content comes from the Vital Pulp Treatment chapters. Individual recommendations of the ESE S3 guideline were not read.
- Marzouk 1985 and Phillips 2013: years taken from the site's reference wording, not printed in the extracts.
- Vital Pulp Treatment PDF pp. 114 and 157 did not extract.
- Dynamic Aspects of Dental Pulp and Bioceramics in Endodontics were not used.
- The second pass checked selected points (definitions, intervals, haemostasis, Biodentine, tunnel defects) in Grossman, Sikri Endodontics and Ingle, not every line of every answer.

## Decisions for Niranjan
1. Q14 marks are not printed in the repository: 10 proposed.
2. Keep or drop P1 (predicted).
3. "Calcium Hydroxide in restorative dentistry" (100m, May 2009) was left to the medicaments cluster: confirm.
4. "Recent advances in pulp capping agents" (20m), mentioned in conservative_miscellaneous/_QUESTIONS.md, was not found in the repositories: if real, Q10 needs a longer version.
5. Read the AAE statement and the ESE S3 guideline in full before Q03 is published.
