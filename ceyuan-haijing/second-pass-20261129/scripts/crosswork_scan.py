"""Read all supplied companion units and index shared glossary terms.
Only short necessary rendering quotations enter the final comparison report.
"""
import csv,json,re,collections,argparse
from pathlib import Path
import audit
p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--start',type=int,default=0);p.add_argument('--end',type=int,default=999);a=p.parse_args()
rs=list(csv.DictReader((audit.ROOT/'review/terms_catalog.tsv').open(),delimiter='\t'))
norm=lambda s:re.sub('[^a-zü]','',s.lower())
variants=str.maketrans({'頋':'顧','虚':'虛','髙':'高','乗':'乘','歩':'步','亷':'廉',
                      '寔':'實','幂':'冪','羃':'冪','圎':'圓','内':'內','逺':'遠'})
zh_norm=lambda s:s.translate(variants)
out=[]
for name in ['jiuzhang-suanshu','shushu-jiuzhang','sunzi-suanjing']:
 us=list(map(json.loads,(a.source/'other_works'/f'{name}_units.jsonl').open()))
 print('WORK',name,len(us),'units')
 for i,r in enumerate(rs):
  als=r['zh'].split('、');roman=[norm(x) for x in r['romanization'].split(';') if norm(x)]
  hs=[u for u in us if any(zh_norm(x) in zh_norm(u['zh']) for x in als)];forms={}
  for u in hs:
   for m in re.finditer(r'\(([^)]*)\)',u['en']):
    t=norm(re.sub('[\u3400-\u9fff]','',m.group(1)))
    if t in roman:
     v=re.split('[.;:\n]',u['en'][:m.start()])[-1][-68:].strip()
     if v not in forms:forms[v]=u['id']
  out.append(dict(zh=r['zh'],other_work=name,source_units=len(hs),ids=';'.join(u['id'] for u in hs),romanization_matches=len(forms)))
  if a.start<=i<a.end and forms:print(str(i),r['zh'],' | '.join(k+' ['+v+']' for k,v in list(forms.items())[:4]))
 # Named-figure compounds are indexed separately from generic headwords.
 # A literal occurrence is a candidate, not evidence of the same mathematical sense.
 named=[('通',['通']),('邊',['邊']),('底',['底']),('黄廣',['黄廣','黃廣']),
        ('黄長',['黄長','黃長']),('上髙',['上髙','上高']),('下髙',['下髙','下高']),
        ('上平',['上平']),('下平',['下平']),('大差',['大差']),('小差',['小差']),
        ('皇極',['皇極','極']),('太虚',['太虚','太虛','虚','虛']),
        ('明',['明']),('□、叀',['□','叀'])]
 suffixes=['勾','股','弦','和','較','差','黄方','黃方','積','直積','三事和']
 for label,prefixes in named:
  patterns=[p+s for p in prefixes for s in suffixes]
  hs=[u for u in us if any(zh_norm(x) in zh_norm(u['zh']) for x in patterns)]
  out.append(dict(zh='[named compounds] '+label,other_work=name,source_units=len(hs),ids=';'.join(u['id'] for u in hs),romanization_matches='not used'))
  if hs:print('NAMED',label,[(u['id'],[x for x in patterns if x in u['zh']]) for u in hs])
with (audit.ROOT/'review/CROSSWORK_COVERAGE.tsv').open('w') as f:
 w=csv.DictWriter(f,out[0].keys(),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(out)
