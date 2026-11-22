# Locators for P3 "Selection criteria: direct versus indirect restoration for a large posterior cavity" (10m, predicted). All keys prefixed p3_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Sikri, Indirect Restorations in Dental Practice 2nd ed (first eBook edition 2017), Ch.1 Decision Making in Indirect Restorations. No printed page numbers visible: offset None.
 'p3_sk': (B+'Indirect_Restorations_Sikri.md', None, 'Sikri, 2017 (first eBook edition; 2nd ed)'),
 # Summitt's 4th ed (Hilton, Ferracane, Broome eds; Quintessence 2013): no printed page numbers, offset None. Chapter authors not resolved: cited by editors.
 'p3_su': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Hilton and Broome, 2013 (Direct Posterior Esthetic Restorations, pdf 564+)'),
 'p3_suf': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Fan et al., 2013 (Cast Gold Restorations, pdf 1030+)'),
 'p3_sue': (B+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Fasbinder et al., 2013 (Esthetic Inlays and Onlays, pdf 983+)'),
 # Sturdevant's 2nd South Asia ed (2019). Offset 19 confirmed at PDF 395 (376), 396 (377), 514, 515, 653 (634). Contributors listed jointly: cited by editors (verify against printed book).
 'p3_st': (B+'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al., 2019'),
 # Alani and Patel, Adhesive Techniques in Restorative Dentistry (Springer 2025) Ch.6. Offset 23 confirmed at PDF 216 (193), 217 (194), 218 (195), 223 (200).
 'p3_al': (B+'Adhesive_Techniques_in_Restorative_Dentistry_Alani_Patel.md', 23, 'Alani and Patel, 2025'),
}
L = {
 'p3_sk_fac': ('p3_sk', 'size of the lesion, endodontic/periodontic condition, patient’s own compliance and performance, aesthetics and also the competence of the operator'),
 'p3_sk_small': ('p3_sk', 'where lesion is small and can easily be restored with direct restorative materials'),
 'p3_sk_mand': ('p3_sk', 'where indirect restorations are mandatory; such as large cavities, failed direct restorations, teeth with large proximal area involved, teeth with missing cusps or full crowns and also where occlusal anatomy and contact/contours are to be modified'),
 'p3_sk_gold': ('p3_sk', 'which needs minimum tooth preparation and provides best marginal adaptation'),
 'p3_sk_cusp': ('p3_sk', 'The consensus amongst the clinician is to restore to functional cusp(s) indirectly and non-functional cusp(s) directly'),
 'p3_su_first': ('p3_su', 'resin composite is the first choice for direct-placement posterior restorations'),
 'p3_su_sup': ('p3_su', 'do not perform as well as other restorative materials'),
 'p3_su_par': ('p3_su', 'Large restorations are required in the teeth of a patient with significant parafunction, bruxism, or heavy occlusal stress, where most or all function will be on the restoration and not on tooth structure'),
 'p3_su_iso': ('p3_su', 'The clinician is unable to obtain adequate field isolation'),
 'p3_su_cast': ('p3_suf', 'They are generally indicated for situations in which other, less expensive materials are not suitable for establishing proper proximal and/or occlusal contacts, creating appropriate axial contours, or protecting the remaining tooth structure'),
 'p3_su_third': ('p3_suf', 'When an inlay preparation exceeds one-third of the intercuspal (buccal cusp tip to lingual cusp tip) width, an onlay or another extracoronal restoration should be considered'),
 'p3_st_cons': ('p3_st', 'The preparation for a complex amalgam restoration is usually more conservative than the preparation for an indirect restoration'),
 'p3_st_two': ('p3_st', 'An indirect restoration generally requires at least two appointments unless it is done using a chairside'),
 'p3_st_pref': ('p3_st', 'complex amalgam restoration may be the treatment preferred over the more expensive and time-consuming indirect restoration'),
 'p3_st_less': ('p3_st', 'does not protect the tooth from fracture as ef- fectively as a full-coverage indirect restoration'),
 'p3_st_comp': ('p3_st', 'the need to strengthen remaining weakened unprepared tooth struc- ture with an economical composite restoration procedure (compared with an indirect restoration)'),
 'p3_st_contra': ('p3_st', 'if the tooth cannot be restored properly with direct res- toration because of anatomic or functional considera- tions (or both)'),
 'p3_al_supra': ('p3_al', 'The majority of the restoration margin is coronal and supragingivally placed rather than cervical'),
 'p3_sue_vitro': ('p3_sue', 'Resin inlays are reported to have less microleakage'),
 'p3_sue_clin': ('p3_sue', 'no statistically significant difference was found in the success rates for resin inlays compared with direct-placement resin composite restorations'),
 'p3_sue_when': ('p3_sue', 'there are instances when an inlay could be well recommended'),
 'p3_sue_int': ('p3_sue', 'a large interproximal distance between teeth leading to difficulty in achieving proper interproximal contact'),
 'p3_sue_first': ('p3_sue', 'resin composite should be considered first for use in two- and three-surface inlay preparations of moderate width'),
}
