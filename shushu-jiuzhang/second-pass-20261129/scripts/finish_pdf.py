"""Close the PDF stage from the final build and the recorded personal inspections.

This script verifies existing evidence; it does not perform or substitute for
the visual reading documented in PDF_VISUAL_REVIEW.jsonl.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, subprocess
import fitz

ROOT = Path(__file__).resolve().parents[1]
REC = ROOT / 'records'
stamp = datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def readj(p): return json.loads(p.read_text())
def readjl(p): return [json.loads(s) for s in p.read_text().splitlines()]

pdfpath = ROOT / 'edition/shushu-jiuzhang.pdf'
texpath = ROOT / 'edition/shushu-jiuzhang.tex'
pdfhash, texhash = sha(pdfpath), sha(texpath)
passes = readjl(REC / 'PDF_BUILD_PASSES.jsonl')
last, previous = passes[-1], passes[-2]
assert last['label'] == 'pass06' and last['exit_code'] == previous['exit_code'] == 0
assert last['pdf_sha256'] == pdfhash and last['tex_sha256'] == texhash
assert last['aux_sha256'] == previous['aux_sha256']
assert last['tex_sha256'] == previous['tex_sha256']
assert last['overfull_boxes'] == last['missing_character_warnings'] == 0
logpath = ROOT.parent / 'pdf_build/pass06.tex.log'
log = logpath.read_text()
assert not re.search(r'Overfull \\[hv]box|Missing character:', log)
warnings = [s for s in log.splitlines() if re.search(r'(?:Underfull|Overfull) \\[hv]box|Missing character:|Warning:', s)]
underfull = readj(REC / 'PDF_UNDERFULL_CHECKS.json')
assert len(warnings) == len(underfull) == 10
assert all(s.startswith('Underfull ') for s in warnings)

qa = readj(REC / 'PDF_QA_SELECTION.json')
visual = readjl(REC / 'PDF_VISUAL_REVIEW.jsonl')
assert qa['pdf_sha256'] == pdfhash
assert len(qa['pairs']) == 32 and len(qa['selected_pages']) == 64
assert sorted(p for pair in qa['pairs'] for p in pair['pages']) == qa['selected_pages']
current_visual = [v for v in visual if v['pdf_sha256'] == pdfhash and v['status'] == 'pass']
for pair in qa['pairs']:
    assert pair['status'] == 'pass' and (REC / 'pdf_qa' / pair['image']).is_file()
    assert any(v['image'] == pair['image'] and v['pages'] == pair['pages'] for v in current_visual)
assert any(v['image'] == 'glyph_proof.png' for v in current_visual)
assert set(x['pdf_page'] for x in underfull) <= set(qa['selected_pages'])

units = readjl(ROOT / 'edition/units.jsonl')
unittext = ''.join(u['zh'] + u['en'] for u in units)
pdf = fitz.open(pdfpath)
assert len(pdf) == qa['pdf_pages'] == 286
pdftext = ''.join(page.get_text() for page in pdf)
for g in qa['glyph_proof']:
    assert unittext.count(g['character']) == pdftext.count(g['character']) == g['pdf_count']
placeholders = {c: {'unit_text_count': unittext.count(c), 'pdf_count': pdftext.count(c)} for c in ['□', '○', '\ufffd']}
assert all(v['unit_text_count'] == v['pdf_count'] for v in placeholders.values())
assert placeholders['\ufffd']['pdf_count'] == 0
label_ids, label_clearances, outside = set(), [], []
for n, page in enumerate(pdf, 1):
    for block in page.get_text('dict')['blocks']:
        for line in block.get('lines', []):
            for span in line['spans']:
                x0, y0, x1, y1 = span['bbox']
                if min(x0, y0) < -0.01 or x1 > page.rect.width + 0.01 or y1 > page.rect.height + 0.01:
                    outside.append(n)
                if span['size'] <= 6.1:
                    ids = re.findall(r'shushu-\d+\.\d+', span['text'])
                    if ids:
                        label_ids.update(ids)
                        label_clearances.append(page.rect.width - x1)
assert not outside and not qa['text_spans_outside_page']
assert label_ids == {u['id'] for u in units}
toc = pdf.get_toc()
assert len(toc) == 20 and all(t[2] in qa['selected_pages'] for t in toc)
source_links = [l['uri'] for l in pdf[-1].get_links() if 'uri' in l]
assert len(source_links) == 19
font_output = subprocess.check_output(['pdffonts', str(pdfpath)], text=True)
font_lines = font_output.splitlines()[2:]
assert len(font_lines) == 7 and all(s.split()[-5:-2] == ['yes', 'yes', 'yes'] for s in font_lines)
fonts = [s.split()[0].split('+', 1)[-1] for s in font_lines]

diagnostics = [
    'Final XeLaTeX diagnostic extract', '',
    'Build pass: pass06', 'Started UTC: ' + last['started_utc'],
    'Ended UTC: ' + last['ended_utc'], 'Compiler: ' + log.splitlines()[0],
    'The compiler banner uses its local clock; the pass timestamps above are UTC.',
    'Command from edition: xelatex -interaction=nonstopmode -halt-on-error shushu-jiuzhang.tex',
    'Exit code: 0', 'PDF pages: 286',
    'Raw TeX log SHA-256: ' + sha(logpath),
    'This extract retains every overfull, underfull, missing-character and warning diagnostic.',
    'Absolute environment paths and routine package-loading lines are excluded.', '',
    'Overfull boxes: 0', 'Overfull above 2 pt: 0', 'Overfull above 10 pt: 0',
    'Largest overflow: 0 pt', 'Missing-character warnings: 0',
    'Underfull boxes: 10', 'Other warning diagnostics: 0', '',
    *warnings, '', 'All ten underfull diagnostics were located and visually inspected.',
    'The six affected physical PDF pages are 66, 83, 187, 236, 238 and 270.',
    'References settled: pass05 and pass06 have identical aux, toc and out SHA-256 values.',
]
(REC / 'PDF_BUILD_DIAGNOSTICS.txt').write_text('\n'.join(diagnostics) + '\n')
verification = {
    'date_utc': stamp, 'status': 'PASS', 'pdf_sha256': pdfhash, 'tex_sha256': texhash,
    'pdf_pages': len(pdf), 'final_pass': last['label'], 'references_settled': True,
    'overfull_boxes': 0, 'overfull_above_2pt': 0, 'overfull_above_10pt': 0,
    'missing_character_warnings': 0, 'underfull_boxes': len(underfull),
    'underfull_pages': sorted({x['pdf_page'] for x in underfull}),
    'visually_inspected_pages': qa['selected_pages'], 'visual_pairs': len(qa['pairs']),
    'glyph_proof_passed': True, 'text_spans_outside_page': 0,
    'unit_labels_present': len(label_ids), 'minimum_label_right_clearance_pt': min(label_clearances),
    'embedded_subset_unicode_fonts': fonts, 'placeholder_counts': placeholders,
    'toc_entries': toc, 'sources_uri_links': len(source_links),
    'personal_visual_review_completed_utc': max(v['utc'] for v in current_visual),
    'scope': 'Personal image inspection of 64 selected pages and the 18-character proof; whole-document build, text-boundary, unit-label and glyph-count checks.'
}
(REC / 'PDF_VERIFICATION.json').write_text(json.dumps(verification, ensure_ascii=False, indent=2) + '\n')

lines = [
    '# PDF verification — final reader', '',
    f'Completed {stamp}. **PASS.** The delivered reader has **286 pages**, **zero overfull boxes** and **zero missing-character warnings**.', '',
    '## Build and reference stability', '',
    'XeLaTeX pass06 completed successfully on 2026-11-29 at 13:32:02 UTC. Its aux, toc and out hashes equal those from pass05, so references and contents pagination have settled. The delivered PDF and TeX match the recorded pass06 hashes. The engine was XeTeX 0.999996 (TeX Live 2025/dev/Debian); the PDF producer was xdvipdfmx 20240305.', '',
    '| Pass | Ended (UTC) | Exit | Overfull | Missing characters | Interpretation |',
    '|---|---|---:|---:|---:|---|',
]
interpretations = {
    'pass01': 'Rare Han fallback worked; three mathematical signs still required font selection.',
    'pass02': 'Mathematical signs fixed; initial references settled.',
    'pass03': 'Runtime font lookup failed while making the optional runtime search portable; no final PDF was accepted from this pass.',
    'pass04': 'Explicit margin dimensions put all unit labels inside the page.',
    'pass05': 'Labels anchored to their first Chinese lines; pagination updated.',
    'pass06': 'Final accepted build; references stable against pass05.',
}
for p in passes:
    lines.append(f'| {p["label"]} | {p["ended_utc"]} | {p["exit_code"]} | {p["overfull_boxes"]} | {p["missing_character_warnings"]} | {interpretations[p["label"]]} |')
lines += [
    '', 'The full pass history is in `records/PDF_BUILD_PASSES.jsonl`. `records/PDF_BUILD_DIAGNOSTICS.txt` retains every final warning and box diagnostic, with the raw log hash. Routine environment-path lines are omitted for privacy.', '',
    '## Overflow and page boundaries', '',
    '| Check | Final result |', '|---|---:|',
    '| Overfull horizontal or vertical boxes | 0 |', '| Overflow above 2 pt | 0 |',
    '| Overflow above 10 pt | 0 |', '| Largest overflow | 0 pt |',
    '| Missing-character warnings | 0 |', '| Text spans outside physical page (0.01 pt numerical tolerance) | 0 |',
    '| Unit identifiers located | 1,106 of 1,106 |',
    f'| Minimum right-edge clearance of unit-label spans | {min(label_clearances):.3f} pt |',
    '', 'Ten underfull horizontal boxes remain on six pages. These report loose justification, not text protruding from the page. Every affected page was personally inspected: long numerals cause wider spaces in some lines, but the text remains legible, contained and non-overlapping. The supplied justified layout is retained.', '',
    '| Physical PDF page | Unit | Badness values |', '|---:|---|---|',
]
for page in sorted({x['pdf_page'] for x in underfull}):
    group = [x for x in underfull if x['pdf_page'] == page]
    lines.append(f'| {page} | {group[0]["unit"]} | '+', '.join(str(x['badness']) for x in group)+' |')
lines += [
    '', '## Documented layout repairs', '',
    'Only four exact preamble changes were made. Each has a correction-ledger row and a confirmed second reading; no unit content was changed to solve a layout issue.', '',
    '| Correction row | Repair | Reason |', '|---:|---|---|',
    '| 6660 | Select bundled ShushuRareFallback.ttf for CJK fallback | Print the 15 Han characters absent from the selected primary face without requiring SimSun. |',
    '| 6661 | Select Noto Sans Math for −, √ and ≈ | Eliminate the 85 missing-sign occurrences reported by the first pass. |',
    '| 6662 | Set margin separation to 6 pt and margin width to 45 pt | Move unit labels inside the physical page; the inherited setting extended 0.706 pt beyond it. |',
    '| 6663 | Add leavevmode inside the existing unitlabel macro | Keep each label with the first line of its Chinese unit. The observed split for shushu-031.2 across pages 142–143 is resolved. |',
    '', 'Macro names and the bilingual unit structure are retained. All 123 units whose final English is unchanged retain byte-identical TeX blocks. All other non-unit TeX, including credits and rights notices, matches the original after removing these four documented changes. See `records/EDITION_INTEGRITY.tsv`.', '',
    '## Fonts and character coverage', '',
    'All seven PDF fonts are embedded, subsetted and have Unicode mappings. `pdffonts` reports the following names:', '',
    *['- ' + f for f in fonts], '',
    'The CJK font collection exposes a shared internal CFF name containing “jp”. Inspection of both selected regional faces confirms Noto Serif CJK SC, collection index 2, with the SC PostScript names in the name tables. The shared CFF name alone does not establish Japanese-face selection. Evidence is retained in `records/PDF_FONT_SELECTION.json`.', '',
    'The 15-character fallback is a renamed subset of BabelStone Han 16.0.3. Its character mappings and glyph outlines were preserved. The original Arphic Public License is included unaltered in `edition/fonts/ARPHICPL.TXT` and in the font. This font has its own license, separate from the edition’s unchanged rights notices. Source and derivative hashes are in `records/FONT_PROVENANCE.json`.', '',
    'West, A. (2025). *BabelStone Han* (Version 16.0.3) [Font]. BabelStone. [Font source and licensing information](https://www.babelstone.co.uk/Fonts/Han.html).', '',
    'Each count below agrees between the complete unit text and extracted PDF text. The corresponding rendered glyph proof was personally inspected on 2026-11-29 at 13:40:20 UTC; every glyph is visibly formed.', '',
    '| Character | Unicode | Unit-text count | PDF count | First physical PDF page |', '|---|---|---:|---:|---:|',
]
for g in qa['glyph_proof']:
    lines.append(f'| {g["character"]} | {g["unicode"]} | {g["unit_text_count"]} | {g["pdf_count"]} | {g["first_pdf_page"]} |')
lines += [
    '', 'The 52 square placeholders (□) and 96 circle placeholders (○) also match exactly. They are received content, not missing-font boxes. No replacement character U+FFFD occurs in either the unit text or the PDF text.', '',
    '## Personal visual inspection', '',
    '**64 distinct physical PDF pages** were rendered and personally inspected in 32 image pairs. Selection includes the title and contents, the first page of all 19 text sections and Sources, the eight longest English units and their continuations, representative extended calculations, every fallback/sign proof location, all six underfull-warning pages, and the final two pages. No overflow-above-10-pt pages existed to add.', '',
    'This is a distributed visual inspection, not a claim that every one of the 286 pages was visually read. Build-log, text-boundary, label-presence and character-count checks cover the whole PDF. Dates, observations, selection reasons and exact PDF hashes are retained in `records/PDF_VISUAL_REVIEW.jsonl` and `records/PDF_QA_SELECTION.json`; inspected images and the glyph proof are in `records/pdf_qa`.', '',
    '| Physical PDF pages | Personal inspection (UTC) | Result |', '|---|---|---|',
]
for pair in qa['pairs']:
    lines.append('| '+', '.join(map(str,pair['pages']))+f' | {pair["reviewed_utc"]} | Pass |')
lines += [
    '', 'Checks covered clipping and collisions; bilingual pairing and paragraph continuations; unit labels; commentary brackets and small-print hierarchy; long integers, fractions, exponents and mathematical signs; section headings and footer placement. The final contents has 20 destinations, and the Sources page contains 19 source URI links. The last unit is on physical page 285; Sources is on page 286. Printed body page numbers are one less than physical PDF page numbers because the title page is unnumbered.', '',
    'The earlier label-separation defect and its image are retained in `records/pdf_qa_history` as historical evidence. Final acceptance uses only inspection records carrying the final PDF hash.', '',
    '## Reproducibility and file identity', '',
    'From `edition`, run `xelatex -interaction=nonstopmode -halt-on-error shushu-jiuzhang.tex` until the references settle. Required installed fonts are Noto Serif, Noto Serif CJK SC and Noto Sans Math; the rare-Han fallback is bundled. A complete XeLaTeX installation must include geometry, fontspec, xeCJK, newunicodechar, xcolor and hyperref. `scripts/build_reader.py` records an individual build pass and accepts an optional complete runtime directory.', '',
    '- Final TeX SHA-256: `' + texhash + '`.',
    '- Final PDF SHA-256: `' + pdfhash + '`.',
    '- Final raw TeX log SHA-256: `' + sha(logpath) + '`.', '',
    'The machine-readable final verification is `records/PDF_VERIFICATION.json`. The archive manifest records the exact sizes and hashes of all delivered files.',
]
(ROOT / 'PDF_CHECK.md').write_text('\n'.join(lines)+'\n')

sourcepath = ROOT / 'edition/SOURCES.md'
if '## Typesetting asset provenance' not in sourcepath.read_text():
    with sourcepath.open('a') as f:
        f.write('\n## Typesetting asset provenance\n\nWest, A. (2025). *BabelStone Han* (Version 16.0.3) [Font]. BabelStone. https://www.babelstone.co.uk/Fonts/Han.html\n\nThe bundled ShushuRareFallback font is a renamed 15-character subset, with glyph outlines and Unicode mappings unchanged. It is distributed under the original Arphic Public License, retained in edition/fonts/ARPHICPL.TXT and in the font. This asset license is separate from the edition’s unchanged credits and rights notices above. Source and subset hashes and the derivation record are in records/FONT_PROVENANCE.json.\n')

events_path = ROOT / 'CHECK_EVENTS.tsv'
events = list(csv.DictReader(events_path.open(), delimiter='\t'))
eid = 'shushu-001.1.pdf_final'
if not any(e['id'] == eid for e in events):
    with events_path.open('a', newline='') as f:
        csv.writer(f, delimiter='\t', lineterminator='\n').writerow([
            eid, stamp, 'GPT-6 Astra, ChatGPT Pro mode, this run', 'used and rechecked in this run',
            'Final pass06 PDF verified: 286 pages; stable references; 0 overfull boxes; 0 missing-character warnings; all 1106 labels present and inside the page; 64 selected pages and the rare-glyph proof personally inspected. The four layout corrections 6660–6663 are complete. Earlier build-pending events are closed by this result. See PDF_CHECK.md and records/PDF_VERIFICATION.json.',
            'shushu-001.1; 數書九章; document-wide PDF verification'])
state = readj(REC / 'state.json')
state['pdf_verified'] = True
state.setdefault('pdf_verified_utc', stamp)
state['pdf_sha256'] = pdfhash
(REC / 'state.json').write_text(json.dumps(state, indent=2) + '\n')
with (ROOT / 'progress.log').open('a') as f:
    f.write(f'pdf verification complete {stamp}; 286 pages; 64 personally inspected; zero overfull and missing-character warnings\n')
print(json.dumps({'status':'PASS','pdf_pages':len(pdf),'visual_pages':len(qa['selected_pages']),'overfull':0,'missing_characters':0,'date_utc':stamp}))
