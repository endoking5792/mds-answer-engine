# Locators first needed by Q19 (10m silver diamine fluoride). q19cr = Craig's 14th ed Ch.8.
import os
F_EXTRA = {
 'q19cr': (os.path.join(os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/')), 'Operative_and_Dental_Materials_Textbooks', 'Craigs_Restorative_Dental_Materials.md'), 11, 'Sakaguchi, Ferracane and Powers, 2019'),
}
L = {
 'q19_ph': ('q19cr', 'in water with a pH of approximately 10'),
 'q19_30': ('q19cr', 'approximately 25% is silver and 5% is fluoride'),
 'q19_skin': ('q19cr', 'as skin or clothing'),
 'q19_ind': ('st', 'either do not have access to traditional restorative care or to whom delivery of the standard treatment is challenging'),
 'q19_hyp': ('st', 'topical solution used as a caries-arresting and anti-hypersensitivity agent'),
 'q19_act': ('st', 'Silver has an antibacterial action that slows demineralization and enhances remineralization'),
 'q19_app': ('st', 'uct with a microbrush for 3 min, then either rinsing the area with water or covering the lesion with fluoride varnish'),
 'q19_vas': ('st', 'should be covered with petroleum jelly to avoid staining'),
 'q19_ppm': ('st', 'SDF (38%) 44,800'),
 'q19_rest': ('st', 'there is a rationale for restoring these arrested lesions from both the caries management approach and for function and esthetics'),
 'q19_1wk': ('st', 'the lesion should be reassessed 1–2 weeks after first application'),
 'q19_sik': ('q3sk', 'Twice yearly application of this concentration might be able to arrest the carious process'),
 'q19_bond': ('lit4', 'Overall SDF had no effect on bond strength of glass ionomer or composite; unrinsed SDF decreased glass ionomer bond to carious dentine'),
 'q19_coch': ('lit4', 'permanent-tooth arrest very uncertain'),
 'q19_coch2': ('lit4', 'likely prevents new root caries (MD -0.79 surfaces, moderate certainty)'),
}
