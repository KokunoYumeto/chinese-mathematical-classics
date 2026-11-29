"""Render mandatory section starts, long computations, final pages and rare-glyph proofs."""
from pathlib import Path
from collections import defaultdict
import fitz, json, csv, re, subprocess, hashlib
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
pdf = fitz.open(ROOT.parent / 'pdf_build/shushu-jiuzhang.pdf')
units = [json.loads(l) for l in (ROOT / 'edition/units.jsonl').read_text().splitlines()]
folder = ROOT / 'records/pdf_qa'
folder.mkdir(exist_ok=True)
page_map = {}
outside = []
for n, page in enumerate(pdf, 1):
    for block in page.get_text('dict')['blocks']:
        for line in block.get('lines', []):
            for span in line['spans']:
                if span['size'] <= 6.1:
                    for uid in re.findall(r'shushu-\d+\.\d+', span['text']):
                        page_map[uid] = n
                x0, y0, x1, y1 = span['bbox']
                if min(x0, y0) < -0.01 or x1 > page.rect.width + 0.01 or y1 > page.rect.height + 0.01:
                    outside.append({'page': n, 'text': span['text'], 'bbox': span['bbox']})
assert set(page_map) == {u['id'] for u in units}, (len(page_map), len(units))
with (ROOT / 'records/PDF_PAGE_MAP.tsv').open('w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(['unit', 'pdf_page_of_margin_label'])
    w.writerows((u['id'], page_map[u['id']]) for u in units)
selected = defaultdict(list)
for page in [1, 2, len(pdf)-1, len(pdf)]: selected[page].append('title/contents/final pages')
for level, title, page in pdf.get_toc(): selected[page].append('first page of ' + title)
for u in sorted(units, key=lambda x: len(x['en']), reverse=True)[:8]:
    p = page_map[u['id']]
    selected[p].append('long translated computation/commentary: ' + u['id'])
    if p < len(pdf): selected[p+1].append('continuation of long unit: ' + u['id'])
for uid in ['shushu-003.41','shushu-005.6','shushu-017.12','shushu-020.20',
            'shushu-027.20','shushu-031.15','shushu-045.11','shushu-051.11',
            'shushu-053.11','shushu-054.13','shushu-061.8','shushu-065.15']:
    if uid in page_map: selected[page_map[uid]].append('representative extended computation: ' + uid)

proof_chars = '𠉀𠕂𡚁𢃄𢡖𣹰𣺌𤣥𦕈𨳩𫎇𬋩𭣄𭣣𮅕−√≈'
all_pdf_text = ''.join(p.get_text() for p in pdf)
all_units = ''.join(u['zh'] + u['en'] for u in units)
proof_font = subprocess.check_output(['fc-match', '-f', '%{file}', 'DejaVu Sans'], text=True).strip()
font = ImageFont.truetype(proof_font, 20)
glyph_tiles, glyph_records = [], []
for c in proof_chars:
    original_count, pdf_count = all_units.count(c), all_pdf_text.count(c)
    assert original_count == pdf_count, (c, original_count, pdf_count)
    n, rect = next((n, rect) for n, p in enumerate(pdf, 1) for rect in p.search_for(c))
    selected[n].append('rare/mathematical glyph: U+' + f'{ord(c):04X}')
    page = pdf[n-1]
    clip = fitz.Rect(max(0, rect.x0-62), max(0, rect.y0-11), min(page.rect.width, rect.x1+62), min(page.rect.height, rect.y1+11))
    pix = page.get_pixmap(matrix=fitz.Matrix(3, 3), clip=clip, alpha=False)
    crop = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    tile = Image.new('RGB', (550, 180), 'white'); draw = ImageDraw.Draw(tile)
    draw.text((12, 8), f'U+{ord(c):04X} — PDF page {n}; count {pdf_count}', font=font, fill='black')
    if crop.width > 530 or crop.height > 130: crop.thumbnail((530,130))
    tile.paste(crop, (10,45)); glyph_tiles.append(tile)
    glyph_records.append({'character': c, 'unicode': f'U+{ord(c):04X}', 'first_pdf_page': n,
                          'unit_text_count': original_count, 'pdf_count': pdf_count})
sheet = Image.new('RGB', (1650, 180*6), '#dddddd')
for i, tile in enumerate(glyph_tiles): sheet.paste(tile, ((i%3)*550, (i//3)*180))
sheet.save(folder / 'glyph_proof.png')

pages = sorted(selected)
pair_records = []
for k in range(0, len(pages), 2):
    group = pages[k:k+2]
    images = []
    for n in group:
        pix = pdf[n-1].get_pixmap(matrix=fitz.Matrix(110/72,110/72), alpha=False)
        im = Image.frombytes('RGB', (pix.width,pix.height), pix.samples)
        images.append(im)
    width = sum(im.width for im in images)+20*(len(images)+1)
    height = max(im.height for im in images)+65
    canvas = Image.new('RGB', (width,height), '#e4e4e4'); draw = ImageDraw.Draw(canvas)
    x = 20
    for n, im in zip(group, images):
        draw.text((x,12), f'PDF page {n}', font=font, fill='black')
        canvas.paste(im,(x,45)); x += im.width+20
    name = 'pages_' + '_'.join(f'{n:03d}' for n in group) + '.jpg'
    canvas.save(folder / name, quality=91, subsampling=0)
    pair_records.append({'image': name, 'pages': group, 'status': 'pending visual inspection'})
selection = {'pdf_pages': len(pdf), 'pdf_sha256': hashlib.sha256((ROOT.parent / 'pdf_build/shushu-jiuzhang.pdf').read_bytes()).hexdigest(), 'selected_pages': pages, 'selection_reasons': dict(selected),
             'pairs': pair_records, 'glyph_proof': glyph_records, 'text_spans_outside_page': outside,
             'overflow_pages_above_10pt': [], 'note': 'The latest successful build pass had zero overfull boxes; therefore no additional overflow pages are mandatory. Page-boundary checking uses a 0.01-point numerical tolerance.'}
(ROOT / 'records/PDF_QA_SELECTION.json').write_text(json.dumps(selection, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({'pdf_pages': len(pdf), 'selected_pages': len(pages), 'page_pairs': len(pair_records), 'text_spans_outside_page': len(outside), 'first_pairs': pair_records[:3]}))
