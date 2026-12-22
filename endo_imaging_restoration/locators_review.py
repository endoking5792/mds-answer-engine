# Locators added in the topic review (2026-12-23): Q01 history table, Q13 and Q15 endocrown and margin elevation.
import os, glob
_T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))
F_EXTRA = {
 'ala': (_T + '/Operative_and_Dental_Materials_Textbooks/Adhesive_Techniques_in_Restorative_Dentistry_Alani_Patel.md', 23, 'Alani and Patel, 2025'),
 'rv01': (glob.glob(_T + '/Endodontic_Radiology*/01_1_*.md')[0], 20, 'Kfir and Basrani, 2012'),
 'rv21': (glob.glob(_T + '/Endodontic_Radiology*/21_21_*.md')[0], 20, 'Estrela, Bueno and Alencar, 2012'),
}
L = {
 'v_endo2': ('ala', 'occlusal reduction of at least 2 mm'),
 'v_endoun': ('ala', 'walls of the pulp chamber require preparation to ensure no'),
 'v_endosup': ('ala', 'characterised by a supra-gingival margin'),
 'v_endoseal': ('ala', 'should have a base subseal material placed'),
 'v_dme': ('ala', 'Cervical Margin Relocation (CMR)'),
 'v_1896': ('rv01', 'who made the first dental radiograph 14 days after'),
 'v_1904': ('rv01', 'first introduced in 1904 by Weston Price'),
 'v_1947': ('rv01', 'F.G. Fitzgerald with the introduction of the long-cone'),
 'v_028': ('rv21', 'with panoramic radiographs (sensitivity, 0.28)'),
}
