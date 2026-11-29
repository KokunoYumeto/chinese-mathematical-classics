"""Explicit plans for retained values, multiplication wording, and placed quotients.
The output is applied by second_reading.py and then read personally row by row.
"""
import json,re,sys
from pathlib import Path
import review
us=review.read_units(); byid={u['id']:u for u in us}; edits=[]; events=[]

def exact(uid,old,new,kind,evidence,reason,layer=None,count=1):
    u=byid[uid]; assert u['en'].count(old)==count,(uid,old,u['en'].count(old),count)
    if layer is None:layer=review.layer_at(u['en'],u['en'].index(old)+1,'classic')
    edits.append(dict(unit=uid,old=old,new=new,count=count,kind=kind,layer=layer,evidence=evidence,reason=reason));u['en']=u['en'].replace(old,new)

def matched(uid,pattern,new,kind,evidence,reason,flags=0,main_only=False):
    u=byid[uid]
    for m in reversed(list(re.finditer(pattern,u['en'],flags))):
        if main_only and review.layer_at(u['en'],m.start()+1,'classic')!="classic":continue
        s=u['en'];a=max(0,m.start()-55);b=m.end();old=s[a:b]
        while s.count(old)!=1:
            a=max(0,a-55);b=min(len(s),b+55);old=s[a:b]
        repl=new(m) if callable(new) else new
        exact(uid,old,s[a:m.start()]+repl+s[m.end():b],kind,evidence,reason,review.layer_at(s,m.start()+1,'classic'))

selected=['004.12','004.13','005.17','006.13','007.17','008.13','009.5','009.17','010.4','014.10','014.11','014.22','014.26','024.7']
for tail in selected:
    matched('shushu-'+tail,r'lodged number|lodged(?= from)|lodged|lodge',lambda m: ('Retain' if m[0][0].isupper() else 'retain') if m[0].lower()=='lodge' else ('retained value' if m[0].lower() in ('lodged number',) or m[0]=='lodged' and byid['shushu-'+tail]['en'][m.end():m.end()+5]==' from' else 'retained'),'term','寄; 寄數; 寄左行 / 寄衍','Use retain / retained value consistently for a number kept for a later operation; the separate nontechnical lodging contexts are unchanged.',re.I)

uid='shushu-017.9'
exact(uid,'The stepping of the divisor (bu fa) cannot leap (chao)','The extraction procedure (bufa) cannot advance to a higher place (chao)','meaning','歩法不可超','Here the fourth root is below ten, so the procedure cannot advance the quotient to a higher place; bufa denotes the extraction procedure, not a divisor making an unexplained leap.')
exact(uid,'generating (sheng) it together with the corner coefficient, 1, gives 9','multiplying (sheng) it by the corner coefficient, 1, gives 9','meaning','與隅一相生，得九','Make the stated multiplication operation explicit.')
exact(uid,'generating again together with the quotient: 81 cun','multiplying again by the quotient gives 81 cun','meaning','又與商相生，八十一寸','Make the successive multiplication explicit without supplying a modern equation in the main text.')
exact(uid,'generating again together with the quotient gives 729','multiplying again by the quotient gives 729','meaning','又與商相生，得七百二十九','Make the successive multiplication explicit.')
exact(uid,'After that, again with the quotient generate the corner coefficient into the two edges and on to the square (fang), generating again in succession. When this is finished, add the square, edges and corner all together','After that, again multiply by the quotient successively from the corner coefficient into the two edge coefficients and on to the linear coefficient (fang), repeating these updates in sequence. When this is finished, add the linear, edge and corner coefficients all together','meaning','已而復以商生隅，入二亷至方，陸續又生。畢，以方亷隅共併之','Express the successive coefficient updates and use the same coefficient names as elsewhere; no geometrical square is added here.')

for tail in ['023.7','023.8','023.9','023.10']:
    uid='shushu-'+tail
    matched(uid,r'([Ff])rom the corner coefficient generate the linear coefficient',lambda m: ('F' if m[1]=='F' else 'f')+'orm the linear coefficient from the corner coefficient','meaning','以隅生方','Preserve the abbreviated source instruction while explaining its arithmetic explicitly in the translator’s note.')
    additions={
    '023.7':"[Translator's note: Here 'form the linear coefficient from the corner coefficient' refers to the completed square-root update. With corner coefficient 1, the linear coefficient is twice the extracted whole root: 2×31 = 62 and 2×79 = 158. Adding the corner coefficient gives the displayed interpolation denominators 63 and 159.]",
    '023.8':"[Translator's note: The completed square-root updates give the linear coefficients 2×9 = 18 and 2×71 = 142. Adding the corner coefficient 1 gives the interpolation denominators 19 and 143.]",
    '023.9':"[Translator's note: The completed square-root update gives linear coefficient 2×9 = 18; adding corner coefficient 1 gives interpolation denominator 19.]",
    '023.10':"[Translator's note: The completed square-root update gives linear coefficient 2×25 = 50; adding corner coefficient 1 gives interpolation denominator 51.]"}
    end=byid[uid]['en'][-110:]
    exact(uid,end,end+' '+additions[tail],'addition','以隅生方，又益隅 / 又增隅 / 併隅','Explain the recurring abbreviated operation using the actual quotient and corner coefficient, confined to our note.',"translator's note")

for tail in ['020.10','020.12']:
    uid='shushu-'+tail
    matched(uid,'trial digit','quotient','meaning','以商隅相生 / 以商生隅','Translate 商 as quotient; the single-digit implementation is an explanation, not a different numeral supplied by the main Chinese text.')
uid='shushu-020.19'
exact(uid,'let the subordinate edge coefficient skip one place and the augmenting corner coefficient skip three places','let the subordinate edge coefficient advance over one intervening place and the augmenting corner coefficient over three intervening places','meaning','從亷超一位，益隅超三位','Make clear that the named positions are intervening places in the jump, consistent with the subsequent displayed quadratic and quartic coefficient scaling.')
exact(uid,'fixed trial quotient (dingshang)','definite quotient (dingshang)','term','定商','Use the established definite terminology for 定 while retaining quotient for 商.')
matched(uid,r'trial digit 8|digit 8','quotient','meaning','以商生益隅; 又以商生下亷; 又與商相生','Keep the received quotient wording in the main text; its board digit 8 is already explained in the translator’s note.',main_only=True)
exact(uid,'multiply again by 8 to obtain 78848000000','multiply again by the quotient to obtain 78848000000','meaning','又與商相生，得七百八十八億四千八百萬','Do not introduce an inferred single-digit multiplier into the main translation; retain the source quotient reference.')
uid='shushu-020.20'
matched(uid,'trial digit 8','quotient','meaning','與商相生; 以商生益隅','Retain 商 without supplying the inferred board digit in the source translation.')
end=byid[uid]['en'][-85:]
exact(uid,end,end+" [Translator's note: These products continue the placed quotient 800 from the preceding unit. Because the coefficients have been scaled to its hundreds place, each board multiplication uses its digit 8; the Chinese continues to call it the quotient.]",'addition','以益隅一億與商相生，得八億; previous 置商八百','Explain the distinction between the placed quotient and its operative board digit in our own layer.',"translator's note")
uid='shushu-021.3'
for old,new,ev in [
 ('Multiply its digit 8 by the corner coefficient','Multiply the quotient by the corner coefficient','以商生隅'),
 ("the trial digit's product","the quotient's product",'乃命上商除實'),
 ('by digit 8','by the quotient','又以商生隅入方'),
 ('by digit 4','by the continued quotient','續商四里，生隅入從方内'),
 ("the continued digit's product","the continued quotient's product",'乃命續商除實')]:
    exact(uid,old,new,'meaning',ev,'Retain the source’s quotient reference and reserve explanation of board digits for the translator’s note.')
old='The final 84-by-1 rectangle expresses an equivalent area, not the shape of the original triangular field.]'
new='The final 84-by-1 rectangle expresses an equivalent area, not the shape of the original triangular field. The placed quotient 80 operates through digit 8 after the corner coefficient has advanced to 100: 8×100 = 800 and 8×800 = 6400. After retreating the coefficients, the continued quotient 4 gives 4×164 = 656, exhausting the remainder.]'
exact(uid,old,new,'addition','隅超歩為一百; 商置八十; 續商四里','Explain the place scaling and operative digits in our note, using the received placed quotients.',"translator's note")

assert 9**4==6561 and 7325-9**4==764 and 10**4-9**4==3439
assert [2*x+1 for x in [31,79,9,71,25]]==[63,159,19,143,51]
assert 800*8==6400 and 7056-6400==656 and 164*4==656
assert 763200*800**2-800**4-40642560000==38205440000
events=[['shushu-004.12','used and rechecked in this run','Whole-edition lodging search distinguished 18 technical occurrences in 14 units from nontechnical 寓, 宿程 and temporary grain storage. Selected the mathematical retain / retained value wording only.'],['shushu-017.9','computation or formal certificate','The repeated products 9,81,729 and 9×729=6561 leave764; the completed coefficient sum1+36+486+2916=3439. Multiplication wording and extraction-place interpretation match these received values.'],['shushu-023.7','computation or formal certificate','Recomputed all repeated square-root interpolation denominator updates in023.7–10:2×31+1=63;2×79+1=159;2×9+1=19;2×71+1=143;2×25+1=51.'],['shushu-020.19','computation or formal certificate','Placed quotient800 uses digit8 after hundred-place scaling;763200×800²−800⁴−40642560000=38205440000. Main translation retains 商 and the digit explanation stays in our note.'],['shushu-021.3','computation or formal certificate','Placed quotient80 uses8 against advanced corner100:8×100=800;8×800=6400;7056−6400=656;continued quotient4 gives4×164=656.']]
json.dump(dict(decisions=[],edits=edits,events=events),sys.stdout,ensure_ascii=False,indent=2);print()
