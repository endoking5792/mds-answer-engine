# Second-reader locators (agent b), Q09 to Q17. All keys start with yb.
import os
_T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))
_o = lambda n: os.path.join(_T, 'Operative_and_Dental_Materials_Textbooks', n)
_g = lambda n: os.path.join(_T, 'Grossman_s_Endodontic_Practice_14th_ed_1_Chapterwise', n)
F_EXTRA = {
 'ybsin': (_o('Essentials_of_Preclinical_Conservative_Dentistry_Harpreet_Singh.md'), 17, 'Singh and Sroa, 2020'),
 'ybpic': (_o('Pickards_Guide_to_Minimally_Invasive_Operative_Dentistry.md'), 11, 'Banerjee and Watson, 2015'),
 'ybinc': (os.path.join(_T, 'Principles_and_practice_of_endodontic_2002_compressed_Chapterwise/22_Part_22_Management_of_Incompletely_Formed_Roots.md'), 15, 'Pitt Ford and Shabahang, 2002'),
 'ybg02': (_g('02_Chapter_2_Endodontic_Microbiology.md'), 25, 'Gopikrishna, 2021'),
 'ybg12': (_g('12_Chapter_12_Regenerative_Endodontics.md'), 25, 'Gopikrishna, 2021'),
 'ybg15': (_g('15_Chapter_15_Irrigants_and_Intracanal_Medicaments.md'), 25, 'Gopikrishna, 2021'),
 'ybs14': (os.path.join(_T, 'Treatment_of_Endodontic_Infections_Chapterwise/14_Chapter_14_Supplementary_disinfection_of_the_root_canal_syst.md'), None, 'Siqueira and Rôças, 2022, Ch.14'),
 'yblit': (os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit', '_lit_notes_second_b.md'), None, 'journal abstract notes (second reader)'),
}
L = {
 # OSHA, exposure and waste (Singh and Sroa)
 'yb_hbv': ('ybsin', 'without charge within 10 days of employment'),
 'yb_eng': ('ybsin', 'include use of rubber dam, suction and hard-walled containers'),
 'yb_eat': ('ybsin', 'Eating, drinking and handling contact lenses should be prohibited'),
 'yb_was': ('ybsin', 'for washing skin or eyes immediately on contact with blood'),
 'yb_ppe': ('ybsin', 'Provide the attending staff with necessary PPE'),
 'yb_lau': ('ybsin', 'must be provided at no cost to the attending staff'),
 'yb_sch': ('ybsin', 'A written schedule for cleaning'),
 'yb_lab': ('ybsin', 'label must be used to indicate contaminated parts'),
 'yb_src': ('ybsin', 'must be tested for hepatitis B, hepatitis C and HIV'),
 'yb_rep': ('ybsin', 'The incident should be reported to the imme'),
 'yb_hou': ('ybsin', 'as soon as possible after the incident and ideally within an hour'),
 'yb_col': ('ybsin', 'Red bag: Infectious plastic waste'),
 'yb_10s': ('ybsin', 'lather hands for at least 10 seconds'),
 # sterilization (Singh and Sroa)
 'yb_ind': ('ybsin', 'This compact apparatus is considered indispensable'),
 'yb_lat': ('ybsin', 'gives up its latent heat to that surface'),
 'yb_tap': ('ybsin', 'autoclave tape test or Bowie–Dick tape test'),
 'yb_bar': ('ybsin', 'there is uniform development of bars throughout'),
 'yb_bro': ('ybsin', 'from red to amber and finally to green'),
 'yb_gam': ('ybsin', 'commonly used at the industrial level for sterilisation of disposable items'),
 'yb_hfl': ('ybsin', 'water has to be flushed through it for about 30 seconds'),
 'yb_hbr': ('ybsin', 'taken off with a brush under running water'),
 'yb_hch': ('ybsin', 'Chemical wiping down of a handpiece before sterilisation'),
 'yb_hoi': ('ybsin', 'the handpiece is made to run for 20 seconds'),
 'yb_hdr': ('ybsin', 'mitted to process through the dry cycle'),
 'yb_hva': ('ybsin', 'may not penetrate the intricate internal workings of the handpiece'),
 # Pickard's Guide
 'yb_mas': ('ybpic', 'They do not protect the wearer from aerosol inhalation'),
 'yb_res': ('ybpic', 'Respirator-type masks can be used to protect against aerosol inhalation'),
 'yb_cut': ('ybpic', 'protected with waterproof dressings'),
 'yb_vac': ('ybpic', 'recommended for wrapped/unwrapped, hollow-lumen items'),
 'yb_lub': ('ybpic', 'Dental handpieces require lubrication before and after sterilization'),
 # already-listed books, new phrases
 'yb_cdc': ('fen', 'Full text summary document describing basic expectations for safe care'),
 'yb_mmr': ('fen', 'annual vaccination against viral influenza has become the recommended standard'),
 'yb_cal': ('s4', 'Careful calibration with a pyrometer'),
 'yb_dul': ('s4', 'do not rust, corrode or lose their temper or cutting edges'),
 'yb_edg': ('s4', 'edges of the rectangular mask should be pressed close'),
 'yb_nri': ('wei', 'high-speed processing of costly items, like handpieces'),
 'yb_msd': ('wei', 'Material Safety Data Sheets'),
 'yb_gua': ('sik', 'guarantees sterilization of inside of all hollow devices'),
 'yb_nod': ('sik', 'Never clean the handpiece with boiling water, chemical solution, ultrasonic cleaner'),
 'yb_bsu': ('wei', 'nonpathogenic Bacillus stearothermophilus or Bacillus subtilis spores'),
 # Q13
 'yb_3yr': ('ybinc', 'Apical closure occurs approximately 3 years after eruption'),
 'yb_ept': ('ybinc', 'Electric pulp testing is unreliable in traumatized young teeth'),
 'yb_vpt': ('ybinc', 'treatment of a vital pulp in an immature tooth'),
 'yb_mta': ('ybinc', 'more effective and convenient than the use of calcium hydroxide'),
 'yb_thi': ('ybinc', 'especially in thin-walled roots'),
 'yb_reg': ('ybg12', 'have, of late, emerged as valuable alternatives'),
 'yb_acu': ('wal', 'symptoms of pulpitis do not seem to be as acute in the older patient'),
 'yb_non': ('wal', 'nonresponsive to one form of testing'),
 'yb_slo': ('wal', 'significantly slower or in impaired healing'),
 'yb_lea': ('wal', 'An extensively restored tooth is more prone to coronal leakage'),
 'yb_neg': ('wal', 'Canals that cannot be negotiated to length may contain persistent irritants'),
 'yb_fra': ('lev', 'the dentin undergoes reduction in fracture resistance'),
 # Q14
 'yb_ent': ('sq1', 'also indicates that entombment is unpredictable and unreliable'),
 'yb_nos': ('sq1', 'Based on current knowledge, the response to both questions is'),
 'yb_fie': ('sq1', 'clean the operative field with hydrogen peroxide'),
 'yb_2ml': ('sq1', 'at least 2 ml of solution following each instrument used'),
 'yb_1mm': ('sq1', 'enlarged to within 1 mm short of the apical foramen'),
 'yb_sme': ('sq1', 'Remove the smear layer by using EDTA or citric acid, followed by NaOCl'),
 'yb_uls': ('sq1', 'ultrasonic activation of NaOCl by a free'),
 'yb_len': ('sq1', 'The paste is ideally applied in the canal using Lentulo spirals'),
 'yb_rem': ('sq1', 'should be used for the removal of the paste'),
 'yb_eda': ('ybs14', 'Smear layer removal: 17% EDTA'),
 'yb_5mm': ('ybs14', 'temporary cement to at least a 3- to 5-mm thickness'),
 'yb_1wk': ('ybs14', 'The second appointment is scheduled for at least 1 week later'),
 'yb_tob': ('ybs14', 'acts as a temporary root canal obturation'),
 'yb_ph': ('ybg15', 'highly alkaline substance with a pH of approximately 12.5'),
 'yb_for': ('ybg15', 'is no longer recommended to be used as an intracanal medicament'),
 'yb_nod2': ('ybg02', 'no significant difference between success rates'),
 # journal
 'yb_nsp': ('yblit', 'employee input, and a sharps injury log'),
}
# reconciliation of the two readers (2026-12-23)
L.update({
 'yb_tet': ('ybsin', 'Spores of non-toxic strain of Clostridium tetani are used'),
 'yb_stm': ('ybsin', '106 spores of Bacillus stearothermophilus'),
 'yb_dry': ('ybsin', 'A holding period of 160°C for 1 hour is used'),
})
