"""Add actual underfull-warning pages to the final visual inspection selection."""
from pathlib import Path
import re, json, subprocess
import fitz
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1]
selection_path = root / 'records/PDF_QA_SELECTION.json'
selection = json.loads(selection_path.read_text())
log = (root.parent / 'pdf_build/pass06.tex.log').read_text()
tex = (root / 'edition/shushu-jiuzhang.tex').read_text().splitlines()
warnings = []
for m in re.finditer(r'Underfull \\hbox \(badness (\d+)\) in paragraph at lines (\d+)--(\d+)', log):
    previous_pages = re.findall(r'\n\[(\d+)(?:\n|\])', log[:m.start()])
    page = int(previous_pages[-1]) + 2
    unit = re.findall(r'\\unitlabel\{([^}]+)\}', '\n'.join(tex[:int(m[2])]))[-1]
    warnings.append({'pdf_page': page, 'badness': int(m[1]), 'tex_line': int(m[2]), 'unit': unit})
    reason = 'underfull spacing diagnostic, badness ' + m[1] + ': ' + unit
    reasons = selection['selection_reasons'].setdefault(str(page), [])
    if reason not in reasons: reasons.append(reason)
new_pages = sorted({x['pdf_page'] for x in warnings} - set(selection['selected_pages']))
pdf = fitz.open(root / 'edition/shushu-jiuzhang.pdf')
font_name = subprocess.check_output(['fc-match', '-f', '%{file}', 'DejaVu Sans'], text=True).strip()
font = ImageFont.truetype(font_name, 20)
for k in range(0, len(new_pages), 2):
    group = new_pages[k:k+2]
    images = []
    for n in group:
        pix = pdf[n-1].get_pixmap(matrix=fitz.Matrix(110/72,110/72), alpha=False)
        images.append(Image.frombytes('RGB', (pix.width,pix.height), pix.samples))
    canvas = Image.new('RGB', (sum(x.width for x in images)+20*(len(images)+1), max(x.height for x in images)+65), '#e4e4e4')
    draw = ImageDraw.Draw(canvas); x = 20
    for n, im in zip(group, images):
        draw.text((x,12), f'PDF page {n}', font=font, fill='black')
        canvas.paste(im, (x,45)); x += im.width+20
    name = 'pages_' + '_'.join(f'{n:03d}' for n in group) + '.jpg'
    canvas.save(root / 'records/pdf_qa' / name, quality=91, subsampling=0)
    selection['pairs'].append({'image': name, 'pages': group, 'status': 'pending visual inspection'})
selection['selected_pages'] = sorted(set(selection['selected_pages']) | set(new_pages))
selection_path.write_text(json.dumps(selection, ensure_ascii=False, indent=2)+'\n')
(root / 'records/PDF_UNDERFULL_CHECKS.json').write_text(json.dumps(warnings, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({'underfull_diagnostics': len(warnings), 'affected_pages': sorted({x['pdf_page'] for x in warnings}), 'additional_pages': new_pages, 'total_selected_pages': len(selection['selected_pages'])}))
