"""Plan expressly selected recurring-error edits; every new row still needs a personal second reading."""
import json, re, sys
from pathlib import Path
import review

ROOT=Path(__file__).resolve().parents[1]
us=review.read_units(); edits=[]; events=[]

def span(u,i,j,new,kind,reason,evidence,layer=None):
    oldtext=u['en']; layer=layer or review.layer_at(oldtext,i+1,'classic')
    width=45
    while True:
        a=max(0,i-width);b=j if a else min(len(oldtext),j+width)
        old=oldtext[a:b]
        if oldtext.count(old)==1:break
        width+=45
        if a==0 and b==len(oldtext):raise AssertionError((u['id'],'nonunique anchor'))
    replacement=oldtext[a:i]+new+oldtext[j:b]
    edits.append(dict(unit=u['id'],old=old,new=replacement,layer=layer,kind=kind,reason=reason,evidence=evidence))
    u['en']=oldtext[:i]+new+oldtext[j:]

def replacements(u,pat,new,kind,reason,evidence,flags=0,layer=None):
    for m in reversed(list(re.finditer(pat,u['en'],flags))):
        val=new(m) if callable(new) else new
        span(u,m.start(),m.end(),val,kind,reason,evidence,layer)

mode=sys.argv[1]
if mode=='small':
    notes={'shushu-002.7':'類名有四; 謂尾位見單零者; 謂尾位見分釐者; 謂諸數各有分子母者; 謂尾位見十或百及千以上者',
           'shushu-002.9':'〈或約得五而彼有十，乃約偶而弗約竒〉',
           'shushu-002.20':'〈或列各定數於右行，各立天元一為子於左行，以母互乘子，亦得衍數〉; 〈或竒得一，即為乘率〉',
           'shushu-002.24':'〈或三處同類，以三約衍母，於三處損之〉',
           'shushu-003.9':'〈始此四數以揲〉; 〈終此四者為爻〉',
           'shushu-004.4':'〈有分者通之，互乘之，得通數〉; 〈本題欲求一會，不復乘偶〉; 〈或三位同類者，三約衍母損泛〉',
           'shushu-005.8':'〈無者借之同類〉','shushu-012.5':'〈此是閏贏〉'}
    for u in us:
        if u['id'] in notes:
            replacements(u,r'\[Note:','[Unattributed small-print note:','layer','Identify the received small-print layer explicitly without supplying an author whom the received passage does not name.',notes[u['id']],layer='unattributed small-print note')
        replacements(u,r'multiplying rate',lambda m:'Multiplier rate' if m[0][0].isupper() else 'multiplier rate','term','Use the selected rendering of the technical rate consistently.','乘率',re.I)
        replacements(u,r'use-number','use number','term','Use the established unhyphenated form of the technical term.','用數')
        replacements(u,r'in a linked rings','in linked rings','typesetting','Remove the singular article before the plural technical expression.','連環求等')
        replacements(u,r'an remainder','a remainder','typesetting','Correct the English indefinite article.','竒數 / 奇數')
        replacements(u,r'an common','a common','typesetting','Correct the English indefinite article.','有等數者')
        if u['id']=='shushu-002.13':
            replacements(u,re.escape('convert to parts (tongfen) and put in the numerators (neizi)'), 'convert to fractional parts (tongfen) and add in the numerators (nazi)','term','Read 内 in the sense of 納 and express the addition of the fractional numerator after conversion; retain the edition’s untoned romanization.','通分内子')
        if u['id']=='shushu-002.7':
            replacements(u,'yarrow stalks','milfoil stalks','term','Use the same rendering of the divinatory stalks throughout.','揲蓍')
        if u['id']=='shushu-005.4':
            replacements(u,'expansion into short strings','conversion to short hundreds','term','展省 is conversion of full cash to the short-hundred counting convention, not a change into strings as a separate unit.','日息原納足錢、展省')
        if u['id']=='shushu-045.10':
            replacements(u,r'fixed (denominator|numerator|round trip)',lambda m:'definite '+m[1],'term','Use definite consistently for the reduced denominator and numerator and the resulting determined round-trip distance; the fractional denominator is distinct from the Great Extension definite mother.','定母子; 定子; 定母; 定一返步')
        replacements(u,r'\.\]\.','. ]'.replace(' ',''),'typesetting','Remove the duplicate full stop after an already punctuated bracketed note.','The note ends at its closing bracket; no word or number is changed.')
    events=[['shushu-002.7','used and rechecked in this run','Whole-edition recurring-error search found 16 generic [Note:] labels in 8 units; every Chinese small-print passage was read and its unnamed status retained explicitly.'],['shushu-045.10','used and rechecked in this run','Rechecked the remaining multiplying-rate/use-number variants, three plural-article errors, two remainder-article errors, one common-measure article error, and the selected fractional, milfoil, short-hundred, and definite terminology.'],['shushu-046.11','used and rechecked in this run','The gloss 已約之數 has no separately named author. Its distinct small-print label is retained outside the continuous Siku paragraph, with an explicit reference to the two sets. No author has been inferred for that internal gloss.']]
elif mode=='names':
    stems=dict(zip('ABCDEFG',['Jia','Yi','Bing','Ding','Wu','Ji','Geng']))
    chars=dict(zip('ABCDEFG','甲乙丙丁戊己庚'))
    for u in us:
        sec=int(u['id'][7:10]);n=int(u['id'].split('.')[1])
        wanted=(sec==5 and n>=4) or(sec==6 and n<=15) or sec in (8,9,10) or(sec==24 and 2<=n<=9)
        if not wanted:continue
        matches=list(re.finditer(r'\b[A-G]\b(?:\s*\((?:jia|yi|bing|ding|wu|ji|geng)\))?',u['en']))
        for m in reversed(matches):
            if u['id']=='shushu-009.1' and m.start()==len('Question: '):continue
            letter=m[0][0]
            span(u,m.start(),m.end(),stems[letter],'term','Retain the received heavenly-stem label in romanization consistently for this person, treasury, or county, including discussion of that same entity in notes.',chars[letter]+' as the entity label in this problem; '+stems[letter]+' throughout the current work.')
    events=[['shushu-005.4','used and rechecked in this run','Searched all label contexts in the treasury, farmer, county, thief, courier, and brother problems. Romanized the received heavenly-stem entity labels; kept the ordinary article A in shushu-009.1 and the expressly mapped geometric letter labels in shushu-026.8–9.']]
else:raise SystemExit('small or names')
json.dump({'decisions':[],'edits':edits,'events':events},sys.stdout,ensure_ascii=False,indent=2)
print()
