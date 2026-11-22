# Locators for P1 "Cuspal coverage restorations: indications, onlay/overlay and direct techniques" (10m, predicted). All keys prefixed p1_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Sturdevant's 2nd South Asia ed (2019): Ch.11 (rule, PDF 292), Ch.14 (complex amalgam, PDF 395-396), Ch.23 (cast metal, PDF 652). Offset 19 confirmed at PDF 292 (273), 396 (377), 397 (378), 652 (633). Contributors listed jointly: cited by editors (verify against printed book).
 'p1_st': (B+'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al., 2019'),
 # Summitt's 4th ed (Hilton, Ferracane, Broome eds; Quintessence 2013): no printed page numbers, offset None.
 'p1_su': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Rose et al., 2013 (chapter Patient Evaluation, pdf 97-159)'),
 'p1_suo': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Overton et al., 2013 (Amalgam Restorations)'),
 'p1_suf': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Fan et al., 2013 (Cast Gold Restorations, pdf 1030+)'),
 # Torres (ed) Modern Operative Dentistry (Springer 2020) Ch.6, Torres and Schwendicke. Offset 12 confirmed at PDF 212 (200), 213 (201), 214 (202).
 'p1_mo6': (B+'Modern_Operative_Dentistry.md', 12, 'Torres and Schwendicke, 2020'),
 # Same book Ch.18 Dentin Hypersensitivity and Cracked Teeth, Bresciani, Torres and Wiegand. Offset 6 confirmed at PDF 707 (701), 708 (702).
 'p1_mo18': (B+'Modern_Operative_Dentistry.md', 6, 'Bresciani et al., 2020'),
 # Marzouk, Simonton and Gross, Operative Dentistry: Modern Theory and Practice (Ishiyaku EuroAmerica; year not found in file). Ch.18. Offset -1 confirmed at PDF 324 (325), 325 (326), 326 (327).
 'p1_mz': (B+'Operative_Dentistry_Marzouk.md', -1, 'Marzouk et al. (year not printed in extract)'),
 # Singh, Essentials of Preclinical Conservative Dentistry (Wolters Kluwer India 2020), Ch.11. Offset 17 confirmed at PDF 129 (112), 130 (113).
 'p1_si': (B+'Essentials_of_Preclinical_Conservative_Dentistry_Harpreet_Singh.md', 17, 'Singh, 2020'),
 # Sikri, Indirect Restorations in Dental Practice 2nd ed (first eBook edition 2017). No printed page numbers visible: offset None.
 'p1_sk': (B+'Indirect_Restorations_Sikri.md', None, 'Sikri, 2017'),
 # Radford and Stevenson, Gold crowns, in Advanced Operative Dentistry (Elsevier 2011) Ch.8. Offset 4 confirmed at PDF 107 (103), 108 (104), 109 (105).
 'p1_ad': (B+'Advanced_Operative_Dentistry.md', 4, 'Radford and Stevenson, 2011'),
 # Alani and Patel, Adhesive Techniques in Restorative Dentistry (Springer 2025) Ch.6. Offset 23 confirmed at PDF 216 (193), 217 (194), 218 (195), 223 (200).
 'p1_al': (B+'Adhesive_Techniques_in_Restorative_Dentistry_Alani_Patel.md', 23, 'Alani and Patel, 2025'),
}
L = {
 'p1_st_rule': ('p1_st', 'no cusp reduction and coverage should be done; if the extension is one-half to two-thirds of the distance, consider cusp reduction and coverage'),
 'p1_st_endo': ('p1_st', 'Teeth that have lost an excessive amount of dentin support in the central area of the tooth secondary to endo- dontic procedures'),
 'p1_st_ind': ('p1_st', 'reduction of one or more of the cusps followed by coverage with amalgam may be indicated'),
 'p1_st_cuts': ('p1_st', 'The depth cuts should be a minimum of 2 mm for functional cusps and 1.5 mm for nonfunctional cusps'),
 'p1_st_72': ('p1_st', 'documented longevity of 72% after 15 years'),
 'p1_st_less': ('p1_st', 'does not protect the tooth from fracture as ef- fectively as a full-coverage indirect restoration'),
 'p1_st_frac': ('p1_st', 'significantly in- crease the fracture resistance of weakened teeth'),
 'p1_st_part': ('p1_st', 'covers and restores at least one but not all of the cusp tips of a posterior tooth'),
 'p1_st_onl': ('p1_st', 'The class II onlay is a cast metal restoration that involves the occlusal and proximal surfaces of a posterior tooth and caps all of the cusps'),
 'p1_su_third': ('p1_suf', 'When an inlay preparation exceeds one-third of the intercuspal (buccal cusp tip to lingual cusp tip) width, an onlay or another extracoronal restoration should be considered'),
 'p1_su_25': ('p1_suo', 'A good guideline for amalgam thickness in centric holding cusps (stamp or functional cusps) of molars and premolars is 2.5 mm'),
 'p1_su_cuts': ('p1_suf', 'Depth cuts of 1.5 to 2.0 mm are made for the centric (vertical holding) cusp(s), and cuts of 1.0 to 1.5 mm are made for the noncentric cusp(s)'),
 'p1_su_crack': ('p1_su', 'cuspal coverage and protection may also be accomplished with the use of an amalgam restoration'),
 'p1_su_bond': ('p1_su', 'bonded intracoronal restorations presently have not been considered to be adequate for long-term resolution of the problem'),
 'p1_su_overlay': ('p1_su', 'direct resin composite intracoronal or cuspal overlay restorations'),
 'p1_su_endo': ('p1_suf', 'endodontically treated teeth with intracoronal restorations were six times more likely to fail catastrophically than teeth restored with full-coverage restorations'),
 'p1_mo6_23': ('p1_mo6', 'If the extension is less than 2/3 of the distance, the cusp covering is not necessary'),
 'p1_mo6_adh': ('p1_mo6', 'If an adhesive material is used, however, this may allow increasing the fracture resistance even without cusp coverage'),
 'p1_mo18_nofail': ('p1_mo18', 'No failures were observed when compos- ite restorations were performed with cuspal coverage'),
 'p1_mz_mand': ('p1_mz', 'exceeds one-half the intercuspal dis- tance'),
 'p1_mz_third': ('p1_mz', 'if the lesion width is one-third to one-half the intercuspal distance'),
 'p1_si_mand': ('p1_si', 'If the extension is more than two-thirds of the distance, then cusp capping is considered mandatory'),
 'p1_si_half': ('p1_si', 'then cusp capping is considered'),
 'p1_sk_onlay': ('p1_sk', 'covers one or more cusps, but not all the cusps'),
 'p1_sk_full': ('p1_sk', 'In case all cusps are covered, the term ‘full crown’ is preferred'),
 'p1_sk_func': ('p1_sk', 'The consensus amongst the clinician is to restore to functional cusp(s) indirectly and non-functional cusp(s) directly'),
 'p1_ad_overlay': ('p1_ad', 'Many authorities consider that an overlay/onlay may be the most appropriate restoration for a tooth that has been root-treated'),
 'p1_al_use': ('p1_al', 'This technique can be used for both RCT teeth and vital teeth that are cracked and require cuspal protection for structural protection'),
 'p1_al_when': ('p1_al', 'the clinician may consider provision of a direct composite resin onlay cuspal coverage restoration to provide both coronal seal and mechan- ical protection'),
 'p1_al_supra': ('p1_al', 'The majority of the restoration margin is coronal and supragingivally placed rather than cervical'),
 'p1_al_prep': ('p1_al', 'The tooth is isolated then prepared across its full occlusal surface and a cir- cumferential finish line is made'),
 'p1_al_matrix': ('p1_al', 'A translucent and non-perforated impression tray is filled with a translucent sili- cone impression material'),
 'p1_al_load': ('p1_al', 'Once the tooth is sandblasted, etched, resin bond applied and light cured, both the tooth and the matrix can be pre-loaded with composite resin material'),
}
