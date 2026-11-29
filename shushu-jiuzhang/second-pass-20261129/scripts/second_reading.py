"""Explicit row-by-row second reading ledger; no automatic semantic approval.

show prints a contiguous pending group for the human-readable review stream.
record accepts only expressly selected row decisions and optional exact edits.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, sys
import review

ROOT=Path(__file__).resolve().parents[1]
LEDGER=ROOT/'records/second_reading.jsonl'
FIELDS=['unit','section','layer','old','new','reason','evidence','kind','confidence']
KINDS={'omission','addition','meaning','number','term','layer','structure','received text noted','typesetting'}

def now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')

def rows():
    return list(csv.DictReader((ROOT/'CORRECTIONS.tsv').open(),delimiter='\t'))

def history():
    return [json.loads(x) for x in LEDGER.read_text().splitlines()] if LEDGER.exists() else []

def show(limit=40000):
    rr=rows();done={x['row'] for x in history()};us={u['id']:u for u in review.read_units()}
    first=next((i for i in range(1,len(rr)+1) if i not in done),None)
    if first is None:
        print('ALL CORRECTION ROWS HAVE SECOND-READING DECISIONS',len(rr));return
    chunks=[];total=0;lastunit=None;last=first-1
    for i in range(first,len(rr)+1):
        if i in done:continue
        r=rr[i-1];newunit=r['unit']!=lastunit
        if newunit and total>=limit:break
        prefix=('\nUNIT '+r['unit']+' '+r['section']+'\nZH: '+us[r['unit']]['zh']+'\n') if newunit else ''
        chunk=prefix+f"ROW {i} [{r['layer']}; {r['kind']}]\nOLD: {r['old']}\nNEW: {r['new']}\nWHY: {r['reason']}\nEVIDENCE: {r['evidence']}\n"
        chunks.append(chunk);total+=len(chunk);lastunit=r['unit'];last=i
    print('SECOND READING ROWS',first,'TO',last,'OF',len(rr),'CHARS',total)
    print(''.join(chunks))

def record(d):
    rr=rows();hh=history();done={x['row'] for x in hh};decisions=d['decisions'];stamp=now()
    expected=next((i for i in range(1,len(rr)+1) if i not in done),None)
    selected=[]
    for item in decisions:
        ids=item['rows']
        if isinstance(ids,str):
            ids=[n for part in ids.split(',') for n in (range(int(part.split('-')[0]),int(part.split('-')[1])+1) if '-' in part else [int(part)])]
        for i in ids:
            assert i not in done and i not in selected,(i,'already reviewed')
            assert 1<=i<=len(rr)
            selected.append(i)
    if selected:
        assert sorted(selected)==list(range(expected,expected+len(selected))),'Review the pending rows consecutively.'
    else:
        assert expected is None and (d.get('edits') or d.get('extra_rows')),'Finish pending reading before recording further selected corrections.'
    event_prefix='sr'+str(min(selected)) if selected else 'add'+str(len(rr)+1)
    out=[]
    for item in decisions:
        ids=item['rows']
        if isinstance(ids,str):
            ids=[n for part in ids.split(',') for n in (range(int(part.split('-')[0]),int(part.split('-')[1])+1) if '-' in part else [int(part)])]
        assert item['status'] in ['confirmed','amended','withdrawn']
        assert item['confidence'] in ['high','medium','low']
        for i in ids:
            r=rr[i-1];before=dict(r)
            for k,v in item.get('metadata',{}).items():
                assert k in FIELDS and k not in ['unit','section','confidence'];r[k]=v
            assert r['kind'] in KINDS,('Normalize kind explicitly',i,r['kind'])
            r['confidence']=item['confidence']+'; '+item['status']+' at second reading'
            out.append({'row':i,'unit':r['unit'],'date_utc':stamp,'who':review.WHO,'status':item['status'],'confidence':item['confidence'],'note':item['note'],'before_sha256':hashlib.sha256(json.dumps(before,ensure_ascii=False,sort_keys=True).encode()).hexdigest(),'metadata_changes':item.get('metadata',{})})
    # Edits are explicit, exact and applied to JSONL and matching TeX together.
    units=review.read_units();byid={u['id']:u for u in units};tex=(ROOT/'edition/shushu-jiuzhang.tex').read_text();added=[]
    for event in d.get('events',[]):
        assert len(event)==3 and event[0] in byid,('Invalid check-event unit',event)
    for edit in d.get('edits',[]):
        u=byid[edit['unit']];oldunit=dict(u)
        assert u['en'].count(edit['old'])==edit.get('count',1),(edit['unit'],edit['old'])
        u['en']=u['en'].replace(edit['old'],edit['new'])
        oldblock=review.unit_tex(oldunit);assert tex.count(oldblock)==1
        tex=tex.replace(oldblock,review.unit_tex(u),1)
        assert edit['kind'] in KINDS
        newrow={'unit':u['id'],'section':u['section'],'layer':edit['layer'],'old':edit['old'],'new':edit['new'],'reason':edit['reason'],'evidence':edit['evidence'],'kind':edit['kind'],'confidence':'pending second reading'}
        for occurrence in range(edit.get('count',1)):
            occurrence_row=dict(newrow)
            if edit.get('count',1)>1:
                occurrence_row['reason']+=f" Occurrence {occurrence+1} of {edit['count']}."
            rr.append(occurrence_row);added.append(len(rr))
    for extra in d.get('extra_rows',[]):
        assert extra['unit'] in byid and extra['kind'] in KINDS
        assert extra['old']!=extra['new']
        u=byid[extra['unit']]
        rr.append({'unit':u['id'],'section':u['section'],**extra,'confidence':'pending second reading'})
        added.append(len(rr))
    if d.get('edits'):
        (ROOT/'edition/units.jsonl').write_text(''.join(json.dumps(u,ensure_ascii=False)+'\n' for u in units))
        (ROOT/'edition/shushu-jiuzhang.tex').write_text(tex)
    with (ROOT/'CORRECTIONS.tsv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rr)
    with LEDGER.open('a') as f:
        for x in sorted(out,key=lambda x:x['row']):f.write(json.dumps(x,ensure_ascii=False)+'\n')
    for number,event in enumerate(d.get('events',[]),1):
        unit,how,result=event
        review.append_tsv('CHECK_EVENTS.tsv',[[unit+'.'+event_prefix+'_'+str(number),stamp,review.WHO,how,result,unit+'; '+byid[unit]['section']]])
    with (ROOT/'progress.log').open('a') as f:
        if selected:f.write(f"second-reading rows {min(selected)}-{max(selected)} done {stamp}\n")
        else:f.write(f"{stamp} selected recurring-error corrections recorded as rows {min(added)}-{max(added)}; second reading pending.\n")
    state=json.loads((ROOT/'records/state.json').read_text());state['second_reading_rows_completed']=len(done)+len(selected);state['second_reading_rows_total']=len(rr);(ROOT/'records/state.json').write_text(json.dumps(state,indent=2)+'\n')
    if added:state['second_reading_complete']=False;(ROOT/'records/state.json').write_text(json.dumps(state,indent=2)+'\n')
    print(json.dumps({'reviewed_rows':len(selected),'through':max(selected) if selected else len(done),'remaining':len(rr)-len(done)-len(selected),'added_rows':added,'date_utc':stamp}))

if __name__=='__main__':
    if sys.argv[1]=='show':show(int(sys.argv[2]) if len(sys.argv)>2 else 40000)
    elif sys.argv[1]=='record':record(json.load(sys.stdin))
    else:raise SystemExit('show or record')
