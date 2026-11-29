"""Reproduce whole-reader searches and retain the contextual adjudications."""
from pathlib import Path
from collections import Counter
import csv,json,re
ROOT=Path(__file__).resolve().parents[1]
us=[json.loads(s)for s in (ROOT/'edition/units.jsonl').read_text().splitlines()]
rs=list(csv.DictReader((ROOT/'CORRECTIONS.tsv').open(),delimiter='\t'))
old=Counter(r['old']for r in rs if r['old'] and r['unit']!='DOCUMENT')
context={
'diameter':'Retained for actual circles, spheres, circle-ratio formulas and explicit discussion of the received term. Annular field dimensions use ring breadth; a circle ratio inside the same unit still needs diameter.',
'chapter 1':'The genuine contents entry is Chapter 1; the substring also matches Chapter 10. Juan end headings and editorial headings use Juan.',
'your servants chunfeng et al. respectfully note:':'Every surviving occurrence is inside an explicitly named Li Chunfeng bracket, including quoted lemmata; the honorific formula does not merge layers.',
'juan 2':'Case-insensitive hits are the correct capitalized Juan 2. The lower-case old spelling does not survive.',
'juan 4':'Case-insensitive hits are the correct capitalized Juan 4. The lower-case old spelling does not survive.',
'paddy':'The six surviving units refer to 稻 and correctly retain paddy rice. 米 is hulled grain in the conversion table.',
'the square at the cut top of the inner block the altitude':'This survives only within the repaired phrase the side of the square at the cut top of the inner block the altitude. The stated magnitude is a side length, not an area; units 017.11 and 017.16 were reread in full.',
"turtle's forelimb":'Retained once as the explicit literal gloss of bienao in unit 019.11; it is not the repeated technical name of the solid. The chosen technical rendering and geometry are explained there.',
'chapter 5':'Genuine chapter title in the contents, not a juan heading.',
'chapter 9':'Genuine chapter title in the contents, not a juan heading.',
'rice':'Most substring hits are in price. Word-boundary matches refer to the six 稻 passages and retain paddy rice.'}
out=[]
for query,n in old.items():
    if n<2:continue
    hits=[u['id']for u in us if query.casefold()in u['en'].casefold()]
    reason=context.get(query.casefold()) if hits else 'The old span is absent after the recorded corrections.'
    assert reason,(query,hits)
    out.append(['repeated old literal; case-insensitive',query,len(hits),'; '.join(hits),'contextually retained'if hits else 'absent',reason])
families=[
('breadth terminology',r'\bwidths?\b','Old geometric width terminology is absent; 廣 consistently uses breadth.'),
('radius spelling',r'half[- ]diameter','Both hyphenated and unhyphenated old renderings are absent. The late search found two unhyphenated instances, corrected in rows 801–802.'),
('unnamed generic note',r'\[Note:','No generic [Note:] remains in place of an identifiable author layer.'),
('unbracketed author opening',r'^(?:Your servants|Liu Hui:|Li Chunfeng)','No English unit begins with an unbracketed commentary attribution.'),
('obsolete figures',r'\b(?:hexagon|dodecagon|square cone|round cone)\b|\bround fort\b(?!-mound)','The selected polygon, pyramid, circular-cone and fort-mound renderings replace the inconsistent alternatives.'),
('obsolete grain and labour terms',r'\b(?:coarse hulled grain|fine hulled grain|refined hulled grain|imperial hulled grain|large groats|small groats|bad millet|tax counts|standard march)\b','The reconciled commodity and labour terminology replaces these old alternatives.'),
('obsolete operation terms',r'\b(?:unlike names|like names|makes numerators uniform|repeated proportions|small posit|rates of payment|quotient 1 person)\b','Algorithmic names and roles follow the selected entries; no old literal alternative remains.'),
('obsolete office title',r'\b(?:acting Grand Astrologer|Supreme Commandant)\b','The corrected office and merit-rank renderings replace these alternatives.'),
('romanization variant',r'\b(?:mi lü|length \(zong\))','The edition’s milü and the chosen cong reading are consistent.'),
('duplicated introductory formula',r'Suppose there is Suppose there is','No duplicated introductory formula remains.'),
('lowercase juan heading',r'\bjuan\s+[1-9]\b','The heading spelling is Juan; the case-sensitive search has no residual lowercase form.')]
for name,pattern,reason in families:
    flags=0 if name=='lowercase juan heading' else re.I
    hits=[u['id']for u in us if re.search(pattern,u['en'],flags)]
    assert not hits,(name,hits)
    out.append(['error family regex',pattern,0,'','absent',reason])
rice=[u['id']for u in us if re.search(r'\brice\b',u['en'],re.I)]
assert len(rice)==6
out.append(['boundary-qualified literal',r'\brice\b',len(rice),'; '.join(rice),'retained in the correct sense','All six are 稻 / paddy rice. Substring matches inside price are excluded.'])
bad=[];small=[]
for u in us:
    depth=0
    for c in u['en']:
        if c=='[':depth+=1
        elif c==']':depth-=1
        if depth<0:bad.append(u['id']);break
    if depth:bad.append(u['id'])
    if '〈'in u['zh'] and '['not in u['en']:small.append(u['id'])
assert not bad and not small
out.append(['structural check','balanced English square brackets',0,'','passed','All 689 units have balanced English brackets.'])
out.append(['structural check','Chinese small print without an English bracket',0,'','passed','Every unit containing Chinese small-print markers has an English bracketed passage; authorship was reviewed contextually, not inferred from this mechanical check.'])
with (ROOT/'SEARCH_AUDIT.tsv').open('w')as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['search_type','query','unit_hits','units','disposition','reason']);w.writerows(out)
labels=Counter()
for u in us:
    labels.update(re.findall(r'\[([^\[\]:]{1,90}):',u['en']))
s='''# Whole-reader recurring-error search

The final search covers all 689 English units and the Chinese layer markers. The unit reading and row-by-row second reading precede this search; the search checks recurrence and consistency, not semantic correctness by substring alone. `SEARCH_AUDIT.tsv` records each exact query, every matching unit ID, its disposition, and the reason.

## Repeated corrections and contextual survivors

All 75 old literal spans appearing in two or more correction rows were searched throughout the final English, without a length cutoff. Searches are case-insensitive so capitalization variants are not missed. Sixty-four spans are absent. Eleven have contextual or substring matches, all explicitly adjudicated in the TSV. Surviving “diameter” is appropriate to circles and spheres; annular breadth and circle-ratio diameters are distinguished. “Paddy rice” is retained for 稻. Chapter numbers in the contents are preserved, while the reader’s juan headings use Juan. The remaining “turtle’s forelimb” is a literal gloss of bienao. Two long geometry spans survive only after the added words “the side of,” which repair the length/area distinction. Honorific commentary formulas remain inside named brackets.

The late spelling-variant search found **two unhyphenated “half diameter” instances** after the hyphenated form had been regularized. Correction rows 801–802 change these to radius. The explicit explanatory phrase “half the circle’s diameter” remains where it describes a construction; it is not a competing name for 半徑.

## Error families

The recorded regex families cover breadth/radius terminology, polygon and solid names, grains and labour standards, named operations, official titles, romanization, duplicated problem openings, case-sensitive juan headings, generic note labels, and unbracketed commentary openings. All obsolete patterns return zero. A word-boundary rice search leaves exactly six units, all the 稻 passages; the broader substring search also matches price.

Layer review distinguishes classic, Liu Hui, Li Chunfeng and colleagues, quoted classic or commentary, Dai Zhen, unattributed annotations, series/contents notes, memorial formulas, and Kong Jihan’s postface. In editorial correction sections, quoted lemmata are separately identified rather than silently merged with the editor’s argument. The editorial mode resets at the actual new-juan heading even when the inherited section metadata groups that heading with previous corrections. The repeated anonymous lemmata found at the final pass were corrected in rows 796–799. All 689 English units have balanced brackets; every Chinese small-print unit has an English bracket. Those are supporting mechanical checks, not substitutes for the contextual layer reading.

## Numerical and interpretive recurrence

The source’s numerals were preserved when their computations failed. Such cases were checked against the snapshots and recorded as received-text notes; there is no global replacement of a numeral merely because it makes an equation close. The final replay recomputes 1,551 executable recorded checks, with the 96 prose certificates and contradictions separately listed. The geometric roles of 徑, 半徑, 正從, 上廉/下廉, and area versus side length were distinguished by context; 齊/同 and the roles of dividend, divisor and array column were followed through their methods. The signed-array “empty” entry was re-examined in its actual elimination, and its source contradiction is retained in a note.

The finite-source gnomon argument and the colour-area dissection were independently re-proved on second reading, leading to withdrawal of two first-pass fault claims. Their refined statement IDs now resolve in CHECK_EVENTS.tsv. The war-horse lexical change was withdrawn after the primary Yinyi gloss was checked. The correct Song-history location for 行/守/試 is Juan 169; its citation correction and evidence amendment are recorded explicitly.

Geometric 青 is blue-green, the silk commodity is blue, and 青禾 is green grain in its context. These are distinct senses, not inconsistent names for one mathematical object. Likewise, 馮翊 is the place Pingyi; 奉議郎 retains the unrelated office name Fengyilang. Terms with several technical or ordinary senses are separated in the 666-entry contextual register. Every entry was compared with all three companion readers; the 1,998 dispositions and 177 contrast rows remain available separately.

## Final bracket-label inventory

The following counts are occurrences of colon-labelled bracket openings, not counts of authors, units, or mathematical statements. Nested brackets and repeated passages are counted separately.

| Label | Occurrences |
|---|---:|
'''
for label,n in labels.most_common():s+=f'| {label} | {n} |\n'
(ROOT/'SEARCH_AUDIT.md').write_text(s)
print(len(out),'recorded searches; 75 repeated spans; structural and family checks passed.')
