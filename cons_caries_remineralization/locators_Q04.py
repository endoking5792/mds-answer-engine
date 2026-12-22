# Locators first needed by Q04 (25m critical evaluation). lit4 = figures checked against PubMed abstracts (audit/_lit_notes_cochrane.md).
import os
F_EXTRA = {
 'lit4': (os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit/_lit_notes_cochrane.md'), None, 'PubMed abstract'),
}
L = {
 'lit4_wat': ('lit4', 'difference in dmft 0.24 (95% CI -0.03 to 0.52), 2 studies, low certainty'),
 'lit4_wat2': ('lit4', 'Fluorosis of aesthetic concern about 12% at 0.7 ppm'),
 'lit4_wat3': ('lit4', 'No eligible studies in adults'),
 'lit4_pas': ('lit4', '1000 to 1250 ppm v non-fluoride SMD -0.28, high certainty, 55 studies'),
 'lit4_pas2': ('lit4', 'dose-response observed'),
 'lit4_pas3': ('lit4', 'Balance concentration in young children against fluorosis'),
 'lit4_sdf': ('lit4', 'likely prevents new root caries (MD -0.79 surfaces, moderate certainty)'),
 'lit4_sdf2': ('lit4', 'may help arrest caries in primary teeth (MD 0.86 surfaces, low certainty)'),
 'lit4_sdf3': ('lit4', '29 RCTs, all with high risks of bias'),
 'lit4_seal': ('lit4', 'OR 0.67 (95% CI 0.37 to 1.19), very low certainty; neither shown superior'),
 'lit4_diet': ('lit4', 'evidence greater for fruit/vegetable and alcohol than for sugar'),
 'lit4_diet2': ('lit4', 'four showed a significant change in at least one dietary outcome'),
 'lit4_mic': ('lit4', 'OR 0.24 (95% CI 0.14 to 0.41), 7 studies, moderate quality; best technique unclear'),
 'lit4_ctr': ('lit4', 'failure higher for complete than stepwise removal (OR 2.06) and for stepwise than selective (OR 2.25), both moderate certainty'),
 'lit4_ctr2': ('lit4', 'conventional restoration v Hall crown OR 8.35, low certainty'),
}
