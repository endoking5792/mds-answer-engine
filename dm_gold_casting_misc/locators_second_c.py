# Second-reader check, agent c (Q15). Book sources are shared from locators_core.py; two Summitt chapters are added here
# because their authors differ from Ch.20 (Fan et al).
import os
_T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))
_s = os.path.join(_T, 'Operative_and_Dental_Materials_Textbooks', 'Summitts_Fundamentals_of_Operative_Dentistry.md')
F_EXTRA = {
 'ycros': (_s, None, 'Rose et al, 2013'),
 'ycrou': (_s, None, 'Rouse, 2013'),
}
_n = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit', '_second_reader_c.md')
F_EXTRA['yclit'] = (_n, None, 'journal abstract notes')
L = {
 # properties
 'yc500': ('ana', '500 times the thermal conductivity'), 'yc395': ('sak', 'increases the tensile strength to 395 MPa'),
 'yc28': ('sak', 'Cast 24k gold 19.3 28 (VHN) 105 30'), 'yckhn': ('ana', 'KHN, Knoop hardness number'),
 'ycp64': ('ana', 'Mechanical 155 64 14.5'), 'ycscr': ('sak', 'scrap of other dental alloys should not be mixed'),
 # direct gold
 'ycnoc': ('mar', 'making the surface permanently'), 'yctwo': ('mar', 'as long as two weeks'),
 # alloys
 'ycspec': ('ana', 'formerly classified gold alloys as types 1 through 4'), 'yc98': ('rit', 'highest concentration of gold at 98%'),
 'yc69': ('rit', 'lowest concentration of gold (69%)'), 'yctwice': ('ana', 'up to twice as high as those for some popular noble metal alloys'),
 'ycden': ('sak', 'Alloys with high densities will generally accelerate faster'), 'ycden2': ('mcc', 'greater density which results in better castability'),
 'ycstr': ('ana', 'relieve all residual strain hardening'), 'ycwir': ('ana', 'Noble metal wires are still occasionally employed'),
 # casting, preparation, cementation
 'ycdef': ('ana', 'Defects in castings can be classified under four headings'), 'ycspr': ('ana', 'approximately the same size as the thickest area'),
 'ycbev': ('rit', 'decreases the 50 µm error of seating to 20 µm'), 'yconl': ('hil', 'an onlay or another extracoronal restoration should be considered'),
 'ycgen': ('rit', 'applied generously to the preparation side of the casting'), 'ychar': ('rit', 'After the cement has hardened, any excess is cleaned off'),
 'yctin': ('hil', 'additional retention can be obtained by tin plating the inside'), 'ycsen': ('hil', 'proper use of sealers, liners, and bases'),
 # indications, contraindications
 'yccon': ('adv', 'Gold onlays need less occlusal and axial reduction'), 'yccap': ('rit', 'abutments for a removable partial denture can be restored'),
 'ycend': ('rit', 'molar or premolar with endodontic treatment can be restored'), 'ycdis': ('rit', 'eliminate electrical and corrosive activity'),
 'ycpla': ('rit', 'correct the occlusal plane of a slightly tilted tooth'), 'yccar': ('rit', 'should be brought under control before expensive cast metal'),
 'ycyng': ('rit', 'Clinical crowns are shorter with larger pulp chambers'), 'ycsml': ('hil', 'usually indicated over cast gold for restoration of small caries lesions'),
 # advantages and disadvantages
 'ycfra': ('hil', 'strong material that rarely fractures'), 'yccns': ('hil', 'nearly ideal contours and occlusion'), 'ycadp': ('hil', 'marginal adaptation can usually be improved'),
 'ycbio': ('hil', 'among the most biocompatible of dental materials'), 'ycthn': ('mou', 'used in relatively thin sections'),
 'yccem': ('mou', 'dependent on another material, a luting cement'), 'yccos': ('mou', 'relatively high cost initially'), 'ycstp': ('rit', 'multistep process tend to be compounded'),
 # comparison table
 'yccg': ('hil', 'Depth cuts of 1.5 to 2.0 mm are made for the centric'), 'yccn': ('hil', 'cuts of 1.0 to 1.5 mm are made for the noncentric'),
 'ycam': ('rit', '2 mm for functional cusps and 1.5 mm for nonfunctional cusps'), 'yccp': ('rit', 'have no minimal thickness'),
 'yccr': ('rit', '1.5 mm occlusal reduction in the central fissure area'), 'ycwg': ('ycros', 'generates minimal wear of opposing tooth structure'),
 'ycwa': ('ycros', 'causes less wear to the opposing dentition than does enamel'), 'ycwc': ('ycros', 'more wear on opposing enamel than does either amalgam or enamel'),
 'ycwp': ('ycros', 'severely abrade the enamel of the opposing dentition'), 'ycsel': ('mou', 'corrosion products will seal the margins against microleakage'),
 'yclk': ('mou', 'risk of microleakage in anything but small restorations'), 'ycgap': ('sak', 'yet greater than with gold inlays or onlays'),
 'ycfai': ('mou', 'composite resins and amalgam are fracture and recurrent caries'), 'ycbri': ('mou', 'relatively brittle and may be prone to cracking'),
 'yccad': ('rit', 'during a single dental appointment'), 'ycaes': ('mou', 'very poor aesthetics'), 'yccae': ('mou', 'excellent aesthetics'),
 'ycbma': ('rit', 'double the casting shrinkage at 2.4%'),
 # performance, status, future
 'yc40': ('yclit', '17 secondary caries (40%) and 13 retention losses (31%)'), 'yctyp': ('yclit', 'inlay versus onlay did not influence survival'),
 'yc36': ('yclit', '19 patients and 36 restorations in the survival analysis'), 'yckru': ('yclit', '161 ceramic in/onlays and 164 cast gold partial crowns'),
 'ycsub': ('ycrou', 'inability to isolate subgingival margins prevents predictable dentin'), 'ycmil': ('ana', 'milling of a wax pattern'),
 'ycres': ('sak', 'milled to create lost wax frames'), 'yclap': ('hil', 'although it is disputed by other studies'),
}
