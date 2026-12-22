# Locators first needed by Q15 (20m badly mutilated teeth). Shared by Q16 and Q18.
import os, glob
_T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))
_O = _T + '/Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 'stu': (glob.glob(_O + 'Sturdevants*.md')[0], 19, 'Sturdevant, complex amalgam chapter'),
 'aod': (_O + 'Advanced_Operative_Dentistry.md', 4, 'Advanced Operative Dentistry, cores chapter'),
 'seo': (_O + 'Restoration_of_Root_Canal_Treated_Teeth.md', 7, 'Seong, 2016'),
}
L = {
 'm_cusp2': ('stu', 'The depth cuts should be a minimum of 2 mm for func'),
 'm_72': ('stu', 'documented longevity of 72% after'),
 'm_slotind': ('stu', 'When loss of vertical coronal height is approximately'),
 'm_slot': ('stu', 'should be about 1 mm wide and 1 mm deep'),
 'm_pin4': ('stu', 'resulted in the loss of 4 mm or more of vertical coronal'),
 'm_pinrisk': ('stu', 'penetrating into the pulp or perforating the external tooth'),
 'm_self': ('stu', 'The most frequently used type of parapulpal pin is the'),
 'm_pinweak': ('stu', 'The use of pins decreases the tensile and horizontal strength'),
 'm_control': ('stu', 'with a control restoration'),
 'm_full': ('stu', 'does not protect the tooth from fracture as ef'),
 'm_core50': ('aod', 'when more than 50% of the coronal part of the tooth is'),
 'm_ret50': ('aod', 'tooth structure has been lost or removed, additional'),
 'm_amcore': ('die', 'amalgam coronal-radicular restoration with 4+ mm of chamber wall'),
 'm_23': ('die', '2 to 3 mm coronally of each canal'),
 'm_castwall': ('seo', 'amount of tooth structure present (such as one wall or less'),
 'm_abut': ('die', 'abutments for fixed or removable partial dentures clearly dictate more extensive'),
 'm_45': ('die', 'a 4- to 5-mm height and 1-mm thickness of sound, suprabony tooth structure should be available'),
 'm_furc': ('die', 'crown lengthening is limited by tooth and furcation anatomy'),
}
