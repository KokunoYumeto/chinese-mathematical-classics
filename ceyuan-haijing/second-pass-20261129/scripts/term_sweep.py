"""Apply the personally reviewed recurring-term decisions; record every exact edit."""
import json,re,contextlib,io
import audit,second_read

def layers(text,old):
    labels=[]
    for hit in re.finditer(re.escape(old),text):
        stack=[]
        for m in re.finditer(r'\[|\]',text[:hit.start()]):
            if m.group()=='[':
                tail=text[m.end():m.end()+32]
                lab=('Siku editors' if tail.startswith('Siku editors:') else "translator's note" if tail.startswith(("Translator's note:",'Translator’s note:')) else 'unattributed small-print note' if tail.startswith('Note:') else (stack[-1] if stack else 'classic'))
                stack.append(lab)
            elif stack:stack.pop()
        labels.append(stack[-1] if stack else 'classic')
    labs=list(dict.fromkeys(labels));return labs[0] if len(labs)==1 else 'composite: '+'; '.join(labs)

def main():
    payload={'units':[]}
    for u in audit.load():
        en=u['en']; changes=[]
        def add(old,new,zh,reason,kind='term'):
            nonlocal en
            if old not in en or old==new:return
            changes.append(dict(old=old,new=new,all=True,layer=layers(en,old),kind=kind,reason=reason,evidence=zh))
            en=en.replace(old,new)
        def pattern(p,new,zh,reason):
            for old in dict.fromkeys(m.group() for m in re.finditer(p,en)):
                repl=re.sub(p,new,old);add(old,repl,zh,reason)
        uid=u['id'][7:]
        if '在地' in u['zh']:
            add('on the ground','for calculation','在地','Computational placement, consistently rendered as setting out for calculation.')
        if uid in ['026.3','026.8']:
            add(', not knowing the number of bu',' an unknown number of bu','不知步數','The distance is unknown in the problem, not a claim about the walker’s knowledge.','meaning')
        if uid=='026.18':add('each not knowing the number of bu','each an unknown number of bu','各不知步數','The two walking distances are unknown quantities.','meaning')
        if '弦方實' in u['zh']:
            add('square dividend of the hypotenuse','dividend for square-root extraction of the hypotenuse','弦方實','Distinguish the root-extraction dividend from a geometric square.')
        add('third-multiplication-power extraction','extraction for the third-multiplication power','三乘方','Use the same historical power-order term throughout.')
        if uid!='022.28':add(', the fourth power','','三乘方','Keep the historical power name in running translation; its degree is explained in the glossary.','addition')
        if '半徑' in u['zh'] or '半城徑' in u['zh'] or '半圓徑' in u['zh']:
            pattern(r'half[- ]diameter','radius','半徑 / 半城徑 / 半圓徑','Canonical rendering of the radius; distinguish 圓半, a half-circle construction.')
        if '步' in u['zh']:
            add('paces (bu 步)','bu (步)','步','Retain the edition’s unit bu consistently.')
            add('paces (bu)','bu','步','Retain the edition’s unit bu consistently.')
            pattern(r'\bpaces\b','bu','步','Retain the edition’s unit bu consistently.')
        if '汎' in u['zh'] or '泛' in u['zh']:
            add('floating rate','provisional rate','汎 / 泛率','The rate is provisionally introduced for the calculation.')
        for old,new in [('lodged denominator','retained denominator'),('lodged great-hypotenuse denominator','retained great-hypotenuse denominator'),('lodged as denominator','retained as denominator'),('lodged on the left','set aside on the left'),('lodged position','stored position'),('provisionally lodged','provisionally set aside')]:
            add(old,new,'寄 / 分母 / 寄左','Distinguish retaining a denominator from setting aside a quantity.')
        if uid in ['031.1','031.2']:
            add('large base','larger triangle’s base','大勾','This is the local larger triangle, not the named great-difference triangle.')
            add('large altitude','larger triangle’s altitude','大股','This is the local larger triangle, not the named great-difference triangle.')
        for word in ['things','elements','items','sides']:
            add('sum of the three '+word,'perimeter','三事和','三事 are the three sides: their sum is the perimeter, distinct from the two-leg sum.')
        for dash in ['-','–']:
            add('hypotenuse'+dash+'difference sum','sum of the hypotenuse and leg difference','弦較和','Make both operands explicit; 較 here is the altitude–base difference.')
            add('hypotenuse'+dash+'difference difference','difference between the hypotenuse and leg difference','弦較較','Make both operands explicit; subtract the leg difference from the hypotenuse.')
        if '相消' in u['zh']:
            for old,new in [('eliminate','cancel'),('Eliminate','Cancel'),('eliminating','cancelling'),('elimination','cancellation')]:
                add(old,new,'相消','Canonical rendering of cancellation of equal expressions; distinct from 方程.')
        add('great extension method','Great Extension method','大衍術','Consistent capitalization of the method’s name.')
        specific={
          '002.23': [('half a portion (duan) of the diameter area (mi)','half (duan) the diameter square (mi)'),('half a portion of the diameter area','half the diameter square'),('radius area','radius square'),('diameter area','diameter square'),('one portion of the imperial-pole area','one imperial-pole rectangular product'),('one portion of the great-void area','one great-void rectangular product'),("\n\n[Translator's note: The diameter square and radius square are the squares on those lengths. The imperial-pole area and great-void area here are the products of the respective base and altitude, without halving.]",'')],
          '007.13':[('a half-portion of the area','half the area')],
          '008.18':[('one piece of the square','one full square')],
          '016.3':[('the half portion of the square','half the square')],
          '025.7':[('2 portions (duan) of the great-void greater and lesser hypotenuse–leg differences added together','twice (duan) the sum of the great-void greater and lesser hypotenuse–leg differences'),('3 portions of the void yellow-square side','three times the void yellow-square side')],
          '029.25':[('one piece (duan) of the square','one full square (duan)')],
          '029.34':[('half a piece of the area','half the area')],
          '031.4':[('half a portion of the square','half the square'),('half portion of the square','half the square')],
          '032.5':[('225 pieces (duan) of the base square','225 times (duan) the base square')],
          '032.7':[('225 pieces of the square','225 times the square')],
          '032.11':[('one piece of the square','one full square')],
          '008.24':[('great-difference area','great-difference rectangular product')],
          '011.27':[('small-difference area','small-difference rectangular product')],
          '011.28':[('small-difference area','small-difference rectangular product')],
        }
        for old,new in specific.get(uid,[]):
            add(old,new,u['zh'],'Render 冪 as the square, 段 as the stated multiplicity, and named 積 as the base–altitude rectangular product.', 'addition' if not new else 'term')
        # Earlier notes made different claims about what a blank encodes. Preserve
        # the transmitted glyphs but do not infer an array size or missing value.
        if uid in ['007.13','008.10','009.1','011.10','012.1','015.2','018.1','022.3','023.5','024.1']:
            for m in list(re.finditer(r'\[Translator\x27s note: [^\]]*\]',en)):
                if '□' in m.group() and len(m.group())<430:
                    add(m.group(),"[Translator's note: □ marks material not reproduced in the supplied transcription; the surviving array signs are retained without reconstruction.]",'□; surviving signs such as 丨 and ○','A blank does not establish a recoverable coefficient, number of entries, or complete rod figure.','meaning')
        if changes:payload['units'].append(dict(id=u['id'],changes=changes,review='Book-wide terminology sweep: exact source phrases, mathematical roles and affected layers checked; individual changes await a separate rereading.'))
    (audit.ROOT/'review/TERM_SWEEP.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
    with contextlib.redirect_stdout(io.StringIO()) as buf:second_read.amend(payload)
    print(buf.getvalue().splitlines()[0]);print('Rows:',sum(len(i['changes']) for i in payload['units']))

if __name__=='__main__':main()
