# Locators first needed by Q16 (10m rampant caries). q16pk = Pickard's Guide to MI Operative Dentistry, 10th ed (Banerjee and Watson).
import os
F_EXTRA = {
 'q16pk': (os.path.join(os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/')), 'Operative_and_Dental_Materials_Textbooks', 'Pickards_Guide_to_Minimally_Invasive_Operative_Dentistry.md'), 11, 'Banerjee and Watson, 2015'),
}
L = {
 'q16_ten': ('q3sk', 'A caries increment of ten or more new carious lesions over a year is characteristic of rampant caries'),
 'q16_kd': ('kd', 'Rampant caries is the name given to multiple active lesions occurring in the same patient'),
 'q16_surf': ('q16pk', 'often involving surfaces of teeth ordinarily expected to be caries-free'),
 'q16_types': ('kd', 'bakers’ caries, radiation caries, and drug-induced caries when seen in adults'),
 'q16_drug': ('q16pk', 'addicted to recreational drugs'),
 'q16_st': ('st', 'gross dietary inadequacy, a complete absence of oral hygiene practice, systemic illness'),
 'q16_site': ('st', 'may point more to diet as the main driving factor'),
 'q16_trans': ('q16pk', 'early stabilizing minimally invasive adhesive restorations'),
 'q16_pmtc': ('q16pk', 'Professional mechanical tooth cleaning (PMTC)'),
 'q16_xyl': ('q16pk', 'The minimal effective dose was around 6.5 g per day'),
 'q16_chx': ('q16pk', 'There is little clinical evidence for the use of chlorhexidine in the medium- to long-term control of caries'),
 'q16_pulp': ('q3mt1', 'the pulp will be at risk of irreversible damage because the remineralizing and sclerosing process'),
 'q16_meth': ('st', 'Typically used in association with ‘baby bottle caries’, ‘radiation therapy caries’ or ‘meth-mouth caries’'),
}
