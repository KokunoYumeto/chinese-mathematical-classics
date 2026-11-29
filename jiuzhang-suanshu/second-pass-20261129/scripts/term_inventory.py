"""Collect terminology occurrences for manual comparison; never auto-approve them."""
from pathlib import Path
import csv,json,re,unicodedata
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT.parent/'work'
VARIANTS=str.maketrans({'句':'勾','羃':'冪','幂':'冪','靑':'青','亷':'廉','釐':'厘','凖':'準','徧':'遍','𮮐':'黍','鴈':'雁','閒':'間','乗':'乘','傜':'徭','内':'內','竝':'并','併':'并','幷':'并','强':'強','彊':'強','荅':'答','寔':'實','髙':'高','逺':'遠','歩':'步','卽':'即','㑹':'會','從':'縱','亘':'亙','圗':'圖','倂':'并'})
def canonical(s):return unicodedata.normalize('NFKC',s).translate(VARIANTS)
def norm(s):
    return re.sub(r"[^a-zü]",'',s.lower())
def loadunits(p):return [json.loads(x) for x in p.read_text().splitlines()]
def candidates(u,r):
    forms=r['zh'].split('／')
    if not any(canonical(s) in canonical(u['zh']) for s in forms):return []
    romans={norm(x) for x in r['romanization'].split(';')}
    found=[]
    for m in re.finditer(r'\(([^()]{1,100})\)',u['en']):
        inside=m.group(1)
        roman=re.split(r'[\u2e80-\u9fff]',inside)[0].strip()
        if norm(roman) not in romans and not any(canonical(s) in canonical(inside) for s in forms):continue
        before=u['en'][:m.start()].rstrip()
        words=re.split(r'(?<=[.!?;:\[\]])\s*',before)[-1].split()
        prefix=' '.join(words[-10:])
        found.append({'unit':u['id'],'prefix':prefix,'parenthesis':inside})
    return found
def inventory():
    terms=list(csv.DictReader((ROOT/'TERMS_DATA.tsv').open(),delimiter='\t'))
    works={'jiuzhang':loadunits(ROOT/'edition/units.jsonl')}
    works.update({p.name.split('_')[0]:loadunits(p) for p in (SOURCE/'other_works').glob('*_units.jsonl')})
    normalized={w:[(u,canonical(u['zh'])) for u in us]for w,us in works.items()}
    out=[]
    for n,r in enumerate(terms,1):
        item={'n':n,**r,'works':{}}
        for work,us in works.items():
            forms=[canonical(f)for f in r['zh'].split('／')]
            hits=[u for u,z in normalized[work] if any(f in z for f in forms)]
            hits=sorted(hits,key=lambda u:len(u['zh']))
            item['works'][work]={'ids':[u['id'] for u in hits],'inline':[x for u in hits for x in candidates(u,r)]}
        out.append(item)
    return out
if __name__=='__main__':
    import sys
    data=inventory()
    private=ROOT.parent/'private';private.mkdir(exist_ok=True)
    (private/'term_inventory.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
    a=int(sys.argv[1])if len(sys.argv)>1 else 1;b=int(sys.argv[2])if len(sys.argv)>2 else len(data)
    mode=sys.argv[3]if len(sys.argv)>3 else'all'
    for r in data[a-1:b]:
        if mode=='other' and not any(x['ids'] for w,x in r['works'].items()if w!='jiuzhang'):continue
        print('\nTERM',r['n'],r['zh'],r['romanization'],'OURS',r['rendering'])
        for work,hit in r['works'].items():
            if mode=='ours'and work!='jiuzhang':continue
            if mode=='other'and work=='jiuzhang':continue
            if not hit['ids']:continue
            print(work,'count',len(hit['ids']),'short units',','.join(hit['ids'][:4]))
            seen=set()
            for c in hit['inline']:
                key=c['prefix']+' ('+c['parenthesis']+')'
                if key in seen:continue
                seen.add(key);print(c['unit'],key)
