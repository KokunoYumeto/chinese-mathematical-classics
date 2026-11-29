"""Generate a lexical candidate index over the supplied companion translations.

The output indexes terms, unit identifiers and counts only; it does not copy sources.
Candidates require human lexical-sense judgment, especially one-character heads.
"""
from pathlib import Path
import re,json,csv
ROOT=Path(__file__).resolve().parents[1]
ORIGINAL=ROOT.parent/'work/other_works'
variants=str.maketrans({'歩':'步','竒':'奇','亷':'廉','圎':'圓','圆':'圓','從':'從','术':'術','数':'數','畆':'畝','觔':'斤','䇿':'策','㣲':'微','巳':'已','筭':'算','羃':'冪','幂':'冪','幷':'并','併':'并','倂':'并','乗':'乘','髙':'高','廣':'廣','实':'實','寔':'實','斜':'斜','鼈':'鱉','阜':'阜','内':'內','粧':'妝','𮅕':'算','餘':'餘','句':'勾','個':'箇','杪':'秒','汎':'泛','氂':'釐'})
def norm(s):return s.translate(variants)
rows=[]
for line in (ROOT/'TERMS.md').read_text().splitlines():
    if line.startswith('| ') and not line.startswith('| Chinese'):
        z,e,r=[x.strip() for x in line.strip('|').split('|')]
        bare=re.sub(r'（.*?）|\(.*?\)','',z)
        atoms=[x.strip() for x in re.split('[／；;/、]',bare) if re.fullmatch(r'[\u3400-\u9fff\U00020000-\U000313ff]+',x.strip())]
        rows.append((z,e,r,atoms))
works={p.stem.replace('_units',''):[json.loads(l) for l in p.read_text().splitlines()] for p in sorted(ORIGINAL.glob('*.jsonl'))}
normalized={w:[(u['id'],norm(u['zh'])) for u in us] for w,us in works.items()}
index=[]
for i,(z,e,r,atoms) in enumerate(rows,1):
    for w,units in works.items():
        matched={a:[uid for uid,zhn in normalized[w] if norm(a) in zhn] for a in atoms}
        found=sorted(set(k for v in matched.values() for k in v))
        index.append({'term_no':i,'zh':z,'ours':e,'this_evidence':r,'other_work':w,'atoms':atoms,'matches':matched,'count':len(found),'status':'pending lexical inspection' if found else 'no lexical string match'})
# This is an index of our editorial work, not a source extraction.
(ROOT/'records/term_candidates.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in index))
print(json.dumps({'entries':len(rows),'comparisons':len(index),'candidate_comparisons':sum(bool(x['count']) for x in index),'candidate_terms':len(set(x['term_no'] for x in index if x['count'])),'works':{w:len(v) for w,v in works.items()}},ensure_ascii=False))
