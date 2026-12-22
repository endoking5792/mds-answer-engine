# Locators first needed by Q06 (25m digital imaging systems) and Q12. Caries phrases also appear in ../caries_diagnosis_treatment_planning.
import os
_T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))
F_EXTRA = {'dac': (_T + '/Operative_and_Dental_Materials_Textbooks/Detection_and_Assessment_of_Dental_Caries.md', 0, 'Detection and Assessment of Dental Caries, 2019 (Ch.12, 14, 15, 16)')}
L = {
 'z_acc': ('dac', 'digital bitewing radiography is now at least as accurate as conventional films'),
 'z_dose': ('dac', 'the effective radiation dose reduction for the patients is frequently not as high as assumed'),
 'z_dsr': ('dac', 'higher inter-observer agreement for evaluation of lesion status'),
 'z_cav': ('dac', 'able to clearly discriminate between cavitated and non-cavitated lesions'),
 'z_cbct': ('dac', 'the dose from a CBCT of the same region would be 10–100 times higher'),
 'z_difoti': ('dac', 'DIFOTI utilises a CCD sensor, effectively replacing the human eye with a grey scale camera'),
 'z_780': ('dac', 'emits near-infrared light with a wavelength of ~780 nm'),
 'z_qlf': ('dac', 'blue visible light with a wavelength of 405 nm induces fluorescence within the tooth structure'),
 'z_lat16': ('r4', '16,384'),
 'z_256': ('r4', '256'),
 'z_36': ('r4', '36 min/day for CCD/CMOS users'),
 'z_64': ('r4', '64 shades of gray'),
 'z_ai': ('lit', 'pooled sensitivity 0.94 and specificity 0.91'),
 'z_ppv': ('lit', 'positive predictive value ranged from 0.15 to 0.87'),
 'z_oct': ('lit', 'sensitivity 0.94 for OCT, near-infrared 0.58 and FOTI/DIFOTI 0.47'),
 'z_ios': ('lit', 'reliable method for fabricating inlay and onlay restorations'),
}
