# Second-reader locators (agent a, Q01 to Q08), 2026-12-23. Keys start with ya.
import os
_T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))
_j = lambda *p: os.path.join(_T, *p)
F_EXTRA = {
 'yasin': (_j('Operative_and_Dental_Materials_Textbooks', 'Essentials_of_Preclinical_Conservative_Dentistry_Harpreet_Singh.md'), 17, 'Singh and Sroa, 2020'),
 'yagul': (_j('Endodontics_Kishor_Gulabivala_Yuan_Ling_Ng_4th_Ed_Mosby_2014_Chapterwise', '06_6_Pre_endodontic_management.md'), 9, 'Gulabivala and Ng, 2014'),
 'yac17': (_j('Cohen_s_Pathways_of_the_Pulp_12th_edi_Louis_H_Berman_Chapterwise', '17_17_Evaluation_of_outcomes.md'), None, 'Ng and Gulabivala, 2021'),
 'yaami': (_j('Endodontics_Principles_and_Practice_Chapterwise', '02_2_Systemic_Health_Considerations_in_the_Endodontic_Patient_a.md'), 7, 'Aminoshariae and Fouad, 2021'),
 'yamal': (_j('Endodontic_Prognosis_Clinical_Guide_Chapterwise', '11_11_Local_Systemic_and_Genetic_Considerations_of_Endodontic_T.md'), 7, 'Malek and Lin, 2017'),
}
L = {
 # infection control
 'ya1cri': ('yasin', 'Instruments that contact cut tissues or penetrate the tissues'),
 'ya1sem': ('yasin', 'Semi-critical items should not be disinfected'),
 'ya1non': ('yasin', 'These include chairs, tables'),
 'ya1yel': ('yasin', 'tissue/ organs, pathological waste, soiled cotton'),
 'ya1red': ('yasin', 'Infectious plastic waste—tubes, gloves'),
 'ya1blu': ('yasin', 'Cardboard blue box: Glass waste, glass slides'),
 'ya1src': ('yasin', 'tested for hepatitis B, hepatitis C and HIV'),
 'ya1was': ('yasin', 'The wound should be washed with soap'),
 'ya1hcv': ('yasin', 'There is no PEP available till'),
 'ya1200': ('yasin', 'should contain no more than 200 colony'),
 'ya1chk': ('fen', 'Infection Prevention Checklist for Dental Settings'),
 'ya1alc': ('fen', 'Not recommended for environmental surface cleaning'),
 'ya1hyp': ('fen', 'Hypochlorites (600–6,000 ppm'),
 'ya1iod': ('fen', 'Iodophors (450 ppm, 10 min on precleaned surface'),
 'ya1phe': ('fen', 'Synthetic phenolics (<3%'),
 'ya1nit': ('fen', 'toward the universal use of nitrile gloves'),
 'ya1tst': ('fen', 'should be tested for HBV surface antigen'),
 'ya1htm': ('yagul', 'should only be reused on the same patient'),
 'ya1new': ('yagul', 'a new packet of files should be sterilized before use'),
 'ya1sal': ('sik', 'Use sterile water/saline when flushing open vascular sites'),
 'ya1spt': ('fen', 'generally spores of Bacillus stearothermophilus or Bacillus subtilis'),
 'ya1bur': ('sik', 'Steam autoclaves effectively sterilize burs'),
 'ya1pre': ('sq0', 'Some brands are already sterilized'),
 # geriatric
 'ya2vas': ('lev', 'elective dental treatment should be delayed until the blood pressure is under control'),
 'ya2inr': ('yaami', 'maintenance of the INR at the 2- to 3-unit range'),
 'ya2ant': ('yaami', 'anticoagulant therapy should not be altered'),
 'ya2pac': ('wal', 'unlikely that these tests could cause a pacemaker to malfunction'),
 'ya2dpc': ('yac17', 'did not have a significant influence on success'),
 'ya2ipc': ('yac17', 'pulpal exposure during excavation were significant negative prognostic factors'),
 'ya2edt': ('lev', 'Copious use of chelating agent'),
 'ya2nao': ('lev', 'Frequent irrigation with sodium hypochlorite'),
 'ya2one': ('wal', 'must rely on others for transportation'),
 'ya3age': ('yac17', 'age and sex consistently had no significant effect on outcome'),
 'ya3mal': ('yamal', 'may be confounded by the smaller number of older patients'),
 'ya3dia': ('wal', 'There is no evidence that this presumption is true'),
 'ya3frx': ('gor', 'Root fractures may occur when much taper is given to the canals'),
 'ya3asa': ('lev', 'type IV or type V patient'),
 'ya4rec': ('s3', 'is at least twice that of amalgam restorations in high caries risk patients'),
 'ya4rep': ('pre', 'repairing rather than replacing failing restorations'),
}
L.update({
 'ya8vac': ('yagul', 'steam-sterilizers with a vacuum phase are generally recommended'),
 'ya8pap': ('yagul', 'unsuitable for sterilizing cotton wool and paper products'),
})
