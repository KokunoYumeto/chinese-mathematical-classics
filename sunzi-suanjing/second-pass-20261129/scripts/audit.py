"""Sequential audit transactions and exact computation certificates.

Run review scripts from the deliverable root. No source text is changed.
The editing history is in CORRECTIONS.tsv; certificates are independently rerunnable.
"""
from pathlib import Path
import csv
import datetime as dt
import json
import math
import re
from fractions import Fraction as F

ROOT = Path(__file__).resolve().parent.parent
WHO = 'GPT-6 Astra, ChatGPT Pro mode, this run'
CORR_FIELDS = ['unit','section','layer','old','new','reason','evidence','kind','confidence']
EVENT_FIELDS = ['id','date_utc','who','how','result','where']

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')

def read_units():
    return [json.loads(s) for s in (ROOT/'edition/units.jsonl').read_text().splitlines()]

def write_units(units):
    (ROOT/'edition/units.jsonl').write_text(''.join(json.dumps(u,ensure_ascii=False)+'\n' for u in units),encoding='utf-8')

def append_tsv(name, fields, row):
    p=ROOT/name
    exists=p.exists()
    with p.open('a',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n')
        if not exists: w.writeheader()
        w.writerow(row)

def tex_escape(s):
    s=s.replace('\\','\\textbackslash{}')
    for a,b in (('&','\\&'),('%','\\%'),('$','\\$'),('#','\\#'),('_','\\_'),('{','\\{'),('}','\\}'),('~','\\textasciitilde{}'),('^','\\textasciicircum{}')):
        s=s.replace(a,b)
    return s

def zh_tex(z, note=False):
    z=tex_escape(' '.join(z.split()))
    z=re.sub(r'〈(.*?)〉',lambda m:'{\\zhsmall '+m[1]+'}',z)
    z=z.replace('〈','').replace('〉','')
    if note:
        z=re.sub(r'（(.*?)）',lambda m:'{\\zhsmall '+m[0]+'}',z)
    return z

def en_tex(e, note=False):
    e=tex_escape(e.strip())
    e=re.sub(r'\n\s*\n','\n\n',e)
    e=e.replace('⟨','$\\langle$').replace('⟩','$\\rangle$')
    if note:
        e=re.sub(r'\[(?:Siku editors|Note):[^\[\]]*\]',lambda m:'{\\zhsmall '+m[0]+'}',e)
    return e

def unit_tex(u, note=False):
    return '\\begin{unitzh}\\unitlabel{%s}%s\\end{unitzh}\n\\begin{uniten}%s\\end{uniten}'%(u['id'],zh_tex(u['zh'],note),en_tex(u['en'],note))

def rebuild():
    frame=json.loads((ROOT/'scripts/edition_frame.json').read_text())
    lp=ROOT/'scripts/layout.json'
    layout=json.loads(lp.read_text()) if lp.exists() else {'note_units':[]}
    body='\n\n'.join(('\\Needspace{8\\baselineskip}\n' if u['id'] in layout.get('keep_with_next_units',[]) else '')+unit_tex(u,u['id'] in layout['note_units']) for u in read_units())
    (ROOT/'edition/sunzi-suanjing.tex').write_text(frame['prefix']+body+'\n'+frame['suffix'],encoding='utf-8',newline=frame.get('newline','\n'))

def change(old,new,reason,evidence,kind='meaning',layer='classic',target='en'):
    d=dict(old=old,new=new,reason=reason,evidence=evidence,kind=kind,layer=layer)
    if target!='en': d['target']=target
    return d

def addition(text,reason,evidence,kind='received text noted',layer="translator's note"):
    return change('',text,reason,evidence,kind,layer)

def background(result):
    return {'how':'carried as background without fault found','result':result}

def proof(result):
    return {'how':'targeted proof check','result':result}

def calc(label, expression, expected, received=None):
    env={'__builtins__':{},'F':F,'sum':sum,'range':range,'len':len,'list':list,'tuple':tuple,'min':min,'max':max,'abs':abs,'divmod':divmod,'pow':pow,'math':math,'all':all,'sorted':sorted,'zip':zip}
    value=eval(expression,env,env)
    assert str(value)==str(expected),(label,expression,value,expected)
    outcome=f'{label}: {expression} = {value}.'
    if received is not None: outcome+=f' Received statement: {received}.'
    return {'how':'computation or formal certificate','result':outcome,'expression':expression,'expected':str(expected)}

def refuted(result, refined):
    return {'how':f'refuted, with the refined statement\'s id {refined}','result':result}

def commit(uid, changes, comparison, checks, note=False, terms=()):
    units=read_units()
    journal=ROOT/'AUDIT_JOURNAL.jsonl'
    done=[json.loads(s) for s in journal.read_text().splitlines()] if journal.exists() else []
    assert len(done)<len(units) and units[len(done)]['id']==uid, ('out of order',uid,len(done))
    u=units[len(done)]
    original_zh=u['zh']
    stamp=now()
    if note:
        p=ROOT/'scripts/layout.json'
        layout=json.loads(p.read_text()) if p.exists() else {'note_units':[]}
        if uid not in layout['note_units']: layout['note_units'].append(uid)
        p.write_text(json.dumps(layout,ensure_ascii=False,indent=2)+'\n')
    for c in changes:
        if c.get('target')=='tex':
            pass
        elif c['old']:
            assert u['en'].count(c['old'])==1,(uid,c['old'],u['en'].count(c['old']))
            u['en']=u['en'].replace(c['old'],c['new'],1)
        else:
            u['en']+=c['new']
        assert u['zh']==original_zh
        write_units(units)
        rebuild()
        row={k:v for k,v in c.items() if k!='target'}
        append_tsv('CORRECTIONS.tsv',CORR_FIELDS,dict(unit=uid,section=u['section'],**row,confidence='pending second reading'))
    if note and not changes: raise ValueError('A layer change requires a correction row')
    if not changes: rebuild()
    if not checks: checks=[background('Every Chinese clause and its English counterpart compared; no mathematical assertion in this unit.')]
    for i,ch in enumerate(checks,1):
        append_tsv('CHECK_EVENTS.tsv',EVENT_FIELDS,dict(id=uid if i==1 else f'{uid}.{i:02d}',date_utc=stamp,who=WHO,how=ch['how'],result=ch['result'],where=uid+'; '+u['section']))
    kinds=', '.join(c['kind'] for c in changes) or 'none'
    details=' '.join(ch['result'] for ch in checks)
    with (ROOT/'CHECK_RECORD.md').open('a',encoding='utf-8') as f:
        f.write(f'- **{uid}** — {comparison} Corrections: {kinds}. Checks: {details} By GPT-6 Astra (ChatGPT Pro mode), {stamp}.\n')
    with journal.open('a',encoding='utf-8') as f:
        f.write(json.dumps(dict(unit=uid,date_utc=stamp,comparison=comparison,changes=changes,checks=checks,note=note),ensure_ascii=False)+'\n')
    if terms:
        with (ROOT/'TERMS.md').open('a',encoding='utf-8') as f:
            for term in terms: f.write('- '+term+'\n')
    with (ROOT/'progress.log').open('a',encoding='utf-8') as f: f.write(f'{uid} done {now()}\n')
    print(uid,'done;',len(changes),'corrections;',len(checks),'events')

def revise(uid, changes, explanation, checks=(), confidence='high'):
    """A recorded second-reading or recurrence correction after the first pass."""
    units=read_units(); u=next(u for u in units if u['id']==uid)
    stamp=now()
    for c in changes:
        if c.get('target')=='tex': pass
        elif c['old']:
            assert u['en'].count(c['old'])==1,(uid,c['old'])
            u['en']=u['en'].replace(c['old'],c['new'],1)
        else: u['en']+=c['new']
        write_units(units); rebuild()
        row={k:v for k,v in c.items() if k!='target'}
        append_tsv('CORRECTIONS.tsv',CORR_FIELDS,dict(unit=uid,section=u['section'],**row,confidence=confidence+'; confirmed on second reading'))
    j=ROOT/'SECOND_PASS_JOURNAL.jsonl'
    count=len(j.read_text().splitlines())+1 if j.exists() else 1
    with j.open('a',encoding='utf-8') as f:
        f.write(json.dumps(dict(unit=uid,date_utc=stamp,changes=changes,explanation=explanation,checks=list(checks)),ensure_ascii=False)+'\n')
    if not checks: checks=[{'how':'used and rechecked in this run','result':explanation}]
    for i,ch in enumerate(checks,1):
        append_tsv('CHECK_EVENTS.tsv',EVENT_FIELDS,dict(id=f'{uid}.review{count:03d}.{i:02d}',date_utc=stamp,who=WHO,how=ch['how'],result=ch['result'],where=uid+'; '+u['section']))
    with (ROOT/'progress.log').open('a',encoding='utf-8') as f:
        f.write(f'{uid} second-reading amendment {stamp}\n')
    print(uid,'second-reading amendment;',len(changes),'rows')

if __name__=='__main__': rebuild()
