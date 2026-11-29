"""Render a documented PDF inspection set; no visual verdict is automatic."""
import argparse
import collections
import csv
import hashlib
import json
import re
from pathlib import Path
import fitz
from PIL import Image, ImageDraw, ImageFont
import audit

p=argparse.ArgumentParser();p.add_argument('--aux',type=Path,required=True);args=p.parse_args()
root=audit.ROOT;doc=fitz.open(root/'edition/ceyuan-haijing.pdf')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
review_path=root/'review/PDF_VISUAL_REVIEW.tsv'
previous={r['pdf_page']:r for r in csv.DictReader(review_path.open(),delimiter='\t')} if review_path.exists() else {}
image_path=lambda page:root/'review/pdf_previews'/('rare-characters.png' if page=='rare-character contact sheet' else f'page-{int(page):03}.png')
old_hashes={k:sha(image_path(k)) for k in previous if image_path(k).exists()}
aux=args.aux.read_text()
pages={u:int(n)+1 for u,n in re.findall(r'\\newlabel\{(ceyuan-[^}]+)\}\{\{[^}]*\}\{(\d+)\}',aux)}
assert len(pages)==821
with (root/'review/PDF_UNIT_PAGES.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['unit','section','pdf_page','printed_page'])
 for u in audit.load():w.writerow([u['id'],u['section'],pages[u['id']],pages[u['id']]-1])
reasons=collections.defaultdict(list)
for page,reason in [(1,'Title and original credits'),(2,'Table of contents'),(len(doc)-2,'Final commentary and postface'),(len(doc)-1,'Postface and rare character'),(len(doc),'Sources and document end')]:reasons[page].append(reason)
for level,title,page in doc.get_toc():reasons[page].append('Section start: '+title)
for uid in ['ceyuan-002.4','ceyuan-002.13','ceyuan-002.22','ceyuan-007.13','ceyuan-011.10','ceyuan-015.17','ceyuan-018.10','ceyuan-021.2','ceyuan-021.4','ceyuan-022.28','ceyuan-027.13','ceyuan-029.25','ceyuan-031.4','ceyuan-033.6','ceyuan-033.19']:
 reasons[pages[uid]].append('Rates, long working, layers or mathematical note: '+uid)
out=root/'review/pdf_previews';out.mkdir(exist_ok=True)
for old in out.glob('page-*.png'):old.unlink()
rare=collections.defaultdict(list);outside=[];label_count=0;tiles=[]
for i,page in enumerate(doc,1):
 for char in '𧁑𫝊𢃄𤣥':
  for rect in page.search_for(char):
   rare[char].append(i)
   clip=fitz.Rect(max(0,rect.x0-42),max(0,rect.y0-8),min(page.rect.width,rect.x1+42),min(page.rect.height,rect.y1+8))
   pix=page.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip,alpha=False)
   tiles.append((f'PDF {i}; U+{ord(char):X}',Image.frombytes('RGB',[pix.width,pix.height],pix.samples)))
 for block in page.get_text('dict')['blocks']:
  for line in block.get('lines',[]):
   for span in line.get('spans',[]):
    b=span['bbox']
    if b[0]<0 or b[1]<0 or b[2]>page.rect.width or b[3]>page.rect.height:outside.append(dict(page=i,text=span['text'],bbox=b))
    if span['text'].startswith('ceyuan-'):label_count+=1
assert not outside, outside[:3]
assert label_count==821
reasons[rare['𢃄'][0]].append('First printed occurrence of U+220C4')
for n in sorted(reasons):doc[n-1].get_pixmap(matrix=fitz.Matrix(1.8,1.8),alpha=False).save(out/f'page-{n:03}.png')
font=ImageFont.truetype('DejaVuSans.ttf',17)
cellw=405;cellh=145;sheet=Image.new('RGB',(cellw*2,cellh*((len(tiles)+1)//2)), 'white');draw=ImageDraw.Draw(sheet)
for k,(label,tile) in enumerate(tiles):
 x=(k%2)*cellw;y=(k//2)*cellh;draw.text((x+8,y+7),label,font=font,fill='black')
 tile.thumbnail((cellw-16,cellh-36));sheet.paste(tile,(x+8,y+32))
sheet.save(out/'rare-characters.png')
with review_path.open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['pdf_page','printed_page','reason','status','findings','date_utc','image_sha256'])
 entries=[(str(n),n-1 if n>1 else 'unnumbered','; '.join(why)) for n,why in sorted(reasons.items())]
 entries.append(('rare-character contact sheet','multiple','Every printed occurrence of the four fallback characters'))
 for key,printed,reason in entries:
  digest=sha(image_path(key));old=previous.get(key,{})
  same=old_hashes.get(key)==digest and old.get('status')=='visually inspected; pass'
  w.writerow([key,printed,reason,old['status'] if same else 'pending',old['findings'] if same else '',old['date_utc'] if same else '',digest])
metrics=dict(date_utc=audit.now(),pdf_sha256=sha(root/'edition/ceyuan-haijing.pdf'),page_count=len(doc),toc=doc.get_toc(),rare_character_pages=dict(rare),margin_labels=label_count,outside_page_spans=outside,inspection_pages=sorted(reasons),rare_character_samples=len(tiles),unchanged_previously_inspected_images=sum(old_hashes.get(k)==sha(image_path(k)) and previous[k].get('status')=='visually inspected; pass' for k in previous if image_path(k).exists()))
(root/'review/PDF_GEOMETRY.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(metrics,ensure_ascii=False))
