# Locators first needed by Q13 (10m saliva in conservative dentistry).
import os
_O = os.path.join(os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/')), 'Operative_and_Dental_Materials_Textbooks')
F_EXTRA = {
 'q13iso': (os.path.join(_O, 'Summitts_Fundamentals_of_Operative_Dentistry.md'), None, 'Summitt, 2013'),
 'q13am': (os.path.join(_O, 'Modern_Operative_Dentistry.md'), 9, 'Torres, Patil and Batista, 2020'),
 'q13dh': (os.path.join(_O, 'Modern_Operative_Dentistry.md'), 6, 'Bresciani, Torres and Wiegand, 2020'),
 'q13gi': (os.path.join(_O, 'Preservation_and_Restoration_of_Tooth_Structure_Mount.md'), 16, 'Mount and Ngo, 2016'),
}
L = {
 'q13_bond': ('q13iso', 'salivary contamination can adversely affect the bond strength provided by some dentin bonding systems'),
 'q13_nodiff': ('q13iso', 'shown no difference in outcomes for restorations placed with rubber dam or good cotton roll isolation'),
 'q13_amal': ('q13am', 'by moisture from saliva or crevicular fluid, which could result in a delayed expansion, surface corrosion and tarnish increasing, strength reduction'),
 'q13_ero': ('q13dh', 'hyposalivation are more prone to erosion'),
 'q13_erop': ('q13dh', 'it forms a protective salivary pellicle on the tooth surface'),
 'q13_girec': ('q13gi', 'fluoride ions can be taken up into the cement again'),
 'q13_gidry': ('q13gi', 'Severe impairment of salivary flow will damage glass‐ionomer'),
 'q13_corr': ('st', 'chemical corrosion of occlusal surface with sulphide ions in saliva'),
 'q13_seal': ('q13gi', 'apply a waterproof seal over the restoration immediately after removal of the matrix to maintain the water balance'),
}
