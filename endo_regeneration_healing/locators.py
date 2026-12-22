import re, os
# Verbatim-phrase locators for one topic. Every [SRC] fact in an answer has one entry in L.
# Run `python3 locators.py`: it must print "missing 0" before you publish.
T = os.environ.get('MDS_TEXTBOOKS', os.path.expanduser('~/mds-textbooks/'))   # clone of the private textbook repo
# F: source key -> (chapter file, offset, in-text citation)
#   offset int  : printed page = PDF marker - offset (check it at 2+ pages in THAT chapter)
#   offset None : cite the PDF page marker only (use when no printed page number is visible)
B = T
F = {
 'coh': (T+'Cohen_s_Pathways_of_the_Pulp_12th_edi_Louis_H_Berman_Chapterwise/12_12_Regenerative_endodontics.md', None, 'Diogenes, Simon and Law, 2021'),
 'ing': (T+'Ingles_Endodontics_7th_Chapterwise/29_Chapter_29_Regenerative_Endodontics.md', -111, 'Diogenes and Smith, 2019'),
 'sik': (T+'Vimal_K_Sikri_Essentials_of_Endodontics_2nd_Ed_Chapterwise/38_38_Regenerative_Endodontics.md', 21, 'Sikri, 2019'),
 'gro': (T+'Grossman_s_Endodontic_Practice_14th_ed_1_Chapterwise/12_Chapter_12_Regenerative_Endodontics.md', 25, 'Gopikrishna, 2021'),
 'sel': (T+'Seltzer_and_Bender_Dental_Pulp_Chapterwise_MD/Chapter_05_Stem_Cells_and_Regeneration_of_the_Pulpodentin_Complex.md', None, 'Murray and García-Godoy, 2012'),
 'prog': (T+'Endodontic_Prognosis_Clinical_Guide_Chapterwise/05_5_Regenerative_Approaches_in_Endodontic_Therapies_of_Immatur.md', 9, 'Kang and Bogen, 2017'),
 'tor': (T+'Endodontics_Principles_and_Practice_Chapterwise/10_10_Management_of_the_Vital_Pulp_and_of_Immature_Teeth.md', 7, 'Diogenes, Botero and Kang, 2021'),
 'vpt': (T+'Vital_Pulp_Treatment_Chapterwise/06_Pages_181_210.md', 21, 'Widbiller and Galler, 2024'),
 'vpt2': (T+'Vital_Pulp_Treatment_Chapterwise/07_Pages_211_240.md', 21, 'Widbiller and Galler, 2024'),
 'cus': (T+'Vital_Pulp_Treatment_Chapterwise/07_Pages_211_240.md', 21, 'Cushley et al., 2024'),
 'pm': (os.path.join(os.path.dirname(os.path.abspath(__file__)),'pubmed_abstract_phrases.md'), 'abs', 'PubMed abstract'),
}
L = {}
import glob, importlib.util
for _p in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'locset_*.py'))):
    _s = importlib.util.spec_from_file_location(os.path.basename(_p)[:-3], _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
    for _k, _v in getattr(_m, 'F', {}).items(): F[_k] = (T+_v[0],)+_v[1:]
    for _k, _v in _m.L.items():
        assert _k not in L or L[_k] == _v, 'key clash '+_k
        L[_k] = _v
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
    if off == 'abs': return f"PubMed abstract, PMID {p}"
    if off is None: return f"PDF p.{p}"
    return f"PDF p.{p} (printed p.{p-off})"
if __name__=='__main__':
    bad = 0
    for k in L:
        lab = page_label(k)
        if lab is None: bad += 1; print('MISSING', k, L[k][1][:70])
    print('checked', len(L), 'missing', bad)
