# Locators for Q06-Q10 (lining materials; grossly mutilated vital posterior tooth; midline diastema; intermediate restorations; thermal sensation after restoration). Keys prefixed q06_ ... q10_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
O = T + 'Operative_and_Dental_Materials_Textbooks/'
STU = O + 'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md'
SUM = O + 'Summitts_Fundamentals_of_Operative_Dentistry.md'
PKG = O + 'Pickards_Guide_to_Minimally_Invasive_Operative_Dentistry.md'
MZ = O + 'Operative_Dentistry_Marzouk.md'
CR = O + 'Restorative_Dental_Materials_Craig_Michigan_11th.md'
F_EXTRA = {
 # Sturdevant's 2e South Asia (Elsevier/RELX 2019). Ch.6 Dental Biomaterials: chapter author not unambiguous in the OCR contributors list; cited as the lead editors (verify against printed book). Offset 19 confirmed PDF 163 (p144), 164 (p145), 165 (p146), 166 (p147).
 'q06_stu': (STU, 19, 'Ritter et al., 2019'),
 # Summitt's 4th ed (Quintessence 2013) Ch.6 Pulpal Considerations: Hilton and Summitt (chapter opening page). Printed page numbers not visible in extract: PDF page cited.
 'q06_sum': (SUM, None, 'Hilton and Summitt, 2013'),
 # Pickard's Guide to MI Operative Dentistry (Banerjee and Watson, OUP 2015). Offset 11 confirmed PDF 102 (p91), 103 (p92).
 'q06_pkg': (PKG, 11, 'Banerjee and Watson, 2015'),
 # Marzouk, Simonton and Gross, Operative Dentistry: Modern Theory and Practice (year not printed). Ch.13 offset -1 confirmed PDF 259 (p260), 260 (p261), 261 (p262), 267 (p268).
 'q06_mz': (MZ, -1, 'Marzouk et al., n.d.'),
 # Craig and Powers (eds), Restorative Dental Materials 11th ed (Mosby 2002). Ch.20 Cements offset 9 confirmed PDF 616 (p607), 617 (p608).
 'q06_cr': (CR, 9, 'Craig and Powers, 2002'),
}
L = {
 'q06_stu_noconsensus': ('q06_stu', 'there is a general lack of consensus among authorities'),
 'q06_stu_liner05': ('q06_stu', 'Liners should not be used in layers thicker than 0.5 mm'),
 'q06_stu_caoh': ('q06_stu', 'have a very high pH (9–14), are antibacterial and promote sclerosis'),
 'q06_stu_caohbase': ('q06_stu', 'must not be used as a base because they have very poor physical properties'),
 'q06_stu_mta': ('q06_stu', 'Calcium hydroxide has largely been replaced by bioactive cements such as mineral trioxide aggregate'),
 'q06_stu_rmgi': ('q06_stu', 'They bond very predictably to dentin, provide an excellent seal and are very compatible with the pulp.'),
 'q06_stu_tooth': ('q06_stu', 'the sealing effects of the bonding agents preclude the need for traditional liners and bases'),
 'q06_stu_shallow': ('q06_stu', 'pulpal protection, other than in terms of chemical protection, is not necessary'),
 'q06_stu_mod': ('q06_stu', 'light cured RMGIs are now recommended'),
 'q06_stu_deep': ('q06_stu', 'A thickness of 0.5–1 mm of set calcium hydroxide liner is sufficient to treat a near or actual pulp exposure.'),
 'q06_stu_eug': ('q06_stu', 'eugenol has the potential to inhibit polymerization'),
 'q06_stu_base': ('q06_stu', 'A base is any substance (typically 1–2 mm) placed under a restoration'),
 'q06_stu_varnish': ('q06_stu', 'Cavity varnishes are no longer popular and have been replaced by cavity sealers.'),
 'q06_stu_sealer': ('q06_stu', 'These sealers contain both HEMA and Glutaraldehyde'),
 'q06_stu_2mm': ('q06_stu', 'the ultimate goal is to have a minimum of 2 mm of tooth structure'),
 'q06_stu_needliner': ('q06_stu', 'The need for liners is greatest with pulpally extended metallic restorations'),
 'q06_stu_amalg': ('q06_stu', 'It is no longer considered necessary to use bases to build up deep cavity preparations'),
 'q06_stu_zpcseal': ('q06_stu', 'When using zinc phosphate cement, dentin is routinely protected with a cavity sealer.'),
 'q06_sum_rdt': ('q06_sum', 'The remaining dentinal thickness (RDT), from the depth of the cavity preparation to the pulp, is the single most important factor'),
 'q06_sum_75': ('q06_sum', 'a 0.5-mm thickness of dentin reduces the effect of toxic substances on the pulp by 75% and a 1.0-mm thickness reduces the effect of toxins by 90%'),
 'q06_sum_2mm': ('q06_sum', 'Little pulpal reaction occurs when there is an RDT of 2 mm or more.'),
 'q06_sum_bact': ('q06_sum', 'significant adverse pulpal responses occur more as the result of pulpal invasion by bacteria or their toxins'),
 'q06_sum_conserve': ('q06_sum', 'Conservation of remaining tooth structure is more important to pulpal health than is replacement of lost tooth structure with a cavity liner or base.'),
 'q06_sum_base': ('q06_sum', 'Materials to replace missing dentin, used for bulk buildup'),
 'q06_sum_assist': ('q06_sum', 'reparative dentin formation is assisted, rather than stimulated'),
 'q06_sum_caohprop': ('q06_sum', 'Conventional formulations of calcium hydroxide liners have demonstrated poor physical properties.'),
 'q06_sum_gic': ('q06_sum', 'chemical bond to tooth structure and fluoride release'),
 'q06_sum_gicleak': ('q06_sum', 'Glass ionomer has been shown to reduce microleakage under amalgam'),
 'q06_stu_coats': ('q06_stu', 'coated with two thin coats of a varnish'),
 'q06_sum_sand': ('q06_sum', 'open sandwich or bonded-base restoration appears to be superior to the closed technique'),
 'q06_sum_nobase': ('q06_sum', 'Do not remove sound tooth structure to provide space for a base.'),
 'q06_sum_fract': ('q06_sum', 'lead to decreased bulk of restorative material and increased potential for restoration fracture'),
 'q06_sum_05': ('q06_sum', 'For liners under amalgam restorations, this should not exceed 0.5 mm.'),
 'q06_sum_adhseal': ('q06_sum', 'long-term clinical evidence is not strong'),
 'q06_sum_zoe': ('q06_sum', 'their use has diminished in recent years with the growing question of their benefit to pulpal health'),
 'q06_pkg_terms': ('q06_pkg', 'these terms should no longer be used, so as to avoid confusion'),
 'q06_pkg_caoh': ('q06_pkg', 'The authors cannot suggest any positive indications for their use beneath adhesive restorations as an IPC.'),
 'q06_pkg_mta': ('q06_pkg', 'high solubility, long setting time (up to 3 hours), and expense are disadvantages'),
 'q06_pkg_second': ('q06_pkg', 'Both setting calcium hydroxide cements and MTA need a second protective covering'),
 'q06_pkg_adh': ('q06_pkg', 'a separate thin layer of pulp protection is not necessary'),
 'q06_mz_ph': ('q06_mz', 'This will be in the range of a pH of 3-4 in the first hour'),
 'q06_mz_zpc15': ('q06_mz', 'At effective depth less than 1.5 mm, there will always'),
 'q06_mz_zpcth': ('q06_mz', 'In answer to the fourth question, ZPC is an excellent thermal'),
 'q06_mz_pcc': ('q06_mz', 'Yes, it is minimally irritating to the P-D organ,'),
 'q06_mz_pccth': ('q06_mz', 'Regarding the fourth question—PCC is a good thermal'),
 'q06_mz_v70': ('q06_mz', 'Nevertheless, a varnish (liner) layer can hinder the'),
 'q06_mz_vth': ('q06_mz', 'thermal or electrical insulators at any thickness used clinically.'),
 'q06_mz_weak': ('q06_mz', 'Therapeutic intermediary bases are always very weak'),
 'q06_mz_margin': ('q06_mz', 'A. Do not apply the intermediary base material on margins'),
 'q06_mz_min': ('q06_mz', 'C. Apply the minimal thickness of base material to fulfill'),
 'q06_mz_70': ('q06_mz', 'tion of 70% of the acids and irritating elements'),
 'q06_mz_zoe': ('q06_mz', 'Zinc oxide and eugenol can interfere with the setting'),
 'q06_mz_six': ('q06_mz', 'Presently, there are six materials that can be used in a variety'),
 'q06_cr_zoe': ('q06_cr', 'thermal insulating properties of the cements are excellent and are approximately the same as those for human dentin'),
}

# ---------------- Q07 Grossly mutilated vital posterior tooth ----------------
F_EXTRA.update({
 # Pickard's Guide Ch.6 Principles of management of the badly broken down tooth (Banerjee and Watson, 2015): offset 11 confirmed PDF 111 (p100), 112 (p101), 113 (p102), 117 (p106); Ch.7 PDF 133 (p122).
 'q07_pkg': (PKG, 11, 'Banerjee and Watson, 2015'),
 # Sturdevant's 2e SA Ch.14 Complex Amalgam Restorations: contributor list not unambiguous (Ritter appears on the chapter list; verify). Offset 19 confirmed PDF 394 (p375), 395 (p376), 398 (p379), 400 (p381), 401 (p382).
 'q07_stu': (STU, 19, 'Ritter et al., 2019'),
 # Summitt's 4e Amalgam Restorations chapter: Overton, Summitt and Osborne (contents page). No printed page numbers: PDF page cited.
 'q07_sum': (SUM, None, 'Overton, Summitt and Osborne, 2013'),
 # Summitt's 4e Cast Gold Restorations: Fan, Stevenson and Berry (contents page).
 'q07_fan': (SUM, None, 'Fan, Stevenson and Berry, 2013'),
 # Summitt's 4e Restoration of Endodontically Treated Teeth: Broome and Robbins (contents page).
 'q07_br': (SUM, None, 'Broome and Robbins, 2013'),
 # Marzouk Ch.11 Pin- and post-retained non-cast restorations: offset 0 confirmed PDF 206 (p206), 207 (p207), 208 (p208), 209 (p209).
 'q07_mz': (MZ, 0, 'Marzouk et al., n.d.'),
})
L.update({
 'q07_pkg_restorable': ('q07_pkg', 'Is the broken down tooth restorable?'),
 'q07_pkg_pulp': ('q07_pkg', 'pulp sensibility/vitality'),
 'q07_pkg_ovd': ('q07_pkg', 'occlusal vertical dimension (OVD) assessment to ensure that there is enough inter-occlusal space'),
 'q07_pkg_cusps': ('q07_pkg', 'the presence of solid cusps directly or diagonally opposite one another can help to support and even retain the core restoration'),
 'q07_pkg_reduce': ('q07_pkg', 'the retained, weaker cusps/walls may be reduced in height vertically and the core material overlaid'),
 'q07_pkg_subgingival': ('q07_pkg', 'The sub-gingival extent of the coronal damage.'),
 'q07_pkg_elective': ('q07_pkg', 'the need for elective RCT of a vital tooth for core retention is not normally indicated'),
 'q07_pkg_amalgam': ('q07_pkg', 'dental amalgam, due to its high compressive strength and wear resistance under occlusal loading'),
 'q07_pkg_moisture': ('q07_pkg', 'moisture control and the relative complexity of their placement technique'),
 'q07_pkg_gic': ('q07_pkg', 'unless there are at least two opposing walls of tooth tissue present'),
 'q07_pkg_pins': ('q07_pkg', 'dentine pins should not be used in modern dentistry'),
 'q07_pkg_cement': ('q07_pkg', 'self-curing adhesive luting cements to couple the cavity walls to the amalgam restoration'),
 'q07_pkg_split': ('q07_pkg', 'A split-dam technique may be required'),
 'q07_pkg_post': ('q07_pkg', 'The maximum width of the post is normally equal to one-third of the diameter of the remaining root'),
 'q07_pkg_apical': ('q07_pkg', 'at least 4 mm of residual root canal filling material remaining at the root apex'),
 'q07_pkg_perio': ('q07_pkg', 'Active periodontal disease, LOA, < 50% bone levels, grade II–III mobility'),
 'q07_pkg_adaptive': ('q07_pkg', 'adaptive matrixing'),
 'q07_pkg_indirect': ('q07_pkg', 'to protect a broken down, weakened tooth from further fracture'),
 'q07_stu_indic': ('q07_stu', 'Complex amalgam preparations should be considered when large amounts of tooth structure are missing'),
 'q07_stu_more': ('q07_stu', 'As more tooth structure is lost, more auxiliary retention is required.'),
 'q07_stu_cuspcov': ('q07_stu', 'Amalgam restorations with cusp coverage significantly increase the fracture resistance of weakened teeth'),
 'q07_stu_notfull': ('q07_stu', 'The complex amalgam restoration does not protect the tooth from fracture as effectively as a full-coverage indirect restoration.'),
 'q07_stu_twothirds': ('q07_stu', 'When the facial or lingual extension exceeds two-thirds the distance from a primary fissure towards the cusp tip'),
 'q07_stu_depth': ('q07_stu', 'The depth cuts should be a minimum of 2 mm for functional cusps and 1.5 mm for nonfunctional cusps.'),
 'q07_stu_72': ('q07_stu', 'Complex amalgam restorations that cover one or more cusps have documented longevity of 72% after 15 years'),
 'q07_stu_slot': ('q07_stu', 'A slot is a horizontal retention groove in dentin.'),
 'q07_stu_slot24': ('q07_stu', 'When loss of vertical coronal height is approximately 2–4 mm, use of slots'),
 'q07_stu_slotdim': ('q07_stu', 'should be about 1 mm wide and 1 mm deep'),
 'q07_stu_pin4': ('q07_stu', 'the loss of 4 mm or more of vertical coronal height, consideration should be given to the use of a parapulpal retention pin'),
 'q07_stu_selfthread': ('q07_stu', 'The most frequently used type of parapulpal pin is the self-threading pin.'),
 'q07_stu_pindepth': ('q07_stu', 'Recommended pinhole depth is generally accepted to be 2 mm.'),
 'q07_stu_craze': ('q07_stu', 'may create craze lines or fractures and internal stresses in dentin'),
 'q07_stu_control': ('q07_stu', 'Control restorations in teeth that have a questionable pulpal or periodontal prognosis'),
 'q07_stu_found': ('q07_stu', 'prefabricated posts and cast post/cores are used to provide additional retention for the foundation material in endodontically treated teeth'),
 'q07_sum_bonded': ('q07_sum', 'There is now more than adequate evidence that properly bonded amalgam restorations will be as successful as pin-retained amalgam restorations.'),
 'q07_sum_reduce': ('q07_sum', 'At present, it is still advisable to reduce severely weakened cusps for replacement and protection with a strong restorative material.'),
 'q07_sum_additive': ('q07_sum', 'Pins and bonding can have an additive effect'),
 'q07_sum_selfcure': ('q07_sum', 'it is important to use a self-curing or chemically activated bonding resin'),
 'q07_sum_apin': ('q07_sum', 'adhesive bonding, an amalgapin, or a segment of a circumferential slot may be indicated'),
 'q07_sum_apin2': ('q07_sum', 'provided by amalgapins is similar to that provided by pins'),
 'q07_sum_apin3': ('q07_sum', 'a depth of 1.5 to 2.0 mm is adequate for amalgapins'),
 'q07_sum_pinrisk': ('q07_sum', 'crazing of tooth structure, perforation into the pulp or periodontium, and weakening of the amalgam restoration over pins'),
 'q07_sum_dam': ('q07_sum', 'A rubber dam should be in place when pin channels are prepared'),
 'q07_sum_dej': ('q07_sum', 'Pin channels should be initiated at least 0.5 mm from the DEJ'),
 'q07_fan_onlay': ('q07_fan', 'an onlay or another extracoronal restoration should be considered to protect the cusps of the tooth'),
 'q07_fan_stiff': ('q07_fan', 'decrease tooth stiffness by 50%'),
 'q07_fan_gold': ('q07_fan', 'provide a splinting effect and greater resistance to cuspal movement'),
 'q07_br_struct': ('q07_br', 'Perhaps the most important factor related to the survivability of an endodontically treated tooth is the amount of coronal and radicular tooth structure that remains prior to restoration.'),
 'q07_br_ferrule': ('q07_br', 'a ferrule of only 1.0 mm in vertical height doubles the resistance to fracture of a tooth without remaining coronal tooth structure'),
 'q07_br_opt': ('q07_br', 'Optimal beneficial effect can be expected from a ferrule of at least 1.5 to 2.0 mm of vertical height.'),
 'q07_br_4mm': ('q07_br', 'at least 4 mm of sound supra-alveolar tooth structure is necessary for mechanical stability and periodontal health'),
 'q07_br_bw': ('q07_br', 'has been estimated to be approximately 2 mm'),
 'q07_br_cl': ('q07_br', 'crown lengthening surgery are utilized to create more available vertical tooth'),
 'q07_br_longer': ('q07_br', 'Ferrule length was found to be more important than post length'),
 'q07_mz_misc': ('q07_mz', 'It is a misconception that they serve to reinforce or improve'),
 'q07_mz_young': ('q07_mz', 'Frequently, it is necessary to place a transitional restoration in badly broken down teeth'),
 'q07_mz_prog': ('q07_mz', 'In teeth with questionable prognosis endodontically or peri'),
})

# ---------------- Q08 Management of midline diastema ----------------
GOLD = O + 'Esthetics_in_Dentistry_Goldstein.md'
ALANI = O + 'Adhesive_Techniques_in_Restorative_Dentistry_Alani_Patel.md'
F_EXTRA.update({
 # Goldstein's Esthetics in Dentistry 3rd ed (Wiley 2018) Ch.26 Restorative Treatment of Diastema: Hammond, Frazier, Oquendo and Goldstein (chapter opening page). Offset 35 confirmed PDF 877 (p842), 878 (p843), 879 (p844), 881 (p846), 884 (p849), 886 (p851).
 'q08_gold': (GOLD, 35, 'Hammond et al., 2018'),
 # Alani and Patel, Adhesive Techniques in Restorative Dentistry (Springer BDJ Clinician's Guides, 2025 copyright line) Ch.4. Offset 21 confirmed PDF 123 (p102), 124 (p103), 125 (p104), 129 (p108).
 'q08_al': (ALANI, 21, 'Alani and Patel, 2025'),
})
L.update({
 'q08_gold_50': ('q08_gold', 'approximately 50% of all children between 6 and 8 years old exhibit maxillary midline spaces'),
 'q08_gold_6': ('q08_gold', 'except for approximately 6% that'),
 'q08_gold_table': ('q08_gold', 'Hereditary Factors Developmental Factors Congenitally missing teeth Habits Tooth/jaw size discrepancy Periodontal disease Supernumerary teeth Tooth loss Frenal attachments Posterior bite collapse Tooth shape Occlusal trauma'),
 'q08_gold_super': ('q08_gold', 'unerupted supernumerary teeth can create a diastema by their position between the roots of other teeth'),
 'q08_gold_habit': ('q08_gold', 'Among the most common developmental causes of diastemata are habits, one of which is tongue thrusting.'),
 'q08_gold_frenum': ('q08_gold', 'The presence of fibrous frenal attachments (often found in the maxillary midline) can result in a persistent midline diastema'),
 'q08_gold_timing': ('q08_gold', 'to determine the appropriate timing for frenal resection'),
 'q08_gold_cause': ('q08_gold', 'one should attempt to identify and treat the underlying cause(s) if possible and applicable'),
 'q08_gold_perio': ('q08_gold', 'predictably with restorations alone if alveolar bone has been lost and the teeth are mobile'),
 'q08_gold_measure': ('q08_gold', 'the width of each tooth adjacent to the space, the width of the space, and the width-to-length ratio of these teeth'),
 'q08_gold_ratio': ('q08_gold', 'ranges from 72% to 81%'),
 'q08_gold_first': ('q08_gold', 'Use of directly bonded composite resin is considered by many to be the first line of treatment for a single diastema'),
 'q08_gold_adv': ('q08_gold', 'maximum conservation of tooth structure, since mechanical tooth preparation is often unnecessary'),
 'q08_gold_bleach': ('q08_gold', 'bonding being delayed for 10–14 days following completion of bleaching'),
 'q08_gold_ortho': ('q08_gold', 'Orthodontics requires the use of appliances, which means a more complex, longer, and often more expensive treatment.'),
 'q08_gold_prosth': ('q08_gold', 'Prosthodontics requires indirect and more invasive procedures'),
 'q08_gold_sect': ('q08_gold', 'Sectional veneers enable the diastema to be closed with minimal or no tooth preparation'),
 'q08_gold_goals': ('q08_gold', 'The specific goals of treating diastemata remain unchanged regardless of the technique used'),
 'q08_gold_mock': ('q08_gold', 'chairside application of tooth-colored wax or unbonded composite resin'),
 'q08_gold_combo': ('q08_gold', 'Orthodontics, operative (direct restorative) dentistry, prosthodontics, or combinations of these therapies'),
 'q08_al_multi': ('q08_al', 'The aetiology of the spacing is multifactorial'),
 'q08_al_ortho': ('q08_al', 'orthodontics could be considered to reduce spacing to make closure with a restoration more amenable'),
 'q08_al_frenal': ('q08_al', 'Soft tissue factors such as thick and low frenal attachments may also require assessment'),
 'q08_al_large': ('q08_al', 'should be considered here to fully close or reduce the size of the diastema'),
})

# ---------------- Q09 Intermediate restorations ----------------
PHI = O + 'Phillips_Science_of_Dental_Materials.md'
BP = O + 'A_Clinical_Guide_to_Applied_Dental_Materials.md'
F_EXTRA.update({
 # Phillips' Science of Dental Materials 12th ed (Anusavice, Shen, Rawls eds; year not printed in the extract). Ch.14 Dental Cements: contributor list gives Carolyn Primus and Chiayi Shen (verify against printed book). Offset 16 confirmed PDF 347 (p331), 348 (p332).
 'q09_phi': (PHI, 16, 'Primus and Shen, n.d.'),
 # Same book, glossary (printed page numbers not visible): cited to the editors.
 'q09_phig': (PHI, None, 'Anusavice, Shen and Rawls, n.d.'),
 # Bonsor and Pearson, A Clinical Guide to Applied Dental Materials (Elsevier 2013, copyright line). Ch.12 cements; printed pages not visible: PDF page cited.
 'q09_bp': (BP, None, 'Bonsor and Pearson, 2013'),
 # Sturdevant's 2e SA Ch.14 (see q07_stu note). Offset 19 confirmed PDF 395 (p376), 396 (p377); foundation section PDF 409-411 region checked by locator.
 'q09_stu': (STU, 19, 'Ritter et al., 2019'),
 # Marzouk Ch.11 offset 0 confirmed PDF 206 (p206), 207 (p207).
 'q09_mz': (MZ, 0, 'Marzouk et al., n.d.'),
})
L.update({
 'q09_phig_def': ('q09_phig', 'Intermediate restoration—A tooth filling placed or prosthesis that is cemented for a limited time'),
 'q09_phig_def2': ('q09_phig', 'designed to seal a tooth and maintain its position until a long-term restoration is produced'),
 'q09_phi_types': ('q09_phi', '(III) temporary fillings and thermal insulating bases; and (IV) intermediate fillings'),
 'q09_phi_weeks': ('q09_phi', 'Temporary ZOE restorations are expected to last a few weeks at most.'),
 'q09_phi_seal': ('q09_phi', 'They seal the dentinal tubules surprisingly well against the ingress of oral fluids'),
 'q09_phi_pulp': ('q09_phi', 'and should not be used directly on a pulp'),
 'q09_phi_year': ('q09_phi', 'When ZOE cement is mixed to a stiff puttylike consistency, it serves effectively as an intermediate restorative material for at least a year.'),
 'q09_phi_eug': ('q09_phi', 'Residual free eugenol interferes with the proper setting of resin-based composites or resin cements'),
 'q09_phi_mpa': ('q09_phi', 'compressive strengths ranging from 3 to 55 MPa'),
 'q09_phi_eba': ('q09_phi', 'One system substitutes orthoethoxybenzoic acid (EBA) for part of the eugenol liquid, and includes alumina in the powder.'),
 'q09_phi_gic': ('q09_phi', 'non-stress-bearing restorations, and intermediate restorations'),
 'q09_bp_irm': ('q09_bp', 'IRM (Intermediate Restorative Material)'),
 'q09_bp_wear': ('q09_bp', 'It also has high wear resistance and so temporized teeth can be maintained in the correct occlusal relationship.'),
 'q09_bp_caries': ('q09_bp', 'The use of this material is indicated in patients with high caries rates and with many teeth requiring stabilization prior to definitive restoration.'),
 'q09_bp_buildup': ('q09_bp', 'It can also be used to build up badly destroyed teeth'),
 'q09_bp_endo': ('q09_bp', 'capable of maintaining a good coronal seal is particularly desirable while an endodontic procedure is being performed'),
 'q09_bp_gic': ('q09_bp', 'Long-term intermediate restoration'),
 'q09_bp_diss': ('q09_bp', 'Where the cement will be exposed to oral and tissue fluids as it will slowly dissolve'),
 'q09_bp_comp': ('q09_bp', 'Where a resin composite-containing material may be used in future'),
 'q09_stu_uncertain': ('q09_stu', 'definitive treatment is uncertain;'),
 'q09_stu_several': ('q09_stu', 'several teeth require immediate attention for control of caries lesions'),
 'q09_stu_prog': ('q09_stu', 'prognosis is questionable.'),
 'q09_stu_pulp': ('q09_stu', 'protect the pulp from the oral cavity'),
 'q09_stu_interim': ('q09_stu', 'as interim restorations for teeth that require elaborate occlusal alterations'),
 'q09_mz_trans': ('q09_mz', 'prior to endodontic or orthodontic treatment'),
 'q09_mz_build': ('q09_mz', 'act as build-ups for rubber dam application or band attachment'),
})

# ---------------- Q10 Thermal sensation just after restoration ----------------
F_EXTRA.update({
 # Summitt's 4e Ch.6 Pulpal Considerations (Hilton and Summitt); no printed page numbers visible.
 'q10_sum': (SUM, None, 'Hilton and Summitt, 2013'),
 # Summitt's 4e Direct Posterior Esthetic Restorations (Hilton and Broome, contents page).
 'q10_sum11': (SUM, None, 'Hilton and Broome, 2013'),
 # Summitt's 4e Adhesion to Enamel and Dentin (Breschi, Ferracane, Cadenaro, Mazzoni, Hilton; contents page).
 'q10_sumad': (SUM, None, 'Breschi et al., 2013'),
 # Sturdevant's 2e SA Ch.6/12/15 (Ritter et al. as lead editors; chapter authors not confirmed, verify). Offset 19 confirmed PDF 163-168 (Ch.6) and PDF 434 vs printed pages not re-checked for Ch.15.
 'q10_stu': (STU, 19, 'Ritter et al., 2019'),
 # Craig and Powers 11th ed (2002) Ch.3 offset 11 confirmed PDF 60 (p49), 62 (p51), 63 (p52).
 'q10_cr': (CR, 11, 'Craig and Powers, 2002'),
 # Marzouk Ch.13 offset -1 (see q06_mz).
 'q10_mz': (MZ, -1, 'Marzouk et al., n.d.'),
})
L.update({
 'q10_sum_base': ('q10_sum', 'Prevention of postoperative thermal sensitivity has long been a rationale for the placement of cavity bases beneath metallic restorations.'),
 'q10_sum_6mo': ('q10_sum', 'by 6 months postoperatively, few patients had thermal sensitivity regardless of whether a cavity base had been placed'),
 'q10_sum_30d': ('q10_sum', 'almost all describe it as minor, and it has almost always disappeared within 30 days'),
 'q10_sum_over': ('q10_sum', 'the prevalence and magnitude of this problem have likely been overestimated'),
 'q10_sum_shock': ('q10_sum', 'sensitivity is the result of direct thermal shock to the pulp via temperature changes transferred from the oral cavity through the restorative material'),
 'q10_sum_comp': ('q10_sum', 'resin composite exhibits such low thermal diffusivity that a thermal insulating base should be unnecessary'),
 'q10_sum_075': ('q10_sum', 'its thickness should be restricted to no more than 0.75 mm'),
 'q10_sum_hydro': ('q10_sum', 'temperature sensitivity is based on pulpal hydrodynamics'),
 'q10_sum_cold': ('q10_sum', 'Cold temperatures cause a sudden contraction of this fluid, resulting in a rapid increase in the flow, which is perceived by the patient as pain.'),
 'q10_sum_seal': ('q10_sum', 'The operative factor in reducing sensitivity to thermal change thus becomes effective sealing of dentinal tubules rather than placement of an insulating material of a certain thickness.'),
 'q10_sum_deep': ('q10_sum', 'This may explain why deeper restorations are sometimes associated with more problems of sensitivity.'),
 'q10_sum11_shrink': ('q10_sum11', 'the most commonly accepted theories relate to polymerization shrinkage'),
 'q10_sum11_gap': ('q10_sum11', 'Gap formation also allows a slow, continuous outflow of dentinal fluid from the pulp through the tubules to the gap.'),
 'q10_sum11_cusp': ('q10_sum11', 'Contraction forces of polymerization shrinkage may also result in cuspal deformation, with resultant cracking and crazing of remaining tooth structure'),
 'q10_sum11_flex': ('q10_sum11', 'Flexure of resin composite under an occlusal load may cause hydraulic pressure in the tubular fluid'),
 'q10_sum11_twice': ('q10_sum11', 'patients who experience postoperative sensitivity within 1 month of posterior resin composite restoration placement are about twice as likely to have that restoration fail within 5 years'),
 'q10_sum11_gi': ('q10_sum11', 'use of a glass-ionomer liner on dentin cavity surfaces has been shown to significantly reduce postoperative sensitivity compared to use of a dentin adhesive alone'),
 'q10_sumad_perm': ('q10_sumad', 'Postoperative sensitivity may also result from increased dentin permeability after etching.'),
 'q10_stu_multi': ('q10_stu', 'the phenomenon of postoperative sensitivity is multifactorial and complex, and not due to thermal conductivity alone'),
 'q10_stu_2mm': ('q10_stu', 'the thickness of remaining dentin and the thickness of the base or liner should be at least 2 mm'),
 'q10_stu_rmgi': ('q10_stu', 'a RMGI liner should be placed to reduce postoperative sensitivity'),
 'q10_stu_sea': ('q10_stu', 'recent clinical studies have shown no relationship between the type of adhesive and the occurrence of postoperative sensitivity'),
 'q10_stu_gi': ('q10_stu', 'sensitivity is likely related to technique (e.g. overdrying the prepared tooth) or contamination of the setting cement by saliva'),
 'q10_stu_amalg': ('q10_stu', 'Temperature gradients (amalgam is an excellent thermal conductor) also may result in rapid fluid movement in the dentinal tubules'),
 'q10_cr_metal': ('q10_cr', 'a large gold or amalgam filling or crown in proximity to the pulp may cause the patient considerable discomfort when hot or cold foods produce temperature changes'),
 'q10_cr_mitig': ('q10_cr', 'this effect is mitigated when adequate tooth tissue remains or nonmetallic substances are placed between the tooth and filling for insulation'),
 'q10_mz_desic': ('q10_mz', 'Heat or air desiccation of vital dentin, by eliminating fluids'),
 'q10_mz_therm': ('q10_mz', 'Examples of thermal stresses are temperature cycling in the'),
})
