# Second-reader locators, answers Q01-Q09 (agent a). Same format as locators_core.py; keys start with ya.
import os
_T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))
_o = lambda n: os.path.join(_T, 'Operative_and_Dental_Materials_Textbooks', n)
_v = lambda n: os.path.join(_T, 'Vimal_K_Sikri_Essentials_of_Endodontics_2nd_Ed_Chapterwise', n)
F_EXTRA = {
 'ya_fon': (_o('Preservation_and_Restoration_of_Tooth_Structure_Mount.md'), 16, 'Fontana et al, 2016'),
 'ya_si18': (_v('18_18_Root_Canal_Irrigants_and_Medicaments.md'), 21, 'Sikri, 2019a'),
 'ya_si20': (_v('20_20_Obturation_of_Root_Canal_Spaces.md'), 21, 'Sikri, 2019b'),
}
L = {
 # Q01
 'ya1pvs': ('vnb', 'incorporated into polyvinylsiloxane impression materials'),
 'ya1rat': ('vnb', 'viscosity, tensile strength and working and setting time could be adjusted'),
 'ya1con': ('vnb', 'expense of the degree of conversion of monomer to polymer'),
 'ya1sor': ('vnb', 'elevated water sorption and solubility'),
 'ya1mtp': ('vnb', 'the adhesion of the nanoMTA was superior'),
 'ya1saf': ('vnb', 'no convincing reason for the dental community'),
 'ya1mat': ('vnb', 'compared to non-nanofilled materials that also exhibit other differences'),
 'ya1dos': ('vnb', 'must be in the context of the dose'),
 'ya1sil': ('sak', 'treated with a silane coupling agent to provide compatibility'),
 'ya1mic': ('sak', 'mechanical strength of a microhybrid but at the same time retains smoothness'),
 'ya1dul': ('sak', 'gradually dull after a few years of clinical service'),
 'ya1sha': ('kis', 'size, surface area, shape, aspect ratio, surface chemistry'),
 'ya1eur': ('kis', '1 to 100 nm for 50% or more of the particles'),
 'ya1bag': ('kis', 'less antibacterial effect when compared with calcium hydroxide'),
 'ya1mix': ('kis', 'antibacterial efficacy in root canals with mixed results'),
 'ya1rbc': ('kis', 'ability to produce singlet oxygen upon light activation'),
 'ya1rec': ('kis', 'the nanoparticle-conditioned layer impeded bacterial recolonization'),
 'ya1oxy': ('kis', 'active oxygen, which is responsible for their antibacterial effect'),
 'ya1agg': ('pet', 'In gel and liquid form, such nanoparticles'),
 'ya1ph': ('pet', 'the mechanism of action was not pH related'),
 'ya1por': ('ya_fon', 'directly filling up micropores'),
 'ya1tem': ('ya_fon', 'acts as a template in the remineralization process'),
 'ya1cov': ('ya_si18', 'leaves a layer of nanosilver and nanogold particles'),
 'ya1gut': ('ya_si20', 'zirconium dioxide, nanosilver particles and coloring agents'),
}
L.update({
 # Q02
 'ya2grn': ('gar', 'In 1868, American dentist GF Green'),
 'ya2dre': ('gar', 'modern diamond bur was introduced in 1932 by WH Drendel'),
 'ya2d42': ('gar', '1942 Diamond cutting instruments 5000'),
 'ya2cvd': ('gar', 'In 1996, CVD diamond burs attached to an ultrasonic handpiece'),
 'ya2hnd': ('rit', 'not only expensive but also variable in dimension and performance'),
 'ya2g57': ('gar', 'It had speeds up to 250,000 rpm'),
 'ya2sm': ('gar', 'cuts dentin only when large amount of force is applied'),
 'ya2lsp': ('sin', 'water spray was used to cool the tooth being prepared'),
 'ya2opr': ('rit', 'opportunity to treat several teeth in the same arch'),
 'ya2dst': ('rit', 'abrasive dust interfered with visibility of the cutting site'),
})
L.update({
 # Q03
 'ya3sma': ('hil', 'play only a small, albeit important, part'),
 'ya3adj': ('hil', 'without damaging adjacent teeth'),
 'ya3bur': ('hil', 'or the bur would damage the adjacent tooth'),
 'ya3gro': ('mar', 'most universally used instruments for gross removal of tooth structure'),
 'ya3mfr': ('mar', 'The order denotes the purpose of the instrument'),
 # Q04
 'ya4mes': ('rit', 'the instrument has a mesial (or reverse) bevel'),
 'ya4dis': ('rit', 'designed to plane a wall that faces the blade’s inside surface'),
 'ya4out': ('rit', 'plane a wall that faces the blade’s outside surface'),
 'ya4sma': ('mar', 'especially the small ones, are triple bevelled'),
 'ya4cir': ('mar', 'the blade is bevelled at all peripheries'),
 'ya4lng': ('mar', 'longer blades and greater blade angles require triple angle-contrangling'),
 # Q05
 'ya5com': ('rit', 'communicate more clearly and effectively about instrument design'),
 'ya5gau': ('gar', 'place the instrument on the center of the circle'),
 'ya5af': ('gar', 'Angle of cutting edge to blade axis lies between 80 to 85 centigrades'),
 # Q06
 'ya6thn': ('rit', 'a thin film of light oil should be placed on the working surface'),
 'ya6wat': ('hil', 'A good substitute for oil is water'),
 'ya6sic': ('rit', 'in coarse and medium grits, but not in fine grits'),
 'ya6fwd': ('rit', 'cutting edge does not contact the stone during the return stroke'),
 'ya6gmt': ('rit', 'Gingival margin trimmers require more orientation of the cutting edge'),
 'ya6rot': ('hil', 'the instrument is rotated as the blade is advanced on the flat stone'),
 # Q07
 'ya7crz': ('rit', 'cause a craze line (i.e. fracture) that extends gingivally in enamel'),
 'ya7com': ('rit', 'such as a chisel, hatchet or a gingival margin trimmer can be used to finish the enamel wall'),
 'ya7bev': ('gar', 'gingival bevel of approximately 45° to inlay preparations'),
 'ya7grv': ('mar', 'With the tip of a gingival margin trimmer, starting at the gingival base of the retentive groove'),
 'ya7mar': ('rit', 'the instrument may either mar the adjacent proximal surface'),
 # Q08
 'ya8500': ('ban', '500 000 revolutions per minute (rpm) but relatively low torque'),
 'ya8red': ('ban', 'Used for drilling pin holes and other procedures where slow speed is indicated'),
 'ya8550': ('ban', '5500 rpm and is commonly identified with a green band'),
 'ya8flu': ('sin', 'water has to be flushed through it for about 30 seconds'),
 'ya8run': ('sin', 'the handpiece is made to run for 20 seconds'),
 'ya8bag': ('sin', 'The instruments and handpiece are bagged as per CDC guidelines'),
 # Q09
 'ya9hea': ('mar', 'Heat is directly proportional to'),
 'ya9nop': ('mar', 'the no-perception status does not mean'),
 'ya9gar': ('gar', 'Less tactile'),
 'ya9sof': ('ban', 'softer material (caries) is removed more efficiently at lower speeds and higher torque'),
})
L.update({
 'ya4std': ('hil', 'the diameter of the one illustrated is approximately 9.5 mm'),
})
