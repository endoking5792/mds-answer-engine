# Second-reader locators for Q10 to Q18 (2026-12-23). Keys start with yb.
import os
_T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))
F_EXTRA = {
 'yb_bon': (os.path.join(_T, 'Operative_and_Dental_Materials_Textbooks', 'A_Clinical_Guide_to_Applied_Dental_Materials.md'), None, 'Bonsor and Pearson, 2013'),
 'yb_las': (os.path.join(_T, 'Operative_and_Dental_Materials_Textbooks', 'Lasers_in_Dentistry_Current_Concepts.md'), None, 'Lasers in Dentistry: Current Concepts (audit only)'),
}
L = {
 # Q10
 'yb1': ('rit','Carbide burs perform better than steel burs at all speeds'), 'yb2': ('rit','blades on an excavating (cutting) bur may vary from 6 to 8 to 10'), 'yb3': ('rit','usually have 12–40 blades'),
 'yb4': ('rit','customarily has been used for initial entry into the tooth'), 'yb5': ('rit','particularly suitable for providing undercuts'), 'yb6': ('rit','advocated for tooth preparations for amalgam'), 'yb7': ('rit','used for tooth preparations for indirect restorations'),
 'yb8': ('rit','size (usually a number giving the head diameter in tenths of a millimetre)'), 'yb9': ('rit','Standard bur head sizes—carbide and steel'), 'yb10': ('rit','not needed at high speeds'),
 'yb11': ('rit','coarse (125–150 µm)'), 'yb12': ('rit','very fine (38–44 µm)'), 'yb13': ('rit','loss of the diamonds from critical areas'), 'yb14': ('rit','attached to the blank by electroplating'), 'yb15': ('rit','moulded instruments and coated instruments'),
 'yb16': ('rit','Runout is the more significant term clinically'), 'yb17': ('rit','more damaging heat compared with carbide burs'), 'yb18': ('mar','extending preparations apically without axial reduction'),
 'yb19': ('gar','500-800 rpm'), 'yb20': ('gar','artificial diamond layer over the molybdenum substrate'), 'yb21': ('gar','specially designed for pit and fissure lesions'), 'yb22': ('yb_bon','resulting in a smoother prepared surface'), 'yb23': ('rit','bevelling enamel margins on tooth preparations'),
 # Q11
 'yb30': ('rit','increased rotational speed results in increased effectiveness and efficiency'), 'yb31': ('rit','great increase in heat production and reduced efficiency'), 'yb32': ('mar','greater is the bur’s cutting efficiency'),
 'yb33': ('mar','clogged when ductile or soft substances are abraded'), 'yb34': ('mar','60-120 gm (2-4 ounces) at high rotational speed'), 'yb35': ('rit','reduces the likelihood for the edge of the blade to fracture'), 'yb36': ('rit','eliminates rubbing friction of the clearance face'),
 'yb37': ('mar','creates vibrations used to remove hard substances'), 'yb38': ('yb_las','micro-explosions in the water present in tissues'), 'yb39': ('rit','left as a ridge of deformed material'), 'yb40': ('rit','series of subsurface cracks'), 'yb41': ('rit','function of kinetic energy imparted to the actual surface'),
 # Q12
 'yb50': ('mar','the restoration and preventing proximal displacement'), 'yb51': ('mar','flat dentinal transition between it and the proximal gin'), 'yb52': ('mar','reverse bevels are prepared using gingival margin trim'), 'yb53': ('rit','isolation of the proximal (i.e. in this case, mesial) enamel'), 'yb54': ('rit','proximal retention grooves in the axiofacial and axiolingual line angles'),
 # Q13, Q14
 'yb60': ('mar','they may be bibevelled'), 'yb61': ('rit','secondary cutting edge of the enamel hatchet may be useful'), 'yb62': ('sin','refine the line angles and point angles'),
 'yb63': ('rit','gingival cavosurface configuration is 90° to the external surface of the root'), 'yb64': ('mar','sharpen point and line angles'), 'yb65': ('mar','that edge of the blade nearer to the handle'),
 # Q16
 'yb70': ('hil','shimstock should be held securely in place'), 'yb71': ('hil','0.0005-inch (12-μm) thick shimstock'), 'yb72': ('rit','not to bite firmly because of the danger of fracturing'), 'yb73': ('hil','one color for latero-/ mediotrusive and protrusive excursions'), 'yb74': ('hil','total length of the piece of articulating tape or paper'), 'yb75': ('sik','testing the accurate fit of crowns, inlays'),
 # Q17
 'yb80': ('hil','Examples of composite contact-forming instruments'), 'yb81': ('hil','interproximal carver is used to remove flash'), 'yb82': ('gol','carry and place a very small amount'), 'yb83': ('mar','most efficient in cutting, even though they are somewhat brittle'), 'yb84': ('hil','university set of 44 cutting instruments'),
 # Q18
 'yb90': ('rit','operating hand rests on the opposite hand'), 'yb91': ('mar','fingers of the left hand (for a right-handed operator)'), 'yb92': ('rit','instrument should crossover the proximal phalange'), 'yb93': ('rit','employed in the area of the maxillary arch'), 'yb94': ('hil','used frequently with the Wedelstaedt chisel'),
}

# reconciliation of the two readers (2026-12-23)
L.update({
 'yb95': ('gar', '1994 Contemporary air-turbine hand3,00,000 piece with coolant to 4,00,000'),
 'yb96': ('gar', 'second number is 95 to 100, it is distal GMT'),
})
