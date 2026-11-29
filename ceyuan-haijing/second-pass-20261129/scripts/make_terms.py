"""Build the terminology report and exact occurrence inventory from the curated catalog."""
import csv,json,re,collections
from pathlib import Path
import audit
root=audit.ROOT
rows=list(csv.DictReader((root/'review/terms_catalog.tsv').open(),delimiter='\t'))
us=audit.load();clean=lambda s:re.sub('〈.*?〉','',s)
triangles=[('通','tong','through','天—乾—地'),('邊','bian','side','天—西—川'),('底','di','bottom','日—北—地'),('黄廣','huangguang','yellow-breadth','天—金—山'),('黄長','huangchang','yellow-length','月—泉—地'),('上髙','shanggao','upper height','天—旦—日'),('下髙','xiagao','lower height','日—朱—山'),('上平','shangping','upper level','月—青—川'),('下平','xiaping','lower level','川—夕—地'),('大差','dacha','great-difference','天—坤—月'),('小差','xiaocha','small-difference','山—艮—地'),('皇極','huangji','imperial-pole','日—心—川'),('太虚','taixu','great-void','月—水—山'),('明','ming','bright','日—南—月'),('□、叀','□; zhuan','□; 叀','山—東—川')]
text=['# Terminology of the reviewed Sea Mirror','',f'The glossary was begun before unit 1 and consolidated after the ordered reading and the correction rereading. It contains {len(rows)} curated headword entries plus the complete compositional system of named figures below. Source citations use the edition’s stable unit identifiers.','',
'## Editorial conventions','',
'Chinese readings and mathematical roles are controlled by the supplied received text. English headwords are canonical; inflection, explicit expansion of an operand (for example, “sum of base and altitude” for “leg sum”), and the source’s own abbreviated labels do not define new terms. A compound’s scope matters: the great difference is a hypotenuse–leg difference, whereas the great-difference leg difference belongs to the triangle named great-difference.','',
'Romanization retains spellings already used in the supplied edition, without adding tones. Spacing variants such as xiangxiao / xiang xiao or banjing / ban jing are inherited orthography, not different terms; the compact glossary form indexes them together. The letter sequence is not silently changed. A dash means that no romanization is needed for a structural marker or that the received character is retained as a sign.','',
'Formulae and modern degree descriptions in this report are audit explanations. They are not additions to the running translation. A label can have a mathematical sense and an ordinary-language sense: 法 as a divisor is not every occurrence of 法, and 通分 does not always name the same concrete operation.','',
'## All fifteen named right triangles','',
'The complete diagram-name inventory is defined in ceyuan-002.2. Their numeric rates are in 002.4–16. The two height triangles have equal dimensions, as do the two level triangles. Endpoints below preserve the received diagram labels.','',
'| Prefix | Romanization | English prefix | Vertices in the received description |','| --- | --- | --- | --- |']
for zh,rom,en,ends in triangles:text.append(f'| {zh} | {rom} | {en} | {ends} |')
text += ['', '### Productive compounds', '', '| Chinese suffix | Canonical English compound | Rule |','| --- | --- | --- |']
for z,e,r in [('勾','[name] base','First leg of the named triangle.'),('股','[name] altitude','Second leg.'),('弦','[name] hypotenuse','Hypotenuse.'),('和','[name] leg sum','Base plus altitude.'),('差、較','[name] leg difference','Altitude minus base.'),('黄、黄方、黄方面','[name] yellow-square side','Leg sum minus hypotenuse; a length.'),('積、直積','[name] rectangular product','Base times altitude, without halving.'),('三事和','[name] perimeter','All three sides added.'),('大差','[name] greater hypotenuse–leg difference','Hypotenuse minus base.'),('小差','[name] lesser hypotenuse–leg difference','Hypotenuse minus altitude.'),('冪','square of [name/length]','Square the stated length, not the whole figure’s triangular area.'),('率','[name] rate','Proportional value of the specified quantity.')]:text.append(f'| {z} | {e} | {r} |')
text += ['', '皇極 may be shortened to 極 or 皇; 太虚 to 虚; the English follows these source abbreviations as imperial pole/pole and great void/void. 髙 and 高 refer to the same height name, with the received characters preserved. □ and 叀 are not globally interchanged. 大 and 小 in auxiliary constructions mean the locally larger and smaller triangle, unless the full name 大差 or 小差 is present. 太極 in 029.25 is retained as taiji (“supreme ultimate”), with its numerical relation explained in a translator’s note.', '', '## Curated headwords', '']
occ=[]
for cat in dict.fromkeys(r['category'] for r in rows):
 text += ['### '+cat,'','| Chinese | Romanization used in the edition | Chosen rendering | Reason and scope | Source anchors |','| --- | --- | --- | --- | --- |']
 for r in [r for r in rows if r['category']==cat]:
  alts=r['zh'].split('、');hits=[u for u in us if any(a in u['zh'] or clean(a) in clean(u['zh']) for a in alts if a and 'unattributed' not in a)]
  anchor=', '.join(u['id'] for u in hits[:3]) or 'Structural convention; see supplied translation specification.'
  text.append('| '+' | '.join([r['zh'],r['romanization'].strip(),r['rendering'],r['reason'],anchor])+' |')
  occ.append(dict(zh=r['zh'],units=[u['id'] for u in hits],count=len(hits)))
text += ['', '## Cross-work comparison', '', 'TERMS_CROSSWORK.tsv records differences actually observed in the three supplied companion translations, including differences of sense that must not be mechanically harmonized. CROSSWORK_COVERAGE.tsv records the search coverage for every glossary entry against all three files. Identical headwords are documented in the accompanying comparison review, rather than manufactured as differences.', '', '## Reference for official titles', '', 'Hucker, C. O. (1985). *A dictionary of official titles in imperial China*. Stanford University Press. Entry 467 (p. 126), 承直郎; entry 2614 (p. 247), 修撰. See edition/SOURCES.md and review/EXTERNAL_REFERENCES.tsv for the consulted scan, its SHA-256 and the corresponding PDF page numbers. No other edition supplies missing text or missing coefficients.', '']
(root/'TERMS.md').write_text('\n'.join(text))
(root/'review/TERM_OCCURRENCES.json').write_text(json.dumps(occ,ensure_ascii=False,indent=2)+'\n')
print('Wrote glossary:',len(rows),'curated entries, 15 named triangles, 12 composition rules.')
