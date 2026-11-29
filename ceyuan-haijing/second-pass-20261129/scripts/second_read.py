"""Record a personally performed, row-by-row second reading of the correction ledger.

show renders every pending change in each selected unit. Long replacements are
shown as complete edit spans with context; the complete current bilingual unit
is printed above them. No confidence decision is made automatically.
"""
import argparse, csv, difflib, hashlib, json, re
from pathlib import Path
import audit

ROOT = Path(__file__).resolve().parents[1]
REREAD = ROOT / 'review/correction_reread.tsv'
RFIELDS = ['row', 'unit', 'before_sha256', 'after_sha256', 'action', 'confidence', 'notes', 'date_utc']

def corrections():
    with (ROOT/'CORRECTIONS.tsv').open() as f:
        return list(csv.DictReader(f, delimiter='\t'))

def digest(row):
    return hashlib.sha256(json.dumps(row, ensure_ascii=False, sort_keys=True).encode()).hexdigest()

def rereads():
    if not REREAD.exists(): return []
    with REREAD.open() as f: return list(csv.DictReader(f, delimiter='\t'))

def save_table(path, fields, rows):
    with path.open('w', newline='') as f:
        w=csv.DictWriter(f, fields, delimiter='\t', lineterminator='\n');w.writeheader();w.writerows(rows)

def spans(old, new):
    if old == '__APPEND__': return ['ADD: '+new]
    if max(len(old),len(new)) < 900: return ['OLD: '+old, 'NEW: '+new]
    out=['NEW COMPLETE: '+new]; seen=set()
    ot=re.findall(r'\S+\s*',old); nt=re.findall(r'\S+\s*',new)
    for tag,a,b,c,d in difflib.SequenceMatcher(None,ot,nt,autojunk=False).get_opcodes():
        if tag=='equal': continue
        pair=(''.join(ot[a:b]).strip(),''.join(nt[c:d]).strip())
        if pair not in seen: out.append('CHANGE: '+repr(pair[0])+' → '+repr(pair[1]));seen.add(pair)
    return out or ['NO TEXT DIFFERENCE (review metadata/history).']

def show(nunits=8, maxchars=42000, start=None, compact=False):
    cs=corrections(); done={int(r['row']) for r in rereads()}
    pending=[(i,c) for i,c in enumerate(cs,1) if i not in done and (start is None or i>=start)]
    print(f'SECOND READING: {len(done)}/{len(cs)} rows recorded; {len(pending)} pending in this selection.')
    by={u['id']:u for u in audit.load()}; selected=[]
    for i,c in pending:
        if c['unit'] not in selected: selected.append(c['unit'])
        if len(selected)>=nunits: break
    used=0
    for uid in selected:
        u=by[uid]; rows=[(i,c) for i,c in pending if c['unit']==uid]
        block=[f'\n### {uid} {u["section"]} ROWS '+','.join(str(i) for i,c in rows), 'ZH '+u['zh']]
        if not compact: block += ['CURRENT EN '+u['en']]
        for i,c in rows:
            block += [f'ROW {i} | {c["kind"]} | {c["layer"]}']+spans(c['old'],c['new'])
            block += ['REASON: '+c['reason'], 'EVIDENCE: '+c['evidence']]
        txt='\n'.join(block)
        if used and used+len(txt)>maxchars: break
        print(txt);used+=len(txt)

def event(uid, section, how, result):
    p=ROOT/'CHECK_EVENTS.tsv'
    with p.open() as f: es=list(csv.DictReader(f,delimiter='\t'))
    suffix=[]
    for e in es:
        if e['id']==uid:suffix.append(1)
        elif e['id'].startswith(uid+'.'):
            tail=e['id'][len(uid)+1:]
            if tail.isdigit():suffix.append(int(tail))
    eid=uid+'.'+str(max(suffix,default=0)+1)
    audit.table_append(p,audit.EVENTS,[dict(id=eid,date_utc=audit.now(),who=audit.WHO,how=how,result=result,where=uid+' '+section)])

def review(payload):
    cs=corrections(); rs=rereads();done={int(r['row']) for r in rs}
    indices=payload['rows']; assert indices and len(indices)==len(set(indices))
    units={};t=audit.now()
    for i in indices:
        assert i not in done,('already reviewed',i)
        c=cs[i-1]; before=digest(c);d=payload.get('decisions',{}).get(str(i),{})
        action=d.get('action',payload.get('action','confirmed'))
        conf=d.get('confidence',payload.get('confidence','high'))
        assert action in ['confirmed','amended','withdrawn']
        assert conf in ['high','medium','low']
        for k,v in d.get('fields',{}).items():
            assert k in ['layer','kind','reason','evidence'];c[k]=v
        c['confidence']=conf+'; '+action+' on second reading'
        notes=d.get('notes',payload.get('notes',''))
        assert notes,'Explicit second-reading notes required.'
        rs.append(dict(row=i,unit=c['unit'],before_sha256=before,after_sha256=digest(c),action=action,confidence=conf,notes=notes,date_utc=t))
        units.setdefault(c['unit'],[]).append(str(i))
    save_table(ROOT/'CORRECTIONS.tsv',audit.FIELDS,cs);save_table(REREAD,RFIELDS,rs)
    us={u['id']:u for u in audit.load()}
    for uid,nums in units.items():
        event(uid,us[uid]['section'],'used and rechecked in this run','Second reading of correction rows '+','.join(nums)+': '+payload.get('notes','See correction_reread.tsv for individual decisions.'))
    with (ROOT/'progress.log').open('a') as f:f.write('second reading rows '+','.join(map(str,indices))+' done '+t+'\n')
    audit.record_report();print(f'RECORDED {len(indices)} row decisions; total {len(rs)}/{len(cs)}.')

def amend(payload):
    us=audit.load();by={u['id']:u for u in us}; cs=corrections(); changed=[]
    texp=ROOT/'edition/ceyuan-haijing.tex';tex=texp.read_text()
    for item in payload['units']:
        u=by[item['id']];before=dict(u); newrows=[]
        for c in item['changes']:
            old=u['en'] if c['old']=='__ALL__' else c['old'];new=c['new']
            if old=='__APPEND__':u['en']+='\n\n'+new
            else:
                assert old in u['en'],(u['id'],old)
                assert c.get('all') or u['en'].count(old)==1,(u['id'],old,u['en'].count(old))
                u['en']=u['en'].replace(old,new) if c.get('all') else u['en'].replace(old,new,1)
            row={k:c.get(k,'') for k in audit.FIELDS}
            row.update(unit=u['id'],section=u['section'],old=old,new=new,confidence='pending second reading')
            newrows.append(row)
        oldtex=audit.unit_tex(before);assert oldtex in tex,('TeX mismatch',u['id'])
        tex=tex.replace(oldtex,audit.unit_tex(u),1)
        cs.extend(newrows);changed.append((u['id'],len(cs)-len(newrows)+1,len(cs)))
    (ROOT/'edition/units.jsonl').write_text('\n'.join(json.dumps(u,ensure_ascii=False) for u in us)+'\n')
    texp.write_text(tex);save_table(ROOT/'CORRECTIONS.tsv',audit.FIELDS,cs)
    for item in payload['units']:
        u=by[item['id']];event(u['id'],u['section'],'used and rechecked in this run',item['review'])
        with (ROOT/'progress.log').open('a') as f:f.write(u['id']+' amended during second reading '+audit.now()+'\n')
    with (ROOT/'review/SECOND_READING_AMENDMENTS.jsonl').open('a') as f:
        f.write(json.dumps(dict(time=audit.now(),**payload),ensure_ascii=False)+'\n')
    audit.record_report();print('AMENDED '+json.dumps(changed));
    for uid,a,b in changed:
        print('UPDATED '+uid+'\nZH '+by[uid]['zh']+'\nEN '+by[uid]['en'])

if __name__=='__main__':
    import sys
    p=argparse.ArgumentParser();p.add_argument('action',choices=['show','review','amend']);p.add_argument('--units',type=int,default=8);p.add_argument('--maxchars',type=int,default=42000);p.add_argument('--start',type=int);p.add_argument('--compact',action='store_true');a=p.parse_args()
    if a.action=='show':show(a.units,a.maxchars,a.start,a.compact)
    elif a.action=='review':review(json.load(sys.stdin))
    else:amend(json.load(sys.stdin))
