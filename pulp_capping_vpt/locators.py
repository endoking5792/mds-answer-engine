import re, os
# Verbatim-phrase locators for one topic. Every [SRC] fact in an answer has one entry in L.
# Run `python3 locators.py`: it must print "missing 0" before you publish.
T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))   # clone of the private textbook repo
# F: source key -> (chapter file, offset, in-text citation)
#   offset int  : printed page = PDF marker - offset (check it at 2+ pages in THAT chapter)
#   offset None : cite the PDF page marker only (use when no printed page number is visible)
O = T+'Operative_and_Dental_Materials_Textbooks/'
C = T+'Cohen_s_Pathways_of_the_Pulp_12th_edi_Louis_H_Berman_Chapterwise/'
S = T+'Seltzer_and_Bender_Dental_Pulp_Chapterwise_MD/'
V = T+'Vital_Pulp_Treatment_Chapterwise/'
# offset int: printed page = PDF page - offset (checked at two or more pages); None: no printed page number visible, PDF page cited
F = {
 'c14': (C+'14_14_Pulp_reactions_to_caries_and_dental_procedures.md', None, 'Fouad and Levin, 2021'),
 'c24': (C+'24_24_Vital_pulp_therapy.md', None, 'Bogen, Dammaschke and Chandler, 2021'),
 's13': (S+'Chapter_13_Repair_of_Pulpal_Injury_with_Dental_Materials.md', None, 'Goodis et al, 2012'),
 's14': (S+'Chapter_14_Caries_Restorative_Dentistry_and_the_Pulp.md', None, 'Tay, Messer and Schwartz, 2012'),
 'har': (T+'Harty_s_Endodontics_in_Clinical_Practice_7th_ed_Chapterwise/05_5_Maintaining_Dental_Pulp_Vitality.md', 16, 'Duncan, Smith and Cooper, 2017'),
 'gb': (T+'The_Guidebook_to_Molar_Endodontics_Chapterwise/05_5_Vital_Pulp_Therapy_for_Permanent_Molars_Lars_Bj_rndal_Guid.md', 16, 'Bjørndal, 2025'),
 'v4a': (V+'02_Pages_61_90.md', 18, 'Fransson and Bjørndal, 2024'),
 'v4b': (V+'03_Pages_91_120.md', 18, 'Fransson and Bjørndal, 2024'),
 'v5': (V+'03_Pages_91_120.md', 19, 'Dammaschke, 2024'),
 'v6': (V+'04_Pages_121_150.md', 19, 'Careddu et al, 2024'),
 'v7': (V+'05_Pages_151_180.md', 20, 'Dal-Fabbro, de Souza Araújo and Bottino, 2024'),
 'v10': (V+'07_Pages_211_240.md', 21, 'Cushley et al, 2024'),
 'sum6': (O+'Summitts_Fundamentals_of_Operative_Dentistry.md', None, 'Hilton and Summitt, 2013'),
 'sik': (O+'Textbook_of_Conservative_and_Restorative_Dentistry.md', 19, 'Sikri, 2020'),
 'mzA': (O+'Operative_Dentistry_Marzouk.md', 4, 'Marzouk et al, 1985'),
 'mo': (O+'Modern_Operative_Dentistry.md', None, 'de Mello Torres et al, 2020'),
 'stu': (O+'Sturdevants_Art_and_Science_of_Operative_Dentistry_2e_South_Asian.md', 19, 'Ritter et al, 2019'),
 'phi': (O+'Phillips_Science_of_Dental_Materials.md', 16, 'Primus and Shen'),
 'ing27': (T+'Ingles_Endodontics_7th_Chapterwise/27_Chapter_27_Vital_Pulp_Therapy.md', -100, 'Bogen and Chandler, 2019'),
 'gro': (T+'Grossman_s_Endodontic_Practice_14th_ed_1_Chapterwise/11_Chapter_11_Vital_Pulp_Therapy_and_Apexification.md', 25, 'Gopikrishna, 2021'),
 'ske': (T+'Vimal_K_Sikri_Essentials_of_Endodontics_2nd_Ed_Chapterwise/25_25_Vital_Pulp_Therapy.md', 21, 'Sikri, 2019'),
}
# L is merged from loc_*.py, each holding a dict named L
L = {}
import glob, importlib.util
for _p in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'loc_*.py'))):
    _s = importlib.util.spec_from_file_location(os.path.basename(_p)[:-3], _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
    _d = set(L) & set(_m.L)
    if _d: raise SystemExit(f'duplicate keys {_d} in {_p}')
    L.update(_m.L)
def norm(s):
    s = re.sub(r'\u00ad\s*', '', s).replace('\u2010', '-')  # soft hyphen, also at a line end (Phillips' extraction)
    s = re.sub(r'\s+', ' ', s).replace('- ', '')
    return s.strip()
_cache = {}
def _pages(path):
    if path in _cache: return _cache[path]
    if path.endswith('.pdf'):
        import fitz
        d = fitz.open(path); pages = {i+1: p.get_text() for i,p in enumerate(d)}
    else:
        txt = open(path,encoding='utf8').read()
        parts = re.split(r'(?:<!-- PDF page (\d+) -->|===== PAGE (\d+) =====)', txt)
        pages = {}
        for i in range(1,len(parts),3):
            cur = int(parts[i] or parts[i+1]); pages[cur] = pages.get(cur,'')+' '+parts[i+2]
    _cache[path] = {k: norm(v) for k,v in pages.items()}
    return _cache[path]
def find(key):
    f,ph = L[key]; path,off,cite = F[f]
    pages = _pages(path); n = norm(ph)
    hits = [p for p,t in pages.items() if n in t]
    if hits: return hits[0],None
    ks = sorted(pages)
    for a,b in zip(ks,ks[1:]):
        if n in pages[a]+' '+pages[b]: return a,None
    return None,None
def page_label(key):
    p,_ = find(key); f = L[key][0]; off = F[f][1]
    if p is None: return None
    if isinstance(off,tuple): return f"p.{off[1]+p-1}"
    if off is None: return f"PDF p.{p}"
    return f"PDF p.{p} (printed p.{p-off})"
if __name__=='__main__':
    bad = 0
    for k in L:
        lab = page_label(k)
        if lab is None: bad += 1; print('MISSING', k, L[k][1][:70])
    print('checked', len(L), 'missing', bad)
