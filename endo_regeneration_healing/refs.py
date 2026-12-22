"""Shared Vancouver strings; `python3 refs.py canonical/<file>` fills the reference list from {{R:key,key}} in order given."""
import sys,re
R={
'coh':"Diogenes A, Simon S, Law AS. Regenerative endodontics. In: Berman LH, Hargreaves KM, editors. Cohen's pathways of the pulp. 12th ed. St Louis: Elsevier; 2021. Ch.12.",
'ing':"Diogenes AR, Smith AJ. Regenerative endodontics. In: Rotstein I, Ingle JI, editors. Ingle's endodontics. 7th ed. Raleigh (NC): PMPH USA; 2019. Ch.29.",
'sik':"Sikri VK. Regenerative endodontics. In: Essentials of endodontics. 2nd ed. New Delhi: CBS Publishers; 2019. Ch.38.",
'gro':"Gopikrishna V, editor. Grossman's endodontic practice. 14th ed. Wolters Kluwer; 2021. Ch.12, Regenerative endodontics.",
'gro3':"Gopikrishna V, editor. Grossman's endodontic practice. 14th ed. Wolters Kluwer; 2021. Ch.3, Rationale of endodontic treatment.",
'sel':"Murray PE, García-Godoy F. Stem cells and regeneration of the pulpodentin complex. In: Hargreaves KM, Goodis HE, Tay FR, editors. Seltzer and Bender's dental pulp. 2nd ed. Chicago: Quintessence; 2012. Ch.5.",
'prog':"Kang MK, Bogen G. Regenerative approaches in endodontic therapies of immature teeth. In: Chugal N, Lin LM, editors. Endodontic prognosis: clinical guide for optimal treatment outcome. Cham: Springer; 2017. Ch.5.",
'tor':"Diogenes A, Botero T, Kang M. Management of the vital pulp and of immature teeth. In: Torabinejad M, Fouad AF, Shabahang S, editors. Endodontics: principles and practice. 6th ed. St Louis: Elsevier; 2021. Ch.10.",
'vpt':"Widbiller M, Galler KM. Regenerative endodontics. In: Duncan HF, El-Karim IA, editors. Vital pulp treatment. Hoboken (NJ): Wiley Blackwell; 2024. Ch.9.",
'cus':"Cushley S, Shimizu E, Kobayashi Y, Nagendrababu V. Ch.10. In: Duncan HF, El-Karim IA, editors. Vital pulp treatment. Hoboken (NJ): Wiley Blackwell; 2024.",
'kim':"Kim SG. Dental pulp regeneration. In: Jain P, editor. Current therapy in endodontics. Ames (IA): Wiley Blackwell; 2016. Ch.11.",
'nak':"Nakashima M, Iohara K, Murakami M, Nakamura H, Sato Y, Ariji Y, et al. Pulp regeneration by transplantation of dental pulp stem cells in pulpitis: a pilot clinical study. Stem Cell Res Ther. 2017;8(1):61. doi:10.1186/s13287-017-0506-5",
'xua':"Xuan K, Li B, Guo H, Sun W, Kou X, He X, et al. Deciduous autologous tooth stem cells regenerate dental pulp after implantation into injured teeth. Sci Transl Med. 2018;10(455):eaaf3227. doi:10.1126/scitranslmed.aaf3227",
'bri':"Brizuela C, Meza G, Urrejola D, Quezada MA, Concha G, Ramírez V, et al. Cell-based regenerative endodontics for treatment of periapical lesions: a randomized, controlled phase I/II clinical trial. J Dent Res. 2020;99(5):523-9. doi:10.1177/0022034520913242",
'hil':"Hilkens P, Driesen RB, Wolfs E, Gervois P, Vangansewinkel T, Ratajczak J, et al. Cryopreservation and banking of dental stem cells. Adv Exp Med Biol. 2016;951:199-235. doi:10.1007/978-3-319-45457-3_17",
'thi':"Thirumala S, Goebel WS, Woods EJ. Clinical grade adult stem cell banking. Organogenesis. 2009;5(3):143-54. doi:10.4161/org.5.3.9811",
'gro1':"Gopikrishna V, editor. Grossman's endodontic practice. 14th ed. Wolters Kluwer; 2021. Ch.1, The dental pulp and periradicular tissues.",
'gro13':"Gopikrishna V, editor. Grossman's endodontic practice. 14th ed. Wolters Kluwer; 2021. Ch.1, The dental pulp and periradicular tissues; Ch.3, Rationale of endodontic treatment.",
'lin':"Lin LM, Huang GTJ. Pathobiology of apical periodontitis. In: Berman LH, Hargreaves KM, editors. Cohen's pathways of the pulp. 12th ed. St Louis: Elsevier; 2021. Ch.16.",
'coh11':"Johnson BR, Fayad MI, Berman LH. Periradicular surgery. In: Berman LH, Hargreaves KM, editors. Cohen's pathways of the pulp. 12th ed. St Louis: Elsevier; 2021. Ch.11.",
'gul3':"Gulabivala K, Ng YL. Biological and clinical rationale for root-canal treatment and management of its failure. In: Gulabivala K, Ng YL, editors. Endodontics. 4th ed. Edinburgh: Mosby; 2014. Ch.3.",
'sik7':"Sikri VK. Rationale of endodontic treatment. In: Essentials of endodontics. 2nd ed. New Delhi: CBS Publishers; 2019. Ch.7.",
'sik32':"Sikri VK. Surgical endodontics. In: Essentials of endodontics. 2nd ed. New Delhi: CBS Publishers; 2019. Ch.32.",
'adj':"Torabinejad M, Lundgren T, Tatakis DN, Fayad MI. Adjunctive procedures. In: Torabinejad M, Rubinstein R, editors. The art and science of contemporary surgical endodontics. Hanover Park (IL): Quintessence; 2017. Ch.15.",
'har7':"Schäfer E. Preparation of the root canal system. In: Chong BS, editor. Harty's endodontics in clinical practice. 7th ed. Elsevier; 2017. Ch.7.",
'har5':"Duncan HF, Smith AJ, Cooper PR. Maintaining dental pulp vitality. In: Chong BS, editor. Harty's endodontics in clinical practice. 7th ed. Elsevier; 2017. Ch.5.",
'wei':"Weine FS. Basis for successful endodontics. In: Endodontic therapy. 6th ed. St Louis: Mosby; 2004. Ch.1.",
'siq':"Siqueira JF Jr, Rôças IN. Controlling endodontic infections: an overview. In: Siqueira JF Jr, editor. Treatment of endodontic infections. 2nd ed. Quintessence; 2022. Ch.11.",
'ing33':"Gulabivala K, Ng YL. Outcomes of endodontic therapy. In: Rotstein I, Ingle JI, editors. Ingle's endodontics. 7th ed. Raleigh (NC): PMPH USA; 2019. Ch.33.",
'gul12':"Gulabivala K, Ng YL, editors. Endodontics. 4th ed. Edinburgh: Mosby; 2014. Ch.12, The perio–endo interface.",
'har12':"Sigurdsson A, Bourguignon C. Endodontic aspects of traumatic injuries. In: Chong BS, editor. Harty's endodontics in clinical practice. 7th ed. Elsevier; 2017. Ch.12.",
'sik10':"Sikri VK. Endodontic case selection: treatment planning. In: Essentials of endodontics. 2nd ed. New Delhi: CBS Publishers; 2019. Ch.10.",
'bar':"Barnett F. Anatomy, access, and length determination. In: Chugal N, Lin LM, editors. Endodontic prognosis: clinical guide for optimal treatment outcome. Cham: Springer; 2017. Ch.7.",
}
if __name__=='__main__':
    for p in sys.argv[1:]:
        t=open(p,encoding='utf8').read()
        m=re.search(r'\{\{R:(.*?)\}\}',t)
        if m:
            ks=[k.strip() for k in m.group(1).split(',')]
            t=t.replace(m.group(0),'\n'.join(f'{i}. {R[k]}' for i,k in enumerate(ks,1))); open(p,'w',encoding='utf8').write(t)
