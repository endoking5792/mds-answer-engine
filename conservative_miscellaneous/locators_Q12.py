# Locators for Q12 "Tribology." (10m). All keys prefixed q12_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Craig's Restorative Dental Materials 14th ed (Sakaguchi, Ferracane, Powers eds; 2019). Offset 11 confirmed at PDF 56 (printed 45), PDF 57 (46), PDF 89 (78).
 'q12_cr': (B+'Craigs_Restorative_Dental_Materials.md', 11, 'Pfeifer and Sakaguchi, 2019 (Ch.4)'),
 'q12_cr5': (B+'Craigs_Restorative_Dental_Materials.md', 11, 'Braga et al., 2019 (Ch.5; contributors list Braga, Pfeifer, Sakaguchi)'),
 # Phillips' 12th ed Ch.11. Offset 16 confirmed at PDF 252 (printed 236) and PDF 253 (237).
 'q12_ph': (B+'Phillips_Science_of_Dental_Materials.md', 16, 'Antonson and Anusavice, Phillips 12th ed. (Ch.11; year not printed in extract)'),
 # van Noort 4th ed (2013). Offset 15 confirmed at PDF 102 (87) and PDF 103 (88).
 'q12_vn': (B+'Introduction_to_Dental_Materials_4th.md', 15, 'van Noort, 2013'),
 # McCabe and Walls 9th ed (2008). Offset 9 confirmed at PDF 21 (12), PDF 22 (13), PDF 221 (212).
 'q12_mw': (B+'Applied_Dental_Materials_McCabe_Walls_9th.md', 9, 'McCabe and Walls, 2008'),
 # Summitt's 4th ed (Hilton, Ferracane, Broome eds; 2013): no printed page numbers, offset None.
 'q12_su': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Rose et al., 2013 (pdf 97-159 chapter Patient Evaluation)'),
 'q12_suc': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Hilton and Broome, 2013'),
 'q12_rud': (B+'Advanced_Dental_Metallic_Materials.md', None, 'Rudolf et al., 2024'),
 # Gillam (ed) Dentine Hypersensitivity (Springer 2024) Ch.4 Olley and Bartlett. Offset 19 confirmed at PDF 69 (printed 50) and PDF 70 (51).
 'q12_dh': (B+'Dentine_Hypersensitivity.md', 19, 'Olley and Bartlett, 2024'),
}
L = {
 'q12_cr_def': ('q12_cr', 'Wear is a loss of material resulting from removal and relocation of materials through the contact of two or more materials'),
 'q12_cr_fric': ('q12_cr', 'The frictional force, which resists motion, is pro- portional to the normal force and the coefficient of friction'),
 'q12_cr_sal': ('q12_cr', 'The presence of a lubricating film, such as saliva, separates surfaces during relative motion and reduces frictional forces and wear'),
 'q12_cr_four': ('q12_cr', 'adhesive wear; (2) corrosive wear; (3) surface fatigue wear; and (4) abrasive wear'),
 'q12_cr_adh': ('q12_cr', 'Adhesive wear is characterized by the formation and disruption of microjunctions'),
 'q12_cr_abr': ('q12_cr', 'Abrasive wear involves a harder material cutting or plowing into a softer material'),
 'q12_cr_corr': ('q12_cr', 'Corrosive wear is secondary to physical removal of a protective layer'),
 'q12_cr_fat': ('q12_cr', 'Particles break off under cyclic loading and sliding'),
 'q12_cr_met': ('q12_cr', 'metals are susceptible to adhesive, corrosive, and three-body wear, whereas polymers are susceptible to abrasive and fatigue wear'),
 'q12_cr_bio': ('q12_cr', 'wear can produce particles that can elicit an inflammatory response'),
 'q12_cr_ctrl': ('q12_cr', 'under controlled conditions during finishing and polishing, controlled wear can be very useful'),
 'q12_cr_two': ('q12_cr5', 'Two-body abrasion tests include the restorative material and an enamel or simulated enamel antagonist'),
 'q12_cr_three': ('q12_cr5', 'adds an additional substance such as toothpaste or prophylaxis paste that intervenes between the restorative material and enamel'),
 'q12_cr_ratio': ('q12_cr5', 'a 1:1 ratio between wear observed clinically and that measured in the laboratory seldom exists'),
 'q12_cr_enamel': ('q12_cr5', 'Enamel is about 5 to 20 times more abrasion resistant than dentin'),
 'q12_cr_cem': ('q12_cr5', 'cementum is the least resistant to abrasion'),
 'q12_ph_two': ('q12_ph', 'abrasive particles are firmly bonded to the surface of the abrasive instrument and no other abrasive particles are used'),
 'q12_ph_three': ('q12_ph', 'abrasive particles are free to translate and rotate between two surfaces'),
 'q12_ph_ero': ('q12_ph', 'Erosive wear is caused by hard particles impacting a substrate surface'),
 'q12_vn_att': ('q12_vn', 'direct tooth-to-tooth contact, in what most dentists would call attrition'),
 'q12_vn_three': ('q12_vn', 'occurs in the mouth during mastication, with food acting as the abrasive agent'),
 'q12_vn_fat': ('q12_vn', 'The repeated loading of teeth produces cyclic stresses that can lead in time to the growth of fatigue cracks'),
 'q12_vn_corr': ('q12_vn', 'Chemical attack on composites can occur as hydrolytic breakdown of the resin'),
 'q12_vn_main': ('q12_vn', 'the main wear mechanisms are two-body abrasion and fatigue, whereas three-body abrasion dominates in non-contact areas'),
 'q12_vn_none': ('q12_vn', 'none has been found to predict, with any measure of certainty, the in vivo rate of wear of the posterior composites'),
 'q12_vn_attrs': ('q12_vn', 'a high filler loading, a smooth surface finish, a hydrolyti- cally stable resin'),
 'q12_mw_fat': ('q12_mw', 'is termed fatigue wear'),
 'q12_mw_abr': ('q12_mw', 'Wear caused by indenting and scratching of the surface by abrasive toothpastes or food is termed abrasive wear'),
 'q12_mw_chem': ('q12_mw', 'water absorption may cause structural changes within a material which accelerate the rate of degradation by abrasive wear or fatigue'),
 'q12_mw_lab': ('q12_mw', 'often produce unconvincing or even misleading results'),
 'q12_mw_comb': ('q12_mw', 'most wear processes occur by a combination of two or more mechanisms'),
 'q12_mw_ero': ('q12_mw', 'The term erosion has been used in dentistry to imply the loss of material through a chemical effect such as acid attack'),
 'q12_su_pred': ('q12_su', 'the best predictor of wear is the relative clinical performance of the various materials'),
 'q12_su_amal': ('q12_su', 'The amalgam causes less wear to the opposing dentition than does enamel'),
 'q12_su_gold': ('q12_su', 'Polished cast gold is more wear resistant than enamel or amalgam and generates minimal wear of opposing tooth structure'),
 'q12_su_cer': ('q12_su', 'Ceramic restorations have demonstrated a consistent ability to severely abrade the enamel of the opposing dentition'),
 'q12_su_low': ('q12_su', 'just as many have contradicted it'),
 'q12_su_guid': ('q12_su', 'Ensure anterior guidance, which disoccludes posterior teeth in excursive movements'),
 'q12_su_gold2': ('q12_su', 'Use gold alloys in functional bruxing areas'),
 'q12_su_comp': ('q12_suc', 'less heavily filled composites (less than 60% filled by volume) to exhibit unacceptable wear'),
 'q12_su_three': ('q12_su', 'leading to three-body wear and generalized loss of material'),
 'q12_dh_trib': ('q12_dh', 'through dental tribology terminology as two body, three body, and chemico-physical wear, respectively'),
 'q12_rud_comp': ('q12_rud', 'Tribological compatibility of materials is the ability of materials that are in contact with each other not to be prone to welding'),
}
