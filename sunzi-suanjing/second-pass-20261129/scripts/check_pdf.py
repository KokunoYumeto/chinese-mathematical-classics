"""Check final PDF extraction, glyph coverage and page layout; render for inspection.

Optional --render-dir writes review page images to a chosen directory.
"""
from pathlib import Path
import argparse,collections,json,re,subprocess
from audit import ROOT,read_units
import fitz
from fontTools.ttLib import TTFont,TTCollection
p=argparse.ArgumentParser();p.add_argument('--render-dir',type=Path);a=p.parse_args()
pdf=ROOT/'edition/sunzi-suanjing.pdf';doc=fitz.open(pdf);units=read_units()
texts=[page.get_text() for page in doc]
merged='\n'.join(texts)
unit_pages={}
for u in units:
    hits=[n for n,s in enumerate(texts,1) if re.search(re.escape(u['id'])+r'(?![0-9.])',s)]
    assert len(hits)==1,(u['id'],hits)
    unit_pages[u['id']]=hits[0]
# A margin label must share the page containing the beginning of its Chinese.
cjk_only=lambda s:''.join(c for c in s if 0x3400<=ord(c)<=0x9FFF)
cjk_pages=[cjk_only(s) for s in texts]
label_mismatches=[]
for u in units:
    prefix=cjk_only(u['zh'])[:18]
    if prefix not in cjk_pages[unit_pages[u['id']]-1]:label_mismatches.append(u['id'])
assert not label_mismatches,label_mismatches
# Every source CJK character occurs somewhere in the extracted PDF. Per-unit
# Chinese identity is separately checked before layout; extraction is only QA.
zhchars=set(''.join(u['zh'] for u in units))
missing_extracted=sorted(c for c in zhchars if 0x2E80<=ord(c)<=0x9FFF and c not in merged)
assert not missing_extracted,missing_extracted
fontresults=[]
alltext=''.join(u['zh']+u['en'] for u in units)
for family in ['Noto Serif','Noto Serif CJK SC']:
    info=subprocess.check_output(['fc-match','-f','%{file}|%{index}',family],text=True).strip()
    filename,index=info.rsplit('|',1);index=int(index.split(',')[0])
    f=TTFont(filename,fontNumber=index) if filename.endswith('.ttc') else TTFont(filename)
    cmap=f.getBestCmap()
    assigned=set(c for c in alltext if not c.isspace() and ((0x2E80<=ord(c)<=0x9FFF or 0xFF00<=ord(c)<=0xFFEF or c in '□○−')==(family=='Noto Serif CJK SC')))
    missing=sorted(c for c in assigned if ord(c) not in cmap)
    fontresults.append(dict(family=family,face_index=index,assigned_distinct_characters=len(assigned),missing_characters=missing))
    assert not missing,(family,missing)
# Bound checks exclude invisible PDF marks and require visible glyph bboxes
# to remain on paper. They do not substitute for visual reading.
outside=[]
for n,page in enumerate(doc,1):
    for b in page.get_text('dict')['blocks']:
        for line in b.get('lines',[]):
            for span in line['spans']:
                x0,y0,x1,y1=span['bbox']
                if x0<0 or y0<0 or x1>page.rect.width+0.2 or y1>page.rect.height+0.2:outside.append(dict(page=n,text=span['text'],bbox=span['bbox']))
assert not outside,outside
minus_expected=sum(u['en'].count('−') for u in units)
assert merged.count('−')==minus_expected,(minus_expected,merged.count('−'))
report=dict(pages=len(doc),all_166_unit_labels_found_once=True,labels_share_page_with_chinese_start=True,unit_first_pages=unit_pages,missing_source_cjk_in_extraction=missing_extracted,font_coverage=fontresults,unicode_minus_expected=minus_expected,unicode_minus_extracted=merged.count('−'),visible_text_outside_page=outside)
(ROOT/'verification/PDF_EXTRACTION_AND_FONTS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
fonts=subprocess.check_output(['pdffonts',str(pdf)],text=True)
(ROOT/'verification/PDF_FONTS.txt').write_text(fonts)
if a.render_dir:
    a.render_dir.mkdir(parents=True,exist_ok=True)
    subprocess.run(['pdftoppm','-r','130','-png',str(pdf),str(a.render_dir/'page')],check=True)
print(json.dumps({k:v for k,v in report.items() if k!='unit_first_pages'},ensure_ascii=False))
print('Division/long-working pages:',{u['id']:unit_pages[u['id']] for u in units if u['id'] in ['sunzi-001.1','sunzi-001.8','sunzi-002.11','sunzi-005.7','sunzi-001.15','sunzi-001.17','sunzi-003.6','sunzi-004.4','sunzi-004.6','sunzi-005.2','sunzi-006.19','sunzi-006.28','sunzi-006.32','sunzi-007.15']})
