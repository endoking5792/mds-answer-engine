import os
# Added locators from the second-reader audit of Q01 (audit/AUDIT_u1.md). Keys start with u1_.
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
O = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Craig and Powers 11e, Ch.4 Mechanical Properties, chapter author David H. Kohn (Contents page). Same offset as q01_c11.
 'u1_koh': (O+'Restorative_Dental_Materials_Craig_Michigan_11th.md', 10, 'Kohn, 2002'),
 'u1_bra': (O+'Craigs_Restorative_Dental_Materials.md', 11, 'Braga, Pfeifer and Sakaguchi, 2019'),
 'u1_phi': (O+'Phillips_Science_of_Dental_Materials.md', 16, 'Anusavice, 12th ed.'),
}
L = {
 'u1_koh_tens': ('u1_koh', 'in the center of the lower portion of the beam it is in tension'),
 'u1_koh_diff': ('u1_koh', 'the two beams travel at different rates'),
 'u1_koh_qw': ('u1_koh', 'a second quarter-wave plate'),
 'u1_koh_ord': ('u1_koh', 'The fringe order multiplied by a constant and divided by the thickness of the model gives the value of the differences in the principal stresses'),
 'u1_bra_sa': ('u1_bra', 'two- and three-dimensional photoelasticity, finite element analysis, and other numerical methods'),
 'u1_bra_k': ('u1_bra', 'The stress intensity factor changes with crack length and stress by'),
 'u1_bra_kc': ('u1_bra', 'A material fractures when the stress intensity reaches a critical value, Kc.'),
 'u1_bra_rod': ('u1_bra', 'the test material is bonded between two rods made of steel, glass, or'),
 'u1_bra_poly': ('u1_bra', 'Shrinkage of the resin composite pulls the two bonded surfaces together'),
 'u1_bra_tab': ('u1_bra', 'Typical values of compressive strength of some restorative dental materials are given in Table 5.1.'),
 'u1_phi_ft': ('u1_phi', 'Fracture toughness is a measure of the energy required to propagate critical flaws in the structure.'),
 'u1_phi_avg': ('u1_phi', 'The average maximum sustainable biting force is approximately 756 N'),
 'u1_phi_assume': ('u1_phi', 'If one assumes that if a force of 756 N'),
}
