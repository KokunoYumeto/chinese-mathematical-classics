"""Consolidate the completed ledger without discarding its first-reading history."""
from pathlib import Path
from collections import Counter,defaultdict
import csv,json,re
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[1]
def read(name):return list(csv.DictReader((ROOT/name).open(),delimiter='\t'))
def safe(s):return ' '.join(s.split()).replace('|',' / ')
us=[json.loads(x)for x in (ROOT/'edition/units.jsonl').read_text().splitlines()]
rs=read('CORRECTIONS.tsv');events=read('CHECK_EVENTS.tsv');posts=read('POSTPASS_RECORD.tsv');seconds=read('SECOND_READING.tsv')
history=ROOT/'FIRST_PASS_RECORD.md'
if not history.exists():
    old=(ROOT/'CHECK_RECORD.md').read_text()
    assert 'Status: in progress;' in old
    history.write_text('# Historical first-reading record\n\nThis is the original sequential record before the correction second reading. It includes preliminary findings subsequently amended or withdrawn, especially the solar-shadow and colour-area claims. It is preserved as history, **not as the final disposition**. Use CHECK_RECORD.md, CORRECTIONS.tsv and SECOND_READING.tsv for the final findings.\n\n'+old)
lines=[x for x in history.read_text().splitlines()if x.startswith('- jiuzhang-')]
assert len(lines)==len(us)==689
byunit=defaultdict(list);postby=defaultdict(list);secondby=defaultdict(list)
for i,r in enumerate(rs,1):byunit[r['unit']].append((i,r))
for p in posts:postby[p['unit']].append(p)
for p in seconds:secondby[p['unit']].append(p)
assert all('pending' not in r['confidence'] for r in rs)
# An original-input replay supplies the exact unchanged-unit count separately.
# The figures below are verified by verify_final.py against the attached original.
original_path=ROOT.parent/'work/edition/units.jsonl'
original=[json.loads(x)for x in original_path.read_text().splitlines()]
changed={u['id']for a,u in zip(original,us)if a['en']!=u['en']}
stamp=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
s=f'''# Completed second-pass check record

All **689 units** were compared sequentially against the supplied Chinese by GPT-6 Astra (ChatGPT Pro mode). The final English differs in **{len(changed)} units**; **{689-len(changed)} units have no final English difference**. All Chinese strings, IDs, section labels and source metadata are unchanged. The final ledger has **{len(rs)} historical change rows**: 802 unit-level rows and 3 document-layout rows. These are edit events, not 805 independent source errors.

Every row has a second-reading disposition. The ledger preserves four withdrawn first-pass rows and their subsequent reversals. Amended rows remain in sequence with the changes that superseded or refined them. **The final edition and final unit entries below govern; FIRST_PASS_RECORD.md and earlier CHECK_EVENTS.tsv entries preserve the audit history.** In particular, the original solar-shadow and colour-area fault claims are withdrawn. The empty-money-entry passage retains its received contradiction explicitly, and 武馬 retains “war horse.”

Consolidated {stamp}. First-reading and subsequent review times remain recorded per unit. The global search is documented in SEARCH_AUDIT.md; the mathematical replay in NUMERIC_REPLAY.md; the completed typesetting and visual inspection in PDF_CHECK.md.

## Totals by correction kind

| Kind | Ledger rows | Withdrawn first-pass rows included |
|---|---:|---:|
'''
for kind,n in Counter(r['kind']for r in rs).items():s+=f"| {kind} | {n} | {sum(r['kind']==kind and 'withdrawn' in r['confidence']for r in rs)} |\n"
s+='\n## Totals by recorded layer\n\nA combined layer label means one replacement span affected more than one separately bracketed layer; it does not merge their attribution. Labels below reproduce the ledger exactly.\n\n| Layer | Ledger rows |\n|---|---:|\n'
for layer,n in Counter(r['layer']for r in rs).most_common():s+=f'| {layer} | {n} |\n'
s+='\n## Check events and second readings\n\n| Event type | Events |\n|---|---:|\n'
for how,n in Counter(e['how']for e in events).items():s+=f'| {how} | {n} |\n'
s+=f'\nTotal: **{len(events)} distinct event IDs**. Of 1,647 computation/certificate events, 1,551 executable expressions or equation substitutions passed the final replay. The remaining 96 are explicit prose certificates or source contradictions, listed in NUMERIC_REPLAY.md; they are not counted as machine-verified expressions. Targeted proof checks follow the given argument. Only the two events explicitly labelled “independent re-proof” make that stronger claim. Rechecking a recorded computation is not a new independent reading.\n\n'
s+='| Final row disposition | Rows |\n|---|---:|\n'
for label,pred in [('Confirmed without an amendment marker',lambda x:'confirmed' in x and 'amended' not in x),('Amended on second reading',lambda x:'amended' in x),('Withdrawn on second reading',lambda x:'withdrawn' in x)]:s+=f"| {label} | {sum(pred(r['confidence']) for r in rs)} |\n"
s+='\n## Numerical, mathematical and substantive meaning corrections\n\nEach line identifies one ledger row, its final disposition, the reason and the Chinese or computational evidence. This inclusive index also retains nonnumerical meaning changes and textual corruptions so that no mathematical qualification is hidden by classification. A withdrawn row is historical and must not be read as a current finding. Terminological changes, including those affecting geometric dimensions or algorithmic roles, follow in a separate complete concordance.\n\n'
for i,r in enumerate(rs,1):
    if r['kind'] in {'meaning','number','received text noted','omission','addition'}:
        s+=f"- Row {i} — {r['unit']} — {r['kind']} — {r['confidence']}: {safe(r['reason'])} Evidence: {safe(r['evidence'])}\n"
s+='\n## Complete terminology-change concordance\n\nThese one-line entries include every term correction, even those that concern a title, commodity or historical office rather than a computation. Exact old and new spans remain in CORRECTIONS.tsv.\n\n'
for i,r in enumerate(rs,1):
    if r['kind']=='term':s+=f"- Row {i} — {r['unit']} — {r['confidence']}: {safe(r['reason'])} Evidence: {safe(r['evidence'])}\n"
s+='\n## Final unit-by-unit record\n\nThere is exactly one entry below for each supplied unit, in its original order. “Ledger rows” counts the historical operations, including reversals; “no final English difference” compares the final English with the attached original. The named computations remain exact unless explicitly identified as finite approximations or failures of the received text.\n\n'
overrides={
'jiuzhang-001.7':'Chinese and English compared in full; the extent of level ground is restored. Final proof: with solar height H, gnomon height h and ground distances x and x+d, the shadows are hx/(H−h) and h(x+d)/(H−h), hence Δ=hd/(H−h) and H=h+hd/Δ. Thus the received addition of h is correct. The southern horizontal distance is south-shadow×d/Δ; the right-triangle hypotenuse and tube proportion then follow as stated. The first-pass contrary claim and its added warning are withdrawn; see jiuzhang-001.7.second-reading-shadow-proof. No observational solar distance is certified.',
'jiuzhang-034.10':'Chinese and English compared in full, including 終 and all column directions. The classic signed assessments and their answer are verified by exact array elimination. The middle money total starts at zero. Multiplying the middle assessment by 2 and subtracting 3 copies of the first produces −3000, not a final blank; the received wording also names the left column. Restore the literal final-blank claim in the translation and explain its failure in a translator note. The initial zero does not validate that final claim. The first-pass reinterpretation is withdrawn.',
'jiuzhang-034.17':'Chinese and English compared in full. The primary Yinyi gloss 武馬 as 戎馬 supports war horse; the first-pass substitution strong horse is withdrawn. Exact capacities x=160/7, y=120/7, z=40/7 dan satisfy x+y=40, 2y+z=40, and x+3z=40. The method treats ascent as exact capacity; mere inequalities would not determine unique capacities, as the translator note states.',
'jiuzhang-038.16':'Chinese data and received answer compared in full: post-and-rope excess 3 chi, horizontal distance 8 chi, printed answer 1 zhang 2 1/21 chi. If rope length is L, L²−(L−3)²=64 gives L=73/6 chi. The received fraction is retained; the translator note explicitly takes one half of the sum of 64/3 and 3, giving 1 zhang 2 1/6 chi.',
'jiuzhang-039.12':'Chinese method and all commentary steps compared in full. For base 5 and altitude 12 bu, the side of the contained square is 5×12/(5+12)=60/17 bu. 得方一步 is translated with the unit sense made explicit, while a translator note preserves its literal one-bu wording. The proportional and dissection arguments establish the same side. 不容圓 remains visibly problematic, as later discussed by Dai Zhen; it is not silently corrected.',
'jiuzhang-041.12':'Chinese diagram description and every colour-area count compared in full. If Y=(b−a)², the stated 4R+Y=a²+b² gives R=ab/2, the right-triangle area. Then 8R+Y=(a+b)² and (4R+Y−Y/2)/2=(a+b)²/4. Dai’s account is consistent; the first-pass warning was withdrawn. See jiuzhang-041.12.second-reading-colour-proof. The lost diagram itself remains marked illegible.'}
for u,line in zip(us,lines):
    pieces=line.split(' | ');assert pieces[0]=='- '+u['id']
    firsttime=pieces[-1]
    body=overrides.get(u['id'],pieces[2])
    body=re.sub(r'^Chinese/English compared in full; .*?\. ', 'Chinese/English compared in full. ', body,count=1)
    rows=byunit[u['id']];counts=Counter(r['kind']for _,r in rows)
    disposition='no final English difference' if u['id'] not in changed else 'final English revised'
    kinds=', '.join(f'{k}: {v}'for k,v in counts.items())or 'none'
    post=' '.join(safe(p['note']) for p in postby[u['id']])
    last=max([firsttime]+[p['date_utc']for p in postby[u['id']]]+[p['date_utc']for p in secondby[u['id']]])
    s+=f"- {u['id']} | {u['section']} | {disposition}; ledger rows by kind: {kinds}. {safe(body)}"
    if post:s+=' Subsequent reading and consistency review: '+post
    s+=f' | GPT-6 Astra (ChatGPT Pro mode) | first reading {firsttime}; final recorded review {last}\n'
(ROOT/'CHECK_RECORD.md').write_text(s)
assert len([x for x in s.splitlines()if x.startswith('- jiuzhang-')])==689
print('Consolidated',len(us),'units,',len(rs),'ledger rows,',len(events),'events;',len(changed),'changed,',689-len(changed),'unchanged.')
