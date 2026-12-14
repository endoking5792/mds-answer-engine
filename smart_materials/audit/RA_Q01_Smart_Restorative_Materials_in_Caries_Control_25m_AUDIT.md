# Internal answer audit — Q1. Smart restorative materials in caries control.

**Student-facing answer:** `mds-answer-bank/docs/Recent Advances/Smart Materials/RA_Q01_Smart_Restorative_Materials_in_Caries_Control_25m.md`

**Last updated:** 2026-12-14
**Audit owner:** Niranjan (canonical merge by Claude Code)

> Internal working record only. Do not publish this file to the student-facing Answer Bank.

## Retrieval record

Moved verbatim from the pre-merge published answer (`pre-canonical` before the canonical merge). Copies of the pre-merge answers are also kept in this topic folder and in git history.

### RETRIEVAL REPORT
1. Queries run this session: "smart materials dentistry definition classification review" and "smart restorative materials caries control giomer CPP-ACP ion-releasing review" (WebSearch); direct WebFetch of the dedicated 2026 meta-analysis (PMC12831621) and PyMuPDF extraction of Loya et al, *Cureus* 2023 (PMC/Cureus PDF).
2. No project [SRC] textbook chunk returned a usable hit for "smart material" directly (checked against this session's available extractions) — project retrieval returned no usable chunks for this exact term, consistent with the standing note that no pre-2020 textbook in this library carries a dedicated "smart materials" chapter. One internal cross-reference IS available and reused: this project's own Composites Q2 (100m) answer already retrieved and verified giomer/S-PRG and self-healing-composite literature.
3. Live search was mandatory here: the question names a numerical/comparative claim territory (caries-control efficacy) that is exactly the Retrieval Protocol's trigger, and the decisive evidence (a 2026 meta-analysis) post-dates every standing textbook in this project.
4. All quantitative/comparative claims below are [LIT]-tagged with the paper actually opened; uncontroversial mechanistic framing is [RECALL].

### CRITICAL EVIDENCE SYNTHESIS (25 marks — compressed, one major claim) (original wording; folded into the answer)
### Claim: "Smart/bioactive restorative materials meaningfully reduce secondary caries compared with conventional restoratives."
**What the textbook/mechanistic literature states**: every material class above is mechanistically plausible — ion release buffering acid and supplying remineralising ions is a coherent, laboratory-demonstrated chemical pathway, and the whole premise of "smart" material design in cariology rests on this mechanism (Zailai et al, 2026) [LIT].

**What the clinical evidence actually shows**: a 2026 systematic review and meta-analysis of 40 RCTs (5,506 restorations, permanent teeth, ≥12-month follow-up) found bioactive/smart materials reduced secondary-caries risk by 45% overall versus conventional controls (RR = 0.55; 95% CI 0.46-0.65; p < 0.001; I² = 0%, i.e. no heterogeneity across trials), with trial sequential analysis confirming the required information size was met — a conclusive, not merely suggestive, pooled result (Zailai et al, 2026) [LIT]. **Subgroup analysis, however, shows this benefit is NOT uniform across material classes**: glass-ionomer cements gave by far the strongest protective effect (RR = 0.36; p = 0.002), while giomers showed NO significant benefit at all (RR = 1.09; p = 0.87) — a result directly consistent with this answer's own Section 2(c) sourcing caution that giomer's quantitative ion-release claims are largely manufacturer-derived and that independent comparative data are internally inconsistent (Zailai et al, 2026) [LIT].

**Evidence vs. interpretation vs. limitation, kept separate**: the EVIDENCE is a large, methodologically conclusive (by TSA) pooled clinical result, graded moderate-certainty due to risk of bias in a subset of the 40 included trials. The INTERPRETATION the review's own authors draw is that bioactive materials, particularly GIC and bioactive resins, merit first-line use in high-caries-risk patients. The LIMITATION, stated plainly rather than smoothed over, is twofold: (i) the pooled "45% reduction" headline figure is driven overwhelmingly by the GIC subgroup and should not be generalised to every material marketed as "bioactive" or "smart" — giomer specifically does NOT show this benefit in the same dataset; and (ii) this is secondary-caries incidence data, not a measure of mechanical longevity, and the review itself explicitly flags that long-term mechanical durability of the newer bioactive resin formulations (alkasites, ionic resins) remains an open question requiring future research (Zailai et al, 2026) [LIT].

**Do not manufacture controversy where none exists, but do not flatten a real one either**: the overall 45% figure and the GIC-specific 36%-of-conventional-risk figure are concordant with, and now the strongest clinical confirmation yet of, GIC's long-recognised cariostatic reputation — no real disagreement there. The genuine, live tension is giomer-specific: mechanistic/laboratory literature and manufacturer technical data describe a real ion-release-and-recharge capability [LIT, Section 2(c)], yet the largest and most recent clinical synthesis available finds this translates into NO statistically significant secondary-caries benefit over conventional materials [LIT, this section] — a case where mechanism and clinical outcome genuinely diverge, and an examiner-worthy answer states this divergence explicitly rather than resolving it by assumption.

**Clinical implication**: when selecting a "smart" restorative specifically FOR caries control (as opposed to for other properties such as esthetics or handling), the current best evidence supports glass-ionomer-based materials (conventional, RMGI, high-viscosity) as the first-line, strongest-evidenced choice `[Certain]`; newer alkasite/bioactive-ionic-resin materials are mechanistically promising and included in the same positive pooled estimate but with less individually-reported subgroup detail available in this synthesis `[Likely]`; giomer should NOT be selected on the specific expectation of superior secondary-caries prevention, since the best current clinical evidence does not support that specific claim, even though giomer remains a reasonable restorative on other merits `[Certain]` on the trial finding, `[Guessing]` on why the mechanism-outcome gap exists (the review itself does not resolve this, and this answer does not speculate beyond what is sourced).

### SOURCE LOCATORS
- [LIT] Zailai et al, *Cureus* 2026;18(1):e102221 — fetched directly via the built-in browser (`get_page_text`) this session; abstract + introduction read in full (40 RCTs/5,506 restorations; RR 0.55 overall, RR 0.36 GIC, RR 1.09 giomer; TSA-conclusive; moderate-certainty grading; alkasite/Cention N and ACTIVA BioACTIVE named; mechanical-longevity-of-newer-formulations flagged as a future-research gap).
- [LIT] Loya et al, *Cureus* 2023;15(10):e47185 — fetched directly (WebFetch + PyMuPDF) this session; definition, GIC "intelligent material" history (Davidson 1998), ACP-composite mechanism, giomer mechanism, SmartPrep.
- [LIT] Khan AA, *Biomater Investig Dent* 2025;12:45229 and Zhang et al, *Discover Nano* 2024;19(1) — already independently verified (WebFetch) in this project's Composites Q2 (100m) build; reused here for the self-healing-composite section.
- [LIT] McCabe et al, *Aust Dent J* 2011;56(Suppl 1):3-10 — cited via Loya et al; not independently re-opened this session.


## Source locator ledger

<!--LOC: -->

<!--CHECK--><!--/CHECK-->

<!--LEDGER START-->
<!--LEDGER END-->

Not generated: this answer predates `build_audit.py` locator files. Locator phrases, where they existed, are in the source sections above.

## Evidence and uncertainty notes

Uncertainty tags removed from the student page during the merge:

- **DEFINITION** — Smart (bioactive) restorative materials are restoratives engineered to sense and respond to the local oral environment (principally a fall in plaque/biofilm pH) by releasing therapeutic ions — fluoride, calcium, phosphate — that buffer acid, inhibit bacterial metabolism, and promote hydroxyapatite/fluorapatite remineralisation at the tooth-restoration interface, in contrast to tra
- Secondary (recurrent) caries at the restoration margin is the leading cause of restoration failure, driven by acidogenic biofilm activity, enzymatic degradation, and polymerisation-shrinkage marginal gaps that create bacterial niches (Zailai et al, 2026) [LIT]. A conventional composite or amalgam restoration is passive at this interface; a smart/bioactive restorative is designed to intervene chemi
- **(a) Ion-release-and-recharge materials — the glass-ionomer family.** Conventional GIC, resin-modified GIC (RMGI), and highly-viscous GIC form the strongest-evidenced class. Their polyacid-modified glass matrix sustains long-term, rechargeable fluoride release (topped up by patient fluoride exposure) rather than a single depleting burst — the property Davidson (1998) first termed GIC's own "intel
- **(b) pH-triggered ion-release composites.** Smart composites incorporating amorphous calcium phosphate (ACP) — e.g. Ariston pH Control (Ivoclar-Vivadent) — remain stable at neutral/high pH but release calcium, phosphate and hydroxyl ions once plaque pH falls to the critical ≤5.5-5.8 threshold, buffering the acid and supplying ions for remineralisation on demand (Loya et al, 2023, citing Skrtic et
- **(c) Giomers (Surface Pre-Reacted Glass, S-PRG, fillers).** A fluoroboroaluminosilicate glass filler is pre-reacted with polyacrylic acid during manufacture (not only on water uptake, unlike a compomer), producing a trilaminar particle — outer silica coat, pre-reacted glass-ionomer layer, inner functional glass core — releasing fluoride plus strontium, borate, sodium, silicate and aluminium ions,
- **(d) Alkasites and bioactive ionic resin composites.** Newer categories — alkasites (e.g. Cention N, identified in a 2020 review as the first commercially available bioactive resin composite) and bioactive ionic resins (e.g. ACTIVA BioACTIVE) — combine a resin matrix with an alkaline, ion-releasing filler phase to buffer acid and release calcium/fluoride, extending the ion-release concept into a 
- **(e) CPP-ACP-modified materials.** Casein phosphopeptide-stabilised amorphous calcium phosphate (CPP-ACP), a milk-casein-derived remineralising agent, has been incorporated into GIC specifically to supply additional bioavailable calcium/phosphate; laboratory data report improved flexural strength of the modified GIC and, in one clinical study, prevention of secondary root caries development when 
- **(f) Nanoparticle-doped antimicrobial composites.** Silver- and zinc-oxide-nanoparticle-doped formulations add an antimicrobial, biofilm-suppressing dimension to ion release, intended to enhance physicochemical durability alongside caries control (Zailai et al, 2026) [LIT].
- **(g) Self-healing composites (adjunct, not yet clinical).** Microcapsule-based (extrinsic) or reversible-chemistry (intrinsic — Diels-Alder, disulfide-exchange, supramolecular, shape-memory-polymer) self-repair systems address marginal micro-crack formation — a contributing route to secondary-caries niches — by resealing cracks before bacterial ingress; laboratory fracture-toughness recovery of ~
- Beyond the restorative material itself, SmartPrep polymer burs (hardness intermediate between sound and carious dentin) enable minimally invasive, selective caries excavation that preserves sound tooth structure before any bioactive material is placed — a complementary, procedural dimension of "smart" caries management rather than a restorative material per se (Loya et al, 2023) [LIT].
- **What the textbook/mechanistic literature states**: every material class above is mechanistically plausible — ion release buffering acid and supplying remineralising ions is a coherent, laboratory-demonstrated chemical pathway, and the whole premise of "smart" material design in cariology rests on this mechanism (Zailai et al, 2026) [LIT].
- **What the clinical evidence actually shows**: a 2026 systematic review and meta-analysis of 40 RCTs (5,506 restorations, permanent teeth, ≥12-month follow-up) found bioactive/smart materials reduced secondary-caries risk by 45% overall versus conventional controls (RR = 0.55; 95% CI 0.46-0.65; p < 0.001; I² = 0%, i.e. no heterogeneity across trials), with trial sequential analysis confirming the 
- **Evidence vs. interpretation vs. limitation, kept separate**: the EVIDENCE is a large, methodologically conclusive (by TSA) pooled clinical result, graded moderate-certainty due to risk of bias in a subset of the 40 included trials. The INTERPRETATION the review's own authors draw is that bioactive materials, particularly GIC and bioactive resins, merit first-line use in high-caries-risk patients
- **Do not manufacture controversy where none exists, but do not flatten a real one either**: the overall 45% figure and the GIC-specific 36%-of-conventional-risk figure are concordant with, and now the strongest clinical confirmation yet of, GIC's long-recognised cariostatic reputation — no real disagreement there. The genuine, live tension is giomer-specific: mechanistic/laboratory literature and 
- **Clinical implication**: when selecting a "smart" restorative specifically FOR caries control (as opposed to for other properties such as esthetics or handling), the current best evidence supports glass-ionomer-based materials (conventional, RMGI, high-viscosity) as the first-line, strongest-evidenced choice `[Certain]`; newer alkasite/bioactive-ionic-resin materials are mechanistically promising

## Coverage and overlap

- Second-pass audit additions judged examinable were folded into the canonical answer with author-year citations; the audit narrative stays here.
- References were rebuilt as a numbered Vancouver list in order of first citation from the details already present; nothing was added that the pre-merge answer or the topic audit note did not state.

## Revision history

| Date | Answer version / commit | Change | Audit action |
|---|---|---|---|
| 2026-12-14 | mds-answer-bank branch canonical-single-answer | Study/Exam (or Explanation/Exam core) layers merged into one canonical answer; legacy sections removed from the student page and recorded here | Locators not rechecked (editorial merge, no re-sourcing) |

## Final audit checklist

- [ ] Every factual author-year citation is supported by a verified source.
- [ ] Every numerical value has a traceable source.
- [ ] Chapter authors, edition, year and bibliographic details are verified or explicitly marked unknown.
- [ ] Disagreements between sources are represented accurately.
- [ ] Any [RECALL] or interpretive claim is not disguised as a sourced fact.
- [x] The student-facing answer contains no retrieval report, source locator ledger or generation diagnostics.
- [ ] The reference list matches the in-text author-year citations.

Canonical answer length after merge: 1629 words (including references).

## Merge notes (canonical merge, 14 Dec 2026)

Merged into one answer; diagram text identical to pre-canonical. Library entries that held source-locator text replaced with full entries; internal notes ('abstract only', 'read in full', 'cited by PDF page', 'chapter title not verified') removed from reference entries - journal items read as abstracts remain PENDING full-text check.

No [RECALL] claims. McCabe 2011, Davidson 1998 and Skrtic 2003 now cited through Loya et al 2023 (the original said 'cited in Loya'), so they no longer appear as numbered references. pH/temperature-responsive hydrogel point moved from high-yield into GIC item 1. Kept but uncited: 2020 review calling the GIC family bioactive; giomer/S-PRG paragraph; CPP-ACP-GIC paragraph; 'why caries control' sentence. FLAG: Khan 2025 reference prints article 12:45229 in the library but pages 288-299 in the pre-merge file.
