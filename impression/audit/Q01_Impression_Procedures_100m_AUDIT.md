# Internal answer audit — Q1. "Impression procedures in restoration dentistry."

**Student-facing answer:** `mds-answer-bank/docs/Dental Materials/Impression Materials/Q01_Impression_Procedures_100m.md`

**Last updated:** 2026-12-21
**Audit owner:** Niranjan (canonical merge by Claude Code)

> Internal working record only. Do not publish this file to the student-facing Answer Bank.

## Retrieval record

Moved verbatim from the pre-merge published answer (`pre-canonical` before the canonical merge). Copies of the pre-merge answers are also kept in this topic folder and in git history.

### RETRIEVAL REPORT
Queries run against this session's already-extracted/converted textbook library (vault chapterwise Markdown):
1. "impression" across Conservative Dentistry chapterwise folders → hit: Sikri's *Indirect Restorations in Dental Practice*, Ch.10 "Impression Making" (dedicated chapter, read in full) [SRC].
2. "impression materials and techniques" → hit: Ricketts, in *Advanced Operative Dentistry*, Ch.13 "Impression materials and techniques" (dedicated chapter, read in full) [SRC].
3. "impression" across Module 3 (Dental Materials) already-built study material → hit: `SubModule_8.3_Impression_Materials.md`, itself built from Philips' Ch.8, Craig's 14th ed., McCabe's, Powers & Wataha's, Bhat's, and Michigan Craig's (read in full) [SRC].
4. Sturdevant's and Marzouk's and Pickard's Manual chapterwise folders were grepped for "impression" (titles listed in file search) but returned no dedicated impression-procedure chapter — content there is confined to brief bonding/isolation mentions, not retrieved as primary source for this answer.
Project retrieval was fully usable; no live literature search was required for this question (no comparative/numerical-threshold/contested claim requiring 2020+ evidence beyond what the textbooks already state).

---

### CRITICAL EVIDENCE SYNTHESIS (original wording; folded into the answer)
**Claim 1 — the two-phase, two-stage putty-wash technique is intrinsically more distortion-prone than the single-stage technique.** Textbook position: both Sikri (2017) and Ricketts (2011) independently state that the two-stage approach risks a smaller, distorted die via hydrostatic recoil of the reseated primary impression, and both recommend the single-stage technique with a rigid tray as the more reliable default. [Certain] — this is internally consistent, mechanistically explained (compression of the primary impression on reseating + plastic/elastic rebound on removal), and corroborated independently by two different textbook lineages (an Indian clinical text and a UK-authored advanced-operative text) rather than one source's isolated opinion. EVIDENCE: the mechanism is a straightforward physical consequence of reseating an already-accurate negative mould over a space-filling wash with nowhere to escape. INTERPRETATION: clinicians should default to single-stage putty-wash (or true monophase polyether) whenever feasible. LIMITATION: neither source cites a quantified clinical trial comparing marginal-fit outcomes of single- vs. two-stage technique in this chapter — the claim rests on a well-reasoned mechanical argument, not a cited RCT, so the *direction* of the effect is well-supported but its *magnitude* in actual crown-margin discrepancy (in micrometres) is not given here. [Likely, not Certain, on magnitude specifically.]

**Claim 2 — latex gloves inhibit the set of addition-silicone (polyvinylsiloxane) impression material, but not other elastomers.** Both sources agree this is a real, specific phenomenon: sulfur compounds from latex vulcanisation migrate onto the material and poison the platinum catalyst specifically used in addition-silicone cross-linking (Sikri, 2017; Ricketts, 2011; and independently corroborated in the Module 3 Dental Materials study material from Craig's 14th ed.). EVIDENCE: three independently-authored sources converge on the identical catalyst-poisoning mechanism. INTERPRETATION: vinyl or nitrile gloves (or thorough detergent-washed latex gloves) should be used specifically when handling addition silicone, both for mixing and for touching the prepared tooth before the wash is syringed. LIMITATION: this is presented as settled mechanistic fact across all sources consulted, with no contested evidence found — a case where the textbook and the supplementary source genuinely agree, so no further hedging is warranted here (per the "do not manufacture controversy" rule).

**Claim 3 — contact-angle (hydrophobicity) values for polyether vs. addition silicone differ numerically between the two sources consulted.** Ricketts (2011) gives polyether a contact angle of 49° vs. addition silicone's 98°; the Module 3 study material (citing Powers & Wataha, 10th ed.) instead describes plain addition silicone's contact angle as ~90° falling to 20-40° once modern surfactants are added. **This is flagged explicitly as a genuine point of numeric divergence rather than smoothed into one figure** — the two sources are measuring materials from different eras/formulations (Ricketts' figure may reflect an unmodified product; Powers & Wataha's range reflects deliberately surfactant-modified "hydrophilic" addition silicones now dominant in practice), and the underlying qualitative point (addition silicone is markedly more hydrophobic than polyether in its base form, and both have been chemically modified to narrow this gap) is itself undisputed across all sources. [Likely] on the qualitative ranking; [Guessing] on reconciling the exact degree values without the original studies each source drew from.

---

### SOURCE LIST
**[SRC]**
- Sikri V. *Indirect Restorations in Dental Practice*, 2nd ed. New Delhi: CBS Publishers; 2017. Ch.10 "Impression Making" — file: Indirect_Restorations_Sikri_Chapterwise/19_10_Impression_Making.md.
- Ricketts D. "Impression materials and techniques." In: *Advanced Operative Dentistry: A Practical Approach*. Edinburgh: Elsevier; 2011. Ch.13 — file: Advanced_Operative_Dentistry_Chapterwise/17_Chapter_13_Impression_materials_and_techniques.md.
- Anusavice KJ, Shen C, Rawls HR, eds. *Philips' Science of Dental Materials*, 13th ed. St Louis: Elsevier; 2013 (via Module 3 study material, SubModule 8.3).
- Craig RG, Powers JM, Sakaguchi RL, eds. *Craig's Restorative Dental Materials*, 14th ed. St Louis: Mosby Elsevier (via Module 3 study material).

**[RECALL]** None used for substantive claims in this answer; all content traced to the sources above.


## Source locator ledger

<!--LOC: -->

<!--CHECK--><!--/CHECK-->

<!--LEDGER START-->
<!--LEDGER END-->

Not generated: this answer predates `build_audit.py` locator files. Locator phrases, where they existed, are in the source sections above.

## Evidence and uncertainty notes

Uncertainty tags removed from the student page during the merge:

- **Claim 1 — the two-phase, two-stage putty-wash technique is intrinsically more distortion-prone than the single-stage technique.** Textbook position: both Sikri (2017) and Ricketts (2011) independently state that the two-stage approach risks a smaller, distorted die via hydrostatic recoil of the reseated primary impression, and both recommend the single-stage technique with a rigid tray as the mo
- **Claim 3 — contact-angle (hydrophobicity) values for polyether vs. addition silicone differ numerically between the two sources consulted.** Ricketts (2011) gives polyether a contact angle of 49° vs. addition silicone's 98°; the Module 3 study material (citing Powers & Wataha, 10th ed.) instead describes plain addition silicone's contact angle as ~90° falling to 20-40° once modern surfactants are

## Coverage and overlap

- Second-pass audit additions judged examinable were folded into the canonical answer with author-year citations; the audit narrative stays here.
- References were rebuilt as a numbered Vancouver list in order of first citation from the details already present; nothing was added that the pre-merge answer or the topic audit note did not state.

## Revision history

| Date | Answer version / commit | Change | Audit action |
|---|---|---|---|
| 2026-12-21 | mds-answer-bank branch canonical-single-answer | Study/Exam (or Explanation/Exam core) layers merged into one canonical answer; legacy sections removed from the student page and recorded here | Locators not rechecked (editorial merge, no re-sourcing) |

## Final audit checklist

- [ ] Every factual author-year citation is supported by a verified source.
- [ ] Every numerical value has a traceable source.
- [ ] Chapter authors, edition, year and bibliographic details are verified or explicitly marked unknown.
- [ ] Disagreements between sources are represented accurately.
- [ ] Any [RECALL] or interpretive claim is not disguised as a sourced fact.
- [x] The student-facing answer contains no retrieval report, source locator ledger or generation diagnostics.
- [ ] The reference list matches the in-text author-year citations.

Canonical answer length after merge: 2907 words (including references).

## Merge notes (canonical merge, 21 Dec 2026)

Merged into one answer; diagram text identical to pre-canonical. Bank standard entries applied (Anusavice et al 2013 = Phillips' 12th; van Noort and Barbour 2013; Sakaguchi et al 2019; Marzouk et al 1985; Sikri 2017). Internal notes ('PubMed abstract read', locator text) removed from reference entries.

Original printed 'Phillips 13th 2013'; the 2013 edition is the 12th (bank standard). Q01 states both 'ideally >=0.5 mm supragingival' (exam layer, uncited) and Ricketts' 'subgingival <=0.5 mm from the free gingival margin' - FLAG.
