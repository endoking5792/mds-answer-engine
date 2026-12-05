# Auditor U2 additions for P2 and P3 (keys prefixed u2_). Sources re-verified against the books' front matter.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Pickard's Guide 10th (Banerjee and Watson, OUP 2015). Offset 11 (see P2).
 'u2_pg': (B + 'Pickards_Guide_to_Minimally_Invasive_Operative_Dentistry.md', 11, 'Banerjee and Watson, 2015'),
 # Sturdevant 2e South Asia (Ritter, Boushell, Walter; Elsevier 2019). Offset 19 (see P2).
 'u2_st': (B + 'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al., 2019'),
 # Summitt 4th, Direct Posterior Esthetic Restorations (Hilton and Broome). No printed page numbers.
 'u2_su': (B + 'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Hilton and Broome, 2013'),
 # Summitt 4th, Caries Management: Diagnosis and Treatment Strategies (Amaechi, van Amerongen, van Loveren, Kidd). No printed page numbers.
 'u2_su5': (B + 'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Amaechi et al., 2013'),
 # Torres, Modern Operative Dentistry Ch.16 (Borges, Torres, Schlueter). Offset 6 (see P2).
 'u2_mp': (B + 'Modern_Operative_Dentistry.md', 6, 'Borges et al., 2020'),
 # Kidd and Fejerskov 4th. Offset 13 (see P2).
 'u2_ki': (B + 'Essentials_of_Dental_Caries_4th.md', 13, 'Kidd and Fejerskov, 2016'),
}
L = {
 'u2_pg_bevel': ('u2_pg', 'Fine diamond bur is used to remove grossly unsupported enamel and lightly bevel the margins.'),
 'u2_st_choice': ('u2_st', 'A conservative composite restoration is the treatment of choice for the primary occlusal caries lesion'),
 'u2_su_dam': ('u2_su', 'The preoperative evaluation, marking of occlusion, shade selection, and rubber dam isolation should be accomplished first'),
 'u2_mp_gic': ('u2_mp', 'The use of GIC to seal pit and fissures is a controversial topic in the literature.'),
 'u2_mp_v': ('u2_mp', 'The effect of varnishes is given with 20–75% caries reduction'),
 'u2_mp_73': ('u2_mp', 'sealed permanent molars presented up to 73–84% less caries lesions after 2'),
 'u2_mp_vfin': ('u2_mp', 'application of a highly concentrated fluoride preparation (varnish or fluid)'),
 'u2_su5_seal': ('u2_su5', 'Seal all deep pits and fissures'),
 'u2_su5_vrecall': ('u2_su5', 'Receive fluoride varnish treatment of all teeth'),
 'u2_ki_temp': ('u2_ki', 'The patient should view them as a temporary expedient'),
 'u2_ki_remn': ('u2_ki', 'remnants of the fluoride-releasing dental material remain in the depth of the fissures'),
}
