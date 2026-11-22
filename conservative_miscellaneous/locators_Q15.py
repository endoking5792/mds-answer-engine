# Locators for Q15 "Factors affecting Future Demands for operative dentistry." (5m). Keys prefixed q15_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
O = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Advances in Operative Dentistry Vol 1 (eds Roulet, Wilson, Fuzzi; Quintessence 2001); Introduction by E. Steven Duke. Offset None (printed numbers unclear in extract).
 'q15_adv': (O+'Advances_in_Operative_Dentistry.md', None, 'Duke, 2001'),
 # Craig's Restorative Dental Materials 14e (eds Sakaguchi, Ferracane, Powers; Elsevier 2019), Ch.1. Offset 11 confirmed at PDF 12 (printed 1), 13 (printed 2), 14 (printed 3).
 'q15_cra': (O+'Craigs_Restorative_Dental_Materials.md', 11, 'Sakaguchi, 2019'),
 # Summitt's Fundamentals 4e (eds Hilton, Ferracane, Broome; Quintessence 2013), Ch.5 caries; chapter author not read; offset None.
 'q15_sum': (O+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Amaechi, van Amerongen, van Loveren and Kidd, 2013'),
}
L = {
 'q15_edent': ('q15_adv', 'In most developed populations of the world, edentulism is on the decline.'),
 'q15_age': ('q15_adv', 'an aging population that is retaining teeth well into the later years of life'),
 'q15_costly': ('q15_adv', 'Such restorative procedures are costly and require greater skill from the clinician.'),
 'q15_manp': ('q15_adv', 'there will not be enough dentists to meet the oral health demands of most populations'),
 'q15_aux': ('q15_adv', 'expanded use of dental auxiliaries and the promotion of more effective preventive therapies'),
 'q15_tech': ('q15_adv', 'CAD/CAM to enhance the cost efficiency of dental care and air abrasion and the chemical removal of caries'),
 'q15_region': ('q15_adv', 'Regional issues regarding the general oral health, educational background on oral health issues, and economic conditions of a population'),
 'q15_decl': ('q15_sum', 'The decline in caries prevalence has been accompanied by a change in lesion behavior.'),
 'q15_slow': ('q15_sum', 'Caries lesions progress more slowly than they did several decades ago'),
 'q15_root': ('q15_cra', 'With the aging of the population, restorations for exposed root surfaces and worn dentitions will become more common.'),
 'q15_xer': ('q15_cra', 'reduced salivary flow and atypical salivary pH and chemistry'),
 'q15_endo': ('q15_cra', 'Advances in endodontology and periodontology enable people to retain teeth longer'),
 'q15_impl': ('q15_cra', 'Development of successful implant therapies has encouraged patients to replace individual teeth with fixed, single-tooth restorations'),
 'q15_esth': ('q15_cra', 'An emphasis on esthetics continues to be popular among consumers'),
 'q15_nat': ('q15_cra', 'emerging trend for a more natural looking appearance with some individuality'),
}
