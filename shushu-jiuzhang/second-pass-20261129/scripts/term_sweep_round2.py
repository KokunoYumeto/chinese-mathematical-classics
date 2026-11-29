"""Explicit contextual recurrence plan, after inspection of every selected occurrence.

This historical plan is applied once through second_reading.py; its rows are
then personally reread. It is not an automatic semantic-normalization routine.
"""
import json,re,sys
import review

units=review.read_units(); byid={u['id']:dict(u) for u in units}; edits=[]

def exact(tail,old,new,evidence,reason,kind='term',layer=None,count=1):
    uid='shushu-'+tail;u=byid[uid]
    assert u['en'].count(old)==count,(uid,old,u['en'].count(old),count)
    layer=layer or review.layer_at(u['en'],u['en'].index(old)+1,'classic')
    edits.append(dict(unit=uid,old=old,new=new,count=count,layer=layer,kind=kind,evidence=evidence,reason=reason))
    u['en']=u['en'].replace(old,new)

def matched(tail,pattern,new,evidence,reason,kind='term',flags=0):
    u=byid['shushu-'+tail]
    for m in reversed(list(re.finditer(pattern,u['en'],flags))):
        s=u['en'];a=max(0,m.start()-50);b=m.end()
        while s.count(s[a:b])!=1:
            a=max(0,a-50);b=min(len(s),b+50)
        val=new(m) if callable(new) else new
        exact(tail,s[a:b],s[a:m.start()]+val+s[m.end():b],evidence,reason,kind,review.layer_at(s,m.start()+1,'classic'))

exact('001.14','gnomons (biao)','sighting poles (biao)','先望以表','Use the surveying sense of 表, distinct from the solar-shadow gnomon.')
exact('002.5','edge (lian) and corner (yu) numbers','edge (lian) and corner (yu) coefficients','正負亷隅數','Identify the root-extraction coefficients consistently, retaining the source’s edge and corner names.')
matched('002.16','reduce the odd, do not reduce the even','reduce to an odd result, not to an even result','約竒弗約偶','The parity criterion concerns the result of the reduction, as in the preceding explanation; preserve the separate back-multiplication instructions.')
exact('002.16','or reduce the even or reduce the odd','or reduce to an even result or to an odd result','或約偶或約竒','Make the result-parity sense explicit without changing the received alternatives.')
exact('002.16','or reduce the even, do not reduce the odd','or reduce to an even result, not to an odd result','或約偶弗約竒','Apply the same result-parity sense within the editors’ quotation; retain their disputed prohibition on multiplying back.')
exact('003.38','taking its 37 provisionally as the use number','taking its general number 37 as the use number','就其三十七泛為用數','Here 泛 names the general intermediate sum, before the augmentation to 49; it is not an adverb qualifying acceptance of 37.')
exact('014.4','constant degrees (changdu)','standard arc (changdu)','常度','Use the established name of the stage arc consistently.')
exact('014.4','the text has 曰 "say" for 日 "sun" here, and for 日 "day" in the following note','the received character is 曰, “say”; the planetary context suggests 日, “sun”, here, and the accumulated day counts suggest 日, “day”, in the following note','去曰一十三度; 兩積曰','Distinguish the received graph from the contextual reading proposed in our note.','received text noted')
for old,new in [('xiao fen,','xiaofen,'),('xiao miao,','xiaomiao,')]:
    exact('014.25',old,new,'小分; 小杪','Use the edition’s joined romanization of these fractional-unit names consistently.')

for tail in ['008.1','008.5','008.14']:
    for word,ch in [('bu','歩法'),('li','里法')]:
        matched(tail,word+' rule',word+' conversion factor',ch,'Name the numerical unit-conversion factor consistently, retaining the value specified in this problem.')
for tail in ['021.1','021.3','021.8','045.5','058.3']:
    matched(tail,'li standard','li conversion factor','里法','Use conversion factor consistently; 300 and 360 remain distinct local values.')
for tail in ['021.3','021.8','021.13']:
    matched(tail,r'(mu|qing) standard',lambda m:m[1]+' conversion factor','畆法 / 畝法; 頃法','Use conversion factor for the explicitly supplied area-unit conversion.')
exact('022.3','mu divisor','mu conversion factor','畆法二百四十','Distinguish the unit-conversion factor from the polynomial divisor.')
exact('008.6','per man-day','per workday','春程人功平方六十尺','Use workday consistently for the output of one person in one day.',layer="translator's note")
for tail in ['018.5','018.7']:
    matched(tail,'the secondary','the subtotal','為次; 加次','Use subtotal for this retained intermediate calculation position, as in the construction working; do not confuse 次 with the duplicate 副.')
for tail in ['021.7','021.8','021.11','021.12','021.13']:
    matched(tail,r'\breserved\b','retained','寄; 併寄; 加寄','Use retained for the intermediate quantity stored for later addition.')
    matched(tail,r'\breserve\b','retain','為寄','Use retain for the intermediate quantity stored for later addition.')
for tail in ['045.12','045.14','047.5','047.11']:
    matched(tail,'provisional volume','general volume','為泛; 併泛','Use general for the named intermediate 泛, without implying that its arithmetic is approximate.')
for tail in ['054.7','056.3','056.8','056.9']:
    matched(tail,'provisional quantity','general value','為泛; 併泛','Use general value for the named intermediate 泛, as elsewhere in this work.')

for tail in ['040.5','044.1']:
    matched(tail,'water-freight money','water-freight charges','水脚錢','Use the same rendering for the freight charge throughout.')
for tail in ['047.4','047.12']:
    matched(tail,r'(brick|stone)-volume divisor',lambda m:m[1]+' volume divisor','甎積法; 石積法','Use the unhyphenated volume-divisor terminology consistently.')
exact('032.4','not-yet-added lower rate','uncombined lower rate','未併下率','Identify the lower rate before combination, consistently with the method.')
exact('039.6','Household A (jia)','Household Jia','甲户','Retain the heavenly-stem household name in the same romanization used throughout.')
exact('056.3','retained soldiers','remaining soldiers','存兵','These are soldiers remaining after the detachment, not a retained numerical intermediate.')
exact('056.16','through-diameter (tongjing)','overall diameter (tongjing)','通徑','Use overall diameter consistently for the formation’s full diameter.')
exact('064.12','original capitals','original capital contributions','四人各得原本','Use the established expression for each partner’s original capital contribution.')
for tail in ['006.3','062.3','062.5','062.11','062.13','062.14','063.3','063.8','065.1']:
    matched(tail,'guan wen','guan','貫文','貫文 names cash reckoned in guan; it is not an additional wen amount. Retain every numeral and the mixed place-value explanation where applicable.')
for tail in ['041.1','041.2']:
    for word,ch in [('old','舊㑹'),('new','新㑹'),('full','足')]:
        matched(tail,'guan '+word,'guan in '+word,'貫'+ch,'Make the currency qualifier grammatical, using an exact phrase so no numeral or prefix can be removed.')

for old,new,ev in [
 ('multiply its digit 6','multiply the continued quotient','與隅相生'),
 ("the continued digit's product","the continued quotient's product",'乃命續商除實'),
 ('by the digit 6 (sheng)','by the quotient (sheng)','次以商生隅'),
 ('multiply the digit by','multiply the quotient by','與隅相生'),
 ("the digit's product","the quotient's product",'乃命商除實')]:
    exact('020.11',old,new,ev,'Keep the received quotient reference in the main translation; explain its operative digit only in our note.','meaning')
exact('020.11','The later remainder 206 uses 1472; starting from the printed 1474 would instead leave 208.]','The later remainder 206 uses 1472; starting from the printed 1474 would instead leave 208. The placed continuation 60 operates through digit 6 after the coefficients have been scaled to the tens place; the subsequent quotient 6 is in the units place.]','續商置六十寸; 又商置六寸','Explain the two place values in our own layer.','addition',"translator's note")
for old,new,ev in [
 ('Multiply its digit 4','Multiply the continued quotient','與益隅一萬相生'),
 ('Multiply by the digit 4','Multiply by the quotient','又與商相生'),
 ('Multiply by 4 to obtain','Multiply by the quotient to obtain','又與商相生'),
 ('the continued digit 4','the continued quotient','乃命上續啇四十除實')]:
    exact('020.21',old,new,ev,'Retain the source quotient reference, reserving the scaled board digit for a translator’s note.','meaning')
end=byid['shushu-020.21']['en'][-85:]
exact('020.21',end,end+" [Translator's note: After the coefficient retreats, the placed continuation 40 operates through digit 4. The final product is 4×9551360000 = 38205440000, exactly the remaining dividend.]",'續置置四十歩; 乃命上續啇四十除實','Explain the place-value convention and verify the final subtraction in our own layer.','addition',"translator's note")
assert 12152-6*1780==1472 and 1472-6*211==206
assert 4*9551360000==38205440000

exact('003.5',"卦 here stands for 掛, 'hang'.","The received 卦, ‘hexagram’, is read here as 掛, ‘hang’, in the described milfoil procedure.",'卦一以象三','Identify the received graph and the contextual reading separately.','received text noted')
exact('025.21','here and in several places below the text has 竣 "complete" for 峻 "steep, slope"','the received text has 竣, “complete”, here and in several places below; the geometry and parallel occurrences of 峻 suggest the reading “steep, slope”','共為竣冪; 騐峻實、峻隅','Mark the proposed character reading as a contextual inference.','received text noted')
exact('027.11','表 "pole" here stands for 百 "hundred"','the received 表 means “pole”; the stated pole separation and 111.25×160 = 17800 suggest 百, “hundred”, here','乗表間一表六十歩，得一萬七千八百','Give the numerical evidence for the proposed character reading.','received text noted')
exact('029.9',"The source's 二萬, 20000, is an error for 二里, 2 li: 720/360 = 2.","The received 二萬 denotes 20000; division gives 720/360 = 2 li, suggesting that 二里 was intended.",'以里法約之，得二萬','Separate the certain arithmetic result from the inferred intended characters.','received text noted')
exact('030.17','the text has 兩一 for the usual 而一','the received phrase is 兩一; the division context suggests the usual formula 而一','實如法三百兩一','Distinguish the received phrase from the inferred division formula.','received text noted')
exact('026.2','.].','.]','End of the bracketed translator’s note.','Remove the duplicate full stop introduced by the expanded character note.','typesetting',"translator's note")

events=[
 ['shushu-008.1','used and rechecked in this run','Inspected every remaining bu-rule, li-rule, li-standard, mu-divisor, and selected mu/qing-standard occurrence. Standardized the label while preserving the locally stated conversion factors, including 300 versus360 bu per li.'],
 ['shushu-021.7','used and rechecked in this run','Rechecked every whole-word reserve/reserved occurrence and every provisional occurrence. Changed technical 寄 and 泛; retained fiscal 樁收, the temporary surveying tree 假為, and the partners’ provisional contributions because they express different source senses.'],
 ['shushu-062.13','used and rechecked in this run','Inspected all residual guan wen and selected currency qualifiers. 貫文 denotes guan-denominated cash, not a second amount of wen. The working’s mixed place-value labels and its translator’s explanation remain explicit.'],
 ['shushu-020.11','computation or formal certificate','Recomputed12152−6×1780=1472 and1472−6×211=206. Main English now retains 商/續商, while our note distinguishes the placed60 and the later units-place6.'],
 ['shushu-020.21','computation or formal certificate','Recomputed4×9551360000=38205440000. Main English retains quotient40; our note explains operative board digit4 after the coefficient retreats.'],
 ['shushu-035.6','used and rechecked in this run','Retained three areas: 三積 here denotes three field areas. Also retained 小分底 as a shorter base segment, digit strings as numerals, and the structural continues markers at sentence continuations; none is the technical error caught by the corresponding substring search.'],
 ['shushu-061.9','used and rechecked in this run','Retained accompanying coefficient for received 縱, 縱隅 and 縱方; distinguish the graph and romanization zong from 從/cong subordinate coefficients.'],
 ['shushu-003.5','targeted proof check','The residual textual-note sweep now separates received graphs from inferred readings in003.5,014.4,025.21,027.11,029.9,030.17. In027.11 the multiplication111.25×160=17800 supports the proposed 百 reading; in029.9 the quotient720/360=2 establishes the arithmetic independently.']
]
json.dump(dict(decisions=[],edits=edits,events=events),sys.stdout,ensure_ascii=False,indent=2);print()
