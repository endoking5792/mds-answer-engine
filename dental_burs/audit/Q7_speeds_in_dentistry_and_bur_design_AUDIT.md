# Internal answer audit — "Discuss speeds in dentistry. Explain Bur Design in detail."

**Student-facing answer:** `mds-answer-bank/docs/Conservative Dentistry/Dental Burs/Q7_speeds_in_dentistry_and_bur_design.md`

**Last updated:** 2026-12-13
**Audit owner:** Niranjan (canonical merge by Claude Code)

> Internal working record only. Do not publish this file to the student-facing Answer Bank.

## Retrieval record

Moved verbatim from the pre-merge published answer (`pre-canonical` before the canonical merge). Copies of the pre-merge answers are also kept in this topic folder and in git history.

### Retrieval Report — AUDITED 2026-10-16
Originally built lean-mode with one WebSearch for speed-classification schemes (which surfaced commercial/clinical-guide material attributed loosely to "Vimal Sikri" and "Marzouk"). **This audit extracted and read the actual standing textbooks directly** — Marzouk's *Operative Dentistry* (OCR full text), Sturdevant's *Art and Science of Operative Dentistry* Ch.7 (freshly extracted pp.196-205/PDF pp.204-223), Summitt's *Fundamentals of Operative Dentistry* Ch.7 (freshly extracted, PDF pp.368-371), and Pickard's Manual of Operative Dentistry 9th ed. §5.8 (freshly extracted, printed pp.65-69/PDF pp.75-79). This substantially upgrades the answer: the "multiple competing schemes" point is now [SRC]-confirmed directly from FOUR named textbooks (not two inferred from a commercial summary), with real additional quantified heat/vibration data, and the bur-design section carries the same rake-angle-geometry correction made throughout this topic.

### CRITICAL EVIDENCE SYNTHESIS (original wording; folded into the answer)
Pre-audit, this answer's "no universal rpm standard" point rested on a single WebSearch summary loosely naming two textbook schemes. **The audit substantially strengthens this synthesis by directly sourcing FOUR independent named-textbook speed classifications** (Marzouk's 5-tier, Sturdevant's 3-tier, Summitt's handpiece-based figures, Pickard's handpiece-sub-type figures), confirming the contested-classification point is real and well-corroborated, not a single commercial source's framing. **A further, genuinely important nuance surfaced only by reading the primary sources directly**: Marzouk's heat-generation data shows the relationship between rpm and pulpal heat risk is **not monotonic** — the stated danger zone (3,000–30,000 rpm) is a *mid-range*, not "the higher the rpm the worse the heat," which would be the naive assumption from a cursory classification-only answer. **What this supports:** the broad qualitative ordering (low→intermediate→ultra-high, with clinical task matched to tier) and the "always name your scheme" discipline are now robustly source-backed. **What it does not support:** treating Marzouk's heat-rpm finding as necessarily generalizable to all handpiece/bur combinations without further qualification — it is presented in Marzouk's text as a general clinical guideline, not as a controlled comparative trial result, and this project's source set does not include the original study behind that specific figure. [SRC]

### SOURCE LIST
- [SRC] Marzouk MM, *Operative Dentistry: Modern Theory and Practice* — 5-tier speed classification (p.73 [PDF p.77]), deleterious-speed/heat data (p.56 [PDF p.109]), vibration-vs-rpm data (p.74 [PDF p.78]), rake-angle definition/sign convention and material-specific constraints (p.71-73 [PDF p.75-77]).
- [SRC] Sturdevant's Art and Science of Operative Dentistry, 2nd South Asian ed., Ch.7 — 3-tier speed classification (printed p.188 [PDF p.206]), clinical correlation by speed tier (p.206), Peyton 1955 heat citation and cutting-effectiveness/efficiency distinction (p.201 [PDF p.219]), three-angle bur-design framework (p.197-198 [PDF p.215-216]), diamond grading/brittle-ductile fracture mechanism (p.198-202 [PDF p.216-220]).
- [SRC] Summitt's Fundamentals of Operative Dentistry, Ch.7 — handpiece speed figures and free-running-vs-cutting-speed distinction, shank-handpiece matching, tungsten carbide/engine history, 5 basic head shapes, ANSI/ADA US/ISO numbering, cross-cut correction, rake-angle majority-case and clinical consequence (PDF pp.368-371).
- [SRC] Pickard's Manual of Operative Dentistry, 9th ed., §5.8 — handpiece-sub-type rpm figures with colour-coded bands, hard-vs-soft substrate speed/pressure/torque correlation (p.66, p.69 [PDF p.76, p.79]).


## Source locator ledger

<!--LOC: -->

<!--CHECK--><!--/CHECK-->

<!--LEDGER START-->
<!--LEDGER END-->

Not generated: this answer predates `build_audit.py` locator files. Locator phrases, where they existed, are in the source sections above.

## Evidence and uncertainty notes

Uncertainty tags removed from the student page during the merge:

- None tagged in the pre-merge answer.

## Coverage and overlap

- Second-pass audit additions judged examinable were folded into the canonical answer with author-year citations; the audit narrative stays here.
- References were rebuilt as a numbered Vancouver list in order of first citation from the details already present; nothing was added that the pre-merge answer or the topic audit note did not state.

## Revision history

| Date | Answer version / commit | Change | Audit action |
|---|---|---|---|
| 2026-12-13 | mds-answer-bank branch canonical-single-answer | Study/Exam (or Explanation/Exam core) layers merged into one canonical answer; legacy sections removed from the student page and recorded here | Locators not rechecked (editorial merge, no re-sourcing) |

## Final audit checklist

- [ ] Every factual author-year citation is supported by a verified source.
- [ ] Every numerical value has a traceable source.
- [ ] Chapter authors, edition, year and bibliographic details are verified or explicitly marked unknown.
- [ ] Disagreements between sources are represented accurately.
- [ ] Any [RECALL] or interpretive claim is not disguised as a sourced fact.
- [x] The student-facing answer contains no retrieval report, source locator ledger or generation diagnostics.
- [ ] The reference list matches the in-text author-year citations.

Canonical answer length after merge: 1320 words (including references).


## Merge notes (canonical merge, 13 Dec 2026)

Left out ([RECALL]): Zach and Cohen '5.5 °C pulpal rise'. Audit note cross-referencing Q1, Q2, Q5, Q6 left out (Q5 and Q6 sit under Dental Materials). Peyton cited as (Ritter et al, 2019, citing Peyton, 1955). Kept but uncited: clearance-angle definition. Layout A (Study/Exam Mode) merged into one answer; every diagram kept. Standard entries: Sturdevant's = (Ritter et al, 2019), Summitt's = (Hilton et al, 2013), Pickard's 9th = (Banerjee and Watson, 2011; year from the bank's entry, the file printed none), Marzouk = 1985.
