# Second-reader (auditor U4) additions for P2 (FEA and photoelasticity) and P3 (cuspal flexure and occlusal loading). Keys prefixed u4_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
B = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Mount, Hume, Ngo, Wolff (eds), Preservation and Restoration of Tooth Structure 3rd ed (John Wiley & Sons, 2016: copyright page). Ch.1 by Kaidonis, Townsend, McIntyre, Richards, Hume (Contents). Offset 16 confirmed at PDF 36 (20) and 37 (21).
 'u4_mt': (B+'Preservation_and_Restoration_of_Tooth_Structure_Mount.md', 16, 'Kaidonis et al., 2016'),
}
L = {
 # P2 additions (Kohn, 2002 = Craig 11e Ch.4; offset 10 via p2_c11)
 'u4_c11_split': ('p2_c11', 'split into two components traveling along the directions of principal stress'),
 'u4_c11_cross': ('p2_c11', 'crossed with respect to the first'),
 'u4_c11_retain': ('p2_c11', 'retaining the actual properties of the real materials'),
 'u4_ph_crack': ('p2_ph', 'consistent with the location of maximal tensile stress predicted by the results of the finite element analysis'),
 'u4_c14_match': ('p2_c14c', 'matched fractographic analyses of clinically failed restorations'),
 'u4_mt_caus': ('u4_mt', 'does not of course confirm'),
 'u4_mt_fea': ('u4_mt', 'finite element analyses'),
 # P3 additions
 'u4_su_invitro': ('p3_sua', 'In vitro studies report that large mesio-occlusodistal'),
 'u4_m6_obl': ('p3_m6', 'oblique crack propagation from the internal line angles'),
 'u4_m6_adh': ('p3_m6', 'by providing an adhesive restoration'),
 'u4_m6_mond': ('p3_m6', 'According to Mondelli [4], such elongation'),
 'u4_m15_exc': ('p3_m15', 'excessively tightens a circumferential band'),
 'u4_su_pal': ('p3_suo', 'Palamara et al34 found that enamel dissolution increased significantly when teeth were subjected to cyclic tensile loads while immersed in'),
 'u4_su_slurry': ('p3_suo', 'subjected to a toothpaste slurry and tooth brushing'),
 'u4_st_over': ('p3_st', 'if the extension is more than two- thirds of the distance, usually reduce the cusp and cover it'),
}
