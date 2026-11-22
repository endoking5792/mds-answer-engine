import os
# Added locators from the second-reader audit of Q01 (AUDIT_u1.md). Keys start with u1_.
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
O = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 'u1_cra': (O+'Restorative_Dental_Materials_Craig_Michigan_11th.md', None, 'Craig and Powers, 2002'),
 'u1_mod': (O+'Modern_Operative_Dentistry.md', None, 'Torres, 2020'),
 'u1_pre': (O+'Textbook_of_Preclinical_Conservative_Dentistry.md', None, 'Garg and Garg, 2011'),
}
BOOK_EXTRA = {
 'u1_Craig2002': "Craig RG, Powers JM, editors. Restorative Dental Materials. 11th ed. St Louis: Mosby; 2002.",
 'u1_Torres2020': "Torres CRG, editor. Modern Operative Dentistry: Principles for Clinical Practice. Cham: Springer Nature; 2020 (chapter authors not traced; verify against the printed book).",
 'u1_Garg2011': "Garg N, Garg A. Textbook of Preclinical Conservative Dentistry. 1st ed. New Delhi: Jaypee Brothers Medical Publishers; 2011.",
}
L = {
 'u1_cra_frac': ('u1_cra', 'restorations was more than twice that of restorations'),
 'u1_cra_ret': ('u1_cra', 'provide little or no re- tention for set amalgams'),
 'u1_cra_mpa': ('u1_cra', 'the bond strength may be 20 MPa'),
 'u1_pre_half': ('u1_pre', 'the capping of the cusps is desirable and capping is mandatory'),
 'u1_mod_23': ('u1_mod', 'If the extension is less than 2/3 of the distance, the cusp covering is not necessary'),
 'u1_mod_adh': ('u1_mod', 'this may allow increasing the fracture resistance even with- out cusp coverage'),
 'u1_stu_dual': ('q01_stu', 'condensed into polymerizing dual cure resin'),
 'u1_sik_20': ('q01_sik', 'Delay of 20 minutes is recommended'),
 'u1_tan_15': ('q01_tan', 'decreased by approximately 15 % as a result of 30-day water storage'),
 'u1_tan_1150': ('q01_tan', 'values (up to 1150 MPa)'),
 'u1_tan_plasma': ('q01_tan', 'plasma spraying, have been tested to improve adhesion, but the results have not been promising'),
 'u1_ala_vent': ('q01_ala', 'an injection/vent hole is required'),
 'u1_phi_k13': ('q01_phi', 'KIc increases only to 1.3 MPa'),
 'u1_phi_k33': ('q01_phi', 'KIc increases to 3.3 MPa'),
 'u1_bar_pm': ('q01_bar', 'premolar. In some cases, when the lingual cusp of this tooth is underdeveloped'),
 'u1_ind_year': ('q01_ind', 'First eBook Edition: 2017'),
 'u1_phi_ch': ('q01_phi', 'Chapter 18'),
}
