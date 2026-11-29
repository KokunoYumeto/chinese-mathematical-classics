"""Sequential editorial commits; paths are relative to the deliverable root.

Run review scripts from the parent directory with this directory on sys.path.
Calculations use exact Fraction arithmetic. This is an audit recorder, not an
automatic translator or a claim that unreviewed units have been checked.
"""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction as F
import json, csv, re, hashlib, math

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ['unit','section','layer','old','new','reason','evidence','kind','confidence']
WHO = 'GPT-6 Astra, ChatGPT Pro mode, this run'
BACKGROUND = 'carried as background without fault found'
PROOF = 'targeted proof check'
COMPUTE = 'computation or formal certificate'

def now():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def units():
    return [json.loads(s) for s in (ROOT/'edition/units.jsonl').read_text().splitlines()]

def show(start, stop):
    for i,u in enumerate(units()[start-1:stop], start):
        print(f"\n{i} {u['id']} {u['section']}\nZH {u['zh']}\nEN {u['en']}")

def esc(s):
    s=s.replace('\\', '\\textbackslash{}')
    for a,b in (('&','\\&'),('%','\\%'),('$','\\$'),('#','\\#'),('_','\\_'),('{','\\{'),('}','\\}'),('~','\\textasciitilde{}'),('^','\\textasciicircum{}')):
        s=s.replace(a,b)
    return s

def ztex(z):
    z=esc(' '.join(z.split()))
    return re.sub(r'〈(.*?)〉',lambda m:'{\\zhsmall '+m[1]+'}',z).replace('〈','').replace('〉','')

def etex(e):
    return re.sub(r'\n\s*\n','\n\n',esc(e.strip())).replace('⟨','$\\langle$').replace('⟩','$\\rangle$')

def block(u):
    return '\\begin{unitzh}\\unitlabel{%s}%s\\end{unitzh}\n\\begin{uniten}%s\\end{uniten}'%(u['id'],ztex(u['zh']),etex(u['en']))

def change(old,new,reason,evidence,kind='meaning',layer='classic'):
    return dict(old=old,new=new,reason=reason,evidence=evidence,kind=kind,layer=layer)

def event(how,result):
    return (how,result)

def calc(expression,expected=None):
    value=eval(expression,{'__builtins__':{},'F':F,'sum':sum,'range':range,'abs':abs,'min':min,'max':max,'math':math,'enumerate':enumerate,'zip':zip})
    if expected is not None:
        assert value==F(expected),(expression,str(value),expected)
    return (COMPUTE,expression+' = '+str(value)+(f'; agrees with stated {expected}.' if expected is not None else '.'))

def commit(index, note, changes=(), events=()):
    state=json.loads((ROOT/'state.json').read_text())
    assert state['next_index']==index-1,(state['next_index'],index)
    us=units(); u=us[index-1]; before=block(u)
    rows=[]
    for c in changes:
        if c['old']:
            assert c['old'] in u['en'],(u['id'],c['old'])
            u['en']=u['en'].replace(c['old'],c['new'])
        else:
            u['en']+=' '+c['new']
        rows.append(dict(unit=u['id'],section=u['section'],confidence='pending second reading',**c))
    # Commit corrected bilingual artifacts before their audit entries.
    if changes:
        (ROOT/'edition/units.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in us))
        p=ROOT/'edition/jiuzhang-suanshu.tex'; t=p.read_text()
        assert t.count(before)==1,u['id']
        p.write_text(t.replace(before,block(u)))
        with (ROOT/'CORRECTIONS.tsv').open('a') as f:
            w=csv.DictWriter(f,fieldnames=FIELDS,delimiter='\t',lineterminator='\n');w.writerows(rows)
    stamp=now()
    ev=list(events) or [(BACKGROUND,note)]
    with (ROOT/'CHECK_EVENTS.tsv').open('a') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        for j,(how,result) in enumerate(ev,1):
            w.writerow([u['id']+(f'.s{j}' if len(ev)>1 else ''),stamp,WHO,how,result,u['id']+'; '+u['section']])
    kinds=', '.join(c['kind'] for c in changes) or 'no difference'
    with (ROOT/'CHECK_RECORD.md').open('a') as f:
        f.write(f"- {u['id']} | {u['section']} | Chinese/English compared in full; {kinds}. {note} Checks: "+' ; '.join(v for _,v in ev)+f" | GPT-6 Astra (ChatGPT Pro mode) | {stamp}\n")
    with (ROOT/'progress.log').open('a') as f:f.write(f"{u['id']} done {stamp}\n")
    state['next_index']=index;(ROOT/'state.json').write_text(json.dumps(state,indent=2)+'\n')
    print(index,u['id'],kinds)

if __name__=='__main__':
    import sys
    show(int(sys.argv[1]),int(sys.argv[2]))
