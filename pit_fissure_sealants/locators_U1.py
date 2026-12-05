# Locators added by auditor U1 for Q01 (10m) and P1 (20m). All keys prefixed u1_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
O = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # McCabe and Walls, Applied Dental Materials 9e (Blackwell 2008). Ch.23 fissure sealants PDF 236-237 (printed 227-228); GIC sealants PDF 264-265. Offset 9 (PDF 236 -> 227, 237 -> 228, 264 -> 255).
 'u1_mcc': (O+'Applied_Dental_Materials_McCabe_Walls_9th.md', 9, 'McCabe and Walls, 2008'),
 # Mount, An Atlas of Glass-Ionomer Cements 2e (Martin Dunitz 1994; (c) 1990 and 1994). Ch.6. Offset 11 (PDF 47 -> 36, 48 -> 37, 109 -> 98, 110 -> 99, 113 -> 102).
 'u1_atl': (O+'Atlas_of_Glass_Ionomer_Cements.md', 11, 'Mount, 1994'),
 # Ferreira Zandona and Longbottom (eds), Detection and Assessment of Dental Caries (Springer Nature Switzerland AG 2019). Ch.23 Fontana and Huysmans. Printed = PDF + 4 (PDF 223 -> 227, 224 -> 228, 225 -> 229, 226 -> 230), hence offset -4.
 'u1_det': (O+'Detection_and_Assessment_of_Dental_Caries.md', -4, 'Fontana and Huysmans, 2019'),
 # Sturdevant 2e SA, offset 19 as in Q01.
 'u1_stu': (O+'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al., 2019'),
 # Craig 14e Ch.8, offset 11 as in Q01.
 'u1_cra': (O+'Craigs_Restorative_Dental_Materials.md', 11, 'Ferracane and Sakaguchi, 2019'),
 # Powers and Wataha 10e Ch.3, offset 12 as in Q01.
 'u1_pow': (O+'Powers_Wataha_Dental_Materials_Properties_and_Manipulation.md', 12, 'Powers and Wataha, 2013'),
 # Pickard's Guide 10e, offset 11 as in Q01.
 'u1_pic': (O+'Pickards_Guide_to_Minimally_Invasive_Operative_Dentistry.md', 11, 'Banerjee and Watson, 2015'),
 # Kidd and Fejerskov 4e, offset 13 as in Q01.
 'u1_kid': (O+'Essentials_of_Dental_Caries_4th.md', 13, 'Kidd and Fejerskov, 2016'),
}
MC, AT, DE, S, C, PW, P, K = ('u1_mcc','u1_atl','u1_det','u1_stu','u1_cra','u1_pow','u1_pic','u1_kid')
L = {
 'u1_mc_det': (MC, 'if a sealant becomes detached it may still have some'),
 'u1_mc_imp': (MC, 'leaves behind an enamel surface which is resin impregnated'),
 'u1_mc_two': (MC, 'Surprisingly the two approaches do not produce the same result'),
 'u1_mc_moist': (MC, 'It is the variability in levels of moisture which causes the wide variation in success rates'),
 'u1_mc_gic': (MC, 'Early cements were found to be unsuitable as'),
 'u1_mc_gic100': (MC, 'were less than 100'),
 'u1_at_flow': (AT, 'neither a resin nor a glass-ionomer cement will flow into a fissure beyond the point'),
 'u1_at_200': (AT, 'the fissure narrows down to approximately 200'),
 'u1_at_ret': (AT, 'retention of both materials depends upon adhesion to the enamel at the entrance to the fissure'),
 'u1_de_mon': (DE, 'but the integrity of the sealant needs to be monitored'),
 'u1_de_tr': (DE, 'effect may lead to failure of the sealant and a restoration will be required'),
 'u1_de_rad': (DE, 'Certain occlusal lesions might appear clinically non-cavitated but radiographically extend significantly into dentin'),
 'u1_st_cure': (S, 'The sealant is light-activated for 15 s'),
 'u1_st_4y': (S, 'Teeth that have remained caries-free for ≥4 years'),
 'u1_cr_cure': (C, 'is cured by exposing it to light for 10 to 20 seconds'),
 'u1_pw_cure': (PW, 'held there for at least 20 seconds'),
 'u1_kid_eq': (K, 'Clinical trials show both are equally effective'),
 'u1_pi_cure': (P, 'light cure (470 nm) for 20 s'),
}
