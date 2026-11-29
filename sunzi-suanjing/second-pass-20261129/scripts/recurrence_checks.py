"""Search all 166 units for recurring error families and document exceptions."""
import csv,json,re
from audit import ROOT,read_units
U=read_units();C=list(csv.DictReader((ROOT/'CORRECTIONS.tsv').open(),delimiter='\t'))
queries=[
('Editorial notes and brackets',r'（.*?）','All 20 full-width parenthetical spans in 10 units are kept in Chinese and set in zhsmall. Nineteen 案 notes are attributed to the Siku editors; the parenthesis in 001.17 remains anonymous. Three abstract paragraphs are a separately attributed prefatory layer. No source angle-bracket spans were present.'),
('Rod placement 置',r'置','Every numerical 置 construction was searched for Place, place, set up, Set, set and set out. Numerical placement now uses set out, allowing the object in set it out. Noun place is not changed. Set down in 001.21 translates 下, and lay out translates 列, so these distinct verbs are retained.'),
('Addition 并/合',r'并|併|並|合','Numerical summing uses add. Nonoperative uses such as a combined total and the ambiguous participial 并者 in 005.4 remain contextual; 合 as the capacity unit ge is distinct.'),
('Duplication before addition 副并',r'副并','All occurrences have explicit duplication before addition, preserving the unadded entries needed later. These include averaging, weighted distribution, ranked allocation and feeding proportions.'),
('Common measure 等數',r'等數','The reducing common divisor is common measure (dengshu) throughout. The title and argument of a different work are not imported.'),
('Arrayed proportions 列衰',r'列衰','The one Sunzi occurrence is arrayed proportions (liecui), harmonized with the principal comparison rendering. The note preserves the uncertainty of 并者.'),
('Rod register places',r'頭位|上位|中位|下位|次位','Named register places use leading, upper, middle, lower and next place. General positions of a copied array remain positions. The source 上方 in 001.17 is upper position, not an occurrence of 上位.'),
('Grain grades and generic 米/飯',r'糲米|粺米|御米|□米|米|飯','Coarse, fine and imperial hulled grain are distinct grades; generic 米 is hulled grain and 飯 is cooked grain. All three units containing the unresolved □米 designation retain it. Millet and Rice is retained only as the established chapter title.'),
('Root operation 除實',r'除實','All occurrences were inspected in their algorithmic context. In the two successive square-root procedures, reducing the dividend removes trial products. Ordinary divide-the-dividend instructions outside that operation remain division. The Siku gloss in 004.4 is recorded in its own layer.'),
('Square 方 and dimensions',r'方|積','The side of a square, the square figure, rectangular cellar, volume unit fang, right/left direction and bundled square arrangement were distinguished. Area and volume answers are checked with the source’s own suppressed powers of length.'),
('Fractional roots',r'開|方法|廉法|隅法','Both nonintegral square-root answers are retained as the source gives them and identified as approximations. The last remainder is divided by twice the integral root; no exact modern root is substituted.'),
('Fine units 分/寸 and dimensions',r'分|寸','All fractions and fine units were reread in context. The five fen in half of 639 bu means five tenths of bu. The hu conversion uses decimal subdivisions of cubic chi. The bird-counting fine areas remain conditionally ambiguous in a translator’s note.'),
('Ordered participant labels',r'甲|乙|丙|丁|戊|己|庚|辛|壬|癸','A–J are used for ordered labels, while 丁 as an adult man remains ding. Jia and Yi in the silver array were changed to A and B; the source’s nine-household/ten-label mismatch is preserved and noted.'),
('Labour 功 and norms',r'功|秋程|人功','Counts use labour units; 人功 is a man’s labour and 秋程 the autumn norm. No unexpressed day length or another work’s work quota is supplied.'),
('Cross multiplication',r'維乘|互乘','The operations are consistently cross-multiply, keeping weicheng distinct from hucheng. The earlier wei cheng spelling in 007.13 was harmonized.'),
('Juan headings',r'^卷[上中下]$','Upper Juan, Middle Juan and Lower Juan are consistent. All three now have identical layout protection against splitting a bilingual heading across pages.'),
('Received numerical faults and ambiguities',r'六千萬|八千二百二十五|二百七十|鳥|獸|再|市|不盡','Each mathematical discrepancy found was checked against the supplied source. Chinese is never repaired. The certificate log separately records whether a result fails, is conditional, or is a working approximation. This search is a recurrence follow-up to the full numerical review, not a substitute for it.'),
('Childbirth 難',r'難','The obstetric 難/難月 in the last question and method is childbirth/month of childbirth, retaining nan where originally introduced. 難精 in the preface is ordinary difficult-to-master language and is not normalized.'),
]
lines=['# Recurrence-search record','','All searches cover the complete corrected sequence of 166 units. Their purpose is to check repeated error families after the row-by-row second reading. Exact source identity and arithmetic replay are independently recorded in AUDIT_VERIFICATION.json.','']
for title,pattern,decision in queries:
 hits=[u['id'] for u in U if re.search(pattern,u['zh'])]
 lines += ['## '+title,'',f'Chinese query: `{pattern}`. Matching units: **{len(hits)}**.','',decision,'','Units: '+', '.join(hits)+'.','']
# Residue searches are deliberately narrow, so ordinary words are not mistaken
# for an instance of a technical term.
residues={
'Unbracketed editorial attribution':[u['id'] for u in U if re.search(r'(?<!\[)Siku editors:',u['en'])],
'Old Jia/Yi participant labels':[u['id'] for u in U if re.search(r'\b(?:Jia|Yi)\b',u['en'])],
'Old wei cheng spelling':[u['id'] for u in U if 'wei cheng' in u['en']],
'Old ranked proportions rendering':[u['id'] for u in U if 'ranked proportions' in u['en']],
'Old coarse/fine rice grade wording':[u['id'] for u in U if re.search(r'(?:coarse|fine|imperial) rice',u['en'])],
'Old labours count':[u['id'] for u in U if re.search(r'\blabours\b',u['en'])],
'Old head position wording':[u['id'] for u in U if 'head position' in u['en']],
}
assert all(not v for v in residues.values()),residues
lines+=['## Final residue results','','| Search | Remaining hits |','|---|---:|']
for k,v in residues.items():lines.append(f'| {k} | {len(v)} |')
lines+=['','## Originally flagged short English','','sunzi-002.9, sunzi-002.10 and sunzi-004.3 were all read in full against the Chinese. Shortness was only a lead. No omitted Chinese passage was inferred from the heuristic; 004.3 required a meaning clarification of the square side and an approximation note, while the other two did not require compression repair.','']
(ROOT/'verification/RECURRENCE_CHECK.md').write_text('\n'.join(lines))
print('18 recurring families searched across all 166 units; seven residue searches have zero hits.')
