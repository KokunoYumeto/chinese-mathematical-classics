"""Record the final, visually verified layout dispositions and proof identifiers.

This is a one-time historical commit, not a test to rerun on the final package.
"""
from second_read import *

disposition(803,805,notes={
803:'Confirmed against the preserved Chinese, the font character map, embedded PDF fonts, nine enlarged rare-glyph crops, and the final log: every fallback character has a nonempty outline; no missing-character warning.',
804:'Confirmed by visual inspection and full-document page-boundary checks. All 689 unit labels are inside the page; the body width and unit macro definitions are unchanged.',
805:'Confirmed on physical pages 20–21 and throughout the section-start samples: the label for jiuzhang-007.1 now stays with its Chinese opening. Unit content and macro definitions are unchanged.'})

items=[
('jiuzhang-001.7.second-reading-shadow-proof','used and rechecked in this run','Resolved identifier for the independent re-proof recorded as jiuzhang-001.7.r568.2. With sun height H, gnomon height h, and ground distances x and x+d, shadows are hx/(H−h) and h(x+d)/(H−h). Thus their difference Δ=hd/(H−h), so H=h+hd/Δ; the southern foot distance is x=south-shadow×d/Δ. The first-pass claim that adding h was erroneous is withdrawn.','jiuzhang-001.7; 序'),
('jiuzhang-041.12.second-reading-colour-proof','used and rechecked in this run','Resolved identifier for the independent re-proof recorded as jiuzhang-041.12.r571.2. If Y=(b−a)², then 4R+Y=a²+b² gives R=ab/2. Consequently 8R+Y=(a+b)² and (4R+Y−Y/2)/2=(a+b)²/4. Dai’s colour-area count closes; the first-pass warning was withdrawn.','jiuzhang-041.12; 卷第九'),
('document.layout.final','used and rechecked in this run','157 physical pages; final two XeLaTeX passes have identical auxiliary, contents and outline files. No overfull box or missing-character warning. The 39 selected full pages and nine enlarged rare-glyph samples were visually inspected. All unit labels fit within the page.','DOCUMENT; Whole reader')]
existing={x['id'] for x in csv.DictReader((ROOT/'CHECK_EVENTS.tsv').open(),delimiter='\t')}
assert all(x[0] not in existing for x in items)
with (ROOT/'CHECK_EVENTS.tsv').open('a') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    for ident,how,result,where in items:w.writerow([ident,now(),WHO,how,result,where])
with (ROOT/'progress.log').open('a') as f:
    f.write('final_pdf_visual_inspection done '+now()+'\n')
