# Second-reader audit U1 - Q01 Stress analysis of dental restorative material (50m), 2026-12-06

Internal record. Files touched: canonical Q01, Q01 sidecar, locators_Q01.py (source labels and Summitt re-pointing), locators_U1.py (new, keys u1_), this file.

## Checks done
- build_audit before: LOC 146, missing 0, 1907 words. After: LOC 158, missing 0, quotes not found 0, 1989 words (range 1700-2000), surnames none, numbers without locator none.
- Opened the text for about 40 high-risk claims: bite force 200-3500 N and 400-800 N (Craig 11e), 400-890 N, 756 N, 3.9 mm2, 193 MPa (Phillips; the 756 N figure is a worked "if one assumes" example, average maximum sustainable force); Poisson 0.3; dentin 297 MPa (Craig 14e Table 5.1) versus 266 MPa and tensile 40 MPa (Summitt); compressive length twice diameter; diametral validity; shear "not pure shear"; fatigue 300,000 cycles per year; Brinell, Knoop, Vickers 136 degrees, Rockwell; bond-strength figures (macroshear 10-50 MPa and 55%, chisel 178 versus 69 MPa, macrotensile 10 MPa and 35%, microtensile 30-50 MPa and under 20%, microshear 20 MPa and 50%); Weibull m 5-15 and above 20; fracture toughness definitions; photoelastic principle and fringe interpretation; FEA six-item list; Dicor crown 73 MPa; Summitt MOD threefold, 60%, one third; Marzouk isthmus; Torres wedge and mechanical height; Perdigao/Pegoretti post FEA; Soares post length; Kaidonis FEA sentence. All matched except the points below.
- Absence claims confirmed by grep over the whole folder (including Craig 14e, Craig 11e, Phillips, Powers and Wataha, Bhat, van Noort, Anusavice via Phillips, McCabe, Sturdevant, Summitt, Sikri, Mount and all chapterwise folders): "moire" has no stress-analysis hit; "thermography" appears only in caries detection (Sikri, Sturdevant); "brittle lacquer" and "Stresscoat" do not occur; "brittle coating" occurs once each in Craig 14e Ch.5 (printed p.86) and Craig 11e Ch.4 (p.110), only in a list of techniques with no description; holography likewise only in that list (Goldstein hits are not stress analysis). The answer's single brittle-coating sentence is labelled reasoning and stays so.

## Corrections
1. Chapter authors: Craig 11e Ch.4 is by David H. Kohn (Contents page), not "Craig and Powers"; Phillips 12e Ch.4 and Ch.18 are listed under Anusavice alone in the contributors list; Summitt chapters split by their Contents-page bylines (Fruits, Khajotia and Nicholson for dentin values and MOD/endodontic access data; Hilton and Broome for bonded restorations; Fasbinder, Neiva and Robbins for polymerization-shrinkage flexure; Broome and Robbins for FEA, in vitro and screw-post statements); Mount FEA sentence is in Ch.1 by Kaidonis, Townsend, McIntyre, Richards and Hume, not the editors; van Noort is the author with contributions by Barbour.
2. Bibliography: "2013" removed for Phillips 12e (year not printed in the extract; cited as 12th ed.); Marzouk cited n.d.; publisher forms taken from the title/copyright pages (Quintessence, Wiley, Springer).
3. Photoelastic beam example now includes the tension region (the book says compression below the loading point and above the supports, tension in the centre of the lower portion).
4. FEA "steps": the book gives six items of information needed, not a procedure; the answer now says the order is the drafter's arrangement.
5. Diametral row: "simple and reproducible" is van Noort, not Craig 14e; now attributed.
6. 756 N / 193 MPa: Phillips presents it as an "if one assumes" example using the average maximum sustainable bite force; wording corrected.
7. Uncited sentences fixed: opening definition, adhesive restoration sentences; the classification grouping is flagged as the answer's own.

## Additions (u1_ locators)
Fracture toughness K = Y sigma root a and Kc (Craig 14e); polymerization stress tests with the tensilometer (Craig 14e); photoelastic optical path and the fringe-order formula (Craig 11e); the books' own list of stress analysis techniques including three-dimensional photoelasticity; conflict rows for molar bite force and the fracture toughness definition. To stay in range: removed the redundant "restoration is safe" sentence, the premature-contact sentence and the ceramic-crown paragraph.

## Conflicts shown side by side
Dentin compressive strength 297 (Craig 14e) versus 266 MPa (Summitt); molar bite force 400-800 N (Craig 11e) versus 400-890 N (Phillips); fracture toughness as Kc (Craig 14e and 11e) versus energy to propagate critical flaws (Phillips); diametral popularity (van Noort) versus flexure realism (Bhat).

## Book slips noted, not repeated in the answer
Bhat says the finite element method is used for photoelastic analysis and describes Charpy as "clamped at its ends" (Charpy specimens are supported, not clamped; reasoning from general knowledge, not a book statement). Craig 11e Ch.4 stress-analysis paragraph says only brief summaries of two-dimensional photoelasticity and FEA are given.

## Open points
- Phillips 12e year and Marzouk year not printed in the extract: verify against the printed books. Summitt printed page numbers not confirmed (PDF page cited). Mount printed offset not set.
- Not used: Craig 14e Ch.2 FEA remark on DEJ scallops, Advanced Operative Dentistry abfraction FEA hypothesis (chapter author not traced), Craig 14e Ch.5 Fig 5.4 photoelastic flexural figure; word range.
- Sturdevant, Sikri, Goldstein, Composite Veneers, Hybridization, 3D Printing: FEA and photoelastic hits are reference-list entries only.
