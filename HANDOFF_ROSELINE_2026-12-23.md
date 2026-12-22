# Handoff to Roseline's Claude: finish the partly covered topics

From: Niranjan's Claude session, 23 Dec 2026. Niranjan asked for this work to be handed over when his usage limit was nearly reached.
Repo `endoking5792/mds-answer-engine`, branch **`partly-covered-answers`** (cut from `canonical-single-answer`, which is ahead of `main`).

## Start
```bash
cd ~/mds-answer-engine && git fetch origin && git checkout partly-covered-answers && git pull
export MDS_TEXTBOOKS=$HOME/mds-textbooks/
```
Read, in order: this file; `SESSION_PROMPT.md` sections 2-6; `skill/dental-study-material-SKILL.md` Section 7.1 item 12; the `HANDOFF_<folder>.md` of the topic you pick up. `git -C ~/mds-textbooks pull` and `git -C ~/mds-answer-bank pull` first.

## Rules for this job (these override SESSION_PROMPT.md)
1. **Do not publish to the Answer Bank site until Niranjan has seen the drafts and said yes.** He chose "show first".
2. Commit and push to `partly-covered-answers` only, after every finished answer. Do not merge it into `main`.
3. Current format only: one integrated exam-ready answer plus an audit sidecar. No Explanation/Exam core split, no retrieval report, mnemonic or high-yield list in the answer.
4. Before drafting, open the published site answers named below and skip any wording already well answered; record the site path in `_QUESTIONS.md`.
5. Finish one answer completely (locators, answer, sidecar, clean `build_audit.py`) before starting the next, largest marks first.
6. (Roseline asked for ten parallel agents for the second-reader check on 23 Dec 2026.) Run one or two agents at a time at most. Nine Opus agents in parallel used a whole 5-hour window before writing anything.
7. This repo is public: no textbook text beyond short locator phrases.

Question bank: `Question Paper Bank/*_MASTER_REPOSITORY.md` in the Vault repo. The copy used so far is dated 3 Oct 2026 and has no separate "§21A"; those items are still in Endodontics §21.

## State
<!--STATE-->
| Topic | Answers with a file | Locator check | Audit check | Unfinished |
|---|---|---|---|---|
| `pulp_capping_vpt` | 15 (P1, Q01, Q02, Q03, Q04, Q05, Q06, Q07, Q08, Q09, Q10, Q11, Q12, Q13, Q14) | checked 463 missing 0 | clean on 15; look at: none | second-reader check done 2026-12-23; Niranjan review next |
| `endo_regeneration_healing` | 15 (Q01, Q02, Q03, Q04, Q05, Q06, Q07, Q08, Q09, Q10, Q11, Q12, Q13, Q14, Q15) | checked 439 missing 0 | clean on 15; look at: none | second-reader check done 2026-12-23; Niranjan review next |
| `cons_caries_remineralization` | 25 (Q01, Q02, Q03, Q04, Q05, Q06, Q07, Q08, Q09, Q10, Q11, Q12, Q13, Q14, Q15, Q16, Q17, Q18, Q19, Q20, Q21, Q22, Q23, Q24, Q25) | checked 896 missing 0 | clean on 25; look at: none | second-reader check done 2026-12-23; Niranjan review next |
| `endo_imaging_restoration` | 18 (Q01, Q02, Q03, Q04, Q05, Q06, Q07, Q08, Q09, Q10, Q11, Q12, Q13, Q14, Q15, Q16, Q17, Q18) | checked 474 missing 0 | clean on 18; look at: none | second-reader check done 2026-12-23; Niranjan review next |
| `matrices_contacts_contours` | 17 (Q01, Q02, Q03, Q04, Q05, Q06, Q07, Q08, Q09, Q10, Q11, Q12, Q13, Q14, Q15, Q16, Q17) | checked 408 missing 0 | clean on 17; look at: none | second-reader check done 2026-12-23; Niranjan review next |
| `esthetics_smile_design` | 19 (Q01, Q02, Q03, Q04, Q05, Q06, Q07, Q08, Q09, Q10, Q11, Q12, Q13, Q14, Q15, Q16, Q17, Q18, Q19) | checked 551 missing 0 | clean on 19; look at: none | second-reader check done 2026-12-23; Niranjan review next |
| `infection_control_geriatric` | 17 (Q01, Q02, Q03, Q04, Q05, Q06, Q07, Q08, Q09, Q10, Q11, Q12, Q13, Q14, Q15, Q16, Q17) | checked 492 missing 0 | clean on 17; look at: none | second-reader check done 2026-12-23; Niranjan review next |
| `instruments_nanotechnology` | 18 (Q01, Q02, Q03, Q04, Q05, Q06, Q07, Q08, Q09, Q10, Q11, Q12, Q13, Q14, Q15, Q16, Q17, Q18) | checked 485 missing 0 | clean on 18; look at: none | second-reader check done 2026-12-23; Niranjan review next |
| `dm_gold_casting_misc` | 20 (Q01, Q02, Q03, Q04, Q05, Q06, Q07, Q08, Q09, Q10, Q11, Q12, Q13, Q14, Q15, Q16, Q17, Q18, Q19, Q20) | checked 809 missing 0 | clean on 20; look at: none | second-reader check done 2026-12-23; Niranjan review next |

A second reader has checked every answer against the books; findings are in each topic's `audit/AUDIT_2026-12-23.md`. Niranjan has not reviewed the drafts. "Clean" means the script found every quoted phrase and matched every citation; it does not prove every statement.

## Remaining topics, in suggested order
"Check" = published site answers to test for overlap first.

1. **`cons_caries_remineralization`** (Conservative). Conservative §2 and §21, Dental Materials §12, root caries in geriatric patients (Conservative §25). Large items: prevention and management 75m; reversal of dysbiosis 50m; saliva with advances 50m; prevention strategies, contemporary management, caries immunity, fluorides 25m each. Also vaccine, diet, chemomechanical and non-rotary removal, root, radiation, rampant, secondary and incipient caries, SDF, remineralizing agents. Check: Diagnosis, Treatment Planning and Caries Risk Assessment; Minimally Invasive Dentistry; Miscellaneous (deep caries 100m); Pit and Fissure Sealants; Glass Ionomer P10.
2. **`endo_imaging_restoration`** (Endodontics). All of §26: dental imaging 50m; "Will Visual Enhancement Shape Endodontics Future?" 50m; illumination, magnification and digital imaging 50m; CBCT and digital methods 25m/20m; CT, radiographs, visualization endogram. Then only the gaps in §24: recent advances 100m, anterior teeth 20m, custom posts, cast vs fibre post, 3R, monoblock, mutilated teeth 20m, core build-up materials (Dental Materials §18). Check: Post and Core (8); Magnification (10); Diagnosis in Endodontics; Cracked Tooth; Obturation.
3. **`matrices_contacts_contours`** (Conservative). All of §13, plus circumferential tie (§25) and the contact point item left by restorative_forces_biomechanics Q06. Two 25m, several 20m. Check: Composite Resin; Amalgam; Glass Ionomer (sandwich); Microleakage. If "traffic light matrix" cannot be sourced, say so; do not guess.
4. **`esthetics_smile_design`** (Conservative). All of §18: principles of esthetic dentistry 75m; trends in smile design 50m; esthetic restorations 50m; digital smile design, smile design principles, color and shade, full mouth rehabilitation 25m each; facial analysis; hue/value/chroma. Check: Tooth Bleaching (discoloured teeth); Ceramic and Indirect; Composite Resin (veneers, layering).
5. **`infection_control_geriatric`** (Endodontics, some Conservative). Endodontics §28 and §30; Conservative §22 OSHA, sterilization methods and monitoring, handpiece sterilization. Geriatric endodontics 25m; geriatric prognosis, geriatric restorative care, cervical lesions in ageing, infection control 20m each. Check: Miscellaneous Topics in Endodontics; Tooth Structure (age changes); Non-Carious Defects. Date and attribute every guideline. The CDC and OSHA pages refused automated download; use PubMed records or the books.
6. **`instruments_nanotechnology`** (Conservative). §24B nanotechnology and nanomaterials, two 50m wordings (one answer may serve both); §22 hand instruments, handpieces, speeds, evolution of rotary tools 20m, articulating papers, Minnesota ditch. Check: Dental Burs; Composite Resin; Endodontic Microbiology. If "Minnesota ditch" cannot be sourced, say so.
7. **`dm_gold_casting_misc`** (Dental Materials). §2 gold and alternatives (25m items); §5 tooth-coloured materials, liners and bases 25m, temporary restorations and cements; §9 die, investment, refractory, divestment, casting machines, biologic form; §16 class I amalgam designs; §19 CAD/CAM; §20 finishing, microleakage 20m, fluoride release; Conservative §25 anaesthesia and pain control in operative dentistry. Check: Casting Alloys and Defects (18); Inlay Wax; Luting; Ceramics; Composite Resin; Miscellaneous; Pain, Anxiety and Emergencies.

## When a topic is finished
Second-reader check and textbook audit (SESSION_PROMPT.md section 6), write `HANDOFF_<folder>.md`, update the table above and the topic's row in `WORKFLOW.md` on this branch, push, and tell Niranjan it is ready for review.
