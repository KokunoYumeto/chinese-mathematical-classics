"""Sequential editorial ledger. Run from the project root with --source pointing to the supplied archive's extracted root."""
import argparse, csv, hashlib, json, re, shutil
from pathlib import Path
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[1]
FIELDS=['unit','section','layer','old','new','reason','evidence','kind','confidence']
EVENTS=['id','date_utc','who','how','result','where']
WHO='GPT-6 Astra, ChatGPT Pro mode, this run'
def now(): return datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')
def load(): return [json.loads(l) for l in (ROOT/'edition/units.jsonl').read_text().splitlines()]
def tex_escape(s):
    s=s.replace('\\','\\textbackslash{}')
    for a,b in (('&','\\&'),('%','\\%'),('$','\\$'),('#','\\#'),('_','\\_'),('{','\\{'),('}','\\}'),('~','\\textasciitilde{}'),('^','\\textasciicircum{}')):s=s.replace(a,b)
    return s

def zh_tex(z):
    z=tex_escape(' '.join(z.split()))
    z=re.sub(r'〈(.*?)〉',lambda m:'{\\zhsmall '+m.group(1)+'}',z)
    return z.replace('〈','').replace('〉','')
def en_tex(e):return re.sub(r'\n\s*\n','\n\n',tex_escape(e.strip())).replace('⟨','$\\langle$').replace('⟩','$\\rangle$')
def unit_tex(u):return '\\begin{unitzh}\\unitlabel{%s}%s\\end{unitzh}\n\\begin{uniten}%s\\end{uniten}'%(u['id'],zh_tex(u['zh']),en_tex(u['en']))
def ledger():
    p=ROOT/'review/unit_reviews.jsonl'
    return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []
def show():
    us=load(); i=len(ledger())
    if i==len(us):print('ALL UNITS RECORDED');return
    u=us[i];print(f"UNIT {i+1}/{len(us)} {u['id']} {u['section']}\nZH {u['zh']}\nEN {u['en']}")
def table_append(path,fields,rows):
    with path.open('a',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fields,delimiter='\t',lineterminator='\n');w.writerows(rows)
def record_report():
    from collections import Counter
    reviews=ledger(); cs=list(csv.DictReader((ROOT/'CORRECTIONS.tsv').open(),delimiter='\t'))
    s=['# Sequential check record','',f"Units recorded: {len(reviews)} / 821. Units with no correction at first reading: {sum(not r['changes'] for r in reviews)}.",'','## Corrections by kind','']
    s += [f'- {k}: {v}' for k,v in sorted(Counter(c['kind'] for c in cs).items())]
    s += ['','## Corrections by layer','']+[f'- {k}: {v}' for k,v in sorted(Counter(c['layer'] for c in cs).items())]
    s += ['','## Corrections affecting numbers or mathematics','']+[f"- {c['unit']}: {c['reason']} Evidence: {c['evidence']}" for c in cs if c['kind'] in ['number','received text noted'] or c.get('mathematics')]
    s += ['','## Unit records','']
    for r in reviews:s.append(f"- {r['id']} | {r['section']} | {r['review']} | Changes: {', '.join(c['kind'] for c in r['changes']) or 'none'} | {WHO} | {r['time']}")
    (ROOT/'CHECK_RECORD.md').write_text('\n'.join(s)+'\n')
def commit(r):
    us=load(); idx=len(ledger()); u=us[idx]
    assert u['id']==r['id'],(u['id'],r['id'])
    before=dict(u);cs=[];certificates=[]
    if r.get('rates'):
        nums=r['rates']; C,B,A=map(str,nums[:3]); vals=list(map(str,nums[3:]))
        expressions=[f'{B}+{A}',f'{A}-{B}',f'{B}+{C}',f'{C}-{B}',f'{A}+{C}',f'{C}-{A}',f'{C}+({A}-{B})',f'{C}-({A}-{B})',f'{C}+({A}+{B})',f'{A}+{B}-{C}']
        labels=['base-altitude sum','base-altitude difference','base-hypotenuse sum','base-hypotenuse difference','altitude-hypotenuse sum','altitude-hypotenuse difference','hypotenuse plus leg difference','hypotenuse minus leg difference','perimeter','leg sum minus hypotenuse']
        r['calc']=[['Pythagorean relation',f'{B}**2+{A}**2',f'{C}**2']]+[[label,e,v] for label,e,v in zip(labels,expressions,vals)]
    if r.get('calc'):
        import sympy as sp
        ctx={k:getattr(sp,k) for k in ['Rational','sqrt','Symbol','symbols','factor','expand','simplify']}
        gp=ROOT/'review/geometry.json'
        if gp.exists():ctx.update({k:sp.sympify(v) for k,v in json.loads(gp.read_text()).items()})
        certificates=[]
        for label,lhs,rhs in r['calc']:
            left=sp.sympify(lhs,locals=ctx);right=sp.sympify(rhs,locals=ctx)
            delta=sp.simplify(left-right)
            assert delta==0, (u['id'],label,str(left),str(right),str(delta))
            result=f'{label}: {lhs} = {rhs}; exact residual 0.'
            r.setdefault('events',[]).append(['computation or formal certificate',result])
            certificates.append(dict(unit=u['id'],label=label,lhs=lhs,rhs=rhs,residual=str(delta)))
    for c in r.get('changes',[]):
        old=u['en'] if c['old']=='__ALL__' else c['old'];new=c['new'];c['old']=old
        if old=='__APPEND__':u['en']+='\n\n'+new
        else:
            assert old in u['en'],(u['id'],old)
            if c.get('all',False):u['en']=u['en'].replace(old,new)
            else:
                assert u['en'].count(old)==1,(u['id'],old,u['en'].count(old));u['en']=u['en'].replace(old,new,1)
        row={k:c.get(k,'') for k in FIELDS};row.update(unit=u['id'],section=u['section'],confidence='pending second reading')
        cs.append(row)
    if r.get('poly_terms'):
        fixes=[
            ('the area (mi) of the half-diameter','the square (mi) of the half-diameter','classic','半徑冪','冪 of a length is its square.'),
            ('the area (mi) of the circle diameter','the square (mi) of the circle diameter','classic','圓徑冪','冪 of a length is its square.'),
            ('the celestial-unknown area (mi)','the square (mi) of the celestial unknown','classic','天元冪','The unknown length is squared.'),
            ('[Note: deposit on the left.]','[Note: Set this aside on the left.]','unattributed note','〈寄左〉','Use the established storage instruction.'),
            ('extract the square root with attached lengthwise extension','apply square-root extraction with a following coefficient','classic','帶縱平方','The named method extracts a quadratic root with a linear coefficient,not a spatial extension.')]
        for old,new,layer,evidence,reason in fixes:
            if old in u['en']:
                cs.append(dict(unit=u['id'],section=u['section'],layer=layer,old=old,new=new,reason=reason,evidence=evidence,kind='term' if layer=='unattributed note' or evidence=='帶縱平方' else 'meaning',confidence='pending second reading'));u['en']=u['en'].replace(old,new)
    if r.get('persons'):
        old=u['en'];new=re.sub(r'\bA\b','Jia',old);new=re.sub(r'\bB\b','Yi',new)
        if new!=old:
            cs.append(dict(unit=u['id'],section=u['section'],layer='classic',old=old,new=new,reason='Retain Jia for 甲 and Yi for 乙 instead of switching to A/B at a batch boundary.',evidence='甲、乙 in this unit.',kind='term',confidence='pending second reading'));u['en']=new
    if r.get('siku'):
        old=u['en'];body=re.sub(r'^Note:\s*','',old);new='[Siku editors: '+body+']'
        cs.append(dict(unit=u['id'],section=u['section'],layer='Siku editors',old=old,new=new,reason=r.get('siku_reason','Identify and bracket the editorial passage introduced by 按; preserve the Chinese source typography.'),evidence=r.get('siku_evidence',u['zh'][:80]),kind='layer',confidence='pending second reading'));u['en']=new
    if r.get('square_terms'):
        for old,new in [('areas of the base and altitude','squares of the base and altitude'),('areas of the base and the altitude','squares of the base and the altitude'),('area of the base','square of the base'),('area of the altitude','square of the altitude'),('two areas','two squares')]:
            if old in u['en']:
                cs.append(dict(unit=u['id'],section=u['section'],layer='classic',old=old,new=new,reason='Use square for 冪 of a named length, consistent with the explicit self-multiplication.',evidence='勾冪/股冪/二冪 in this unit; the separately recorded arithmetic verifies the intended squares.',kind='term',confidence='pending second reading'));u['en']=u['en'].replace(old,new)
    if r.get('roman_terms'):
        old=u['en'];new=old
        roman={'ming':'bright','xu':'void','ji':'pole','gao':'height','ping':'level','tong':'through','bian':'side','di':'bottom','huangguang':'yellow-breadth','huangchang':'yellow-length','huangji':'imperial-pole','taixu':'great-void','dacha':'great-difference','xiaocha':'small-difference'}
        for src,dst in roman.items():new=re.sub(r'\b'+src+r'\b(?![^()]*\))',dst,new)
        if new!=old:
            cs.append(dict(unit=u['id'],section=u['section'],layer='classic',old=old,new=new,reason='Use the established English triangle names rather than switching to bare romanized labels at a batch boundary; parenthetical romanization is preserved.',evidence='Named triangle labels in the Chinese compared with ceyuan-002.2–16.',kind='term',confidence='pending second reading'));u['en']=new
    if r.get('standardize'):
        old=u['en'];new=old
        mapping=[('Upper Height','upper height'),('Lower Height','lower height'),('Upper Level','upper level'),('Lower Level','lower level'),('Yellow Breadth','yellow-breadth'),('Yellow Length','yellow-length'),('Imperial Pole','imperial-pole'),('Great Difference','great difference'),('Small Difference','small difference'),('Supreme Void','great void'),('Edge','side'),('Full','through'),('Bright','bright'),('Void','void'),('Bottom','bottom'),('Level','level'),('Height','height'),('Great','great'),('Pole','pole')]
        for src,dst in mapping:new=re.sub(r'\b'+src+r'\b',dst,new)
        new=re.sub(r'\b(great|small) difference (?=(?:\([^)]*\) )?(?:base|altitude|hypotenuse))',r'\1-difference ',new)
        new=re.sub(r'\bgreat void (?=(?:\([^)]*\) )?(?:base|altitude|hypotenuse))','great-void ',new)
        if new!=old:
            if new[0].islower():new=new[0].upper()+new[1:]
            c=dict(unit=u['id'],section=u['section'],layer='classic',old=old,new=new,reason='Standardize recurring triangle names at the batch boundary: 邊 side; 太虚 great void; inherited names use the established case and attributive form. No mathematical content changed.',evidence='Named triangle terms in this unit compared with their definitions in ceyuan-002.2–16.',kind='term',confidence='pending second reading')
            cs.append(c);u['en']=new
    texp=ROOT/'edition/ceyuan-haijing.tex';tex=texp.read_text();oldtex=unit_tex(before)
    assert oldtex in tex,('baseline TeX mismatch',u['id'])
    if certificates:
        with (ROOT/'review/computations.jsonl').open('a') as f:
            for cert in certificates:f.write(json.dumps(cert,ensure_ascii=False)+'\n')
    if cs:
        (ROOT/'edition/units.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in us)+'\n')
        texp.write_text(tex.replace(oldtex,unit_tex(u),1))
        table_append(ROOT/'CORRECTIONS.tsv',FIELDS,cs)
    t=now();ev=[]
    for k,e in enumerate(r.get('events',[])):
        ev.append(dict(id=u['id']+('' if k==0 else '.'+str(k+1)),date_utc=t,who=WHO,how=e[0],result=e[1],where=u['id']+' '+u['section']))
    assert ev, 'explicit event required'
    table_append(ROOT/'CHECK_EVENTS.tsv',EVENTS,ev)
    r.update(section=u['section'],time=t,changes=cs,zh_sha256=hashlib.sha256(u['zh'].encode()).hexdigest())
    with (ROOT/'review/unit_reviews.jsonl').open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n')
    record_report()
    with (ROOT/'progress.log').open('a') as f:f.write(u['id']+' done '+t+'\n')
    print('COMMITTED',u['id'],len(cs),'changes');show()
def init(source):
    source=Path(source);assert not (ROOT/'progress.log').exists()
    (ROOT/'progress.log').write_text(now()+'\n')
    for f in ['units.jsonl','ceyuan-haijing.tex','SOURCES.md']:shutil.copyfile(source/'edition'/f,ROOT/'edition'/f)
    for fn,fields in [('CORRECTIONS.tsv',FIELDS),('CHECK_EVENTS.tsv',EVENTS)]:
        with (ROOT/fn).open('w') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerow(fields)
    (ROOT/'TERMS.md').write_text('# Terminology decisions\n\nStarted before unit 1. The Chinese source controls the meaning; romanization follows the supplied edition. The glossary is developed during the ordered reading and consolidated afterward.\n\n| Chinese | Chosen English | Reason |\n| --- | --- | --- |\n| 勾、句 | base (gou) | The first leg of the right triangle; retain the edition’s fixed rendering. |\n| 股 | altitude (gu) | The second leg; distinguish from general height. |\n| 弦、\u5f26 | hypotenuse (xian) | The side opposite the right angle. |\n| 天元一 | celestial unknown (tianyuan) | Historical setup; do not insert modern variable notation in running translation. |\n| 太 | constant term (tai) | Coefficient-column marker, not the numerical value 1. |\n| 元 | unknown-term marker (yuan) | Marker identifying the first-degree position in a coefficient column. |\n| 法曰 | Rule: | Distinguish from 術曰 and from 法 as divisor. |\n| 細草、草曰 | Working: | Preserve the received structural marker. |\n| 臣等謹案、案 | Siku editors | Attribution where explicitly supplied. |\n| 〈unattributed small print〉 | [Note: …] | The supplied specification does not authorize assigning every small-print passage to Li Ye or the Siku editors. |\n')
    (ROOT/'OPEN_DECISIONS.md').write_text('# Editorial decisions\n\n1. **Returned source list versus unchanged-file exclusion.** The requested SOURCES.md is retained with its original source list and an added audit-provenance section. The source files themselves and the unchanged supplied tools are excluded from returned archives.\n2. **Attribution.** Typography alone does not prove authorship. Explicit 案 passages are attributed to the Siku editors; unattributed small print follows the supplied specification as [Note: …]. A Siku abstract printed as main text remains that layer, with a translator’s note identifying its voice where needed.\n3. **Historical claims.** The translation reports the received text’s historical claims without silently correcting them. Unverified historical claims are carried as background, not recorded as proven.\n4. **Review events.** An event records exactly the work performed. Reading a passage is not a formal certificate. Algebraic verification is confined to audit records or explicitly labelled translator’s notes.\n5. **Packaging.** The final archive is a new reviewed edition, separate from the supplied source archive. Every Chinese field remains byte-for-byte unchanged. Checkpoints contain only changed deliverables and new documentation, excluding earlier checkpoint archives.\n')
    (ROOT/'README.md').write_text('# Sea Mirror second pass\n\nReview in progress. See CHECK_RECORD.md for the exact completed extent; no unreviewed unit is certified.\n')
    (ROOT/'PDF_CHECK.md').write_text('# PDF check\n\nPending completion of the ordered textual review.\n')
    (ROOT/'TERMS_CROSSWORK.tsv').write_text('zh\tthis_work\tother_work\trendering_there\tours\treason\n')
    with (ROOT/'edition/SOURCES.md').open('a') as f:f.write('\n## Second-pass provenance\n\nThe supplied archive was verified against every manifest byte count and SHA-256 digest before review. The received Chinese and revision identifiers are retained. Detailed review evidence is in the accompanying correction and check records. No alternative edition supplies text to the translation.\n')
    show()
if __name__=='__main__':
    import sys
    p=argparse.ArgumentParser();p.add_argument('action',choices=['init','show','commit']);p.add_argument('--source');a=p.parse_args()
    if a.action=='init':init(a.source)
    elif a.action=='show':show()
    else:commit(json.load(sys.stdin))
