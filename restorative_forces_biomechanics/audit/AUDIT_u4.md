# Second-reader audit U4 - P2 and P3, 2026-12-06

Internal record; not for the Answer Bank. Files touched: P2 and P3 canonical, P2 and P3 sidecars, locators_P2.py (labels, offsets, relinked keys), locators_U4.py (new, keys u4_), this file. Q01 and its files not read or edited (another agent).

## Checks done
- build_audit after: P2 LOC 36 / 397 words; P3 LOC 37 / 396 words; missing 0, quotes not found 0, surnames none, unlocated numbers none. `python3 locators.py`: checked 582, missing 0.
- Opened chapter text for about 60 claims (P2 about 30, P3 about 30): Kohn Ch.4 optics, fringe order, FEA inputs and limits; 100-N Fig 4.23; chisel 15 / 178 / 69 MPa; Phillips Fig 18-25 (0.5 mm, 73 MPa, internal surface under load, crack origin match); Denry FEA ceramic inlays; Marzouk fulcrum and tensile stress; Broome and Robbins equivocal posts and FEA assumptions; Overton FEA, Litonjua, Palamara; threefold and more than 60% (in vitro, against intact teeth); 11,000 teeth; 10-65 micrometres (excessively tight band); GIC base; wedge effect; cusp elongation; Hilton and Broome bonding statements; Sturdevant half / two-thirds rule and narrow isthmus; Marzouk one-fifth to one-fourth; Fan one-third; Kohn ZOE versus zinc phosphate.
- Front-matter checks: Craig 11e (Mosby, St. Louis, copyright 2002; Ch.4 author Kohn from Contents); Craig 14e (Elsevier, St. Louis, [2019]; chapter pages carry no authors, contributors list used); Phillips 12e (no year or imprint printed in the extract: omitted); Marzouk (no year: omitted); Summitt 4e (Quintessence, Hanover Park, 2013); Modern Operative Dentistry (Springer Nature Switzerland, Cham, 2020; Ch.1, 6, 15 authors from Contents); Alani and Patel (Springer Nature Switzerland, Cham, 2025); Mount 3rd ed (John Wiley & Sons, 2016; Ch.1 authors from Contents); Sturdevant 2nd South Asia ed (copyright 2019 Elsevier Inc.; RELX India adaptation copyright 2018).

## Corrections made
1. Craig 11e text re-attributed from "Craig and Powers" (editors) to Kohn (2002) in both answers; imprint now Mosby, St. Louis, 2002 (was "not printed").
2. Craig 14e figures attributed to chapter authors from the contributors list: 100-N (Ch.4, Pfeifer and Sakaguchi); chisel (Ch.5, Braga, Pfeifer and Sakaguchi); ceramic inlays (Ch.11, Denry). Flagged "verify against the printed book".
3. Phillips Ch.18 cited as Anusavice (sole contributor); no year written; reference states year and imprint not printed.
4. P2: "photoelastic analyses place the fulcrum" changed to Marzouk's "most mathematical, mechanical and photoelastic analyses"; section retitled two-dimensional photoelasticity (as the book); the sidecar claim that Craig 14e has one-line FEA mentions was wrong and removed; Dicor wording now follows the book (inner surface below the load point, crack origin matched by fractography).
5. P2 abfraction line no longer implies FEA proves abfraction: Mount (Kaidonis et al.) "does not of course confirm causation".
6. P3: threefold and 60% now carry "in vitro" and "against intact teeth"; 10-65 micrometres now carries the "excessively tight" band condition; Litonjua finding now stated with its toothpaste-brushing condition and set against Palamara (loading with lactic acid increased enamel dissolution); Marzouk's one-fifth to one-fourth restated as the amalgam isthmus rule; Sturdevant's third band (usually cover beyond two-thirds) added; "FEA predicted cervical stress fractures" removed (Overton: stress fractures or stress corrosion).
7. P3 conflict between Hilton and Broome (bonding cannot be relied on; 11,000 teeth) and Torres and Schwendicke (adhesive restoration compensates cusp elongation) now a side-by-side table without ranking; abfraction headed "contested".
8. P3 reasoning sentence confirmed labelled "Reasoning:" (stiffness limits deflection; bonding and coverage decide cusp support).
9. Headers set to `**Marks:** 10 · Predicted`; Bresciani reference dropped (no longer cited); P3 reference list reordered to first-citation order; Sturdevant reference rebuilt from the copyright page.
10. Marzouk printed-page offset 3 confirmed at PDF 140 (137) and 141 (138); both locators files updated.

## Additions (u4_ locators)
P2: Kohn light-path split and crossed plate, "retaining the actual properties"; Phillips crack-origin match; Denry FEA matched fractography; Mount "does not of course confirm". P3: in vitro qualifier, oblique crack from internal line angles, Mondelli and adhesive restoration, excessively tightens band, Palamara, toothpaste slurry, Ritter beyond two-thirds, Mount causation.

## Conflicts shown side by side
Bonded composite and cuspal flexure (Hilton and Broome v Torres and Schwendicke); abfraction (Alani and Patel, Overton including Litonjua v Palamara, Kaidonis et al.). Noted, not shown for length: Fruits more than 60% v Fan 50% and 78% stiffness loss (different studies, same direction).

## Slips (sidecar only)
- Craig 11e print: Ch.4 section "Two-Dimensional Photoelasticity" says photoelasticity can quantify stresses "throughout a three-dimensional structure"; the heading and procedure are for two-dimensional models.
- Craig 14e Ch.4 places Fig 4.23 (100-N FEA molar, caption crediting Magne 2007) beside colloid and wear text, apparently a layout slip.
- Mount Fig 1.21 caption attributes a cervical lesion to acid-accelerated brushing wear "more likely" than abfraction.

## Open points
- Craig 14e chapter authors (Ch.4, 5, 11) rest on the contributors list only; verify against the printed book.
- Phillips 12e year and publisher not printed in the extract; Marzouk year not printed.
- Sturdevant Ch.11 and Ch.13 contributors unresolved: cited as Ritter et al.; year 2019 (original copyright) kept in text for consistency with earlier answers, adaptation copyright 2018.
- Original papers behind all secondary figures not opened (no journal access).
- Not used: Bhat Science of Dental Materials PDF 61 (short photoelastic note), Phillips FEA fatigue prediction (PDF 482), Sikri Textbook of CRD abfraction FEA note (PDF 528), Advanced Operative Dentistry abfraction (PDF 51).
