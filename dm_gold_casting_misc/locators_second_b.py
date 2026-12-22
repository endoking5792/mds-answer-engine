# Locators added by the second reader (Q08 to Q14), 2026-12-23. Same format as locators_core.py.
import os
_T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))
_o = lambda n: os.path.join(_T, 'Operative_and_Dental_Materials_Textbooks', n)
F_EXTRA = {
 'yb_lit': (os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit', '_second_reader_b.md'), None, 'journal abstract notes'),
 'yb_bon': (_o('A_Clinical_Guide_to_Applied_Dental_Materials.md'), None, 'Bonsor and Pearson, 2013'),
 'yb_coh': (os.path.join(_T, 'Cohen_s_Pathways_of_the_Pulp_12th_edi_Louis_H_Berman_Chapterwise', '06_6_Pain_control.md'), None, 'Nusstein et al, 2021'),
 'yb_end': (os.path.join(_T, 'Endodontics_Principles_and_Practice_Chapterwise', '08_8_Local_Anesthesia.md'), 7, 'Reader et al, 2021'),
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
 # Q10, Q11
 'yb40': ('yb_coh','Profound lip numbness does not predict pulpal anesthesia'), 'yb41': ('yb_coh','the onset of pulpal anesthesia occurs within 10 to 15 minutes'), 'yb42': ('yb_coh','Pulpal anesthesia usually occurs within 3 to 5 minutes'), 'yb43': ('yb_coh','It is useful to repeat an initial injection only if'), 'yb44': ('yb_coh','Supplemental injections include the infiltration injection'),
 'yb45': ('yb_coh','patients with severe sulfite allergies'), 'yb46': ('yb_coh','given only after all other supplemental anesthetic techniques'), 'yb47': ('yb_coh','Application of cold or the EPT can be used to test the tooth'),
 'yb48': ('yb_end','in conjunction with a long buccal injection for the molars'), 'yb49': ('yb_end','even with conscious sedation, profound local anesthesia is required'),
 'yb50': ('rit','Bupivacaine 0.5% + epinephrine 1:200,000'), 'yb51': ('rit','necessary to prolong anesthesia by decreasing the rate'), 'yb52': ('rit','allergy is an absolute contraindication'), 'yb53': ('rit','tonic–clonic seizure activity may occur'), 'yb54': ('rit','blood pressure, heart rate and rhythm should be evaluated'), 'yb55': ('rit','to have the entry spot tissue slightly taut'),
 'yb56': ('rit','pain transmission through rapid movements of fluid within'), 'yb57': ('rit','by blocking the nerve pathways capable of conducting'), 'yb58': ('rit','commonly used in operative dentistry and is generally recommended'), 'yb59': ('rit','syringe and needle from the view of the patient'),
 'yb60': ('rit','that are dull or plugged with debris'), 'yb61': ('rit','do serve to remove it before it causes'), 'yb62': ('rit','removing excess moisture, leaving a glistening surface'), 'yb63': ('sik','Local anesthesia is not required; however'), 'yb64': ('gar','air abrasion do not need local anesthesia'), 'yb65': ('sik','Insert cord only after anesthetizing the area'),
 'yb66': ('rit','raising the threshold by inhalation sedation'), 'yb67': ('rit','Use of sharp needles'),
 # Q12
 'yb70': ('cra','Metal dies can be made by copper-plating compound or silicone'), 'yb71': ('cra','silver forming was used to make metal dies'), 'yb72': ('cra','Silicone and polyether impressions can also be silver-formed'), 'yb73': ('cra','addition of acid to the solution produces hydrogen cyanide'), 'yb74': ('cra','finely divided copper powder is brushed'), 'yb75': ('ana','which is the cathode in the electroplating bath'), 'yb76': ('ana','Hydrocolloid impressions are extremely difficult to electroplate'), 'yb77': ('ana','excellent abrasion resistance. Detail reproduction'),
 # Q13
 'yb80': ('gar','compressed air or gases like carbon dioxide or nitrogen'), 'yb81': ('gar','This type of machine is preferred for small castings'), 'yb82': ('mcc','capable of producing extra thrust'), 'yb83': ('cra','casting machine be wound tighter (more turns)'), 'yb84': ('ana','generated from a gas mixture of propane and air'), 'yb85': ('ana','poses a high risk of overheating the alloy'), 'yb86': ('ana','centrifugal force, air pressure, or vacuum'), 'yb87': ('mcc','cause molten alloy to completely'), 'yb88': ('ana','which are alloyed with base metals in trace amounts'),
 # Q14
 'yb90': ('mcc','Hence, there is no initial burst'), 'yb91': ('ana','such as artificial saliva, reduced the release'), 'yb92': ('ana','known to cause surface damage of restoratives'), 'yb93': ('rit','composite resin has no chance of reducing caries'), 'yb94': ('rit','resulting from dissolution of the glass particles'), 'yb95': ('rit','possess the same fluoride release characteristics'), 'yb96': ('mcc','reduced levels of demineralization and caries around'), 'yb97': ('ana','remains detectable for years'), 'yb98': ('rit','indicated for root caries lesions due to their excellent adhesion'), 'yb99': ('sak','recommended for patients with high caries risk'),
}
