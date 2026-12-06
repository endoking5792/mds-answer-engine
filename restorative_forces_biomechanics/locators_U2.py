# Locators added by second reader U2 (Q02 and P1). Keys prefixed u2_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Phillips' Science of Dental Materials 12th ed (Anusavice, Shen, Rawls eds). Ch.4 Mechanical properties: contributors list names Anusavice. Title/copyright pages blank in extract: year and imprint not printed. Offset 16 confirmed at PDF 83 (67), 84 (68).
 'u2_ph': (B+'Phillips_Science_of_Dental_Materials.md', 16, 'Anusavice, n.d.'),
 # Marzouk, Simonton, Gross, Operative Dentistry: Modern Theory and Practice (Ishiyaku EuroAmerica). No year printed. Ch.17 Cast restorations: offset -1 confirmed at PDF 313 (314), 314 (315), 317 (318).
 'u2_mz': (B+'Operative_Dentistry_Marzouk.md', -1, 'Marzouk et al, n.d.'),
 # Advanced Operative Dentistry (Ricketts, Bartlett eds; (c) 2011 Elsevier Ltd). Ch.8 Gold crowns, Radford and Stevenson: offset 4 confirmed at PDF 113 (109), 114 (110), 115 (111), 116 (112).
 'u2_ao': (B+'Advanced_Operative_Dentistry.md', 4, 'Radford and Stevenson, 2011'),
 # Same book, Ch.12 Inlays, onlays and veneers, Bartlett and Ricketts: offset 2 confirmed at PDF 153-157.
 'u2_ao12': (B+'Advanced_Operative_Dentistry.md', 2, 'Bartlett and Ricketts, 2011'),
 # McCabe and Walls, Applied Dental Materials 9th ed (c) 2008 Blackwell Publishing Ltd. Ch.28 (no chapter author). Offset 9 confirmed at PDF 284 (275), 285 (276), 286 (277).
 'u2_mc': (B+'Applied_Dental_Materials_McCabe_Walls_9th.md', 9, 'McCabe and Walls, 2008'),
}
L = {
 'u2_ph_mol': ('u2_ph', 'Maximum bite forces range from 400 to 890 N (90 to 200 lbf) for molar teeth'),
 'u2_ph_pre': ('u2_ph', 'from 222 to 445 N (50 to 100 lbf) for premolars; from 133 to 334 N (30 to 75 lbf) for canines'),
 'u2_ph_inc': ('u2_ph', 'from 89 to 111 N (20 to 55 lbf) for incisors'),
 'u2_mz_taper': ('u2_mz', 'This taper should be on an average of 2-5° from the path of'),
 'u2_mz_10': ('u2_mz', 'although it should not exceed 10°'),
 'u2_mz_one': ('u2_mz', 'The preparation will have a single insertion path'),
 'u2_mz_aux': ('u2_mz', 'means since none of them can substitute for frictional retention'),
 'u2_mz_box': ('u2_mz', 'It can impart four to twelve times the retention of an external'),
 'u2_mz_rev': ('u2_mz', 'the restoration and preventing proximal displacement. It always'),
 'u2_mz_groove': ('u2_mz', 'grooves help prevent lateral displacement of'),
 'u2_ao_taper': ('u2_ao', 'The ideal taper has been stated to be in the range'),
 'u2_ao_toc': ('u2_ao', 'the more realistic range of'),
 'u2_ao_46': ('u2_ao', 'only 46% of molar preparations have adequate resistance form compared to 96% of'),
 'u2_ao_groove': ('u2_ao', 'Placement of grooves essentially bisects the TOC'),
 'u2_ao_adh': ('u2_ao', 'consideration should be given to cementing the crown in place with an adhesive luting'),
 'u2_ao12_gold': ('u2_ao12', 'gold restorations gain most of their retention from the cavity shape'),
 'u2_mc_conv': ('u2_mc', 'This should ideally be 10º (5º taper on each side)'),
}
