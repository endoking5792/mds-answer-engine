# Locators first needed by Q15 (10m senile caries). q15old = Mount 3rd ed Ch.15 (oral care of older people).
import os
F_EXTRA = {
 'q15old': (os.path.join(os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/')), 'Operative_and_Dental_Materials_Textbooks', 'Preservation_and_Restoration_of_Tooth_Structure_Mount.md'), 16, 'Walls and Pretty, 2016'),
}
L = {
 'q15_rec': ('q14rt', '86.5% of people aged 65 years or older'),
 'q15_flu': ('q15old', 'Fluoride remains the mainstay of preventive intervention for older patients'),
 'q15_rep': ('q15old', 'repairing rather than replacing failing restorations'),
 'q15_strat': ('q15old', 'teeth of strategic importance'),
 'q15_flow': ('q15old', 'a salivary flow rate assessment'),
 'q15_dep': ('q15old', 'Pre-dependency / Less Independence'),
 'q15_care': ('kd', 'Each resident will have a care plan'),
 'q15_5000': ('kd', 'paste containing 5000 ppm fluoride may be used or a dental care worker should apply fluoride varnish every 3 months'),
 'q15_syrup': ('kd', 'The medication may be in the form of syrup containing sugar'),
 'q15_asp': ('kd', 'pneumonia and premature death'),
 'q15_sls': ('kd', 'find a toothpaste without'),
 'q15_edu': ('kd', 'Education programmes to teach carers to clean effectively have not been successful'),
 'q15_maint': ('q15old', 'Maintenance of the dentition becomes the dominant consideration rather than restoration to physiological perfection'),
 'q15_eight': ('q15old', 'eight units of posterior support is generally sufficient for most patients'),
}
