"""Consolidate the personally reviewed terminology register; preserve its evidence.

Run before the cross-work comparison. This does not change the bilingual edition.
Context labels distinguish lexical senses; grammar and inflection are not new senses.
"""
from pathlib import Path
from collections import OrderedDict
import json,re
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'TERMS.md'
rows=[]
for line in P.read_text().splitlines():
    if line.startswith('| ') and not line.startswith('| Chinese'):
        c=[v.strip() for v in line.strip('|').split('|')]
        if len(c)==3:rows.append(c)
# A source-specific homograph is kept as a separate sense, not harmonized away.
for c in rows:
    if c[0]=='賦役' and c[1]=='assign as corvée':c[0]='賦役（動詞）'
    if c[0]=='重差' and c[1].startswith('layer difference'):c[0]='重差（軍陣）'
    if c[0]=='倍數' and c[1].startswith('multiplying factor'):c[0]='倍數（乘因子）'
    if c[0]=='表':c[0]='表（測望）'
    if c[0]=='里法／歩法' or c[0]=='里法；歩法':c[0]='里法／步法'
    if c[0]=='甎平法；甎積法':c[0]='甎平法／甎積法'
    if c[0]=='步法不可超':c[0]='歩法不可超'
    if c[0]=='天時':c[2]='Section title for celestial and seasonal phenomena, including calendars, planetary motion, shadows, rain and snow. (shushu-001.3; shushu-011.1–018.17)'
    if c[0]=='見日':c[2]='Named appearance-duration operand in the abstract rule; the received labels and the numerical stages are distinguished in the commentary. (shushu-014.7–014.10)'
    if c[0]=='伏日':c[2]='Named hidden-duration operand; preserve the label even where the source later describes the stages differently. (shushu-014.7–014.10)'
    if c[0]=='入閏':c[2]='Named phase entering the intercalation calculation; its initial and subsequent modular reductions are preserved in the working. (shushu-011.14–011.16)'
    if c[0]=='矩':c[2]='A measuring rule or square used for sight-line geometry; the general compass-and-square pair and the local sighting use are distinguished. (shushu-001.18; shushu-027.1)'
    if c[0]=='典率':c[2]='The class-dependent lending gradation specified in the question and worked through in its allocation, without imposing a modern financial product. (shushu-042.8–042.16)'
overrides={
'子部':('Masters division (zibu)','Bibliographical division of the Siku catalogue. (shushu-001.1; shushu-006.17; shushu-010.17)'),
'天文算法類':('Astronomy and Mathematics category (tianwen suanfa lei)','Catalogue category; capitalization follows heading or running-prose position. (shushu-001.2; shushu-006.17)'),
'奇零／零數':('remainders (jiling / lingshu)','Residual quantities without a parity restriction; the pronunciation jiling was checked against LEX18. (shushu-001.3; shushu-003.2)'),
'綴術':('Linking Method (zhuishu)','The same named astronomical method in the preface and planetary-motion heading. (shushu-001.9; shushu-014.3)'),
'表（測望）':('sighting pole (biao)','The vertical surveying marker used to align sight lines, rather than measure a solar shadow. (shushu-001.14; shushu-025.6)'),
'少廣':('Lesser Breadth (shaoguang)','Historical method/category name; in the snow, field and root procedures its local role is root extraction. The name is preserved without substituting a modern equation. (shushu-002.5; shushu-019.2; shushu-024.2)'),
'亷／隅':('edge coefficient (lian) / corner coefficient (yu)','Names of root-extraction coefficients. They denote numerical entries here, distinct from geometrical edges and corners in other contexts. (shushu-002.5; shushu-017.9–017.12)'),
'乘率':('multiplier rate (chenglü)','The multiplicative coefficient of the modular construction, distinct from 乘數. (shushu-002.20; shushu-005.17)'),
'倍數（乘因子）':('multiplying factor (beishu)','The factor by which another number is taken, as distinct from the resulting integer multiple. (shushu-002.23; shushu-012.8)'),
'定用':('definite use number (dingyong)','The accepted use coefficient after the prescribed adjustment; distinct from 正用, correct use number. Shortened use is grammatical when the number is already explicit. (shushu-003.36; shushu-013.14)'),
'朔䇿':('new-moon tally (shuoce)','The named lunar-period tally. The stated numeral determines whether the full mean period or only its whole-day component is meant. (shushu-004.1; shushu-012.3; shushu-013.11)'),
'子正初刻':('first ke at the middle of the zi double-hour (zizheng chuke)','The explicitly stated midnight origin of the calendar phase count. (shushu-004.21; shushu-011.7)'),
'物力':('property assessment (wuli)','Monetary assessment used as the base for labour or fiscal allocation, without identifying it with market value. (shushu-008.1; shushu-036.5)'),
'力率':('assessment rate (lilü)','An assessment-derived allocation rate: 770 guan per man in the earlier problem, or tax capacity divided by journey days in construction. The local dimension is retained. (shushu-008.5; shushu-045.11; shushu-046.4)'),
'紀䇿':('cycle tally (jice)','The sixty-day sexagenary cycle in modular calendar reckoning. (shushu-011.4; shushu-012.6)'),
'紀法':('cycle divisor (jifa)','Sixty, used as the sexagenary-cycle modulus. (shushu-011.5; shushu-012.3)'),
'天正':('tianzheng (Heavenly Standard)','The named calendar designation attached to the winter-solstice month, here the eleventh month. (shushu-011.9; shushu-012.5)'),
'常度':('standard arc (changdu)','Assigned angular amount of a planetary stage after the junction adjustment specified by the text. (shushu-014.4; shushu-014.18)'),
'寄':('retain; retained value (ji)','Hold an intermediate quantity for a later operation. Amount is the grammatical noun where the retained object has a stated measure. Physical depositing of grain in 寄倉 remains a separate sense. (shushu-014.10; shushu-021.7; shushu-050.9)'),
'小杪／小秒':('small miao (xiaomiao)','The named subdivision is 10^-8 du in this angular hierarchy; retain both received character forms. (shushu-014.25)'),
'從方':('subordinate linear coefficient (congfang)','The linear entry in the root-extraction arrangement; in the fourth-root example 729 is updated to 2916. (shushu-017.9; shushu-017.12)'),
'從法':('method with a subordinate linear coefficient (congfa)','Quadratic extraction with a linear term in this field-partition procedure. (shushu-024.2)'),
'歩法不可超':('the extraction procedure cannot advance to a higher place','The repeat working agrees with the preceding place-selection rule: 9^4 = 6561 < 7325 < 10^4. This supersedes the earlier steps-must-not-be-skipped interpretation. (shushu-017.9; shushu-017.12; SHU.PLACE.017.12)'),
'長冪':('rectangular product (changmi)','Product of two lengths that need not be equal; distinct from self-multiplication to form a square. (shushu-021.4; shushu-026.11)'),
'通徑':('overall diameter (tongjing)','The complete outer diameter of the annulus or formation, distinguished from its empty/inner diameter. (shushu-023.5; shushu-056.16)'),
'圍田':('enclosed field (weitian)','An embanked field; the work calculates the enclosure, labour and revenue without requiring a more specific modern land category. (shushu-034.15; shushu-053.13)'),
'本色':('in kind; goods in kind (bense)','The original commodity instead of its commuted equivalent. The nominal form goods in kind and adjectival/adverbial in kind express the same category. (shushu-036.5; shushu-040.10)'),
'官種／私種':('government/private seed; cultivation with government/private oxen and seed','The abbreviated categories in the question include the oxen-and-seed provisions; when a dan quantity is measured, the reference is specifically the seed. The explicit answer 私出種 confirms the seed component. (shushu-038.1; shushu-038.3; LEX05)'),
'契勘':('on investigation','Administrative verification of fiscal assessments or troops currently on the books. (shushu-039.1; shushu-059.1)'),
'列衰':('listed graded shares (liecui)','The separately listed proportional weights used with their total as divisor. (shushu-039.8; shushu-063.9)'),
'水脚錢':('water-freight charges (shuijiao qian)','Transport charge by water, added to purchase price or proportioned by route distance. (shushu-040.5; shushu-044.1)'),
'本息':('principal and interest (benxi)','The two named components of the loan total. (shushu-042.7; shushu-062.3)'),
'強半／弱半':('strong half (qiangban) / weak half (ruoban)','Keep the historical expressions distinct from 太半 greater half and 少半 lesser half. Here the hauling working uses 3/4 and 1/4, while shushu-035.2 uses weak half for 1/3. Reference-whole discrepancies are noted separately. (shushu-027.7; shushu-035.2; shushu-045.6; shushu-047.3)'),
'泛（體積）':('general volume (fan)','Intermediate volume before the additions and subtractions specified by the procedure; general does not itself assert approximation. (shushu-045.12; shushu-047.5)'),
'定力':('definite assessment weight (dingli)','Reduced proportional assessment used to allocate the levy. (shushu-058.7; shushu-058.13–058.14)'),
'里法／步法':('li conversion factor (lifa) / bu conversion factor (bufa)','Number of smaller length units per larger one as expressly specified locally; 360 bu/li recurs, whereas the chi/bu value varies by problem. Received 歩 is retained as a variant. (shushu-008.1; shushu-025.6; shushu-053.3)'),
}
for c in rows:
    if c[0] in overrides:c[1],c[2]=overrides[c[0]]
    c[1]=c[1].replace('subordinate coefficient','subordinate linear coefficient')
# Duplicate senses are consolidated in first-occurrence order; preserve independent reasons.
d=OrderedDict()
for zh,en,reason in rows:
    if zh not in d:d[zh]=[en,[reason]]
    elif reason not in d[zh][1]:d[zh][1].append(reason)
additions=[
('度','du','Historical astronomical angular unit, retained in the text’s stated scale; not silently identified with a modern degree. (shushu-014.4–014.28)'),
('日（時間）','day','Time quantity; calendar phase, elapsed duration and travel duration follow their local definitions. (shushu-004.1; shushu-010.5; shushu-011.3)'),
('丈','zhang','Length unit, distinct from the timber counting character 章; preserve locally stated conversion into chi. (shushu-007.6; shushu-025.6)'),
('步／歩','bu','Length unit and, when expressly squared, square bu. The chi-per-bu conversion is problem-specific. (shushu-008.1; shushu-021.1; shushu-025.6)'),
('畝／畆','mu','Area unit, using the source’s local conversion (commonly 240 square bu); both received character forms remain. (shushu-021.3; shushu-032.7)'),
('頃','qing','Area unit; 100 mu per qing in the work’s conversions. (shushu-021.3; shushu-021.8)'),
('石（穀量）','dan','Grain capacity, here 10 dou per dan; distinguish ordinary stone and stonework. (shushu-006.5; shushu-038.1)'),
('斗（穀量）','dou','Grain capacity, 10 sheng per dou in the stated conversions; distinguish Dipper in calendar terms. (shushu-006.5; shushu-043.11)'),
('升','sheng','Capacity unit, 10 ge per sheng in the grain quantities. (shushu-009.1; shushu-032.16)'),
('勺','shao','Capacity subdivision, 10 shao per ge; use the full local hierarchy in rounding. (shushu-031.13–031.17; shushu-032.15)'),
('抄（容量）','chao','Capacity subdivision, 10 chao per shao in the fiscal calculations. (shushu-032.15–032.16)'),
('撮','cuo','Capacity subdivision, 10 cuo per chao and 10 gui per cuo in the fiscal calculation. (shushu-032.15–032.16)'),
('斤／觔','jin','Weight unit; 16 liang per jin in the starter exchange, with the received variant 觔 preserved. (shushu-043.11)'),
('兩（重量）','liang','Weight unit, distinct from ordinary two or both; 24 zhu per liang is explicit in the gold calculation. (shushu-063.6; shushu-064.11)'),
('積（量）','area / volume / accumulated quantity','The dimensional role controls the English: area for two-dimensional products, volume for solids, accumulated quantity or accumulation for nongeometrical totals. No universal area translation is imposed. (shushu-020.15; shushu-045.12; shushu-060.6)'),
('法（除數）','divisor','The division operand, with named modifiers kept: day divisor, cycle divisor, volume divisor and so forth. Distinct from method/rule when no divisor is meant. (shushu-005.1; shushu-011.5; shushu-045.12)'),
('軗','carriage pole (shu)','Literal dictionary sense of the rare received graph; a possible intended 較, difference, remains explicitly conjectural. (shushu-020.14; LEX19)'),
('少半','lesser half (shaoban)','Named fraction distinguished from weak half 弱半; the terrace working uses one third. (shushu-045.5; shushu-046.8)'),
]
for zh,en,reason in additions:
    if zh not in d:d[zh]=[en,[reason]]
units={u['id']:u for u in map(json.loads,(ROOT/'edition/units.jsonl').read_text().splitlines())}
heading_ids='003.4 003.45 005.3 006.4 007.3 007.28 008.15 009.9 009.21 011.2 011.8 011.13 014.3 016.4 016.22 017.4 017.13 018.12 020.5 020.15 020.28 021.5 021.9 021.14 022.5 023.4 023.26 025.5 025.18 026.20 027.6 027.15 029.4 029.16 030.9 030.13 031.5 034.15 036.4 036.15 037.8 037.12 037.17 038.11 039.5 040.4 040.9 042.3 042.7 042.17 043.4 043.8 043.19 044.4 045.4 048.7 048.11 050.2 052.3 052.8 052.16 053.4 053.13 055.4 055.11 055.20 056.15 057.3 057.15 057.25 058.5 058.15 060.4 060.9 060.13 060.17 062.2 062.8 062.17 063.5 064.18'.split()
assert len(heading_ids)==81
for k in heading_ids:
    u=units['shushu-'+k]
    zh=u['zh'].split('〈')[0].strip('。：「」 ')
    # The problem header is before any independently attributed explanatory note.
    en=u['en'].split('[Siku editors:')[0].split('[Translator\'s note:')[0].split('[Unattributed small-print note:')[0].strip()
    if zh not in d:d[zh]=[en,[f'Problem heading, retaining the corrected edition’s title and any supplied romanization. ({u["id"]})']]
head='''# Terminology register

The register was begun before the sequential reading and reconciled after both readings. It covers operations, geometrical and numerical objects, units, methods, astronomical and administrative vocabulary, named offices and works, and all 81 problem headings. Every entry gives the preferred rendering and an evidence location in the corrected edition. Source variants remain Chinese variants, not emendations.

A single lexical sense has one preferred rendering. Ordinary inflection, a shortened repeated noun, or a nominal versus verbal construction does not create another technical sense. Genuine polysemy is labeled: for example, 重差 in surveying and troop rings, 表 as the sighting pole and 晷影 as the gnomon shadow, and 積 as area, volume or a nongeometrical accumulation. Romanization follows that used in the edition; spacing variants in existing parenthetical romanization do not imply different readings. No local conversion factor or fraction is made universal.

The cross-work comparison uses the supplied companion JSONL files only for terminology. Mathematical statements from those works are not imported to repair this one. See TERMS_CROSSWORK.tsv and records/TERMINOLOGY_COVERAGE.tsv for the comparison and its coverage.

| Chinese | Chosen rendering | Reason and evidence |
|---|---|---|
'''
text=head+''.join('| '+zh+' | '+en+' | '+' '.join(reasons).replace('|','/')+' |\n' for zh,(en,reasons) in d.items())
P.write_text(text)
print(json.dumps({'entries':len(d),'problem_headings':len(heading_ids)},ensure_ascii=False))
