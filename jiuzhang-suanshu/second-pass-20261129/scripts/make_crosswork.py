"""Export the manually adjudicated crosswork terminology comparison.

The occurrence inventory is a search aid, not an automatic translation alignment.
Only the independently recorded choices become contrast rows.
"""
from pathlib import Path
import csv,json,hashlib
from term_inventory import inventory
R=Path(__file__).resolve().parents[1]
NAMES={'S':('shushu-jiuzhang','數書九章 / 數學九章 — Mathematical Treatise in Nine Sections'),
       'C':('ceyuan-haijing','測圓海鏡 — Sea Mirror of Circle Measurements'),
       'Z':('sunzi-suanjing','孫子算經 — The Mathematical Classic of Master Sun')}
rs=inventory(); byn={r['n']:r for r in rs}
units={u['id']:u for p in (R.parent/'work/other_works').glob('*.jsonl') for u in [json.loads(x)for x in p.read_text().splitlines()]}
choices=[]; contrasts={}
for line in (R/'scripts/crosswork_choices.txt').read_text().splitlines():
    if not line or line.startswith('#'):continue
    n,code,there,ids,reason=line.split('|');n=int(n);r=byn[n];work,name=NAMES[code]
    for uid in ids.split('; '):
        assert uid in units,(n,uid)
        assert uid in r['works'][work]['ids'],(n,r['zh'],uid)
    row={'zh':r['zh'],'this_work':'九章算術 — The Nine Chapters on the Mathematical Art',
         'other_work':name,'rendering_there':there,'ours':r['rendering'],
         'reason':reason+' Attestation: '+ids+'.'}
    choices.append((n,code,row));contrasts[(n,work)]=ids
choices.sort(key=lambda x:(x[0],x[1]))
with (R/'TERMS_CROSSWORK.tsv').open('w')as f:
    w=csv.DictWriter(f,fieldnames=['zh','this_work','other_work','rendering_there','ours','reason'],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(x[2]for x in choices)

# False positives and distinct, non-comparable senses identified in the contextual review.
EXCLUSIONS={
 (13,'S'):'九九 occurs inside written multi-digit numerals; not the multiplication-table name.',
 (47,'S'):'同 in these occurrences is same/common or part of another compound; do not identify romanized 通 as 同.',
 (47,'C'):'Same quantities/denominators and ordinary same are distinct from the named paired 齊/同 procedure; romanized 通 is not evidence for 同.',
 (47,'Z'):'Ordinary same and compounds; no distinct technical equalizing rendering located.',
 (68,'C'):'少半徑 means less the radius; 少半 is not a one-third fraction here.',
 (75,'C'):'The hit crosses the boundary in 大積分母; it is not the compound accumulated fractions.',
 (110,'S'):'定除 occurs across fixed [number] and the verb remove; no named fixed-division quantity.',
 (131,'Z'):'減行年 means subtract the current age; it is not subtraction column.',
 (142,'S'):'Travel/work standards are covered under the separate 程 sense and 程行/功程 entries; no separate array assessment rendering.',
 (142,'C'):'Hits are within 方程, already compared as rectangular arrays.',
 (142,'Z'):'Seasonal work standard is compared under entry 352, not the array assessment sense.',
 (143,'S'):'日程數 is numbers of days of journey, not the compound assessment numbers.',
 (147,'S'):'議 is deliberation about tax relief, not a trial root-digit estimate.',
 (149,'C'):'方法 occurs within statements about a method, including borrowed-root methods; no square divisor named by this string.',
 (169,'S'):'定行陣 means determine marching formations; not definite travel.',
 (227,'S'):'人立圓 means a person stands on a circle; 立圓 is not sphere here.',
 (273,'C'):'頃 is an ordinary temporal expression; no field-area qing.',
 (285,'C'):'升 means raise a numerical position, not the capacity unit sheng.',
 (286,'C'):'合 means agree/combine, not the capacity unit ge.',
 (289,'Z'):'豆 is beans in the problem, not the ancient Qi dou measure.',
 (293,'C'):'石 is stone in a literary example, not the weight/capacity dan.',
 (295,'C'):'斤 occurs in the carpenter example, not a measured weight.',
 (296,'C'):'兩 means two/both in these passages, not the weight liang.',
 (303,'S'):'更 means further/change, not a watch of the night.',
 (303,'C'):'更 means further/change, not a watch of the night.',
 (303,'Z'):'更 means further/change, not a watch of the night.',
 (304,'C'):'日 is the diagram point Ri; no duration is specified by this label.',
 (330,'S'):'素 occurs in ordinary/adverbial language; not the plain-silk commodity.',
 (330,'C'):'素常 is habitual/always, not the plain-silk commodity.',
 (352,'C'):'The graph occurs within 方程; it is not a work/travel standard.',
 (357,'S'):'Computational rods/reckoning are compared separately; no count of the tax unit used in the township problem.',
 (357,'C'):'Computation, not a township tax assessment unit.',
 (357,'Z'):'Computation/counting rods, not a township tax assessment unit.',
 (392,'S'):'Array columns and travel, not the office-grade prefix 行.',
 (392,'C'):'Travel and array columns, not the office-grade prefix 行.',
 (392,'Z'):'Current age, phases, travel or columns, not the office-grade prefix 行.',
 (393,'S'):'Personal name 守敬 and ordinary uses, not the office-grade prefix 守.',
 (393,'C'):'株守 means cling to, not the office-grade prefix 守.',
 (394,'S'):'試 is try/examine, not the office-grade prefix 試.',
 (497,'C'):'The hit crosses the boundary in a difference denominator; not the named distribution expression.',
 (508,'C'):'細草 is detailed working; not commodity fineness.',
 (541,'S'):'徒 is only/merely, not a counted labourer.',
 (556,'S'):'定一返數 is the quantity for one return trip, not the count of return trips.',
 (571,'C'):'卒 means finally in the preface, not a soldier.',
 (614,'S'):'交質 concerns exchanged pledges, not weighing.',
 (618,'S'):'令 means let/order or is a received problematic graph, not the magistrate participant.',
 (618,'C'):'假令 and procedural let, not an official magistrate.',
 (618,'Z'):'Procedural let, not an official magistrate.',
 (620,'S'):'從者 means what follows in the array, not attendants.',
 (663,'S'):'交質 concerns exchanged pledges, not Zhang Heng’s name for the cube.',
 (665,'C'):'稱 means say/call in the cited prose, not weigh.'}
coverage=[]
for r in rs:
    for code,(work,name) in NAMES.items():
        h=r['works'][work]
        if not h['ids']:status='no occurrence under recorded graph variants';note='No term string found; no contrast row.'
        elif (r['n'],work) in contrasts:status='difference recorded';note='See TERMS_CROSSWORK.tsv; the named sense and attested rendering were adjudicated in context.'
        elif (r['n'],code) in EXCLUSIONS:status='non-comparable substring or sense';note=EXCLUSIONS[(r['n'],code)]
        else:status='compared; no additional technical contrast';note='Selected term agrees or differs only by grammar, transparent expansion or ordinary contextual use; compound/homophone matches do not establish a new rendering.'
        coverage.append([r['n'],r['zh'],name,status,len(h['ids']),'; '.join(h['ids']),note])
with (R/'TERMS_CROSSWORK_CHECK.tsv').open('w')as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['term_number','zh','other_work','disposition','candidate_unit_count','candidate_units','note']);w.writerows(coverage)
hashes=[]
for p in sorted((R.parent/'work/other_works').glob('*.jsonl')):
    hashes.append('| '+p.name+' | '+str(len(p.read_text().splitlines()))+' | '+hashlib.sha256(p.read_bytes()).hexdigest()+' |')
text='''# Crosswork terminology comparison

The complete 666-entry contextual register was searched against all three supplied readers. The comparison covers all register entries, including entries with no counterpart; it is a terminology comparison, not a second mathematical audit of those readers. The original other-work files are not changed or republished.

Searches include recorded graph variants (including 句/勾, 羃/幂/冪, 寔/實, 亷/廉, 從/縱, 徧/遍 and 步/歩), the English renderings and the edition’s untoned romanizations. Parenthetical matches are leads only: shi can be 實, 式 or 時, for example. Chinese context was used to distinguish these. Numerical digit strings, a shorter term occurring across a compound boundary, and an ordinary homograph do not automatically constitute a technical counterpart.

`TERMS_CROSSWORK.tsv` records the adjudicated contrasts, with exact source unit IDs and the reason for the rendering retained in this reader. A row can group several attested alternatives within one other work. Differences of technical sense are explicitly identified; they are not reported as errors in the other reader. Pure inflection, case and spacing are normally treated as the same rendering; the Li Shou/Lishou name spacing is recorded for identification transparency.

`TERMS_CROSSWORK_CHECK.tsv` supplies all 1,998 term/work dispositions. Its candidate-unit counts are search hits, not counts of semantically identical occurrences. The full candidate concordance permits the exclusions and contextual decisions to be reproduced. The checked files were:

| Supplied reader | Units | SHA-256 |
|---|---:|---|
'''+ '\n'.join(hashes)+f'\n\nContrast rows: {len(choices)}. Entries with at least one recorded contrast: {len(set(n for n,c,r in choices))}.\n'
(R/'TERMS_CROSSWORK_CHECK.md').write_text(text)
print('Contrasts',len(choices),'term/work dispositions',len(coverage))
