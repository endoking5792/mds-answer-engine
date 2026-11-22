# Locators for P2 "Post-restoration (postoperative) sensitivity: causes, prevention and management" (10m, predicted). All keys prefixed p2_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Summitt's 4th ed (Hilton, Ferracane, Broome eds; Quintessence 2013): no printed page numbers, offset None. Chapter authors not resolved: cited by editors.
 'p2_su': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Hilton and Broome, 2013 (Direct Posterior Esthetic Restorations, pdf 564+)'),
 'p2_sub': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Breschi et al., 2013 (Adhesion to Enamel and Dentin, pdf 423+)'),
 'p2_suv': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Vargas et al., 2013 (Direct Anterior Restorations, pdf 506+)'),
 'p2_suf': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Fan et al., 2013 (Cast Gold Restorations, pdf 1030+)'),
 'p2_sk': (B+'Textbook_of_Conservative_and_Restorative_Dentistry.md', 19, 'Sikri, 2020'),
 # Sturdevant's 2nd South Asia ed (2019). Offset 19 confirmed at PDF 153 (134), 168 (149), 169 (150), 440 (421), 562 (543). Several contributors per chapter: cited by editors (verify against printed book).
 'p2_st': (B+'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al., 2019'),
 # Cohen's Pathways of the Pulp 12th ed (Hargreaves and Berman eds, Elsevier 2021) Ch.14 Pulp reactions to caries and dental procedures, Fouad and Levin. PDF markers 1831+; printed page numbers not in the chapter file: offset None.
 'p2_co': (T+'Cohen_s_Pathways_of_the_Pulp_12th_edi_Louis_H_Berman_Chapterwise/14_14_Pulp_reactions_to_caries_and_dental_procedures.md', None, 'Fouad and Levin, 2021'),
 # Torres (ed) Modern Operative Dentistry (Springer 2020) Ch.18 Dentin Hypersensitivity and Cracked Teeth, Bresciani, Torres and Wiegand. Offset 6 confirmed at PDF 706 (700), 707 (701), 708 (702).
 'p2_mo': (B+'Modern_Operative_Dentistry.md', 6, 'Bresciani et al., 2020'),
}
L = {
 'p2_su_desc': ('p2_su', 'This is often described by the patient as discomfort to cold or to biting pressure'),
 'p2_su_rate': ('p2_su', 'Earlier clinical research noted postoperative sensitivity rates as high as 29% following placement of the restorations'),
 'p2_su_dimin': ('p2_su', 'reports of postoperative sensitivity have diminished with improvements in dentin adhesives'),
 'p2_su_gap': ('p2_su', 'polymerization shrinkage results in formation of a gap, which allows bacterial penetration and fluid flow within it'),
 'p2_su_fluid': ('p2_su', 'Cold or other stimuli may cause a contraction of fluid in the gap, leading to a sudden, rapid outflow of tubular fluid'),
 'p2_su_cusp': ('p2_su', 'Contraction forces of polymerization shrinkage may also result in cuspal deformation'),
 'p2_su_flex': ('p2_su', 'Flexure of resin composite under an occlusal load may cause hydraulic pressure in the tubular fluid'),
 'p2_su_twice': ('p2_su', 'within 1 month of posterior resin composite restoration placement are about twice as likely to have that restoration fail within 5 years'),
 'p2_su_etch': ('p2_sub', 'Postoperative sensitivity may also result from increased dentin permeability after etching'),
 'p2_su_pre': ('p2_sub', 'the pre-etching of dentin before the application of one-step adhesives should be avoided'),
 'p2_su_sea1': ('p2_sub', 'While their use has been associated with lower postoperative sensitivity than that of etch-and-rinse adhesives'),
 'p2_su_sea2': ('p2_sub', 'other research has shown no difference between self-etching and etch-and-rinse adhesive systems in terms of postoperative sensitivity'),
 'p2_su_base': ('p2_su', 'by 6 months postoperatively, few patients had thermal sensitivity regardless of whether a cavity base had been placed'),
 'p2_su_amadh': ('p2_su', 'numerous controlled clinical trials have failed to demonstrate a decrease in postoperative sensitivity with the use of adhesive agents under amalgam restorations'),
 'p2_su_open': ('p2_suv', 'the open sandwich technique reduces postoperative sensitivity and provides protection of dentin margins from demineralization'),
 'p2_su_bact': ('p2_suf', 'The rationale is that bacteria are a primary cause of postoperative sensitivity'),
 'p2_su_desens': ('p2_su', 'Another approach is to use desensitizing agents, usually including hydroxyethyl methacrylate (HEMA)'),
 'p2_su_rebond': ('p2_su', 'including the rebonding procedure described later in this chapter, will help to reduce this problem'),
 'p2_su_zn': ('p2_suf', 'is sometimes associated with postoperative sensitivity'),
 'p2_su_warn': ('p2_su', 'allows the practitioner to forewarn the patient of this possibility'),
 'p2_st_agg': ('p2_st', 'Aggressive tooth preparation (inadequate use of cool- ant systems, inefficient cutting instruments)'),
 'p2_st_adh': ('p2_st', 'Incorrect use of adhesive systems'),
 'p2_st_liner': ('p2_st', 'Not using a liner/base when indicated'),
 'p2_st_micro': ('p2_st', 'Formation of microgaps secondary to excessive polym- erization shrinkage stress, particularly in situations of high C-factor'),
 'p2_st_fin': ('p2_st', 'Aggressive finishing of the restoration'),
 'p2_st_sol': ('p2_st', 'Use a desensitizer solution after dentin acid etching'),
 'p2_st_multi': ('p2_st', 'the phenomenon of postoperative sensitivity is multifac- torial and complex, and not due to thermal conductivity alone'),
 'p2_st_rmgi': ('p2_st', 'a RMGI liner should be placed to reduce postoperative sensitivity'),
 'p2_st_gi': ('p2_st', 'this sensitivity is likely related to technique (e.g. overdrying the prepared tooth) or contamination of the setting cement by saliva'),
 'p2_st_sea': ('p2_st', 'recent clinical studies have shown no relationship between the type of adhesive and the oc- currence of postoperative sensitivity'),
 'p2_st_gluma': ('p2_st', 'the operative technique might be more relevant to prevent postop- erative sensitivity than the use of the glutaraldehyde-based desensitizer'),
 'p2_st_incr': ('p2_st', 'These restorations should be placed in anatomical incre- ments so that the material can shrink freely in one direction'),
 'p2_co_depth': ('p2_co', 'postoperative sensitivity was related to the depth of the cavity but not to the presence or absence of liners or bases'),
 'p2_co_cool': ('p2_co', 'crown preparations without coolants have been shown to dramatically reduce'),
 'p2_co_sea': ('p2_co', 'studies have shown no significant differences between the two adhesive systems in long-term in vitro bond strength, postoperative sensitivity'),
 'p2_mo_occl': ('p2_mo', 'comprises the occlusion of dentinal tubules or nerve desensitiza- tion'),
 'p2_mo_k': ('p2_mo', 'Nerve desensitization is induced by agents containing potassium salts'),
 'p2_mo_varn': ('p2_mo', 'Varnishes form a water- proof film on the surface leading to some physical occlusion of the dentinal tubules'),
 'p2_sk_prep': ('p2_sk', 'Sensitivity due to cavity preparation'),
 'p2_sk_cause': ('p2_sk', 'Exerting excessive pressure – Bur eccentricity (abnormal vibrations)'),
 'p2_sk_rest': ('p2_sk', 'Leakage – Improper bonding procedure – Abnormal cuspal stresses – Improper cementation of indirect restorations'),
 'p2_sk_am': ('p2_sk', 'Delayed expansion: Peculiar to zinc-containing alloys'),
 'p2_sk_hyper': ('p2_sk', 'Hyperocclusion: Leads to inflammation of the apical periodontium'),
 'p2_sk_prot': ('p2_sk', 'Inadequate pulp protection: Amalgam is a good conductor of heat'),
}
