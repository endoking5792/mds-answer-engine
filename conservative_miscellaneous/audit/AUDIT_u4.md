# Second-reader audit U4 - Q06 to Q10, 2026-11-22

Internal record; not for the Answer Bank. Files touched: Q06-Q10 canonical, Q06-Q10 sidecars, locators_U4.py (new, keys u4_), this file. locators_Q06.py unchanged.

## Checks done
- build_audit after: Q06 LOC 68 / 989 words; Q07 63 / 982; Q08 30 / 396; Q09 36 / 399; Q10 31 / 397; all missing 0, quotes not found 0, surnames none; remaining unlocated numbers are only the "25m" label and the Q09/Q10 "10m" label. `python3 locators.py` whole topic: missing 0.
- Opened chapter text for about 100 claims across the five answers (Q06 about 40: RDT bands, 0.5 mm liner, pH 9-14, 0.5-1 mm Ca(OH)2, 1-2 mm base, 2 mm total, Marzouk pH 3-4, 1.5 mm, 1 mm, 70%, Summitt 75%, 0.5 mm liner under amalgam; Q07 about 25: ferrule 1.0 and 1.5-2.0 mm, 4 mm, two-thirds, 2 and 1.5 mm cuts, slot 2-4 mm, pin 4 mm, 72%/15 years, amalgapin 1.5-2.0 mm; Q08 about 15; Q09 about 15; Q10 about 20: 30 days, 0.75 mm, 2 mm, twice as likely).
- Textbook of Conservative and Restorative Dentistry (Sikri 2020) opens as UTF-8 with control characters (mislabelled binary); read through python/strings and cited with offset 19 (confirmed at nine pages).
- Bibliographic check against the books' own front matter: Ritter, Boushell, Walter (copyright 2019 Elsevier Inc.; South Asia adaptation by RELX India 2018, adaptation editor Gopikrishna); Summitt 4e Quintessence 2013, chapter authors confirmed from the contents page; Pickard's Guide 10e OUP 2015; Craig and Powers 11e Mosby 2002 (copyright line); Bonsor and Pearson Elsevier 2013; Goldstein 3e Wiley 2018; Alani and Patel Springer 2025; Marzouk (Ishiyaku EuroAmerica, no year printed); Phillips 12e (Elsevier named in acknowledgments, no year printed). No places of publication appear in the references.

## Corrections made
1. Q06 composite item omitted Ritter's own advice (p147) of a thin RMGI liner in any composite preparation deeper than minimal; conflict with p145 now stated.
2. Q06 unsourced limitation cells removed ("technique sensitive", "declining use" for polycarboxylate); Summitt says ZOE and zinc phosphate use has diminished. Zinc phosphate "destruction below 1.5 mm" reworded to Marzouk's "effective depth less than 1.5 mm".
3. Q06 conflict table cell "Replaced by RMGI" (Ritter) was an overstatement (light-cured RMGI "now recommended"); table rebuilt from Ritter v Singh v Sikri.
4. Q06 conclusion flagged as reasoning, not a book statement.
5. Q07 pin channel start 0.5 mm: Summitt gives 0.5 mm minimum, 1.0 mm preferable (coronal to CEJ); reworded.
6. Q08 unsourced diagnosis bullet removed; Q09 ZOE strength figure and unsourced technique step removed; Q10 "short, sharp" removed, glass-ionomer bullet restricted to luting cement.
7. Citations: Sturdevant chapters 6 and 14 list several or ambiguous contributors, so the reference now reads under the book's authors with a note; Phillips and Marzouk years stay "not printed".

## Additions (u4_ locators)
Q06: Sikri liner 0.1 mm, 2.0-2.5 mm remaining dentin, two coats of varnish 85-90% wetting, varnish not an insulator; Singh RDT-based scheme (varnish only at 2 mm or more; zinc phosphate or GIC 0.5-0.75 mm; Ca(OH)2 plus GIC at 0.5 mm or less). Q07: Sikri pin indications, disadvantages, pin-retained core plus veneer crown. Q08: Sikri cause classification; Torres size classes and the large-diastema rule. Q09: Sikri interim rationale and calcium hydroxide interim, Mount GIC three weeks, Garg ZOE types. Q10: Sikri preparation causes, Hilton and Broome glass-ionomer liner.
Word cuts to stay in range: Q06 Marzouk list of six materials, several duplicate clauses, Banerjee Ca(OH)2 sentence; Q08 "large spaces too wide" sentence and examine/radiograph bullet; Q09 EBA row (merged), Mount detail, complex amalgam sentence; Q10 minor wording.

## Conflicts shown side by side
Liner thickness (Ritter 0.5 mm; Sikri 0.1 mm); shallow cavity protection (Ritter varnish or sealer; Singh varnish only; Sikri none needed at 2.0-2.5 mm); moderate depth base (Ritter RMGI; Singh zinc phosphate or GIC); Ca(OH)2 mechanism (Ritter v Summitt); pins (Banerjee and Watson v Summitt v Sikri); ZOE type numbering (Phillips and Garg I-IV; Sikri I-II); ZOE Type III duration (Phillips few weeks at most; Garg few days to few weeks).

## Slips (sidecar only)
- Ritter ch.6: p145 (no liner for bonded restorations unless very close) v p147 (thin RMGI liner in any composite preparation deeper than minimal).
- Sikri p244 says varnish "does not act as an insulator" while p243 lists it among protection layers; Marzouk agrees on the insulation point.
- Summitt describes ZOE and zinc phosphate as having diminished use; the Q06 draft had applied this to polycarboxylate.

## Open points
- Sturdevant ch.6 and ch.14 chapter authors cannot be resolved from the OCR contributors list: cited under book authors; verify against the printed book.
- Phillips 12e and Marzouk publication years are not printed in the extracts (n.d.); Sikri is cited 2020 from "First eBook Edition: 2020".
- Hammond et al. and Alani and Patel chapter authors taken from drafter's reading of chapter opening pages; not re-opened here.
- Summitt pages have no printed numbers in the extract: PDF pages only.
- Not read in depth: Advanced Operative Dentistry (diastema only in passing, p65), Pickard's Manual 9e (no diastema, one or two liner mentions), Mount (only the GIC passage used).
