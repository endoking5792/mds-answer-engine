# Locators for Q13 "Water treeing." (5m). All keys prefixed q13_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Sikri VK, Textbook of Conservative and Restorative Dentistry (CBS, New Delhi; first eBook edition 2020). Ch.18 Dentin Hybridization. Offset 19 confirmed at PDF 362 (printed 343), PDF 363 (344), PDF 364 (345). Edition number not printed in the extract.
 'q13_sk': (B+'Textbook_of_Conservative_and_Restorative_Dentistry.md', 19, 'Sikri, 2020'),
 # Summitt's 4th ed (Hilton, Ferracane, Broome eds; 2013) adhesion chapter: no printed page numbers, offset None. PDF 472 (water trees) and PDF 578 (water sorption).
 'q13_su': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Breschi et al., 2013'),
 # Sturdevant's 2nd South Asia ed (2019) Ch.15 adhesion. Offset 19 confirmed at PDF 438 (printed 419), PDF 439 (420), PDF 440 (421). Chapter contributors listed jointly: cited by editors (verify against printed book).
 'q13_st': (B+'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al., 2019'),
 # Perdigao (ed) Restoration of Root Canal-Treated Teeth (Springer 2016) Ch.7, Reis, Loguercio, Bitter and Perdigao. Offset 10 confirmed at PDF 154 (printed 144), PDF 155 (145), PDF 156 (146).
 'q13_re': (B+'Restoration_of_Root_Canal_Treated_Teeth.md', 10, 'Reis et al., 2016'),
 # Phillips' 12th ed Ch.12. Offset 16 confirmed at PDF 281 (265), PDF 282 (266), PDF 283 (267).
 'q13_ph': (B+'Phillips_Science_of_Dental_Materials.md', 16, 'Anusavice et al., 2013'),
 # van Noort 4th ed (2013). Offset 15 confirmed at PDF 101 (86), PDF 103 (88).
 'q13_vn': (B+'Introduction_to_Dental_Materials_4th.md', 15, 'van Noort, 2013'),
}
L = {
 'q13_su_semi': ('q13_su', 'produces an adhesive interface after polymerization that acts as a semipermeable membrane on the dentin surface'),
 'q13_su_ws': ('q13_su', 'Simplified adhesives thus demonstrate increased water sorption, which promotes polymer swelling and other water-mediated degradation phenomena'),
 'q13_su_trees': ('q13_su', 'microscopic water-filled channels (water trees)'),
 'q13_su_chan': ('q13_su', 'These channels permit the movement of water from the underlying dentin through the hybrid and adhesive layers to reach the adhesive-composite interface'),
 'q13_su_hyd': ('q13_su', 'the resulting debond is referred to as hydrolytic breakdown'),
 'q13_su_res': ('q13_su', 'Water is absorbed preferentially into the resin component of resin composite materials'),
 'q13_su_swell': ('q13_su', 'Because of the swelling of the resin matrix from water sorption, the filler particle bond to resin is weakened'),
 'q13_st_term': ('q13_st', 'The term ‘water trees’ is associated with porosities in the polymerized adhesive layer'),
 'q13_st_ret': ('q13_st', 'most likely caused by areas where water was not totally removed from the bonding area'),
 'q13_st_poly': ('q13_st', 'The residual water prevents complete polymerization'),
 'q13_re_tree': ('q13_re', 'water accumulates within the adhesive and also on the adhesive interface, known as water trees'),
 'q13_ph_ester': ('q13_ph', 'the polar ester bond inevitably absorbs water and gradually hydrolyzes'),
 'q13_vn_res': ('q13_vn', 'Water sorption occurs mainly as direct absorption by the resin'),
 'q13_sk_def': ('q13_sk', 'These water channels (revealed by silver staining), seen at resin– dentin interface, within the adhesive layer, are termed as ‘water trees’'),
 'q13_sk_loc': ('q13_sk', 'Water trees are generally located along the surface of the hybrid layer extending into the underlying adhesive layers'),
 'q13_sk_rem': ('q13_sk', 'Earlier authors believed that water trees were actually ‘left out’ water that was incompletely removed from dentin adhesives'),
 'q13_sk_uneven': ('q13_sk', 'Water trees are never uniformly distributed'),
 'q13_sk_flux': ('q13_sk', 'The fluid movement in dentin can be of three types, viz. evaporative, osmotic and convective water fluxes'),
 'q13_sk_rev': ('q13_sk', 'forming water channels, referred to as ‘reverse water tree’'),
 'q13_sk_tay': ('q13_sk', 'facilitate leaching of hydrophilic resin components, leading to degradation of resin–dentin bonds'),
 'q13_sk_drop': ('q13_sk', 'Water droplets trapped between the adhesive and the resin composite reduce the bonded surface area and increase interfacial stresses'),
 'q13_sk_coat': ('q13_sk', 'The coating converts one step into two-step self-etch adhesive and renders them less permeable to water movement'),
}
