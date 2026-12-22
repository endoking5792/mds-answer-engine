# Second-reader check, agent a (Q01-Q07). Sources (F keys) are shared from locators_core.py.
import os
_T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))
_o = lambda n: os.path.join(_T, 'Operative_and_Dental_Materials_Textbooks', n)
F_EXTRA = {}
L = {
 # Q01
 'ya1life': ('rit','can last for a lifetime if attention is paid'),
 'ya1cost': ('rit','usage has drastically reduced due to the increasing cost of gold'),
 'ya1high': ('rit','should be brought under control before expensive cast metal'),
 'ya1yng': ('rit','With younger patients, direct restorative materials'),
 'ya1sml': ('rit','Cast metal inlays are rarely done in small class I and II'),
 'ya1rpd': ('rit','abutments for a removable partial denture can be restored'),
 'ya1endo': ('rit','molar or premolar with endodontic treatment can be restored with a cast metal onlay'),
 'ya1burn': ('rit','can be burnished to attain maximum marginal integrity'),
 'ya1wear': ('hil','Gold wears at a rate similar to that of enamel'),
 'ya1frac': ('hil','strong material that rarely fractures'),
 'ya1disp': ('hil','although it is disputed by other studies'),
 'ya1rem': ('hil','offsets this initial investment and decreases frequency'),
 'ya1caro': ('hil','secondary caries, tooth fracture, endodontic treatment'),
 'ya1man': ('lit','ceramic 1.9%, CAD/CAM ceramic 1.7%'), 'ya1303': ('lit','303 cast gold inlays and onlays'),
 # Q02
 'ya2marg': ('rit','superb biocompatibility of gold with the oral environment and its excellent marginal integrity'),
 'ya2cl3': ('sik','Ferrier design, Loma Linda design, Ingraham design'),
 'ya2fer': ('sik','commonly used on the distal surfaces of anterior teeth'),
 'ya2lom': ('sik','Loma Linda design favors a lingual access'),
 'ya2but': ('sik','walls should terminate in butt cavosurface margins'),
 'ya2ing': ('sik','indicated primarily for the incipient proximal lesions'),
 'ya2par': ('sik','general form of the cavity is parallelogram in shape'),
 'ya2pow': ('sik','condenses more readily against butt cavosurface margins'),
 'ya2rnd': ('sik','does not require sharp line angles and point angles'),
 'ya2wk': ('sik','resolution occurs within 4–5'),
 # Q03
 'ya3pla': ('mar','Cast ceramics are also indicated for'),
 'ya3thin': ('mar','thin, containing far more irritating ingredients than the base'),
 'ya3car': ('mar','they are the least toxic'),
 'ya322': ('rit','approximately 22% of women are allergic to nickel'),
 'ya3men': ('rit','incidence of nickel allergy in men is less than 10%'),
 'ya3ber': ('rit','routine wearing of a face mask can prevent'),
 'ya3var': ('rit','Cavity varnishes are no longer popular'),
 'ya3sh': ('rit','Shallow preparation (≥2 mm of RDT)'),
 'ya3mod': ('rit','Moderately deep preparation (0.5–2 mm of RDT)'),
 'ya3rm': ('rit','light cured RMGIs are now recommended'),
 'ya3deep': ('rit','Very deep preparation (<0.5 mm of RDT)'),
 'ya3bw': ('rit','may encroach on the biologic width'),
}
