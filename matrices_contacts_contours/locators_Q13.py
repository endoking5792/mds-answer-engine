# Locators for Q13 (circumferential tie).
import os
_T = os.path.join(os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/')), 'Operative_and_Dental_Materials_Textbooks')
F_EXTRA = {
 'mct': (os.path.join(_T, 'Operative_Dentistry_Marzouk.md'), -1, 'Marzouk et al, n.d.'),
 'gar': (os.path.join(_T, 'Textbook_of_Preclinical_Conservative_Dentistry.md'), 7, 'Garg and Garg, 2011'),
 'sik': (os.path.join(_T, 'Indirect_Restorations_Sikri.md'), None, 'Sikri, 2017'),
}
L = {
 'i_def': ('sin', 'This peripheral marginal anatomy of the preparation is called circumferential tie'),
 'i_weak': ('sin', 'So, special attention should be given to design the margins'),
 'i_noy': ('sin', 'advocated by Noy for an ideal cavity wall'),
 'i_only': ('mct', 'Cast restorations are the only restorations'),
 'i_part': ('mct', 'thirds of its dimension. This is usually not used in cast res'),
 'i_short': ('mct', 'This includes the entire enamel wall, but not dentin'),
 'i_long': ('mct', 'This is the most frequently used bevel for'),
 'i_full': ('mct', 'resistance and retention. Its use should be avoided except in'),
 'i_count': ('mct', 'When capping cusps to protect and support them, this type'),
 'i_holl': ('mct', 'These bevels are ideal for Class IV and V cast'),
 'i_err': ('mct', 'and tooth substances) three or more fold at the margins'),
 'i_prim': ('mct', '45° to the inner dentinal wall proper'),
 'i_sec': ('mct', 'plane superimposed peripherally to a primary flare'),
 'i_broad': ('mct', 'In very broad contact areas or malposed contact areas, the'),
 'i_cham': ('mct', 'ginally, with little tooth involvement (0.5 mm maximal depth)'),
 'i_knife': ('mct', 'is the circumferential tie constituent with the least tooth struc'),
 'i_shoul': ('mct', 'circumferential tie constituent with the most tooth structure'),
 'i_conc': ('mct', 'tually an exaggerated chamfer or a concave bevelled shoulder'),
 'i_deep': ('mct', 'The tooth circumferential tie should have its maximal depth'),
 'i_occ': ('mct', 'should be in occlusal contact during either centric or excursive'),
 'i_smooth': ('mct', 'tie portion should be the smoothest'),
 'i_140': ('sin', 'occlusal marginal metal angle of 40° and an occlusal marginal enamel angle of 140°'),
 'i_ging': ('sin', 'gingival bevel is made 0.5–1 mm wide'),
 'i_30': ('gar', 'metal wedge of 30° to 35°'),
 'i_150': ('gar', 'strong enamel margin with an angle of 140° to 150°'),
 'i_s140': ('sik', 'produce an occlusal marginal enamel of 140° and occlusal marginal metal of 40°'),
}
