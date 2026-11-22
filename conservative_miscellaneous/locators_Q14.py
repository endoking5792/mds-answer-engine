# Locators for Q14 "Enumerate various tooth numbering systems." (5m). Keys prefixed q14_.
import os
T = os.environ.get('MDS_TEXTBOOKS', '/home/user/mds-textbooks/')
O = T + 'Operative_and_Dental_Materials_Textbooks/'
F_EXTRA = {
 # Essentials of Preclinical Conservative Dentistry, ed. Harpreet Singh, 2nd ed, Wolters Kluwer 2020; Ch.4 Tooth Notations by Pooja Kapoor. Offset 17 confirmed at PDF 39 (printed 22) and PDF 40 (printed 23).
 'q14_sin': (O+'Essentials_of_Preclinical_Conservative_Dentistry_Harpreet_Singh.md', 17, 'Kapoor, 2020'),
 # Garg N, Garg A, Textbook of Preclinical Conservative Dentistry, 1st ed 2011, Ch.2. Offset 7 confirmed at PDF 35 (printed 28) and PDF 36 (printed 29).
 'q14_gar': (O+'Textbook_of_Preclinical_Conservative_Dentistry.md', 7, 'Garg and Garg, 2011'),
 # Sikri VK, Textbook of Conservative and Restorative Dentistry, CBS 2020, Ch.2. Offset 19 confirmed at PDF 29 (printed 10) and PDF 32 (printed 13).
 'q14_sik': (O+'Textbook_of_Conservative_and_Restorative_Dentistry.md', 19, 'Sikri, 2020'),
 # Pickard's Guide to MID, Ch.2 (Banerjee and Watson; year verify against printed book). Offset 11 confirmed at PDF 32 (printed 21) and PDF 33 (printed 22).
 'q14_pic': (O+'Pickards_Guide_to_Minimally_Invasive_Operative_Dentistry.md', 11, 'Banerjee and Watson, 2015'),
}
L = {
 'q14_fdi': ('q14_sin', 'the second number represents the number of the tooth from the midline of the face'),
 'q14_fdi16': ('q14_sin', 'the right maxillary first molar is designated as 16 (read as one six and not sixteen)'),
 'q14_fdi54': ('q14_sin', 'the right maxillary deciduous first molar is designated as 54'),
 'q14_fdi1970': ('q14_sin', 'developed by the Fédération Dentaire Internationale in 1970'),
 'q14_zs': ('q14_sin', 'Hungarian dentist Adolf Zsigmondy who proposed this system in 1861'),
 'q14_pal': ('q14_sin', 'Palmer modified this system by changing the notation for deciduous teeth to A, B, C, D and E'),
 'q14_uni': ('q14_sin', 'was proposed by Parreidt (1882) and Cunningham (1883)'),
 'q14_uni1': ('q14_sin', 'representing maxillary right third molar, 8 representing maxillary right central incisor'),
 'q14_unidec': ('q14_sin', 'is the farthest back on maxillary right'),
 'q14_hap': ('q14_sin', 'symbol is added to the digit of the respective tooth in the upper jaw'),
 'q14_oth': ('q14_sin', 'angle system followed in Holland, South African system, Army system, Navy system and Bosworth system'),
 'q14_gzs': ('q14_gar', 'Austrian dentist Adolf Zsigmondy who developed the idea in 1861'),
 'q14_gfdi': ('q14_gar', 'This two-digit system was first introduced in 1971'),
 'q14_guni': ('q14_gar', 'This system was given by American Dental Association in 1968'),
 'q14_sfdi': ('q14_sik', 'The 20 primary teeth are represented in a similar fashion: Quadrant as 5 to 8 and tooth type as 1 to 5.'),
 'q14_spal': ('q14_sik', 'known as Palmer’s notation (Palmer, 1891)'),
 'q14_shap': ('q14_sik', 'This system was invented by Dane, Haderup (1887, 1891)'),
 'q14_pk': ('q14_pic', 'the most commonly used notations are the Palmer system'),
 'q14_pk2': ('q14_pic', 'the FDI (Federation Dentaire Internationale, favoured in mainland Europe'),
}
 
L.update({
 'q14_iso': ('q14_sin', 'It is also known as the ISO 3950 notation'),
 'q14_ada': ('q14_sin', 'adopted by the American Dental Association in 1975'),
 'q14_gdec': ('q14_gar', 'English upper case letters A through T'),
 'q14_32': ('q14_sin', 'Teeth are numbered from 1 to 32'),
})
