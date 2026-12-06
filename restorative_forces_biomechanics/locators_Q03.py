# Locators for Q03 "Analyse various forces acting on restorative materials and restoration; measures to counteract" (25m, marks proposed). Keys prefixed q03_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Craig's Restorative Dental Materials 14th ed (Sakaguchi, Ferracane, Powers eds; Elsevier 2019). Contributors are listed per person (Pfeifer et al. for Ch.4/5), so cited by editors (verify against printed book). Offset 11 confirmed at PDF 41 (30), 42 (31), 84 (73), 162 (151).
 'q03_cr': (B+'Craigs_Restorative_Dental_Materials.md', 11, 'Sakaguchi et al., 2019'),
 # Phillips' Science of Dental Materials 12th ed (Anusavice, Shen, Rawls eds). Year and publisher not printed in extract. Offset 16 confirmed at PDF 82 (66), 83 (67), 369 (353), 370 (354).
 'q03_ph': (B+'Phillips_Science_of_Dental_Materials.md', 16, 'Anusavice et al. (year not printed)'),
 # Summitt's 4e (Hilton, Ferracane, Broome eds; Quintessence 2013). Biologic Considerations chapter (Fruits, Khajotia, Nicholson; PDF 41). No printed page numbers visible: PDF page only.
 'q03_su1': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Fruits et al., 2013'),
 # Direct Posterior Esthetic Restorations chapter (Hilton and Broome; PDF 568-569).
 'q03_su2': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Hilton and Broome, 2013'),
 # Esthetic Inlays and Onlays chapter (Fasbinder, Neiva, Robbins; PDF 991).
 'q03_su3': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Fasbinder et al., 2013'),
 # Modern Operative Dentistry (Torres ed; Springer 2020) Ch.1 Diagnosis and Treatment Planning (Torres, Barbe, Noack, Wicht). Offset 14 confirmed at PDF 26 (12), 27 (13), 28 (14), 55 (41).
 'q03_mo1': (B+'Modern_Operative_Dentistry.md', 14, 'Torres et al., 2020'),
 # Ch.6 General Principles of Tooth Preparation and Carious Tissue Removal (Torres and Schwendicke). Offset 12 confirmed at PDF 208 (196), 209 (197), 212 (200).
 'q03_mo6': (B+'Modern_Operative_Dentistry.md', 12, 'Torres and Schwendicke, 2020'),
 # Ch.13 Light-Curing Units (Scotti, Baldi, Vergano, Kubo and others; first author named). Offset 7 confirmed at PDF 446 (439), 447 (440).
 'q03_mo13': (B+'Modern_Operative_Dentistry.md', 7, 'Scotti et al., 2020'),
 # Sturdevant's 2e South Asia (Ritter, Boushell, Walter eds; Elsevier 2019): Ch.11 and Ch.13. Offset 19 confirmed at PDF 292 (273), 293 (274), 328 (309).
 'q03_st': (B+'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al., 2019'),
 # Sikri, Indirect Restorations in Dental Practice 2e (CBS; first eBook edition 2017) Ch.4. No printed page numbers: PDF page only.
 'q03_sk': (B+'Indirect_Restorations_Sikri.md', None, 'Sikri, 2017'),
}
L = {
 # Craig
 'q03_cr_def': ('q03_cr', 'A force is defined by three characteristics: point of application, magnitude, and direction of application'),
 'q03_cr_max': ('q03_cr', 'Maximum occlusal forces range from 200 to 3500 N'),
 'q03_cr_mol': ('q03_cr', 'Forces on the first and second molars vary from 400 to 800'),
 'q03_cr_avg': ('q03_cr', 'The average force on the premolars, canines, and incisors is about 300, 200, and 150 N, respectively'),
 'q03_cr_area': ('q03_cr', 'cusp areas of contact may have cross-sectional areas of only 0.16 to 0.016 cm2'),
 'q03_cr_mpa': ('q03_cr', 'Stresses of several hundred MPa occur in many types of restorations'),
 'q03_cr_prem': ('q03_cr', 'premature contacts, in which small surface areas are support- ing large occlusal forces, are so damaging'),
 'q03_cr_dist': ('q03_cr', 'Distributing occlusal forces over larger surface areas reduces the local occlusal stress'),
 'q03_cr_pat': ('q03_cr', 'it is important to consider the location in the arch, opposing dentition, and force-generating capacity of the patient'),
 'q03_cr_shear': ('q03_cr', 'Shear occurs from two sets of forces directed parallel to each other, but not along the same straight line'),
 'q03_cr_tens': ('q03_cr', 'Restorative materials are generally weaker in ten- sion than in compression'),
 'q03_cr_min': ('q03_cr', 'Restorations should be designed to minimize areas of high tension'),
 'q03_cr_cyc': ('q03_cr', 'Dental restorations are subjected to cyclic forces during mastication that can result in 300,000 cycles per year'),
 'q03_cr_fat': ('q03_cr', 'Restorations should be designed with appropriate geometry and dimensions to prevent fatigue failure'),
 'q03_cr_env': ('q03_cr', 'fluctuating pH reduce fatigue strength of dental materials'),
 'q03_cr_sorp': ('q03_cr', 'water sorption is a slow process when com- pared to polymerization shrinkage and stress development'),
 'q03_cr_alpha': ('q03_cr', 'ranges from 25 to 38 × 10−6/°C for com- posites with fine particles to 55 to 68'),
 'q03_cr_alpha2': ('q03_cr', 'higher than those for dentin (8.3 × 10−6/°C) and enamel (11.4 ×'),
 'q03_cr_hyd': ('q03_cr', 'hydrolytic degradation of the dentin-material bond'),
 # Phillips
 'q03_ph_mol': ('q03_ph', 'Maximum bite forces range from 400 to 890 N'),
 'q03_ph_prem': ('q03_ph', 'from 222 to 445 N (50 to 100 lbf) for premo'),
 'q03_ph_inc': ('q03_ph', 'from 89 to 111 N (20 to 55 lbf) for incisors'),
 'q03_ph_brux': ('q03_ph', 'patients who exhibit evidence of extreme bruxism represent a higher risk population for the fracture of brittle restorative materials'),
 'q03_ph_brit': ('q03_ph', 'A brittle material is highly susceptible to surface flaws and internal defects when tensile stresses are present'),
 'q03_ph_5pc': ('q03_ph', 'the lowest 5 or 10% of a strength distribution, not mean values'),
 'q03_ph_sc': ('q03_ph', 'a sharp internal angle at the pulpal-axial line angle of a tooth preparation for an amalgam or composite restoration'),
 'q03_ph_mod': ('q03_ph', 'A large difference in elastic moduli or thermal expansion coefficient across a bonded interface'),
 'q03_ph_round': ('q03_ph', 'Internal line angles of tooth preparations should be well rounded to minimize the risk of cusp'),
 'q03_ph_cusp': ('q03_ph', 'the cusp tip of an opposing crown or tooth should be well rounded such that occlusal contact areas in the brittle material are large'),
 'q03_ph_creep': ('q03_ph', 'dental amalgam can undergo creep at a restored tooth site under periodic sustained stress'),
 'q03_ph_cmarg': ('q03_ph', 'the higher the amount of creep, the greater is the degree of mar'),
 'q03_ph_c1': ('q03_ph', 'restorations made from higher-creep alloys generally experience greater marginal breakdown'),
 # Summitt
 'q03_su1_mod': ('q03_su1', 'increase the strain or deflection of facial cusps threefold compared with that of intact control teeth, and coronal stiffness decreases more than 60%'),
 'q03_su1_endo': ('q03_su1', 'A posterior tooth with an endodontic access preparation retains only a third of the fracture resistance of an intact tooth'),
 'q03_su1_flex': ('q03_su1', 'Elastic deformation of the crown and cuspal flexure are factors that can contribute to'),
 'q03_su1_cov': ('q03_su1', 'the dentist should consider complete coverage of the occlusal surface with an onlay or a crown'),
 'q03_su2_bond': ('q03_su2', 'less cuspal flexure occurs with bonded resin composite restorations under subcatastrophic occlusal loads'),
 'q03_su2_not': ('q03_su2', 'not all studies have found that teeth with bonded restorations have an increased resistance to fracture'),
 'q03_su3_shr': ('q03_su3', 'resin composite shrinks on the order of 2% to 4%'),
 'q03_su3_cusp': ('q03_su3', 'Polymerization shrinkage can also cause cuspal flexure, which is sometimes associated with craze lines in the enamel and postoperative sensitivity'),
 # Modern Operative
 'q03_mo1_def': ('q03_mo1', 'The greater the amount of sub- stance loss, the bigger the cuspal deflection will be'),
 'q03_mo1_fat': ('q03_mo1', 'Under the influence of repetitive loads, cusps suffer fatigue and may happen to fracture'),
 'q03_mo6_wedge': ('q03_mo6', 'they are decomposed, resulting in horizontal components, producing so-called wedge effect'),
 'q03_mo6_crack': ('q03_mo6', 'producing cuspal deflection, sometimes resulting in oblique crack propagation from the internal line angles toward the cervical area and cusp fractures'),
 'q03_mo6_elong': ('q03_mo6', 'the cusp elongation phenomenon occurs'),
 'q03_mo13_c': ('q03_mo13', 'The cavity configuration factor or C-factor is the ratio of the bonded surface area in preparation for composite restoration to the unbonded surface area'),
 'q03_mo13_oblq': ('q03_mo13', 'obtained by the application of oblique composite increments, connecting a maximum of two walls simultaneously'),
 # Sturdevant
 'q03_st_cons': ('q03_st', 'Carefully controlled extension of the preparation walls allows conservation of the dentin support of adjacent cusps'),
 'q03_st_hor': ('q03_st', 'help the restoration resist occlusal forces and limit the likelihood of tooth fracture from wedging effects caused by opposing cusps'),
 'q03_st_rnd': ('q03_st', 'are slightly rounded so as to limit stress concentration in these areas'),
 'q03_st_thick': ('q03_st', 'The minimal occlusal thickness, for appropriate resistance to fracture, of amalgam is 1.5–2 mm'),
 'q03_st_glass': ('q03_st', 'of glass–ceramic is 2 mm'),
 'q03_st_half': ('q03_st', 'Cusp reduction should be considered when the outline form has extended half the distance from a primary groove to a cusp tip'),
 'q03_st_load': ('q03_st', 'the greater the occlusal load, the greater is the potential for future fracture of the tooth and/or restoration'),
 'q03_st_amal': ('q03_st', 'at least 1.5–2 mm in areas of occlusal contact and 0.75 mm in axial areas'),
 # Sikri
 'q03_sk_lat': ('q03_sk', 'Lateral forces tend to displace the restoration by causing rotation around gingival margin'),
 'q03_sk_wedge': ('q03_sk', 'The large intracoronal restorations (inlay) may create wedging action leading to fracture of teeth'),
 'q03_sk_full': ('q03_sk', 'since full crowns hold the cusps together'),
 'q03_sk_plunger': ('q03_sk', 'plunger cusps should be reduced accordingly'),
 'q03_sk_groove': ('q03_sk', 'Any groove in the center of the occlusal surfaces should be avoided to prevent stress concentration'),
 'q03_sk_diss': ('q03_sk', 'because of dissolution of cement at the site'),
 'q03_cr_chal': ('q03_cr', 'restorative materials are exposed to chemical, thermal, and mechanical chal- lenges'),
 'q03_cr_axshear': ('q03_cr', 'All stresses, however, can be resolved into combinations of two basic types: axial and shear'),
 'q03_cr_relieve': ('q03_cr', 'Expansion associated with the uptake of water from oral fluids could relieve some polymerization stress'),
 'q03_ph_can': ('q03_ph', 'from 133 to 334 N (30 to 75 lbf) for canines'),
 'q03_ph_compr': ('q03_ph', 'most brittle materials rarely fail under compressive stresses'),
 'q03_ph_polish': ('q03_ph', 'the surface can be polished to reduce the depth of the defects'),
 'q03_ph_match': ('q03_ph', 'the materials must be closely matched in their coefficients of expansion or contraction'),
 'q03_sk_lute': ('q03_sk', 'less soluble luting agents'),
 'q03_cr_hinge': ('q03_cr', 'posterior region closest to the mandibular hinge axis and decrease from the molars to the incisors'),
 'q03_sk_res': ('q03_sk', 'enhance the stability of restoration and resist dislodgement along an axis other than the path of placement'),
 'q03_cr_fcrack': ('q03_cr', 'Fatigue fractures develop from microscopic cracks that coalesce during load cycling'),
 'q03_cr_fsc': ('q03_cr', 'Areas of stress concentration, such as surface defects and sharp tipped notches, are particularly prone to catastrophic failure'),
}
