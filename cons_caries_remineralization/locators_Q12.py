# Locators first needed by Q12 (15m current concepts of remineralization; newer detection methods). q12d* = Detection and Assessment of Dental Caries chapters.
import os
DAC = os.path.join(os.environ['MDS_TEXTBOOKS'], 'Operative_and_Dental_Materials_Textbooks', 'Detection_and_Assessment_of_Dental_Caries.md')
F_EXTRA = {
 'q12d14': (DAC, 0, 'Hogan, Pretty and Ellwood, 2019'),
 'q12d18': (DAC, -1, 'Amaechi, 2019'),
 'q12d20': (DAC, -3, 'Fried, 2019'),
}
L = {
 'q12_foti': ('q12d14', 'FOTI offers a non-invasive, non-irradiating method of caries detection with no limitation on the frequency of use'),
 'q12_difoti': ('q12d14', 'DIFOTI utilises a CCD sensor, effectively replacing the human eye with a grey scale camera'),
 'q12_canary': ('q12d18', 'The Canary System pulses low-energy laser light on the tooth surface'),
 'q12_oct': ('q12d20', 'OCT can be used to measure the reflectivity within dental hard tissues to a depth of up to 3–5 mm in enamel'),
 'q12_octna': ('q12d20', 'Not yet available commercially'),
 'q12_ecm': ('q3to', 'the greater the demineralization degree of the enamel, the greater the electrical conductivity is'),
 'q12_ddact': ('q3to', 'it is not capable to differentiate active from inactive lesions'),
 'q12_ecm61': ('q3to', 'A study showed a sensitivity of 61% and specificity of 86% for the diagnosis of enamel lesions on the occlusal surfaces'),
 'q12_ddfp': ('q3to', 'fluorescent residues in the grooves and pits are present, giving a false-positive result'),
 'q12_canind': ('q3to', 'there is a lack of independent studies for giving a final judgment of the system'),
 'q12_difdep': ('q3sk', 'DIFOTI images cannot indicate the depth of lesion penetration'),
}
