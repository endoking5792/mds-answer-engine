# Locators for Q11 "Influence of co-efficient of thermal expansion on restorations." (10m). All keys prefixed q11_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Phillips' Science of Dental Materials 12th ed (Anusavice, Shen, Rawls eds; Elsevier 2013). Ch.3 offset 16 confirmed at PDF 56 (printed 40) and PDF 57 (printed 41).
 'q11_ph': (B+'Phillips_Science_of_Dental_Materials.md', 16, 'Rawls, Phillips 12th ed. (year not printed in extract)'),
 # Powers and Wataha, Dental Materials: Properties and Manipulation 10th ed (2013). Ch.2 offset 12 confirmed at PDF 28 (printed 16) and Ch.4 PDF 56 (printed 44), PDF 57 (printed 45).
 'q11_pw': (B+'Powers_Wataha_Dental_Materials_Properties_and_Manipulation.md', 12, 'Powers and Wataha, 2013'),
 # McCabe and Walls, Applied Dental Materials 9th ed (2008). Ch.2 offset 9 confirmed at PDF 31 (printed 22) and PDF 32 (printed 23).
 'q11_mw': (B+'Applied_Dental_Materials_McCabe_Walls_9th.md', 9, 'McCabe and Walls, 2008'),
 # van Noort, Introduction to Dental Materials 4th ed (2013). Offset 15 confirmed at PDF 55 (printed 40), PDF 56 (41) and PDF 101 (86).
 'q11_vn': (B+'Introduction_to_Dental_Materials_4th.md', 15, 'van Noort, 2013'),
 # Craig's Restorative Dental Materials 14th ed (Sakaguchi, Ferracane, Powers eds; 2019). Offset 11 confirmed at PDF 70 (printed 59) and PDF 71 (60), PDF 161 (150).
 'q11_cr': (B+'Craigs_Restorative_Dental_Materials.md', 11, 'Mitra and Sakaguchi, 2019 (Ch.9; Ch.4 table is Pfeifer and Sakaguchi)'),
 # Sturdevant's Art and Science of Operative Dentistry 2nd South Asia ed (2019). Offset 19 confirmed at PDF 152 (printed 133), PDF 313 (294). Ch.6 and Ch.12 list several contributors: cited by editors (verify against printed book).
 'q11_st': (B+'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al., 2019 (title-page authors; Ch.6 and Ch.12 have named contributors, no byline printed)'),
 # Summitt's Fundamentals 4th ed (Hilton, Ferracane, Broome eds; Quintessence 2013). No printed page numbers in file: offset None.
 'q11_su': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Hilton and Broome, 2013'),
 'q11_sua': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Vargas et al., 2013'),
 'q11_suf': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Cakir-Ustun et al., 2013'),
}
L = {
 'q11_ph_def': ('q11_ph', 'defined as the change in length per unit of the original length of a material when its temperature is raised 1 °C (1 K)'),
 'q11_ph_tab1': ('q11_ph', 'Aluminous porcelain 6.6 0.58 Dentin 8.3 0.75'),
 'q11_ph_tab2': ('q11_ph', 'Tooth enamel 11.4 1.00 Gold-palladium alloy 13.5 1.18'),
 'q11_ph_tab3': ('q11_ph', 'Amalgam 25.0 2.19 Composite 14–50 1.2–4.4'),
 'q11_ph_tab4': ('q11_ph', 'Pit and fissure sealant 85.0 7.46 Inlay wax 400.0 35.1'),
 'q11_ph_gap': ('q11_ph', 'there may be marginal microleakage adjacent to the restoration, or the restoration may debond from the tooth'),
 'q11_ph_44': ('q11_ph', 'direct restorative materials may change in dimension up to 4.4 times more than the tooth enamel'),
 'q11_ph_mc': ('q11_ph', 'matched fairly closely (within 4%)'),
 'q11_ph_wax': ('q11_ph', 'an accurate wax pattern that fits a prepared tooth contracts significantly'),
 'q11_pw_diff': ('q11_pw', 'a differential expansion occurs that may result in leakage of oral fluids between the restoration and the tooth'),
 'q11_pw_tab': ('q11_pw', 'Human teeth 8-15 Ceramics 8-14 Glass ionomer base 10-11 Gold alloys 12-15'),
 'q11_pw_tab2': ('q11_pw', 'Dental amalgam 22-28 Composites 25-68 Unfilled acrylics and sealants 70-100 Inlay wax 300-1000'),
 'q11_pw_three': ('q11_pw', 'the values for amal- gam and composites are about three to five times those of human teeth'),
 'q11_pw_gaps': ('q11_pw', 'the restoration would contract more than the tooth, and small gaps would result at the junction between the two materials'),
 'q11_pw_undes': ('q11_pw', 'Percolation is thought to be undesir- able because of the possible irritation to the dental pulp and recurrent decay'),
 'q11_pw_amal': ('q11_pw', 'Dental amalgam is unusual in that perco- lation decreases with time after insertion'),
 'q11_pw_bond': ('q11_pw', 'the difference in thermal coefficient of expansion could result in stress at the interface, which could lead to failure of the bond over time'),
 'q11_pw_resin': ('q11_pw', 'The more resin matrix, the higher is the linear coefficient of thermal expansion because the polymer has a higher value than the filler'),
 'q11_mw_def': ('q11_mw', 'the fractional increase in length of a body for each degree centigrade increase in temperature'),
 'q11_mw_tab': ('q11_mw', 'Enamel 11.4 Dentine 8.0 Acrylic resin 90 Porcelain 4 Amalgam 25 Composite resins 25–60 Silicate cements 10'),
 'q11_mw_eq': ('q11_mw', 'is an equilibrium property and the expansion or con- traction due to transient stimuli'),
 'q11_mw_ideal': ('q11_mw', 'the most ideal combination of properties would be a low value of diffusivity'),
 'q11_vn_gap': ('q11_vn', 'thermal mismatch can give rise to marginal gap formation and the breakdown of adhesive bonds'),
 'q11_vn_tab': ('q11_vn', 'Enamel 12 Dentine 14 Resin composite 20–55 Fissure sealant 80 Porcelain 12 Glass–ionomer cement 8'),
 'q11_vn_fill': ('q11_vn', 'the higher the inorganic filler loading, the lower the coefficient of expansion will be'),
 'q11_vn_d': ('q11_vn', 'Z-100 (3M Dental Products) Hybrid 22.5 1.97'),
 'q11_vn_mono': ('q11_vn', 'Methacrylate monomers have a high coefficient of thermal expansion (~80 ppm/°C)'),
 'q11_vn_unres': ('q11_vn', 'it has not yet been resolved'),
 'q11_cr_tab': ('q11_cr', 'Tooth (crown portion) 11.4 Glass ionomer (type 2) 10.2–11.4'),
 'q11_cr_more': ('q11_cr', 'materials such as acrylic resin and amalgam expand more than tooth tissue, whereas ceramic expands less'),
 'q11_cr_comp': ('q11_cr', 'The linear coefficient of thermal expansion (α) of composites ranges from 25 to 38 × 10−6/°C for composites with fine particles'),
 'q11_cr_fat': ('q11_cr', 'the cyclic effect can lead to material fatigue and early bond failure'),
 'q11_cr_perc': ('q11_cr', 'could permit percolation of oral fluids'),
 'q11_st_def': ('q11_st', 'The process of fluids entering the microscopic space between a restorative material and the wall of the cavity preparation is called percolation'),
 'q11_st_seal': ('q11_st', 'corrosion products build up at the tooth–restoration inter- face and effectively seal it, usually 6 weeks after placement of the amalgam'),
 'q11_st_doubt': ('q11_st', 'foods and beverages do not surround the tooth/restoration complex for a long enough time frame'),
 'q11_st_25': ('q11_st', 'Amalgam has a linear coefficient of thermal expansion that is 2.5 times greater than the tooth structure'),
 'q11_st_ex': ('q11_st', 'stresses can build up in the veneering porcelain that result in cracking or fracture of the ceramic'),
 'q11_su_26': ('q11_sua', 'Resin composites have a coefficient of thermal expansion two to six times higher than that of tooth structure'),
 'q11_su_frac': ('q11_su', 'it may result in the fracture of composite or enamel at the margins'),
 'q11_su_leak': ('q11_su', 'as the mismatch in thermal-expansion properties between restorative material and the tooth structure increases, so does marginal leakage'),
 'q11_su_gi': ('q11_suf', 'The CTE of glass ionomers is similar to that of human enamel and dentin, whereas composites have CTEs approximately twice'),
 'q11_su_fill': ('q11_su', 'As the filler content of resin composite increases, however, the mismatch decreases'),
}
