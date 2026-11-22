import os
# Added locators from the second-reader audit U6 of Q04, Q05, Q16 (AUDIT_u6.md). Every key starts with u6_.
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Advances in Operative Dentistry (2001): printed page = PDF + 2 (offset -2), confirmed PDF 33=p.35, 34=p.36 (Ch.3) and PDF 86=p.88, 87=p.89 (Ch.7).
 'u6_adv3': (B+'Advances_in_Operative_Dentistry.md', -2, 'Kunzelmann, 2001'),
 'u6_adv7': (B+'Advances_in_Operative_Dentistry.md', -2, 'Koubi, Koubi and Brouillet, 2001'),
 # Oral Biofilms and Modern Dental Materials: offset 4 confirmed PDF 110=p.106, 111=p.107 (Ch.8) and PDF 135=p.131, 142=p.138 (Ch.10).
 'u6_ob8': (B+'Oral_Biofilms_and_Modern_Dental_Materials.md', 4, 'Pfeifer et al., 2021'),
 'u6_ob10': (B+'Oral_Biofilms_and_Modern_Dental_Materials.md', 4, 'Imazato and Kitagawa, 2021'),
 'u6_s16': (B+'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al., 2019'),
 'u6_su6': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Hilton and Summitt, 2013'),
 'u6_p14': (B+'Phillips_Science_of_Dental_Materials.md', 16, 'Anusavice, Shen and Rawls, 12th ed.'),
 'u6_p21': (B+'Phillips_Science_of_Dental_Materials.md', 16, 'Anusavice, Shen and Rawls, 12th ed.'),
}
L = {
 'u6_dyract': ('u6_adv3', 'based material that does not require the use of rubber dam in its application'),
 'u6_mass': ('u6_adv7', 'posite resins is mass-dependent'),
 'u6_acp10': ('u6_ob8', 'When the ACP is limited to around 10%, remineralization effects persist without a loss of mechanical properties'),
 'u6_biod': ('u6_ob8', 'products have been commercialized for pulp capping applications'),
 'u6_few': ('u6_ob10', 'only a few clinical investigations are available so far'),
 'u6_mdpb': ('u6_ob10', 'contact inhibition” shown by immobilized MDPB'),
 'u6_s16_exp': ('u6_s16', 'have been introduced on an experimental'),
 'u6_su6_animal': ('u6_su6', 'Animal studies have shown that air-abrasion cavity preparation is no more traumatic to the pulp than rotary instrumentation'),
 'u6_p14_child': ('u6_p14', 'A recent study followed two groups of children'),
 'u6_p21_tio2': ('u6_p21', 'a dentin bonding adhesive with TiO2 nanoparticles can provide'),
 'u6_q05_vitro': ('q05_su6', 'In vitro studies have shown that a 0.5-mm thickness of dentin reduces'),
 'u6_q05_anim': ('q05_su6', 'Several animal studies have shown that as long as the contact of the electrosurgical probe'),
 'u6_q05_amal': ('q05_su6', 'as the thickness of the base increases, the fracture resistance of the overlying amalgam decreases'),
 'u6_q05_cad': ('q05_su1', 'From periodontally healthy adult cadaver dissections'),
 'u6_q05_garg': ('q05_su1', 'the biologic width averaged 2.04 mm'),
 'u6_q05_ult': ('q05_su1', 'baseline gingival inflammation and early bone loss were not significantly reversed except in the group with meticulous plaque control'),
 'u6_q16_pal': ('q16_phi', 'the cost of gold has increased progressively to a value more than twice that of palladium in 2012'),
 'u6_q16_att': ('q16_phi', 'palladium-based alloys, base metal alloys, and ceramics have become more attractive'),
 'u6_q16_1314': ('q16_stu', 'A recent study of 1314 cast gold restorations in place from 1 to 55 years'),
 'u6_q16_prop': ('q16_stu', 'Properly done cast gold restorations provide the longest'),
}
