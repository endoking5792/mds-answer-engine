# Locators for Q05 "Secondary retention for cast restoration." (10m, marks proposed). Keys prefixed q05_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Sturdevant's 2nd South Asia ed (Ritter, Boushell, Walter eds; Elsevier 2019). Contributor list is per person, not per chapter: cited by editors (verify against printed book). Ch.11 Step 7 (PDF 296 area), Ch.23 (PDF 652-668). Offset 19 confirmed at PDF 292 (273), 293 (274), 652 (633), 655 (636), 665 (646).
 'q05_st': (B+'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al., 2019'),
 # Summitt's Fundamentals 4e (Hilton, Ferracane, Broome eds; Quintessence 2013), Cast Gold Restorations chapter (Fan, Stevenson, Berry; PDF 1030 onward). Chapter-internal page labels (Fig 20-x) only; no printed page numbers in extract: PDF page only.
 'q05_su': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Fan et al., 2013 (Cast Gold Restorations)'),
 # Marzouk MA, Simonton AL, Gross RD, Operative Dentistry: Modern Theory and Practice, Ch.17 Cast restorations. Year not printed in extract. Offset -1 confirmed at PDF 317 (318), 318 (319), 319 (320).
 'q05_mz': (B+'Operative_Dentistry_Marzouk.md', -1, 'Marzouk et al. (year not printed)'),
 # Sikri VK, Indirect Restorations in Dental Practice 2nd ed (CBS; first eBook edition 2017), Ch.4, 5, 8. No printed page numbers visible: PDF page only.
 'q05_sk': (B+'Indirect_Restorations_Sikri.md', None, 'Sikri, 2017'),
}
L = {
 'q05_st_div': ('q05_st', 'Preparation walls that diverge will not physically retain a restoration that is not bonded in place'),
 'q05_st_conv': ('q05_st', 'When the external walls of the preparation converge towards each other, as they approach the external surface of the tooth'),
 'q05_st_types': ('q05_st', 'Treatments of the preparation walls with etching, priming, and adhesive materials'),
 'q05_st_grv': ('q05_st', 'Shallow (0.3-mm deep) retention grooves may be cut in the facioaxial and linguoaxial line angles with the No. 169L carbide bur'),
 'q05_st_short': ('q05_st', 'These grooves are indicated especially when the prepared tooth is short'),
 'q05_st_sound': ('q05_st', 'the grooves are in sound dentin, close to but not contacting, the DEJ'),
 'q05_st_dove': ('q05_st', 'creating the desired dovetail retention form. This resists distal displacement of the inlay'),
 'q05_st_ext': ('q05_st', 'Such groove extensions, when sufficiently long, are effective for increasing retention'),
 'q05_su_boxpin': ('q05_su', 'The addition of proximal boxes or pins improves both retention and resistance'),
 'q05_su_grv': ('q05_su', 'proximal grooves and slots/potholes mostly enhance resistance form'),
 'q05_su_short': ('q05_su', 'Short, wide preparations do not resist rotational forces well'),
 'q05_su_lim': ('q05_su', 'grooves and boxes seem to possess a limited effect on short, wide, and excessively tapered preparations'),
 'q05_su_taper': ('q05_su', 'The most effective method to improve retention was to decrease the convergence'),
 'q05_su_diverge': ('q05_su', 'must diverge toward the occlusal aspect in a facial and lingual direction'),
 'q05_su_depth': ('q05_su', 'The grooves should be at a depth of one-half the diameter of'),
 'q05_su_chan': ('q05_su', 'resists lingual displacement and helps the restoration resist deformation under pressure'),
 'q05_mz_aux': ('q05_mz', 'none of them can substitute for frictional retention'),
 'q05_mz_dent': ('q05_mz', 'All types of grooves should be located completely in dentin'),
 'q05_mz_2mm': ('q05_mz', 'not exceed 2 mm in depth and should be at the expense of the'),
 'q05_mz_box': ('q05_mz', 'It can impart four to twelve times the retention of an external'),
 'q05_mz_boxind': ('q05_mz', 'indicated for shallow cavities or short tooth preparations'),
 'q05_mz_slot': ('q05_mz', 'They should have a 2-3 mm depth'),
 'q05_mz_recip': ('q05_mz', 'is called reciprocal retention'),
 'q05_mz_skirt': ('q05_mz', 'Collars, skirts and caps can be used for all five classes of'),
 'q05_mz_post': ('q05_mz', 'posts should not be used as a retention'),
 'q05_mz_rev': ('q05_mz', 'the restoration and preventing proximal displacement'),
 'q05_sk_aux': ('q05_sk', 'The auxiliary retentive features are created to achieve better resistance and retention form'),
 'q05_sk_sound': ('q05_sk', 'always create grooves in sound tooth structure'),
 'q05_sk_slot': ('q05_sk', 'Slots, if required, are placed at the occlusal wall or sometimes at the cervical wall'),
 'q05_sk_pin': ('q05_sk', 'are placed inside the dentino-enamel junction (minimum 1.0 mm within dentin)'),
 'q05_sk_when': ('q05_sk', 'secondary retentive features should be incorporated'),
 'q05_sk_grv': ('q05_sk', 'The depth of the groove (0.3 mm) should be more than the width (1.5 mm)'),
 'q05_sk_3q': ('q05_sk', 'routine dimensions being, 4.0–5.0 mm length, 0.5 mm width and 0.6 mm depth'),
 'q05_sk_bevel': ('q05_sk', 'Bevels indirectly improve retention forms for a cast restoration'),
 'q05_sk_dove': ('q05_sk', 'The occlusal dovetail prevents proximal displacement of the restoration'),
 'q05_sk_ledge': ('q05_sk', 'Pin ledges are also used where routine retention is not sufficient'),
 'q05_mz_boxmin': ('q05_mz', 'internal box should have a minimum size of 2 mm in three'),
 'q05_mz_contra': ('q05_mz', 'contraindicated if there is any danger of impinging'),
}
