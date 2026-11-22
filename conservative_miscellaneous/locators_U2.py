# Audit (u2) locators for Q02 Management of deep CARIES lesion (100m). Keys u2_*.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
O = T + 'Operative_and_Dental_Materials_Textbooks/'
V = T + 'Vital_Pulp_Treatment_Chapterwise/'
F_EXTRA = {
 # Vital Pulp Treatment (Duncan and El-Karim, eds; Wiley 2024), Ch.4 by Fransson and Bjorndal. Offset 18: PDF 78 printed 60, PDF 91 printed 73.
 'u2_vpa': (V + '02_Pages_61_90.md', 18, 'Fransson and Bjørndal, 2024'),
 'u2_vpb': (V + '03_Pages_91_120.md', 18, 'Fransson and Bjørndal, 2024'),
 # Guidebook to Molar Endodontics (Peters, ed.; Springer Nature) Ch.5 by Bjorndal. Offset 16: PDF 121 printed 105, PDF 130 printed 114.
 'u2_gb': (T + 'The_Guidebook_to_Molar_Endodontics_Chapterwise/05_5_Vital_Pulp_Therapy_for_Permanent_Molars_Lars_Bj_rndal_Guid.md', 16, 'Bjørndal, 2025'),
 # Ingle's Endodontics 7th Ch.27 (byline garbled in extract; Bogen and Chandler per figure credits). No printed page numbers.
 'u2_ing': (T + 'Ingles_Endodontics_7th_Chapterwise/27_Chapter_27_Vital_Pulp_Therapy.md', None, 'Ingle Ch.27'),
 # Seltzer and Bender's Dental Pulp 2nd ed (Hargreaves, Goodis, Tay, eds; Quintessence 2012). No printed page numbers.
 'u2_sb13': (T + 'Seltzer_and_Bender_Dental_Pulp_Chapterwise_MD/Chapter_13_Repair_of_Pulpal_Injury_with_Dental_Materials.md', None, 'Goodis et al., 2012'),
 'u2_sb14': (T + 'Seltzer_and_Bender_Dental_Pulp_Chapterwise_MD/Chapter_14_Caries_Restorative_Dentistry_and_the_Pulp.md', None, 'Tay, Messer and Schwartz, 2012'),
 # Sikri Essentials of Endodontics 2nd ed (CBS; second eBook edition 2019) Ch.25. Offset 21: PDF 467 printed 446.
 'u2_sik': (T + 'Vimal_K_Sikri_Essentials_of_Endodontics_2nd_Ed_Chapterwise/25_25_Vital_Pulp_Therapy.md', 21, 'Sikri, 2019'),
 # Torabinejad, Fouad, Shabahang, Endodontics Principles and Practice 6th (Elsevier 2021) Ch.10. Offset 7: PDF 183 printed 176.
 'u2_tor': (T + 'Endodontics_Principles_and_Practice_Chapterwise/10_10_Management_of_the_Vital_Pulp_and_of_Immature_Teeth.md', 7, 'Torabinejad, Fouad and Shabahang, 2021'),
 # Detection and Assessment of Dental Caries (Ferreira Zandona and Longbottom, eds; Springer 2019): PDF markers only (printed offsets inconsistent).
 'u2_d8': (O + 'Detection_and_Assessment_of_Dental_Caries.md', None, 'Leal, Ribeiro and Hilgert, 2019'),
 'u2_d9': (O + 'Detection_and_Assessment_of_Dental_Caries.md', None, 'Maltz, Arthur and Fatturi-Parolo, 2019'),
}
L = {
 'u2_c24_arms': ('q02_c24', 'compared with complete caries excavation treated by DPC or partial pulpotomy'),
 'u2_c24_why': ('q02_c24', 'the use of long-term provisional restorations'),
 'u2_vp_def': ('u2_vpa', 'Leaves neither soft nor firm carious dentine behind'),
 'u2_vp_cp2': ('u2_vpa', 'Recommended treatment: Stepwise excavation'),
 'u2_vp_cp3': ('u2_vpa', 'without a radiopaque zone separating the advancing front'),
 'u2_vp_cp3rx': ('u2_vpa', 'Recommended treatment: Pulpectomy or root canal treatment'),
 'u2_vp_int': ('u2_vpa', 'and re-entry after 6–12 mo'),
 'u2_vp_bj': ('u2_vpb', 'in teeth with no pulp exposure, 46% in CCR and 60% in stepwise'),
 'u2_vp_exp': ('u2_vpb', '40% in CCR 18% in stepwise'),
 'u2_vp_bjx': ('u2_vpb', '36% in CCR 21% in stepwise'),
 'u2_vp_exp2': ('u2_vpb', '10% in CCR 0% in one step'),
 'u2_vp_maltz': ('u2_vpb', '80% cumulative success in one step and 56% in stepwise'),
 'u2_vp_miss': ('u2_vpa', 'failing to show up for the second appointment'),
 'u2_gb_int': ('u2_gb', 'Treatment interval 3–9 months'),
 'u2_gb_dl3': ('u2_gb', 'extremely deep caries (DL3) is penetrating the entire thickness of the dentin'),
 'u2_gb_not': ('u2_gb', 'formed in extreme deep lesions or with pulpal symptoms'),
 'u2_ing_chal': ('u2_ing', 'is determining at what point the excavation is terminated'),
 'u2_ing_void': ('u2_ing', 'voids under the restorative material'),
 'u2_ing_react': ('u2_ing', 'rapid reactivation of a dormant lesion'),
 'u2_sb_reent': ('u2_sb14', 'it is unknown whether it is necessary to reenter a tooth'),
 'u2_sb_ipc': ('u2_sb14', 'stepwise excavation approach (ie, indirect pulp capping)'),
 'u2_sb_05': ('u2_sb14', 'unaffected by deeper cavity preparations with as little as 0.5 mm'),
 'u2_sb_03': ('u2_sb14', 'less than 0.3 mm from the pulp'),
 'u2_sb_075': ('u2_sb13', 'the pulp remains reasonably intact if there is at least 0.75 mm of intact'),
 'u2_sik_two': ('u2_sik', 'Indirect pulp capping is two appointment procedure, whereas indirect pulp treatment is a single appointment procedure'),
 'u2_sik_int': ('u2_sik', 'The most common recommendation for the interval between steps is 3–6 months'),
 'u2_sik_wk': ('u2_sik', 'This seal should not be disturbed for 6–8 weeks'),
 'u2_sik_rdt': ('u2_sik', 'no significant disturbance in the pulp is seen'),
 'u2_sik_rdt2': ('u2_sik', '0.25 to 0.5 mm remaining dentin leads to maximal reparative dentin formation'),
 'u2_sik_few': ('u2_sik', 'containing very few bacteria'),
 'u2_tor_05': ('u2_tor', 'residual dentin thickness of at least 0.5 mm from the pulp'),
 'u2_d8_5': ('u2_d8', 'Distinct cavitation into dentin. The pulp chamber is intact'),
 'u2_d8_6': ('u2_d8', 'Involvement of the pulp chamber. Distinct cavitation reaching the pulp'),
 'u2_d9_dye': ('u2_d9', 'increased risk of pulpal exposures in deep carious lesions'),
 'u2_sum_vitro': ('q02_sum', 'In vitro studies have shown that a 0.5-mm thickness'),
 'u2_sum_025': ('q02_sum', 'The greatest impact on the pulp occurs when the RDT is no more than 0.25 to 0.30 mm'),
 'u2_kid_days': ('q02_kid', 'after 25 days to 2 years'),
 'u2_m6_int': ('q02_m6', 'followed 6–12 months later by'),
}
