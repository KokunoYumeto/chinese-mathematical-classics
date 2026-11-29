"""Re-evaluate the executable numerical statements in CHECK_EVENTS.tsv.

This checks the arithmetic recorded by the sequential reading. It is not an
automatic proof checker for the prose arguments or a substitute for that reading.
No edition file or historical event is changed.
"""
from pathlib import Path
from fractions import Fraction as F
import ast,csv,math,re

ROOT=Path(__file__).resolve().parents[1]
SAFE={'F':F,'Fraction':F,'sum':sum,'range':range,'abs':abs,'min':min,
      'max':max,'math':math,'enumerate':enumerate,'zip':zip}
ALLOWED=(ast.Expression,ast.Constant,ast.BinOp,ast.UnaryOp,ast.Add,ast.Sub,
         ast.Mult,ast.Div,ast.FloorDiv,ast.Mod,ast.Pow,ast.USub,ast.UAdd,
         ast.Call,ast.Name,ast.Load,ast.List,ast.Tuple,ast.Attribute,
         ast.GeneratorExp,ast.comprehension,ast.Store)

def expression(s):
    t=ast.parse(s,mode='eval')
    bound={n.id for n in ast.walk(t)if isinstance(n,ast.Name)and isinstance(n.ctx,ast.Store)}
    for n in ast.walk(t):
        if not isinstance(n,ALLOWED):raise ValueError('Not a recorded arithmetic expression')
        if isinstance(n,ast.Name)and n.id not in SAFE and n.id not in bound:raise ValueError('Unknown arithmetic name')
        if isinstance(n,ast.Attribute)and not (isinstance(n.value,ast.Name)and n.value.id=='math'and n.attr in {'sqrt','ceil','floor','gcd','lcm','prod'}):raise ValueError('Disallowed attribute')
    return eval(compile(t,'<recorded arithmetic>','eval'),{'__builtins__':{},**SAFE})

def main():
    rows=list(csv.DictReader((ROOT/'CHECK_EVENTS.tsv').open(),delimiter='\t'))
    verified=[];other=[]
    eq=re.compile(r'^Equation (\d+): coefficients (\[.*?\]) × answer (\[.*?\]) give (.*?), agreeing with (.*?)\.$')
    for r in rows:
        if r['how']!='computation or formal certificate':continue
        text=r['result'];m=eq.match(text)
        if m:
            coeff=expression(m[2]);answer=list(map(F,ast.literal_eval(m[3])))
            got=sum(F(a)*b for a,b in zip(coeff,answer))
            assert got==F(m[4])==F(m[5]),r['id']
            verified.append([r['id'],'array-equation substitution',text,str(got),'pass'])
            continue
        if ' = 'in text:
            left,right=text.split(' = ',1)
            try:got=expression(left)
            except (SyntaxError,ValueError):pass
            else:
                expected=right.split(';',1)[0].removesuffix('.')
                assert str(got)==expected,(r['id'],left,got,expected)
                verified.append([r['id'],'arithmetic-expression replay',left,str(got),'pass'])
                continue
        other.append(r['id'])
    with (ROOT/'NUMERIC_REPLAY.tsv').open('w')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(['event_id','check','expression_or_statement','recomputed','result']);w.writerows(verified)
    text=f'''# Numerical replay

Recomputed {len(verified)} executable numerical events from the recorded audit,
including exact Fraction arithmetic and substitution of every displayed array
equation into its stated answer. All passed. This is an additional consistency
check of the recorded computations, not an independent new reading of the Chinese.

{len(other)} computation/certificate events are prose certificates, elimination
summaries or explicitly described source contradictions rather than expressions
in this replay grammar. Their original checks and outcomes remain in
CHECK_EVENTS.tsv; they are not silently counted as machine-verified here.
The exact rational elimination routine is in scripts/linear_audit.py.

Events outside the expression-replay grammar: {'; '.join(other)}.
'''
    (ROOT/'NUMERIC_REPLAY.md').write_text(text)
    print('Verified executable events:',len(verified),'; prose/certificate events:',len(other))

if __name__=='__main__':main()
