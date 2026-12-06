# Auditor U3 locators for Q03, Q04, Q05. Keys prefixed u3_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Phillips 12th (Anusavice, Shen, Rawls eds); Ch.15 amalgam, contributors list credits Ch.15 to Shen; cited by editors. Offset 16 confirmed at PDF 49 (33), 369 (353), 374 (358).
 'u3_ph': (B+'Phillips_Science_of_Dental_Materials.md', 16, 'Anusavice et al. (year not printed)'),
 # Summitt's 4e, Biologic Considerations (Fruits, Khajotia, Nicholson); no printed page numbers in extract: PDF page only.
 'u3_su1': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Fruits et al., 2013'),
 # Sikri, Textbook of Conservative and Restorative Dentistry (CBS; first eBook edition 2020). Offset 19 confirmed at PDF 240 (221), 241 (222), 242 (223), 326 (307), 327 (308).
 'u3_skt': (B+'Textbook_of_Conservative_and_Restorative_Dentistry.md', 19, 'Sikri, 2020'),
 # Singh, Essentials of Preclinical Conservative Dentistry 2nd ed (Wolters Kluwer India, copyright 2020). Offset 17 confirmed at PDF 134 (117), 135 (118), 136 (119), 137 (120).
 'u3_sg': (B+'Essentials_of_Preclinical_Conservative_Dentistry_Harpreet_Singh.md', 17, 'Singh, 2020'),
 # Marzouk, Simonton, Gross: Ch.1 Principles of operative dentistry (offset 4, PDF 34 (30), 35 (31)); Ch.6 isthmus passage (offset 3, PDF 138 (135), 139 (136), 140 (137)).
 'u3_mz1': (B+'Operative_Dentistry_Marzouk.md', 4, 'Marzouk et al. (year not printed)'),
 'u3_mz6': (B+'Operative_Dentistry_Marzouk.md', 3, 'Marzouk et al. (year not printed)'),
 'u3_st': (B+'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al., 2019'),
 # Sikri, Indirect Restorations 2e (2017), Ch.8; PDF page only.
 'u3_sk': (B+'Indirect_Restorations_Sikri.md', None, 'Sikri, 2017'),
}
L = {
 'u3_ph_lowcu': ('u3_ph', 'Creep rate has been found to correlate with marginal breakdown of conventional low-copper amalgams'),
 'u3_ph_1pc': ('u3_ph', 'There appears to be little correlation between creep and marginal breakdown with alloys having creep values below 1%'),
 'u3_ph_hicu': ('u3_ph', 'the property of creep is not an important property for the prediction of marginal breakdown in high-copper amalgams'),
 'u3_su1_191': ('u3_su1', 'the mean biologic width dimension was 1.91 mm'),
 'u3_su1_204': ('u3_su1', 'biologic width averaged 2.04 mm'),
 'u3_su1_work': ('u3_su1', '3.0 mm (2.0 mm biologic width plus an additional 1.0-mm sulcus depth) is a simplified working concept'),
 'u3_skt_core': ('u3_skt', 'Central core (pulp and 1.0 mm thick surrounding layer of dentin) must not be invaded in vital teeth'),
 'u3_skt_wall': ('u3_skt', 'No dentin wall be reduced to thickness less than 1.0 mm'),
 'u3_skt_mod': ('u3_skt', 'One or two cusps missing, but more'),
 'u3_skt_sev': ('u3_skt', 'Loss of 50% or more of crown.'),
 'u3_skt_tot': ('u3_skt', 'All cusps destroyed; supragingival'),
 'u3_skt_len': ('u3_skt', 'Lengthen the crown surgically, if need be'),
 'u3_skt_grv': ('u3_skt', 'Grooves are indicated for cast restorations'),
 'u3_skt_lock': ('u3_skt', 'Locks are given in the proximal box of Class II cavity preparation and are indicated for silver amalgam restorations'),
 'u3_skt_dep': ('u3_skt', 'The depth of the groove should be more or at least equal to its width for providing proper retention'),
 'u3_skt_skirt': ('u3_skt', 'Skirts, indicated in cast restorations'),
 'u3_skt_dev': ('u3_skt', 'Secondary Retentive Devices'),
 'u3_sg_lock': ('u3_sg', 'Vertically oriented locks are for amalgams and the vertically oriented grooves are for cast metal restoration'),
 'u3_mz1_cem': ('u3_mz1', 'is the least effective auxillary'),
 'u3_mz1_seat': ('u3_mz1', 'occlusal loading (Fig. 74) is directed to seat the restoration rather than to displace it'),
 'u3_mz6_isth': ('u3_mz6', 'In the isthmus, i.e., the junction between the occlusal part of a restoration and the proximal, facial or lingual parts'),
 'u3_st_draw': ('u3_st', 'The long axis of the bur must be held parallel to the line of draw'),
 'u3_sk_3qd': ('u3_sk', 'Depth of the groove should preferably be more than the width or at least equal'),
}
