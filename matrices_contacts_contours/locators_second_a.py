# Locators added at the second-reader check of Q01-Q08 (2026-12-23, agent a). Keys start with ya1_.
import os
_T = os.path.join(os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/')), 'Operative_and_Dental_Materials_Textbooks')
_f = lambda n: os.path.join(_T, n)
_st = _f('Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md')
F_EXTRA = {
 'ya_garg': (_f('Textbook_of_Preclinical_Conservative_Dentistry.md'), 7, 'Garg and Garg, 2011'),
 'ya_sik': (_f('Textbook_of_Conservative_and_Restorative_Dentistry.md'), 19, 'Sikri, 2020'),
 'ya_can': (_f('Modern_Operative_Dentistry.md'), 14, 'Caneppele et al, 2020'),
 'ya_s14': (_st, 19, 'Boushell and Wilder, 2019'),
 'ya_pow': (_f('Powers_Wataha_Dental_Materials_Properties_and_Manipulation.md'), 12, 'Powers and Wataha, 2013'),
}
L = {
 # tooth separation
 'ya1_rubber': ('ya_can', 'It should stay in position for 24 h (incisors), 3 days (premolars), and up to 1 week (molars)'),
 'ya1_gain': ('ya_can', 'The space gained varies from 0.35 to 1 mm'),
 'ya1_close': ('ya_can', 'After the rubber ring is removed, space will close itself in about 48 h'),
 'ya1_discomf': ('ya_can', 'there is some discomfort, and if it is not done carefully, it can cause damage'),
 'ya1_list': ('ya_garg', '1. Separating rubber ring/bands 2. Rubber dam sheet 3. Ligature wire/copper wire'),
 'ya1_sheet': ('ya_garg', 'Time for tooth separation may vary from 1 hour to 24 hours or more'),
 'ya1_gp': ('ya_garg', 'Tooth separation usually takes 1 week to 2 weeks'),
 'ya1_wire': ('ya_garg', 'Separation is usually achieved in 2-3 days'),
 'ya1_crab': ('ya_garg', 'Also known as “Crab claw” separator'),
 'ya1_gpsik': ('ya_sik', 'The material is kept in position for a week and can be renewed'),
 'ya1_wiresik': ('ya_sik', 'The wire can accomplish separation in 48 hours'),
 'ya1_pain': ('ya_sik', 'it may rupture the periodontal ligament fibers and rapid separation may induce pain'),
 'ya1_noinj': ('sin', 'there is no risk of injury to the periodontal'),
 'ya1_visits': ('sin', 'This procedure may require multiple visits of the patient'),
 'ya1_bur': ('sin', 'so that the bur does not accidentally'),
 # matrix practice
 'ya1_autobad': ('ya_s14', 'the band is flat and difficult to burnish and is sometimes unstable'),
 'ya1_autosik': ('ya_sik', 'The instability of this system renders it less suitable for routine use'),
 'ya1_ext': ('s13', 'Ideally the band should be positioned 1 mm apical to the gingival margin'),
 'ya1_loosen': ('s13', 'a quarter turn counter-clockwise will help to ensure proximal contact'),
 'ya1_round': ('s13', 'the round toothpick wedge is preferred for these preparations'),
 'ya1_trianglew': ('s13', 'the triangular wedge is preferred with these preparations because its greatest width'),
 'ya1_straight': ('s13', 'proximal contour that is too straight, thereby causing the contact relationship to be located too far occlusally'),
 'ya1_admix': ('ya_s14', 'proximal contacts may be easier to achieve with admixed alloys because of their condensability'),
 'ya1_dblbad': ('ya_sik', 'insertion of wedges from both embrasures leaves some space just below the contact area'),
 'ya1_siqv': ('ya_sik', 'larger diameter for the occlusal end and smaller for the gingival end'),
 'ya1_collar': ('ya_sik', 'collars are used for materials, which do not require light curing'),
 'ya1_clip': ('sin', 'use shielded snippers and clip any part of projecting end'),
 'ya1_gold': ('m20', 'Autopolymerizing acrylic resin is then placed'),
 # contact: importance, size, choice of material
 'ya1_marble': ('ya_sik', 'properly placed point contacts are necessary'),
 'ya1_broadpm': ('ya_sik', 'A broader buccolingual contact area is required on bicuspids'),
 'ya1_brick': ('ya_sik', 'the same responsibility in providing support that a brick assumes'),
 'ya1_floss2': ('ya_sik', 'if the parallel strands are more than 1.5–2.0 mm apart, the contact is too broad'),
 'ya1_hard': ('ya_sik', 'must be hard in order not to flow, flatten, wear or become abraded with use'),
 'ya1_extend': ('s23', 'indicated when extension of the mesiodistal dimension of the tooth is necessary to form a contact'),
 'ya1_control': ('s23', 'This control becomes especially important when the restoration is larger and more complex'),
 'ya1_appts': ('s23', 'requires at least two appointments and much more time than a direct restoration'),
 'ya1_gicweak': ('s19', 'Because of their limited strength and wear resistance, glass ionomers are indicated generally'),
 'ya1_bw': ('tre', 'Bitewing radiograph illustrating an amalgam overhang'),
 'ya1_balls': ('hil', 'The use of balls of prepolymerized resin composite has also been suggested'),
 # contour and surface
 'ya1_under1': ('m01', 'the latter may lead to traumatic injury of the gingiva during mastication'),
 'ya1_ra': ('ya_pow', 'less than 0.2 um) is desirable to reduce retention of bacteria'),
 'ya1_corr': ('ya_pow', 'Roughness of metallic restorative materials is responsible for accelerating corrosion'),
 'ya1_tarn': ('s13', 'less prone to tarnish and corrosion if a smooth, homogeneous surface is achieved'),
 'ya1_wear': ('tre', 'generates minimal wear of opposing tooth structure'),
 'ya1_cerwear': ('tre', 'consistent ability to severely abrade the enamel of the opposing dentition'),
 'ya1_amsub': ('m15', 'especially subgingivally, where a bio'),
}
