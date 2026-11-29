"""Reproduce the cross-work comparison from the supplied other_works directory.

The comparison is lexical and contextual; it does not audit the other translations.
Every quoted rendering is checked against the actual corresponding supplied unit.
"""
from pathlib import Path
import argparse,csv,json,re
from audit import ROOT
p=argparse.ArgumentParser();p.add_argument('other_works',type=Path);a=p.parse_args()
works={}
for f in sorted(a.other_works.glob('*.jsonl')):
    for line in f.read_text().splitlines():
        u=json.loads(line);works[u['id']]=u
names={'jiuzhang':'九章算術 — Nine Chapters','ceyuan':'測圓海鏡 — Sea Mirror','shushu':'數書九章 — Mathematical Treatise in Nine Sections'}
terms=json.loads((ROOT/'scripts/terms_catalog.json').read_text())
# Representative exact excerpts for every distinct rendering family identified.
# Romanization spacing is included when it differs from this edition.
DATA=r'''等數|jiuzhang-003.12|equal number (dengshu)|Use common measure for a common divisor in reduction; retain the edition's unspaced dengshu.
等數|jiuzhang-016.5|equal number (deng shu)|Same mathematical role, with a different noun and spaced romanization.
等數|shushu-003.18|equal numbers (dengshu)|Common-measure context; number is a less explicit rendering.
等數|shushu-005.8|common divisor (dengshu)|A mathematically explicit synonym; common measure retains the measure-and-reduction language.
等數|shushu-006.3|equal amount (dengshu)|Contextual reduction term; common measure is used consistently here.
等數|shushu-011.16|equal number (dengshu)|Same reduction vocabulary; keep common measure.
等數|shushu-012.1|equal number (deng shu)|Same role, also a spacing difference in the romanization.
列衰|jiuzhang-025.7|ranked proportions (liecui)|Use arrayed proportions, the principal rendering in both other mathematical readers.
列衰|jiuzhang-026.14|listed shares (lie cui)|Use arrayed proportions; shares is more specific than the proportional entries themselves.
列衰|jiuzhang-040.3|arranged proportions (liecui)|A close synonym; arrayed proportions is selected for this work.
列衰|jiuzhang-041.24|arranged proportions (lie cui)|Same synonym with spaced romanization.
列衰|shushu-059.2|listed proportions|Same operation; use arrayed proportions and retain liecui when introduced.
列衰|shushu-063.9|arranged proportions (liecui)|Use arrayed proportions consistently.
列衰|shushu-064.12|listed proportion (liecui)|Singular/plural follows syntax; the stable technical phrase here is arrayed proportions.
副置|ceyuan-008.24|set it up in duplicate (fuzhi)|Use set out for 置 and in duplicate for 副 in ordinary copying instructions.
副置|ceyuan-009.9|put it in duplicate (fu zhi)|Equivalent copying instruction; preserve this edition's fuzhi spacing.
副置|ceyuan-011.27|set it out in duplicate (fu zhi)|English agrees; romanization spacing differs.
副置|ceyuan-028.13|Set it up in two places (fu zhi)|Two separately manipulated copies; set out in duplicate states the same operation.
副置|ceyuan-032.8|Set up the total paces in two positions (fu zhi)|Two copied entries; the object and geometry are specific to the other work.
副置|jiuzhang-015.12|set out in duplicate (fu zhi)|English agrees; retain the edition's fuzhi spelling.
副置|jiuzhang-026.12|divisor in a secondary position (fuzhi)|This work specifies the duplicate explicitly; auxiliary root placement remains contextually distinguished.
副置|jiuzhang-032.7|separately (fuzhi)|Use in duplicate when two copies are actually made; avoid suggesting mere separation.
副置|shushu-015.3|set up in duplicate (fuzhi)|Harmonize the operation 置 as set out.
副置|shushu-065.5|set out a duplicate (fuzhi)|Grammatical variant of the selected rendering; recorded for completeness.
糲米|jiuzhang-008.3|coarse grain (limi)|Hulled grain distinguishes 米 from unhulled 粟; retain the source edition's li mi spacing.
糲米|jiuzhang-009.11|coarse hulled grain (limi)|English agrees; romanization is spaced li mi here.
糲米|jiuzhang-024.4|coarse rice (limi)|Use grain because 米 does not by itself specify the crop as rice.
粺米|jiuzhang-008.3|fine grain (baimi)|Use fine hulled grain, with bai mi as in this edition.
粺米|jiuzhang-009.13|fine hulled grain (baimi)|English agrees; romanization spacing differs.
粺米|jiuzhang-011.2|polished grain (baimi)|Keep the graded pair coarse/fine; do not conflate 粺 with the distinct 鑿 grade.
粺米|jiuzhang-024.4|polished rice (baimi)|Fine hulled grain keeps both the grade and the nonspecific crop.
御米|jiuzhang-008.3|imperial grain (yumi)|Use imperial hulled grain, with yu mi as in this edition.
御米|jiuzhang-009.17|imperial hulled grain (yumi)|English agrees; romanization spacing differs.
米|shushu-006.5|rice|Use hulled grain in this reader's generic 米 passages; do not import another work's crop assumption.
互乘|jiuzhang-012.4|multiply the numerators crosswise (hucheng 互乘)|The grammatical object differs; cross-multiply is the stable operation here.
互乘|jiuzhang-023.13|multiply them crosswise (hucheng)|Equivalent operation; use cross-multiply.
互乘|shushu-006.6|multiply them mutually (hucheng)|Cross-multiply makes the paired operation explicit.
互乘|shushu-057.17|mutually multiply (hu cheng)|Same operation; retain hucheng without a space.
互乘|shushu-058.7|multiply crosswise (hucheng)|Equivalent wording; use cross-multiply.
維乘|shushu-057.17|cross-multiply them (wei cheng)|English agrees; romanization here is weicheng.
方法|jiuzhang-016.12|square divisor (fang fa)|Keep square divisor and the edition's unspaced fangfa.
廉法|jiuzhang-016.12|edge divisor (lian fa)|Keep edge divisor and the edition's unspaced lianfa.
隅法|jiuzhang-016.12|corner divisor (yu fa)|Keep corner divisor and the edition's unspaced yufa.
隅法|ceyuan-009.14|corner divisor (yu fa)|Same technical object; romanization spacing differs.
下法|shushu-018.5|lower divisor (xia fa)|Same technical object; retain xiafa.
中位|shushu-025.16|middle position|Use middle place in the rod register; position remains available for general spatial arrangement.
子|shushu-003.11|son (zi)|This is a contextual metaphor in the Great Expansion procedure, not an ordinary fraction numerator. Record the difference without importing that metaphor here.
命|shushu-021.3|command (ming)|In root work the word directs the quotient's operation; this reader spells out use of the rod product and does not imply ordinary quotient division.
置|ceyuan-004.12|Set up the askew sum|Use set out for placement of numbers; set up for 立 is a distinct verb and is not normalized.
置|jiuzhang-005.10|Set up the diameter|Use set out for the same placement operation.
置|shushu-002.22|Place the remainder|Use set out for 置; noun place is unaffected.
秋程|jiuzhang-018.22|autumn standard|Use autumn norm, retaining qiucheng; the normative amount must follow each text's own data.
秋程|jiuzhang-020.13|autumn norm (cheng)|English agrees; this reader transliterates the full compound qiucheng.
秋程|shushu-045.5|autumn schedule (qiucheng)|Use autumn norm; no fixed modern working day is added to Sunzi's wording.
秋程|shushu-053.5|autumn quota (qiucheng)|Same normative vocabulary; choose norm consistently.
人功|jiuzhang-018.11|one person's work|Retain a man's labour as the edition's person-level norm phrase; numerical requirements are labour units.
人功|shushu-008.1|a man's work|Retain a man's labour; labour norm and person count remain distinct.
均輸|jiuzhang-002.8|Equitable Transport|Retain the present reader's established chapter title Fair Transport.
均輸|shushu-010.4|equitable transport (junshu)|Retain Fair Transport; this is a title/technical-method difference, not a change to the calculation.
商功|jiuzhang-042.8|Consultations on Works (Shanggong)|Retain Assessing Works, also used elsewhere in the comparison corpus.
商功|shushu-060.6|construction works (shanggong)|Retain Assessing Works as the chapter title.
商功|shushu-062.12|Construction Works (shanggong)|Same alternative title with capitalisation; Assessing Works is selected.
粟米|jiuzhang-008.2|Millet and Grain|Retain Millet and Rice as the established chapter title, while generic 米 in calculations is hulled grain.
粟米|shushu-031.4|Millet and Grain|Same title difference; titles are treated separately from literal commodity terms.
差分|jiuzhang-010.13|differentiated division (chafen)|Here an operation in commentary, whereas Sunzi's abstract cites a chapter heading. Retain Distribution by Proportion in that bibliographical context.
差分|shushu-031.4|distribution (chafen)|Retain the fuller established title in Sunzi's abstract; do not silently replace its 差 with 衰.
盈不足|jiuzhang-002.9|Excess and Deficit (yingbuzu)|English agrees; the Sunzi method preserves the edition's ying buzu spacing.
盈不足|jiuzhang-029.7|excess and shortfall|Use excess and deficit as the stable paired terms.
矩|jiuzhang-001.4|compass and square|Use try-square for the instrument, distinguishing it from a square figure.
矩|shushu-027.1|set-square (ju 矩)|Equivalent instrument name; retain try-square.
廣|jiuzhang-003.3|breadth (guang)|Use width throughout Sunzi's ordinary dimensional descriptions.
廣|shushu-045.5|breadth (guang)|Use width; geometric compounds in the Sea Mirror are not reduced to this isolated term.
嘉量|jiuzhang-005.14|Standard excellent-measure hu|A fuller compound naming a standard vessel; Sunzi's generic phrase is standard capacity measure.
積|jiuzhang-010.13|accumulated number|A count of accumulated subunits; Sunzi distinguishes area, volume, product and total count by dimensions.
積|shushu-015.2|accumulation|A calendrical accumulation, not a geometric area; the contextual rendering is intentionally retained.
中半|shushu-045.5|1/2 (zhongban)|Use middle half with its value explained; numerical notation in the other reader is not imported into the translation.
次位|shushu-043.11|next position|Use next place for the ordered rod register; positional language in an unrelated arrangement need not be forced into place-value terminology.
次位|jiuzhang-036.4|second position|Contextual ordinal wording; Sunzi literally names the next place.
次位|jiuzhang-037.7|next positions (ciwei 次位)|Same ordered place; the present work uses next place without adding an unattested romanization.
圓田|shushu-023.5|circular field|Round field is the stable ordinary figure name in this reader.
圓田|jiuzhang-005.7|circular field (yuan tian 圓田)|Equivalent geometry; retain round field as this edition's rendering.
畝法|shushu-021.3|mu standard (mufa)|In Sunzi it is explicitly the divisor used to convert square bu to mu, hence mu divisor.
畝法|jiuzhang-003.6|divisor (fa) for mu|Same operation with different phrase order; use mu divisor.
畝法|jiuzhang-005.3|mu divisor (mu fa 畝法)|English agrees; retain the edition's mufa spacing.
命分|jiuzhang-009.37|name the fraction (mingfen)|Use name the parts (mingfen), preserving the present edition’s phrase for naming a fractional remainder.
命分|jiuzhang-015.13|name the fraction (ming fen)|Same operation; keep mingfen without a space.
平實|ceyuan-011.26|level dividend (ping shi)|This is a polynomial coefficient in the Sea Mirror, not Sunzi's levelling dividend in averaging fractions; keep the contextual distinction explicit.
平實|ceyuan-012.15|plane dividend (ping shi)|Different geometric/algebraic context; do not import plane into Sunzi's balancing procedure.
平實|ceyuan-014.9|level dividend (pingshi)|The unspaced romanization agrees, but the contextual noun phrase differs.
平實|ceyuan-020.6|plane dividend (pingshi)|Preserve levelling dividend in the averaging context here.
平實|ceyuan-021.9|square dividend (pingshi)|Square refers to the other work's root-equation context; levelling is appropriate to the present fraction-equalisation problem.
平實|ceyuan-022.5|square dividend (ping shi)|Same contextual difference, with spaced romanization in the other reader.
列數|jiuzhang-004.4|number of entries (lieshu)|Equivalent counting role; retain number of listed items to make the object explicit.
列數|jiuzhang-007.7|listed numbers|A literal plural; Sunzi's algorithm needs the count of the listed entries.
糲飯|jiuzhang-008.3|cooked coarse grain (lifan)|English agrees; retain li fan as in this edition.
糲飯|jiuzhang-012.8|coarse cooked grain (lifan 糲飯)|Keep cooked coarse grain to parallel the grade coarse hulled grain.
平實|jiuzhang-004.4|equalizing dividend (pingshi)|The same averaging operation; levelling dividend preserves the present edition's established wording.
平實|jiuzhang-007.7|level dividend (pingshi)|Same averaging role; retain levelling dividend consistently here.
副并|jiuzhang-004.4|added in an auxiliary position (fubing)|In Sunzi the entries must remain available after summing, so make a duplicate and add states the copying operation explicitly.
衡|jiuzhang-034.11|balance (heng)|The weighing instrument is named as a whole in the other problem; Sunzi's paired 權衡 distinguishes weight and beam.
'''
rows=[];failures=[]
for n,line in enumerate(DATA.strip().splitlines(),1):
    zh,uid,phrase,reason=line.split('|',3);u=works[uid]
    if phrase.lower() not in u['en'].lower(): failures.append((n,uid,phrase))
    # Variants in Chinese are checked explicitly rather than silently normalised.
    aliases={'廉法':['廉法','亷法'],'商功':['商功','啇功'],'并':['并','併','並']}
    if not any(z in u['zh'] for z in aliases.get(zh,[zh])): failures.append((n,uid,'Chinese term absent: '+zh))
    chosen=next(t['rendering'] for t in reversed(terms) if t['zh']==zh)
    rows.append(dict(zh=zh,this_work='孫子算經 — Sunzi suanjing',other_work=names[uid.split('-')[0]]+'; '+uid,rendering_there=phrase,ours=chosen,reason=reason+' Supplied unit '+uid+'; terminology comparison only.'))
if failures:
    print(json.dumps(failures,ensure_ascii=False,indent=2));raise SystemExit('Fix unverified excerpts before writing comparison')
fields=['zh','this_work','other_work','rendering_there','ours','reason']
with (ROOT/'TERMS_CROSSWORK.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
# Every register entry is searched against each whole other-work file. Homographs
# and differing contexts are reported as candidates, never automatic equivalences.
coverage=[]
for t in terms:
    components=[x.strip() for x in re.split('[、;]',t['zh'])]
    for prefix,name in names.items():
        hits=[u['id'] for uid,u in works.items() if uid.startswith(prefix+'-') and any(c and c in u['zh'] for c in components)]
        variants=[r for r in rows if r['zh']==t['zh'] and r['other_work'].startswith(name)]
        status='documented rendering difference' if variants else ('shared spelling or contextual/homographic occurrence; no distinct equivalent rendering identified' if hits else 'no literal occurrence in supplied comparison text')
        coverage.append(dict(zh=t['zh'],category=t['category'],other_work=name,matching_units=len(hits),unit_ids='; '.join(hits),outcome=status))
with (ROOT/'verification/TERM_COVERAGE.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(coverage[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(coverage)
print(len(terms),'register entries;',len(rows),'verified rendering-variant rows;',len(coverage),'term/work comparisons')
