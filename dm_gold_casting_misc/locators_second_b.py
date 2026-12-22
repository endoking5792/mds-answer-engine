# Locators added by the second reader (Q08 to Q14), 2026-12-23. Same format as locators_core.py.
import os
_T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))
_o = lambda n: os.path.join(_T, 'Operative_and_Dental_Materials_Textbooks', n)
F_EXTRA = {
 'yb_lit': (os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit', '_second_reader_b.md'), None, 'journal abstract notes'),
 'yb_bon': (_o('A_Clinical_Guide_to_Applied_Dental_Materials.md'), None, 'Bonsor and Pearson, 2013'),
}
L = {
 # Q08
 'yb1': ('yb_bon','it is physically and chemically stable, at high temperatures'), 'yb2': ('yb_bon','Construction of refractory models'),
 'yb3': ('bha','undergoes inversion into high β-form with an increase in volume'), 'yb4': ('bha','117°–165°C it undergoes inversion'), 'yb5': ('bha','When heated above 1475°C'),
 'yb6': ('cra','at that temperature, it is converted to P-tridymite'), 'yb7': ('cra','held at that temperature, it is converted to P-cristobalite'),
 'yb8': ('ana','imperative that gypsum investments not be heated above 700 °C'), 'yb9': ('ana','up to 1050 °C for phosphate-bonded investments'), 'yb10': ('ana','between 1090 °C and 1180 °C'), 'yb11': ('ana','results in setting expansion greater than that of the gypsum'), 'yb12': ('ana','generally proportional to the silica content'),
 'yb13': ('bha','Water/powder ratio is lower'), 'yb14': ('bha','a larger amount of silica may decrease the strength'), 'yb15': ('bha','comes into contact with silica (SiO2) refractory material'), 'yb16': ('bha','These refractory materials contain, Al2O3 + ZrO2'),
 'yb17': ('cra','magnesium oxide-based investments, internal porosity results'), 'yb18': ('cra','Investment materials such phosphate-bonded silica'),
 'yb19': ('cra','used for all-ceramic veneers, inlays, and crowns'), 'yb20': ('cra','remove gases that may be detrimental to the ceramic (degassing)'), 'yb21': ('cra','thermal expansion compatible with that of the ceramic'), 'yb22': ('cra','A duplicate refractory cast is obtained'),
 'yb23': ('ana','Clay crucibles are appropriate for many of the crown'), 'yb24': ('ana','alumina, quartz, or silica are recommended for high-fusing'),
 # Q09
 'yb30': ('ana','(Divestment, Whip-Mix Corporation'), 'yb31': ('ana','is invested in a mixture of the investment and water'), 'yb32': ('ana','with a comparable composition'), 'yb33': ('bha','Special GBI (with type V die stone binder)'), 'yb34': ('bha','such as those for long-span bridges'),
 'yb35': ('ana','especially those selected for extracoronal'), 'yb36': ('ana','formulated for use in making ceramic prostheses'), 'yb37': ('bha','about 1.2% at about 850'), 'yb38': ('yb_lit','no ideal investment for it was available'), 'yb39': ('yb_lit','consistently accurate gold castings'),
}
