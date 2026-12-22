# Locators added during the topic review of 2026-12-23.
import os
F_EXTRA = {'rvpre': (os.path.join(os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/')), 'Operative_and_Dental_Materials_Textbooks', [f for f in os.listdir(os.path.join(os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/')), 'Operative_and_Dental_Materials_Textbooks')) if f.startswith('Essentials_of_Preclin')][0]), None, 'Essentials of Preclinical Conservative Dentistry')}
F_EXTRA['rvsu14'] = (os.path.join(os.path.dirname(F_EXTRA['rvpre'][0]), 'Summitts_Fundamentals_of_Operative_Dentistry.md'), None, 'Cakir-Ustun, Lawson and Burgess, 2013')
L = {
 'rv_radgic': ('rvsu14', '80% reduction in recurrent caries lesions adjacent to fluoride-releasing restorations'),
 'rv_senile': ('q3sk', 'Root surface caries also referred to as senile caries'),
 'rv_acute': ('rvpre', 'the dentin is usually stained light yellow'),
 'rv_fibre': ('kd', 'there is no evidence that fibrous foods clean teeth'),
 'rv_sdfall': ('lit4', 'silver allergy is a contraindication; relative contraindications include significant desquamative gingivitis or mucositis'),
 'rv_sdftaste': ('lit4', 'transient metallic or bitter taste'),
 'rv_sdftub': ('lit4', 'layer partially plugging the dentinal tubules'),
 'rv_sal': ('lit4', 'water-spray and reapplication of the bonding system could revert the impairment'),
 'rv_radpat': ('lit4', 'type 1 cervical is most common and can lead to amputation of the crown'),
 'rv_radcol': ('lit4', 'brown-black discoloration of the entire tooth crowns'),
 'rv_radext': ('lit4', 'should be extracted in the preradiation phase so as to reduce the risk of osteoradionecrosis'),
 'rv_radgel': ('lit4', '1% neutral sodium fluoride gel applied daily in custom trays'),
}
