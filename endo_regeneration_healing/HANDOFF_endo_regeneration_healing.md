# HANDOFF: endo_regeneration_healing

## Progress
- [x] Second-reader review done 2026-12-23: see `audit/AUDIT_2026-12-23.md`. Next: Niranjan's review.
- [x] Second-reader check against the books done 2026-12-23: every ledger row read; see the last section of `audit/AUDIT_2026-12-23.md`.
- [x] _QUESTIONS.md, Q01 to Q15, locators, sidecars, second read. Nothing published; the drafting agent made no commit. Checkpoint commit cd3e8be, made by another session, holds a slightly earlier state of this folder, so the last edits are uncommitted.

## Files

Each answer is `canonical/<file>_CANONICAL.md` with `audit/<file>_AUDIT.md`. Every sidecar: missing 0, quotes not found 0, cited surnames not in references none.

| File | Marks | Words | Range | In range |
|---|---|---|---|---|
| Q01_Regenerative_Endodontics_100m | 100 | 3491 | 3200-3500 | yes |
| Q02_Scaffolds_for_Regenerative_Endodontic_Therapy_50m | 50 | 1997 | 1700-2000 | yes |
| Q03_Critical_Analysis_of_Regenerative_Endodontics_25m | 25 | 974 | 850-1000 | yes |
| Q04_Concepts_of_Pulp_Revascularization_25m | 25 | 999 | 850-1000 | yes |
| Q05_Regenerative_Endodontic_Procedures_20m | 20 | 778 | 680-800 | yes |
| Q06_Current_Concepts_and_Stem_Cell_Banking_20m | 20 | 750 | 680-800 | yes |
| Q07_Structure_of_Periapex_and_Healing_20m | 20 | 775 | 680-800 | yes |
| Q08_Rationale_and_Phases_of_Endodontic_Treatment_20m | 20 | 767 | 680-800 | yes |
| Q09_Guided_Tissue_Regeneration_in_Endodontics_10m | 10 | 392 | 320-400 | yes |
| Q10_Platelet_Concentrates_10m | 10 | 399 | 320-400 | yes |
| Q11_Conservative_Attitudes_in_Endodontics_10m | 10 | 399 | 320-400 | yes |
| Q12_Endodontics_as_Key_Stone_of_Modern_Dentistry_10m | 10 (proposed) | 398 | 320-400 | yes |
| Q13_Stem_Cell_Therapy_5m | 5 | 199 | 160-200 | yes |
| Q14_Factors_Influencing_Pulp_Revascularization_5m | 5 | 199 | 160-200 | yes |
| Q15_Endogenous_and_Exogenous_Signalling_Molecules_5m | 5 | 199 | 160-200 | yes |

`locators.py` loads `locset_a.py` to `locset_i.py`: checked 439, missing 0. Helper files `mkside.py` and `refs.py` can be deleted after review.

## Sources and page offsets (printed page = PDF page minus offset)

Cohen's 12e Ch.11, 12, 16 (no printed numbers, PDF pages given); Ingle's 7e Ch.29 (-111) and Ch.33 (-128); Sikri 2e Ch.7, 10, 32, 38 (21); Grossman's 14e Ch.1, 3, 12 (25); Seltzer and Bender's 2e Ch.5 (PDF pages); Endodontic Prognosis Ch.5, 7 (9); Torabinejad 6e Ch.10 (7); Vital Pulp Treatment Ch.9 (21); Current Therapy Ch.11 (26); Gulabivala and Ng 4e Ch.3, 12 (9); Harty's 7e Ch.5, 7, 12 (16); Weine 6e Ch.1 (28); Art and Science of Contemporary Surgical Endodontics Ch.15 (13); Treatment of Endodontic Infections 2e Ch.11 (PDF pages).

PubMed, abstract only: Nakashima 2017, Xuan 2018, Brizuela 2020, Hilkens 2016, Thirumala 2009.

## Source conflicts shown in the answers

- Antibiotic paste strength: Cohen's 1-10 mg/mL; Ingle's not above 1; Grossman's 0.1-1.0; Sikri 0.1.
- Clot level: Cohen's at or above the CEJ; Vital Pulp Treatment about 2 mm below.
- Apical size: Sikri more than 1.0 mm (0.3 mm has succeeded); Ingle's no minimum established.
- PRP: Sikri potentially ideal; Cohen's cautious. PRF spin: Grossman's 3000 rpm for 10 min; Sikri 2700 rpm for 12 min.
- Calcium phosphate scaffolds: Sikri effective; Murray and Garcia-Godoy few living cells.
- TNF-alpha: Cohen's stimulates odontoblastic differentiation; Ingle's impairs it.
- GTR: Sikri favours it; Cohen's shows no benefit when buccal bone is intact.
- Cause of necrosis: Cohen's reports less root growth after trauma; Ingle's calls the effect unknown.
- Contracted access: Barnett supports with balance; Siqueira and Rocas find no outcome support.

## Open points

- [RECALL], stated in the sidecars: stem cell banking steps 1, 2 and 6 (Q06); the clinical step lists in Q08.
- Q12 is an argument built on book facts. No book opened calls endodontics a keystone.
- Indian regulatory position on dental stem cell banking left out: no source opened.
- Vital Pulp Treatment PDF p.216 failed extraction.
- `single_multi_visit/_QUESTIONS.md`, named in the brief, does not exist in the repository.
- The numbers listed by build_audit as without a locator are section numbers, years, table numbers and values such as 17% EDTA; each was read in the source or explained in its sidecar.

## Decisions for Niranjan

1. Confirm 10 marks for Q12 (none printed).
2. Assign "Discuss in detail the principles of endodontic practice" (20m, Nov 2011): no owner found. Weine Ch.1 has a section on it.
3. Keep or cut the banking steps in Q06.
4. Decide if the 10m, 7m and 5m revascularization, scaffold and GTR wordings need their own short versions. They are now covered only by the longer answers.
5. Optional: add Fish's zones to the site's Surgical Endodontics Q12.
6. Choose the folder on the site for Q07, Q08, Q11 and Q12.
