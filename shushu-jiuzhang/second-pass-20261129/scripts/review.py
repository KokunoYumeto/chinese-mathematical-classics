"""Sequential review ledger; all paths are relative to this script's project.

Usage: python scripts/review.py current
       python scripts/review.py commit < one-unit-review.json
A commit records only the expressly supplied observations and calculations.
It never generates a semantic review or a mathematical certification.
"""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
from math import gcd, lcm, isqrt, prod, sqrt, floor, ceil
import csv, json, re, sys, hashlib

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / 'records/state.json'
WHO = 'GPT-6 Astra, ChatGPT Pro mode, this run'

# Mechanical substitutions are opt-in for each individually read unit.
# Selecting a key is a reviewer decision; this table does not review units.
STANDARDS={
 'deng':('等／等數',[('common divisor','common measure'),('equal number','common measure')]),
 'zongdeng':('總等',[('total common divisor','general common measure'),('total common measure','general common measure'),('overall common divisor','general common measure'),('overall common measure','general common measure')]),
 'lianhuan':('連環',[('a linked chain','linked rings'),('linked chains','linked rings'),('linked chain','linked rings')]),
 'yanmu':('衍母',[('extended denominator','extension mother'),('extension denominator','extension mother'),('extension [denominator]','extension mother'),('extended mother','extension mother'),('extension modulus','extension mother'),('expansion mother','extension mother'),('expansion modulus','extension mother')]),
 'yanshu':('衍數',[('extended number','extension number'),('expansion number','extension number')]),
 'dingmu':('定母',[('definite moduli','definite mothers'),('definite modulus','definite mother'),('fixed [denominators]','definite mothers'),('fixed [denominator]','definite mother'),('fixed denominator','definite mother'),('fixed mother','definite mother')]),
 'dingshu':('定數',[('fixed (numbers)','definite numbers'),('fixed (number)','definite number'),('fixed numbers','definite numbers'),('fixed number','definite number')]),
 'dayan':('大衍',[('Great Expansion','Great Extension'),('great extension','Great Extension')]),
 'chengshu':('乘數',[('multiplying number','multiplier number')]),
 'chenglv':('乘率',[('multiplying rate','multiplier rate')]),
 'zhengyong':('正用',[('correct used number','correct use number'),('proper use number','correct use number'),('correct use-number','correct use number')]),
 'fanyong':('泛用',[('provisional used number','general use number'),('provisional use number','general use number')]),
 'jishu':('奇數／竒數',[('odd number','remainder number'),('excess number','remainder number'),('(qishu)','(jishu)')]),
 'tianyuan1':('天元一',[('celestial unknown','celestial one')]),
 'yongshu':('用數',[('use-number','use number'),('used number','use number')]),
 'mo':('市陌／原陌',[('market-string number','market hundred rate'),('market string','market hundred'),('original strings','original hundred rates'),('original string','original hundred rate'),('string numbers','hundred rates'),('string number','hundred rate')]),
 'zhansheng':('展省',[('expansion into short strings','conversion to short hundreds')]),
 'suishi':('嵗實',[('year-length','year value'),('year dividend','year value')]),
 'shi_stalks':('蓍',[('yarrow stalks','milfoil stalks')]),
}

def selected_patches(d,u):
    yield from d.get('patches',[])
    for key in d.get('std',[]):
        zh,variants=STANDARDS[key]
        for old,new in variants:
            variants_found=list(dict.fromkeys(m.group(0) for m in re.finditer(re.escape(old),u['en'],re.I)))
            for actual in variants_found:
                target=new[0].upper()+new[1:] if actual[0].isupper() else new
                if actual==target:continue
                yield {'old':actual,'new':target,'all':True,'autolayer':True,'reason':'Use the established rendering of '+zh+' consistently; this substitution was expressly selected after reading this unit.','evidence':zh,'kind':'term'}

def layer_at(s,index,default):
    stack=[]
    for i,ch in enumerate(s[:index]):
        if ch=='[':stack.append(i)
        elif ch==']' and stack:stack.pop()
    for i in reversed(stack):
        start=s[i+1:i+45]
        if start.startswith("Translator's note:"):return "translator's note"
        if start.startswith('Siku editors:'):return 'Siku editors'
        if start.startswith('Unattributed small-print note:'):return 'unattributed small-print note'
        if start.startswith('Note:'):
            return default if default=='Siku editors' else 'unattributed small-print note'
    return default

def dayan_trace(remainder, modulus):
    """Execute the received positive-coefficient seeking-one convention.

    State after each subtraction: (side, quotient, right upper, right lower,
    left upper, left lower). The final exact division uses quotient one less
    than usual so that the right upper retains 1.
    """
    assert modulus>1 and 0<remainder<modulus and gcd(remainder,modulus)==1
    ru,rl,lu,ll=remainder,modulus,1,0
    trace=[]
    while ru!=1:
        if rl>ru:
            q=rl//ru;rl-=q*ru;ll+=q*lu;side='lower'
        else:
            q=(ru-1)//rl;ru-=q*rl;lu+=q*ll;side='upper'
        trace.append((side,q,ru,rl,lu,ll))
        assert (lu*remainder-ru)%modulus==0
        assert (ll*remainder+rl)%modulus==0
        assert ru>0 and rl>0
    assert (lu*remainder)%modulus==1
    return trace

def dayan(remainder, modulus):
    trace=dayan_trace(remainder,modulus)
    return trace[-1][4] if trace else 1

def atan_bounds(x, terms=20):
    """Exact alternating-series bounds for atan(x), 0 <= x <= 1.

    The next omitted term bounds the remainder in magnitude and supplies
    its sign. These rational endpoints are a certificate, not float output.
    """
    x=Fraction(x)
    assert 0<=x<=1 and isinstance(terms,int) and terms>0
    partial=sum(((-1)**k*x**(2*k+1)/Fraction(2*k+1)) for k in range(terms))
    other=partial+(-1)**terms*x**(2*terms+1)/Fraction(2*terms+1)
    return min(partial,other),max(partial,other)

def lens_area_bounds(length, breadth, terms=20):
    """Bounds for a symmetric lens of two equal circular segments.

    Chord length L and full lens breadth W give radius (L^2+W^2)/(4W).
    Its area is 4 R^2 atan(W/L) - L(R-W/2).
    This certifies only this explicitly stated boundary model.
    """
    length,breadth=Fraction(length),Fraction(breadth)
    assert length>=breadth>0
    radius=(length**2+breadth**2)/(4*breadth)
    low,high=atan_bounds(breadth/length,terms)
    offset=length*(radius-breadth/2)
    return 4*radius**2*low-offset,4*radius**2*high-offset

def utc():
    return datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')

def read_units():
    return [json.loads(x) for x in (ROOT/'edition/units.jsonl').read_text().splitlines()]

def tex_escape(s):
    s = s.replace('\\', '\\textbackslash{}')
    for a,b in (('&','\\&'),('%','\\%'),('$','\\$'),('#','\\#'),('_','\\_'),('{','\\{'),('}','\\}'),('~','\\textasciitilde{}'),('^','\\textasciicircum{}')):
        s=s.replace(a,b)
    return s

def zh_tex(z):
    z=tex_escape(' '.join(z.split()))
    z=re.sub(r'〈(.*?)〉',lambda m:'{\\zhsmall '+m.group(1)+'}',z)
    return z.replace('〈','').replace('〉','')

def en_tex(e):
    e=tex_escape(e.strip())
    e=re.sub(r'\n\s*\n','\n\n',e)
    return e.replace('⟨','$\\langle$').replace('⟩','$\\rangle$')

def unit_tex(u):
    return '\\begin{unitzh}\\unitlabel{%s}%s\\end{unitzh}\n\\begin{uniten}%s\\end{uniten}'%(u['id'],zh_tex(u['zh']),en_tex(u['en']))

def append_tsv(name, rows):
    with (ROOT/name).open('a',encoding='utf-8',newline='') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)

def current():
    s=json.loads(STATE.read_text()); us=read_units(); i=s['next_index']
    print('COMPLETED',i,'OF',len(us),'UTC',utc())
    if i<len(us):
        u=us[i]
        print('NEXT',i+1,u['id'],u['section'])
        print('ZH:',u['zh']);print('EN:',u['en'])
    print('CHECKPOINT_DUE_UTC:',datetime.fromtimestamp(datetime.fromisoformat(s['last_checkpoint_utc'].replace('Z','+00:00')).timestamp()+2700,timezone.utc).isoformat())

def commit(d):
    s=json.loads(STATE.read_text());us=read_units();i=s['next_index'];u=us[i]
    assert d['id']==u['id'],(d['id'],u['id'])
    old=dict(u);dt=utc();rows=[];calculations=[]
    for check in d.get('checks',[]):
        expression,expected=check[:2]
        environment={'__builtins__':{},'Fraction':Fraction,'gcd':gcd,'lcm':lcm,'isqrt':isqrt,'prod':prod,'sqrt':sqrt,'floor':floor,'ceil':ceil,'abs':abs,'sum':sum,'range':range,'int':int,'len':len,'min':min,'max':max,'sorted':sorted,'tuple':tuple,'list':list,'all':all,'any':any,'pow':pow,'dayan':dayan,'dayan_trace':dayan_trace,'atan_bounds':atan_bounds,'lens_area_bounds':lens_area_bounds}
        value=eval(expression,environment,environment)
        assert str(value)==str(expected),(expression,str(value),str(expected))
        calculations.append({'expression':expression,'result':str(value),'claim':check[2] if len(check)>2 else expression})
    for r,m in d.get('traces',[]):
        for step,value in enumerate(dayan_trace(r,m)):
            calculations.append({'expression':f'dayan_trace({r},{m})[{step}]','result':str(value),'claim':f'Seeking-one step {step+1} for remainder {r}, definite number {m}; side, quotient, right upper/lower, left upper/lower; both coefficient congruences checked'})
    for p in selected_patches(d,u):
        if 'wrap' in p:
            before=u['en']
            core=before
            if p.get('remove_prefix'):
                assert core.startswith(p['remove_prefix'])
                core=core[len(p['remove_prefix']):]
            after=p['wrap'][0]+core+p['wrap'][1]
        else:
            before=p['old'];after=p['new']
        if before=='__FULL__':before=u['en']
        assert before in u['en'],before
        pattern=re.escape(before)
        if p.get('whole_word'):
            pattern=r'(?<!\w)'+pattern+r'(?!\w)'
        matches=list(re.finditer(pattern,u['en']))
        count=len(matches) if p.get('all') else 1
        assert matches and len(matches)==count,('non-unique or missing patch',before)
        old_en=u['en']
        positions=[m.start() for m in matches]
        u['en']=re.sub(pattern,lambda m:after,u['en'],count=count)
        for occurrence in range(count):
            reason=p['reason']+(f' Occurrence {occurrence+1} of {count} in this unit.' if count>1 else '')
            default=p.get('layer',d.get('layer','classic'))
            layer=layer_at(old_en,positions[occurrence],default) if p.get('autolayer') or ('layer' not in p and 'wrap' not in p) else default
            rows.append([u['id'],u['section'],layer,before,after,reason,p['evidence'],p['kind'],'pending second reading'])
    assert u['zh']==old['zh']
    if rows:
        lines=(ROOT/'edition/units.jsonl').read_text().splitlines()
        lines[i]=json.dumps(u,ensure_ascii=False)
        (ROOT/'edition/units.jsonl').write_text('\n'.join(lines)+'\n',encoding='utf-8')
        tp=ROOT/'edition/shushu-jiuzhang.tex';t=tp.read_text();a=unit_tex(old)
        assert t.count(a)==1,('TeX block mismatch',u['id'])
        tp.write_text(t.replace(a,unit_tex(u),1),encoding='utf-8')
        append_tsv('CORRECTIONS.tsv',rows)
    events=d.get('events',[])
    assert events or calculations,'Every reviewed unit needs an explicit event.'
    event_rows=[]
    for how,result in events:
        n=len(event_rows)+1;eid=u['id'] if n==1 else u['id']+'.s'+str(n)
        event_rows.append([eid,dt,WHO,how,result,u['id']+'; '+u['section']])
    for c in calculations:
        n=len(event_rows)+1;eid=u['id'] if n==1 else u['id']+'.s'+str(n)
        event_rows.append([eid,dt,WHO,'computation or formal certificate',c['claim']+': '+c['expression']+' = '+c['result'],u['id']+'; '+u['section']])
    append_tsv('CHECK_EVENTS.tsv',event_rows)
    if calculations:
        with (ROOT/'records/calculations.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps({'id':u['id'],'date_utc':dt,'checks':calculations},ensure_ascii=False)+'\n')
    for term in d.get('terms',[]):
        with (ROOT/'TERMS.md').open('a',encoding='utf-8') as f:f.write('| '+' | '.join(term)+' ' +f'({u["id"]}) |\n')
    with (ROOT/'CHECK_RECORD.md').open('a',encoding='utf-8') as f:
        f.write('- '+u['id']+' — '+u['section']+' — '+d['record']+' Corrections: '+(', '.join(r[7] for r in rows) if rows else 'none')+'. GPT-6 Astra (ChatGPT Pro mode); '+dt+'.\n')
    with (ROOT/'records/reviews.jsonl').open('a',encoding='utf-8') as f:
        f.write(json.dumps({'date_utc':dt,**d},ensure_ascii=False)+'\n')
    with (ROOT/'progress.log').open('a',encoding='utf-8') as f:f.write(u['id']+' done '+dt+'\n')
    s['next_index']=i+1;STATE.write_text(json.dumps(s,indent=2)+'\n')
    print('RECORDED',u['id'],'changes',len(rows),'calculations',len(calculations))
    current()

if __name__=='__main__':
    if sys.argv[1]=='current':current()
    elif sys.argv[1]=='commit':commit(json.load(sys.stdin))
    else:raise SystemExit('Unknown action')
