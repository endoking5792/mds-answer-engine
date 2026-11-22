# Second-reader (auditor u4) additions for Q06-Q10. Keys prefixed u4_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
O = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Sikri, Textbook of Conservative and Restorative Dentistry (CBS, first eBook edition 2020). Offset 19 confirmed PDF 243 (p224), 244 (p225), 254 (p235), 328 (p309), 332 (p313), 575 (p556), 454 (p435), 511 (p492), 512 (p493).
 'u4_sik': (O + 'Textbook_of_Conservative_and_Restorative_Dentistry.md', 19, 'Sikri, 2020'),
 # Singh, Essentials of Preclinical Conservative Dentistry 2e (Wolters Kluwer India, 2020). Offset 17 confirmed PDF 133 (p116), 134 (p117), 135 (p118).
 'u4_sing': (O + 'Essentials_of_Preclinical_Conservative_Dentistry_Harpreet_Singh.md', 17, 'Singh, 2020'),
 # Torres (ed), Modern Operative Dentistry (Springer 2020). Offset 7 confirmed PDF 564 (p557), 567 (p560).
 'u4_mod': (O + 'Modern_Operative_Dentistry.md', 7, 'Torres, 2020'),
 # Mount et al (eds), Preservation and Restoration of Tooth Structure 3e (Wiley 2016). Offset 16 confirmed PDF 106 (p90), 108 (p92), 110 (p94), 112 (p96).
 'u4_mnt': (O + 'Preservation_and_Restoration_of_Tooth_Structure_Mount.md', 16, 'Mount et al., 2016'),
 # Garg and Garg, Textbook of Preclinical Conservative Dentistry (Jaypee 2011, first edition). Offset 7 confirmed PDF 154 (p147), 155 (p148), 156 (p149).
 'u4_garg': (O + 'Textbook_of_Preclinical_Conservative_Dentistry.md', 7, 'Garg and Garg, 2011'),
}
L = {
 'u4_sik_liner': ('u4_sik', 'The thickness of liners usually does not exceed 0.1 mm'),
 'u4_sik_2025': ('u4_sik', 'It has been established that 2.0–2.5 mm remaining dentin is capable of countering external stimuli'),
 'u4_sik_bases': ('u4_sik', 'zinc phosphate cements, polycarboxylate cements, glass-ionomers, calcium hydroxide and zinc oxide eugenol are used as bases'),
 'u4_sik_bulk': ('u4_sik', 'The total bulk (dentin + base) should be at least 2.0 mm'),
 'u4_sik_varn': ('u4_sik', 'With the second application, 85–90% wetting is achieved'),
 'u4_sik_noins': ('u4_sik', 'Does not act as an insulator'),
 'u4_sing_shallow': ('u4_sing', 'is 2 mm or more, only a layer of varnish is'),
 'u4_sing_mod': ('u4_sing', 'a layer of zinc phosphate cement or glass ionomer cement (GIC) is given (0.5–0.75 mm) as a base'),
 'u4_sing_deep': ('u4_sing', 'calcium hydroxide is used as a liner as it helps in the formation of reparative dentin'),
 'u4_sik_pinind': ('u4_sik', 'Badly broken down/mutilated teeth; large cavity preparations.'),
 'u4_sik_aux': ('u4_sik', 'pins are auxiliary aids of retention; should be used only if primary retentive features are not sufficient'),
 'u4_sik_pindis': ('u4_sik', 'Do not increase the compressive strength of the overlying restorative material; may reduce the transverse and tensile strengths.'),
 'u4_sik_perf': ('u4_sik', 'Increase the chances of perforations into pulp or on external tooth surface.'),
 'u4_sik_core': ('u4_sik', 'Severe destruction of the crown of posterior teeth can be treated by placement of pin-retained amalgam or composite resin core; followed by restoration of veneer crown.'),
 'u4_sik_dev': ('u4_sik', 'Developmental: Microdontia, missing laterals, mesiodens, macroglossia, fibrous frenum'),
 'u4_sik_path': ('u4_sik', 'Pathological: Midline cysts, tumors and local periodontal problem'),
 'u4_sik_neuro': ('u4_sik', 'Neuromuscular: Oral habits'),
 'u4_mod_size': ('u4_mod', 'small (space smaller than 1 mm), medium (space from 1 to 2.5 mm), and large (space larger than 2.5 mm)'),
 'u4_mod_large': ('u4_mod', 'Large diastemas must be treated associating orthodontic movement with composite restorations'),
 'u4_mod_wide': ('u4_mod', 'the restored teeth will be larger than the natural teeth can be'),
 'u4_sik_rat': ('u4_sik', 'Intermediate restorations allow temporary functioning of the tooth, maintain intra-arch relationships, prevent supraeruption and also provide esthetics.'),
 'u4_sik_rec': ('u4_sik', 'it allows the pulp dentin organ and periodontium to recover before placement of permanent restoration'),
 'u4_sik_acute': ('u4_sik', "provides time to assess the patients' compliance with oral hygiene instructions"),
 'u4_sik_caoh': ('u4_sik', 'The calcium hydroxide preparation is preferred as an interim restoration, in case where composite is to be used as final restoration. Half of the filling can be removed and the other half can be used as a base'),
 'u4_sik_rampant': ('u4_sik', 'Calcium hydroxide is very effective in cases of rampant caries.'),
 'u4_sik_zt1': ('u4_sik', 'Type I (used as a base or temporary restoration)'),
 'u4_sik_zt2': ('u4_sik', 'Type II (used as a cavity liner and cementation of appliances)'),
 'u4_mnt_gic': ('u4_mnt', 'Seal the cavity with glass-ionomer cement for a minimum of three weeks'),
 'u4_garg_t3': ('u4_garg', 'Type III It is used for temporary restorations which last for a few days to few weeks.'),
 'u4_garg_t4': ('u4_garg', 'Type IV It lasts for atleast up to 1 year.'),
 'u4_sik_heat': ('u4_sik', 'Heat generation (lack of adequate cooling during cutting of tooth structure)'),
 'u4_sik_press': ('u4_sik', 'Exerting excessive pressure'),
 'u4_sik_bur': ('u4_sik', 'Bur eccentricity (abnormal vibrations)'),
 'u4_stu_compliner': ('q06_stu', 'a thin RMGI liner should be placed in the deepest portion of the preparation'),
 'u4_stu_rdt': ('q06_stu', 'Moderately deep preparation (0.5–2 mm of RDT)'),
 'u4_stu_rdt2': ('q06_stu', 'Very deep preparation (<0.5 mm of RDT)'),
 'u4_stu_ca': ('q06_stu', 'it is recommended that a calcium-hydroxide liner be overlaid with an RMGI base'),
 'u4_sum_zpcdim': ('q06_sum', 'their use has diminished in recent years'),
 'u4_br_dej': ('q07_sum', 'a 1.0-mm distance from the DEJ is preferable'),
}
