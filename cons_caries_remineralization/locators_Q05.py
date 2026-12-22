# Locators first needed by Q05 (25m definition and methods of prevention). q5mt = Mount 3rd ed Ch.5 (offset 16).
import os
T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))
O = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 'q5mt': (O+'Preservation_and_Restoration_of_Tooth_Structure_Mount.md', 16, 'Fontana et al, 2016'),
}
L = {
 'q5_two': ('q5mt', 'Two preventive strategies have the highest level of supporting evidence; topical fluorides and pit and fissure sealants'),
 'q5_tcp': ('q5mt', 'should only be used as an adjunct to fluoride use, particularly in high caries‐risk individuals'),
 'q5_nha': ('q5mt', 'caused the remineralization of early caries lesions in an in situ study'),
 'q5_power': ('bo', 'are only marginally superior to the manual ones'),
 'q5_idb': ('bo', 'seem to be slightly superior to dental floss'),
 'q5_retain': ('st', 'The principal feature of a sealant required for success is adequate retention'),
 'q5_less': ('st', 'they are less effective in preventing pit-and-fissure caries'),
 'q5_erupt': ('st', 'immediately on eruption of the clinical crowns, provided proper isolation can be achieved'),
 'q5_defect': ('st', 'Restoration defects such as overhangs, open proximal contacts and defective contours contribute to plaque formation and retention'),
 'q5_common': ('kd', 'Public Health experts call this a common risk factor approach'),
 'q5_water': ('kd', 'Drink plain water. Be aware that fruit juices, including those with no added sugar, are cariogenic'),
 'q5_tablet': ('kd', 'the only effect is that children whose parents comply and give them the tablets develop dental fluorosis'),
 'q5_smear': ('kd', 'smear of a toothpaste containing 1000 ppm F'),
 'q5_hap': ('lit4', 'no DMFS increase in 89.3% with hydroxyapatite and 87.4% with fluoride paste; not statistically inferior'),
 'q5_ruf': ('lit4', 'SDF noninferior to glass ionomer sealant with ART: incidence 10.2 v 9.8 per 1000 tooth-years'),
 'q5_pep': ('lit4', 'Resin infiltration, and P11-4 with fluoride varnish, did better than fluoride varnish alone'),
 'q5_vac': ('lit4', 'no commercially available vaccine'),
 'q5_var': ('lit4', 'varnish 43% in permanent and 37% in primary tooth surfaces'),
 'q5_rin': ('lit4', 'rinse 27% permanent surfaces'),
 'q5_hap2': ('lit4', 'a 18-month double-blinded randomized clinical trial'),
 'q5_hap3': ('lit4', '189 adults; no DMFS increase'),
 'q5_rin2': ('lit4', '230 ppm daily or 900 ppm weekly or fortnightly'),
 'q5_gel': ('lit4', 'gel 28% permanent surfaces (21% in placebo-controlled trials)'),
}
