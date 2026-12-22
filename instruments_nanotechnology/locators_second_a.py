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
