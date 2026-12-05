# Locators for Q01 "Pit and fissure sealants." (10m; absorbs 10m and 5m wordings). All keys prefixed q01_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
O = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Modern Operative Dentistry (Torres ed; Springer 2020). Ch.16 Borges, Torres and Schlueter, 'Pit and Fissures Sealants' section 16.3. Offset 6 confirmed at PDF 637 (printed 631), 648 (642), 649 (643).
 'q01_mod': (O+'Modern_Operative_Dentistry.md', 6, 'Borges et al., 2020'),
 # Sturdevant's 2e South Asia (Elsevier/RELX 2019, adaptation of Ritter, Boushell, Walter 7e). Ch.2 has several contributors (Ritter, Boushell, Eidson, Gopikrishna ...): cited as Ritter et al. Offset 19 confirmed at PDF 85 (printed 66), 86 (67), 87 (68).
 'q01_stu': (O+'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al., 2019'),
 # Summitt's Fundamentals 4e (Hilton, Ferracane, Broome eds). Sealant section PDF 585-588 is Ch.11 'Direct Posterior Esthetic Restorations' (Hilton and Broome per Contents; Fig 11-12..11-14). No printed page numbers in the file: PDF page only.
 'q01_sum': (O+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Hilton and Broome, 2013'),
 # Summitt 4e Ch.5 'Caries Management: Diagnosis and Treatment Strategies' (Amaechi, van Amerongen, van Loveren, Kidd per Contents), PDF 261 only; PDF page only.
 'q01_sum5': (O+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Amaechi et al., 2013'),
 # Pickard's Guide to MI Operative Dentistry 10e (Banerjee and Watson, OUP 2015). Offset 11 confirmed at PDF 67 (printed 56), 68 (57), 141 (130).
 'q01_pic': (O+'Pickards_Guide_to_Minimally_Invasive_Operative_Dentistry.md', 11, 'Banerjee and Watson, 2015'),
 # Mount et al (eds) Preservation and Restoration of Tooth Structure 3e (Wiley 2016). Ch.14 Seow and Ngo. Offset 16 confirmed at PDF 244 (228), 245 (229), 246 (230).
 'q01_mou': (O+'Preservation_and_Restoration_of_Tooth_Structure_Mount.md', 16, 'Seow and Ngo, 2016'),
 # Craig's Restorative Dental Materials 14e (Sakaguchi, Ferracane, Powers eds; Elsevier 2019). Ch.8 'Preventive and Intermediary Materials': contributors list gives Ch.8 to Ferracane and to Sakaguchi (no chapter byline printed; verify against the printed book). Offset 11 confirmed at PDF 134 (123), 135 (124), 136 (125).
 'q01_cra': (O+'Craigs_Restorative_Dental_Materials.md', 11, 'Ferracane and Sakaguchi, 2019'),
 # Craig and Powers (eds), Restorative Dental Materials 11e, Ch.8 'Preventive Materials' by Dennison and Craig (Contents) (Mosby; copyright line OCR 'O 2002'). Offset 9 confirmed at PDF 215 (206), 216 (207), 217 (208). Two-column OCR interleaves some lines.
 'q01_c11': (O+'Restorative_Dental_Materials_Craig_Michigan_11th.md', 9, 'Dennison and Craig, 2002'),
 # McCabe and Walls, Applied Dental Materials 9e (Blackwell 2008). Offset 9 confirmed at PDF 236 (227), 237 (228).
 'q01_mcc': (O+'Applied_Dental_Materials_McCabe_Walls_9th.md', 9, 'McCabe and Walls, 2008'),
 # Kidd and Fejerskov, Essentials of Dental Caries 4e (OUP 2016). Offset 13 confirmed at PDF 119 (106), 120 (107), 121 (108).
 'q01_kid': (O+'Essentials_of_Dental_Caries_4th.md', 13, 'Kidd and Fejerskov, 2016'),
 # Powers and Wataha, Dental Materials: Properties and Manipulation 10e (Elsevier/Mosby 2013). Ch.3. Offset 12 confirmed at PDF 42 (printed 30), 44 (32).
 'q01_pow': (O+'Powers_Wataha_Dental_Materials_Properties_and_Manipulation.md', 12, 'Powers and Wataha, 2013'),
}
M, S, SU, P, MO, C, C11, MC, K, PW, SU5 = ('q01_mod','q01_stu','q01_sum','q01_pic','q01_mou','q01_cra','q01_c11','q01_mcc','q01_kid','q01_pow','q01_sum5')
L = {
 'q01_def':   (M, 'create a physical barrier between the occlusal surface and oral environment'),
 'q01_anat':  (M, 'Even if the occlusal surfaces constitute only 12.5% of all tooth surfaces, approximately 50% of all caries lesions in school children occur at these surfaces'),
 'q01_coal':  (S, 'Pits and fissures typically result from an incomplete coalescence of enamel and are particularly prone to caries'),
 'q01_fl':    (S, 'they are less effective in preventing pit-and-fissure caries'),
 'q01_mech':  (S, 'sealants mechanically fill pits and fissures with a resin-based polymer'),
 'q01_gicb':  (P, 'GICs can be used to bond chemically to the 10% polyacrylic acid-conditioned enamel surface'),
 'q01_gicf':  (P, 'but do leach fluoride ions'),
 'q01_hist':  (C11, 'A technique termed occlusal sealing was introduced in 1965'),
 'q01_cya':   (C11, 'use of methyl-2-cyanoacrylate'),
 'q01_uv':    (MC, 'One of the most popular materials in use until a few years ago was activated using ultraviolet radiation'),
 'q01_vis':   (MC, 'replaced by products which are activated by light within the visible range'),
 'q01_cls':   (M, 'Mostly resin-based sealants are recommended, either as unfilled resin formulations or flowable composites'),
 'q01_bis':   (M, 'They contain traditional monomers, such as BisGMA and UDMA'),
 'q01_var':   (MO, 'mode of setting initiation (chemical or light cure)'),
 'q01_nodiff':(MO, 'There is no evidence to suggest that these variations have an influence on clinical performance'),
 'q01_nofl':  (M, 'fluoride release by the resin-based sealants is minimal and there is no advantage over the sealants without fluoride'),
 'q01_flow':  (M, 'can be used as pit and fissure sealants'),
 'q01_flowadh':(M, 'The use of an adhesive system after etching is a prerequisite in case of the usage of a flowable composite'),
 'q01_gic_int':(M, 'GICs are generally used in terms of a temporary treatment'),
 'q01_gic_op': (MO, 'GIC is the material of choice when sealing partially erupted teeth, with the operculum still present'),
 'q01_rmgic': (M, 'glass ionomer cements (RMGIC) can be used'),
 'q01_gic_ret':(C, 'have shown significantly lower retention rates than resin sealants but greater fluoride deposition'),
 'q01_ind1':  (S, 'Caries-free pits and fissures'),
 'q01_ind2':  (S, 'Incipient lesions in enamel not extending to the DEJ'),
 'q01_ind3':  (M, 'indicated for patients at high caries risk and/or presenting teeth with active occlusal incipient lesion'),
 'q01_risk':  (M, 'people with hypomineralized teeth, fixed orthodontic appliances, general health problems, manual disabilities, and xerostomia'),
 'q01_low':   (P, 'FS are not generally indicated'),
 'q01_noabs': (M, 'Except for a proven allergy, there are no absolute contraindications for a fissure sealant'),
 'q01_rel':   (M, 'can be judged as a relative contraindication'),
 'q01_rel2':  (M, 'The presence of a cavitation into dentin, an inadequate moisture control, and deciduous teeth, which will exfoliate soon'),
 'q01_coalesced': (S, 'Well-coalesced fossae and easily cleaned grooves'),
 'q01_t1':    (M, 'Proper isolation of teeth, preferably with rubber dam'),
 'q01_t2':    (M, 'Cleaning of tooth surface with pumice and prophylaxis brush'),
 'q01_t2b':   (M, 'Oily or fluoridated prophylaxis pastes have to be avoided since they may hinder the enamel acid etching'),
 'q01_t3':    (M, 'Etching of the surface with 35–37% phosphoric acid gel for at least 30 s'),
 'q01_t3b':   (M, 'Thorough rinsing with air/water spray until complete removal of the acid for at least 20 s'),
 'q01_frost': (M, 'the surface should have a chalky/frosty-white appearance'),
 'q01_beyond':(M, 'The material should never be applied beyond the etched enamel because no bonding would be obtained'),
 'q01_t4':    (M, 'taking care not to incorporate bubbles into the sealant material'),
 'q01_cure':  (M, 'light-cured for 20–40 s'),
 'q01_self':  (M, 'The curing time is about 3 min'),
 'q01_t5':    (M, 'Evaluating of the entire surface of the sealant with a dental probe to ensure its integrity'),
 'q01_occ':   (M, 'evaluation of the occlusion using an occlusion foil'),
 'q01_stu_et':(S, 'etched with 37% phosphoric acid gel for 15–30 s'),
 'q01_stu_cu':(S, 'The sealant is light-activated for 15 s'),
 'q01_surv':  (M, 'up to 90% after 1 year, 80–93% after 2 years, 41–87% after 3 years, 70% after 4 years, and 39% after 9 years'),
 'q01_red':   (M, 'sealed permanent molars presented up to 73–84% less caries lesions after 2 years compared to the non-sealed molars'),
 'q01_fail':  (SU, 'sealants tend to fail at a rate of 5% to 10% per year'),
 'q01_total': (SU, 'The key to resin sealant success in preventing caries lesions is total retention of the sealant'),
 'q01_sal':   (M, 'Salivary contamination during sealant placement is the most common cause of failure of the technique'),
 'q01_part':  (M, 'the areas below the partially retained material will hardly come into contact with saliva and fluorides'),
 'q01_site':  (SU, 'Mandibular teeth show higher retention rates than maxillary teeth; premolars show higher retention rates than molars'),
 'q01_recall':(SU, 'Annual recall of patients and repair of partially or totally lost sealants improves effectiveness'),
 'q01_fol':   (M, 'periodic visits to the dentist are important so that the sealant margins and integrity can be re-evaluated'),
 'q01_adv1':  (S, 'They provide an alternative to tooth preparation and restoration techniques for elimination of caries prone pits and fissures'),
 'q01_adv2':  (SU5, 'No irreversible interventions are necessary'),
 'q01_cost':  (M, 'Sealants are considered a valuable and low-cost preventive measure'),
 'q01_comb':  (M, 'it has to be ideally used in combination with patient education, effective personal oral hygiene, rational use of fluorides, and regular dental visits'),
 'q01_over':  (M, 'sealing all occlusal surfaces to hinder the caries development is considered nowadays as unacceptable'),
 'q01_overk': (K, 'this automatic sealing approach is over treatment and not cost-effective'),
 'q01_primary':(S, 'Sealants should be used primarily for the prevention of caries rather than for the treatment of existing caries lesions'),
 'q01_pow_ct':(PW, 'on occlusal surfaces where pits and fissures do not exist, on teeth that have been free of caries for several years'),
}
