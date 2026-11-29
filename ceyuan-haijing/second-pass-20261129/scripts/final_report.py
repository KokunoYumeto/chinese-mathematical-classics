"""Write the final human-readable reports from the verified audit records."""
import collections
import csv
import json
import re
import audit

root=audit.ROOT
read_table=lambda p:list(csv.DictReader(p.open(),delimiter='\t'))
one_line=lambda s:' '.join(s.split())
validation=json.loads((root/'review/FINAL_VALIDATION.json').read_text());assert validation['status']=='PASS'
counts=validation['counts'];units=audit.load();by={u['id']:u for u in units}
corrections=read_table(root/'CORRECTIONS.tsv');rereads=read_table(root/'review/correction_reread.tsv')
reviews=audit.ledger();certs=list(map(json.loads,(root/'review/computations.jsonl').open()))
events=read_table(root/'CHECK_EVENTS.tsv');assert len(events)==counts['check_events']
bycor=collections.defaultdict(list);bycert=collections.defaultdict(list);byread=collections.defaultdict(list)
for n,c in enumerate(corrections,1):bycor[c['unit']].append((n,c))
for c in certs:bycert[c['unit']].append(c)
for r in rereads:byread[r['unit']].append(r)

lines=['# Complete second-pass check record','',
f"All {counts['units']} units were read in order by {audit.WHO}. All {counts['correction_rows']} logical correction rows have completed second readings. The final English differs from the supplied English in {counts['english_changed_units']} units and is unchanged in {counts['english_unchanged_units']} units. At the end of the ordered first reading, {counts['first_reading_units_without_correction']} units had no correction; subsequent terminology consolidation accounts for the difference between these counts.",'',
f"There are {counts['exact_certificates']} stored exact computational certificates across {counts['units_with_certificates']} units. All 170 explicitly introduced numerical questions have certificates. The general diagram setup in 006.5 has a targeted directional check and no numerical problem to recompute. The final replay gives exact residual zero for every stored equality, including equalities that demonstrate a received-text discrepancy.",'',
f"The event ledger contains {counts['check_events']} events, with the type of check stated explicitly. Final validation: {validation['date_utc']}. No parallel worker was used.",'',
'## Corrections by kind','', '| Kind | Rows |','| --- | ---: |']
lines += [f'| {k} | {v} |' for k,v in sorted(counts['kinds'].items())]
lines += ['', 'Counts describe editorial operations. An addition-class correction can remove an unsupported addition; an empty new field means deliberate deletion. Six typesetting rows concern the global preamble and do not alter English fields. The other typesetting rows concern the recorded unit text.', '', '## Corrections by layer', '', '| Layer recorded in the ledger | Rows |','| --- | ---: |']
lines += [f'| {k} | {v} |' for k,v in sorted(counts['layers'].items())]
lines += ['', 'Composite labels identify the layers touched by one replacement; the translated brackets and attributions remain separate.', '', '## Second-reading confidence', '',
f"High: {counts['confidence'].get('high',0)} rows. Medium: {counts['confidence'].get('medium',0)} rows. Low: {counts['confidence'].get('low',0)} rows. Every row has a dated decision and digest in review/correction_reread.tsv.",'']
for r in rereads:
 if r['confidence']!='high':
  c=corrections[int(r['row'])-1]
  lines.append(f"- Row {r['row']} — {r['unit']} — {r['confidence']}; {r['action']}. {one_line(c['reason'])} Second-reading decision: {one_line(r['notes'])}")
lines += ['', '## Corrections affecting numbers or mathematics', '',
'Each logical correction is indexed on its own line. This index includes substantive meaning and terminology changes in the mathematical units, so that changes to operands, denominators, coefficient roles, named quantities and person-to-walk assignments are not hidden behind a terminology label. Pure attribution and typography are counted above and located in the individual unit records. The correction table supplies the complete old/new text.', '']
for n,c in enumerate(corrections,1):
 numeric=c['kind'] in ('number','received text noted')
 mathematical_unit=not c['unit'].startswith('ceyuan-001.') and c['unit'] not in ('ceyuan-033.20','ceyuan-033.21','ceyuan-033.22','ceyuan-033.23')
 if numeric or (mathematical_unit and c['kind'] in ('meaning','term','addition')):
  lines.append(f"- Row {n} — {c['unit']} — {c['kind']}. {one_line(c['reason'])} Evidence: {one_line(c['evidence'])} Confidence: {c['confidence']}.")
lines += ['', '## Ordered unit records', '',
'One line follows for each of the 821 original units, in order. The original reading account is followed by the current correction counts and the exact computations recorded for that unit. Full check-event distinctions, including independent re-proofs and refutations, remain in CHECK_EVENTS.tsv. The first-reading history is preserved without rewriting its past status.', '']
for r in reviews:
 uid=r['id'];kinds=collections.Counter(c['kind'] for n,c in bycor[uid])
 corrections_text=', '.join(f'{k} {v}' for k,v in sorted(kinds.items())) or 'none'
 numbers=', '.join(str(n) for n,c in bycor[uid]) or 'none'
 calculations='; '.join(f"{c['label']}: `{c['lhs']} = {c['rhs']}` (exact residual 0)" for c in bycert[uid])
 if not calculations:calculations='No stored numerical equality; the textual, qualitative-proof or background check is described above and in the event ledger.'
 rechecked=max((x['date_utc'] for x in byread[uid]),default='not applicable: no correction row')
 lines.append(f"- {uid} | {r['section']} | Compared: {one_line(r['review'])} | Current corrections: {corrections_text}; logical rows {numbers}. | Computations: {one_line(calculations)} | {audit.WHO} | Ordered reading {r['time']}; latest correction rereading {rechecked}.")
(root/'CHECK_RECORD.md').write_text('\n'.join(lines)+'\n')

build=json.loads((root/'review/PDF_BUILD.json').read_text());geom=json.loads((root/'review/PDF_GEOMETRY.json').read_text())
visual=read_table(root/'review/PDF_VISUAL_REVIEW.tsv');assert all(r['status']=='visually inspected; pass' for r in visual)
pdf=['# PDF build and visual check','', '**Status: passed.** The delivered reader has 185 PDF pages: an unnumbered title page and printed pages 1–184. PDF page references below are one-based physical page numbers. The original A4 layout, 24 mm text margins, main fonts and unit interfaces remain.', '',
'## Rebuild and stable references','',
'All 821 bilingual blocks and all 13 work-section headings were regenerated from the corrected JSONL. Every unchanged unit has exactly its original TeX block. Every Chinese TeX block, the title-page credit text and the closing source/rights notice match the supplied source. The six separately recorded typography changes concern the preamble.', '',
f"The final build required {len(build['passes'])} passes in the final sequence. The auxiliary, contents and outline files were identical on the last two passes. Final PDF SHA-256: `{build['final_pdf_sha256']}`.",'',
'| Final build check | Result |','| --- | --- |',
f"| Overfull horizontal or vertical boxes | {build['passes'][-1]['overfull_boxes']} |",
f"| Maximum overfull extent | {build['passes'][-1]['maximum_overfull_pt']} pt |",
'| Boxes over 2 pt | 0 |','| Pages with a box over 10 pt | None; no additional overflow-page render was required |',
'| Missing-character messages | 0 |','| Unsettled-reference warnings | 0 |','| Visible margin identifiers | 821 |','| Text spans outside the paper | 0 |','',
'The delivered sanitized build log preserves the diagnostics with host paths removed. PDF_BUILD.json records the hashes of the exact TeX and JSONL inputs and the stable auxiliary files. PDF_UNIT_PAGES.tsv maps every unit to its PDF page and printed folio. Every entry was matched against the actual tiny margin identifier on the final PDF page; cross-references inside translator notes were excluded from that identifier count.', '',
'## Repairs verified','',
'- Replaced the unavailable SimSun-ExtB fallback with the bundled renamed subset; included its required space glyph.',
'- Mapped the Unicode minus, radical and approximation symbols to standard TeX glyphs after the first full build exposed their absence from the installed Latin font.',
'- Reduced the margin-label box to 15 mm so the identifiers lie fully inside the paper.',
'- Attached the identifier and PDF anchor to the first text line, repairing an identifier that had been stranded on the preceding page.',
'- Kept the Chinese and English postface heading together with its text on PDF page 184.', '',
'These repairs change no Chinese or English wording. Each has its typesetting row and a completed second reading. The final postface repair changed only two inspection images; both were inspected again. The other 32 inspection images, including the rare-character contact sheet, were regenerated and had identical image hashes.', '',
'## Visual inspection coverage','',
'Thirty-three complete pages were rendered and inspected individually, covering the title, contents, every work-section/juan start, rate listings, long computations, layered notes and the closing pages. All 18 occurrences of the four rare fallback characters were also inspected in enlarged crops. The actual inspected PNG files and their hashes are included.', '',
'| PDF page | Printed page | Inspection reason | Result |','| ---: | --- | --- | --- |']
for r in visual:pdf.append('| '+' | '.join([r['pdf_page'],r['printed_page'],r['reason'],r['status']])+' |')
pdf += ['', 'The page-specific observations and times are in review/PDF_VISUAL_REVIEW.tsv. The final pages are legible, with no observed overlapping text, cropped identifiers or missing glyphs. The source’s intentional □ placeholders remain visible; they are received transcription symbols, not font failures.', '',
'## Rare-character coverage','', '| Character | Unicode | Printed occurrences | PDF pages |','| --- | --- | ---: | --- |']
for char,pages in geom['rare_character_pages'].items():pdf.append(f"| {char} | U+{ord(char):X} | {len(pages)} | {', '.join(map(str,sorted(set(pages))))} |")
pdf += ['', 'The final validation also compares every occurrence count in the PDF with the Chinese and English input, and checks the bundled fallback cmap. The subset contains exactly the four required characters plus space. Glyph provenance and the source-font checksum are in edition/fonts/FONT_PROVENANCE.md.', '',
'## Build environment','',
build['engine_banner'], '',
'LaTeX kernel 2024-11-01, L3 layer 2025-01-18, and compatible xeCJK 3.9.1/ctexhook source from the cited release tag were used. The restored environment’s missing format and Chinese package were repaired for the build. The remaining package warning reports an unknown package name because the Git source retains an unexpanded `$Id$` metadata keyword; it is not a glyph, layout or reference warning. The exact tagged source and checksum are recorded in edition/SOURCES.md. A normal packaged, internally consistent XeLaTeX installation supplies these dependencies directly.', '',
'The main font families are Noto Serif and Noto Serif CJK SC. The bundled fallback replaces only the unavailable rare-character fallback; the original font sizes and text margins are preserved. The corrected translation and notes reflow to the 185-page result.', '']
(root/'PDF_CHECK.md').write_text('\n'.join(pdf))

readme=f'''# Reviewed bilingual edition: Sea Mirror of Circle Measurements

**Complete second pass: 821 of 821 units.** The English has been read against the received Chinese, every correction has been reread, all 170 numerical questions have computational certificates, the terminology has been compared with all three supplied companion works, and the rebuilt PDF has passed the recorded build and visual checks. The work was performed in one stream by {audit.WHO}.

## Results

| Item | Final count or result |
| --- | ---: |
| Ordered unit records | 821 |
| English units changed / unchanged | 653 / 168 |
| Logical correction rows | 3,306 |
| Completed correction second readings | 3,306 |
| High / medium / low confidence | 3,292 / 14 / 0 |
| Exact computational certificates | 3,834 |
| Units with exact certificates | 720 |
| Check events | {counts['check_events']:,} |
| Curated glossary headwords | 214 |
| Named-figure families / compound rules | 15 / 12 |
| Companion units searched | 1,961 |
| Term/work coverage records | 687 |
| Context-checked cross-work differences | 97 |
| PDF pages | 185 |
| Full pages visually inspected | 33 |
| Rare-character occurrences inspected | 18 |
| Final overfull boxes / missing glyph reports | 0 / 0 |

All Chinese and metadata fields, unit order, original title credits and the source/rights notice are unchanged. Every English replacement replays exactly from the supplied edition through CORRECTIONS.tsv. The six global typography rows are separately scoped and do not modify the indexed units’ English fields. Fourteen rows retain medium confidence, with the specific reasoning visible in the second-reading record.

The 3,306 rows count editorial operations, not independent errors. They include 2,225 term, 810 meaning, 98 received-text-note, 74 addition, 68 layer, 29 typesetting and 2 number-class rows. Mathematical changes are indexed individually at the top of CHECK_RECORD.md. Received numerical or textual discrepancies remain in the source wording and are explained in marked translator notes. A successful stored equality can verify a counterexample; it does not imply that every received rule is correct.

## Files

| File or directory | Purpose |
| --- | --- |
| edition/units.jsonl | Corrected machine-readable bilingual edition; unchanged Chinese and metadata. |
| edition/ceyuan-haijing.tex | Regenerated reader source, retaining the original unit interfaces and layout. |
| edition/ceyuan-haijing.pdf | Verified 185-page reader. |
| edition/SOURCES.md | Original source list with audit, lexical-reference and build provenance appended. |
| edition/fonts/ | Necessary renamed fallback subset, required license and provenance. |
| CORRECTIONS.tsv | Complete old/new change ledger, Chinese evidence, reasons, kinds, layers and final confidence. Logical row numbers are one-based after the header. Empty new values denote deletion. |
| CHECK_RECORD.md | Totals, mathematical-change index and one ordered record per unit, including computations and their results. |
| CHECK_EVENTS.tsv | Statement-level check events, distinguishing calculations, proof checks, refutations and background reading. |
| TERMS.md / TERMS_CROSSWORK.tsv | Chosen terminology and 97 sourced comparison decisions. |
| PDF_CHECK.md | Stable build, overflow counts, visual observations, repairs and page/glyph coverage. |
| OPEN_DECISIONS.md | Resolved editorial and production cases and their reasons. |
| MANIFEST_CHECK.tsv | Verification of all 36 files in the supplied input manifest. |
| progress.log | Original UTC start, ordered completion lines, amendments, rereadings and production progress. |
| review/ | Geometry definitions, exact certificates, first-reading history, second-reading digests, amendment journal, recurring searches, comparison coverage, checkpoint history, validation, sanitized build log and PDF inspection evidence. |
| scripts/ | Rebuild, validation, inspection, reporting and historical audit scripts. |
| DELIVERABLE_MANIFEST.tsv | Byte count and SHA-256 for every other delivered file. |

The first-reading snapshots in review/unit_reviews.jsonl preserve the historical state; their old pending statuses are not the final review result. CORRECTIONS.tsv and review/correction_reread.tsv are authoritative for completed rereadings. The original attribution lines remain verbatim; this audit’s authorship is recorded separately here and in the event ledger.

## Rebuild the reader

From the extracted deliverable directory, with Python 3 and a complete, internally consistent XeLaTeX installation:

```bash
python scripts/build_reader.py
python scripts/build_pdf.py
```

The main system font families must be **Noto Serif** and **Noto Serif CJK SC**. The required rare-character fallback is bundled and does not need separate installation. Required TeX packages are article, geometry, fontspec, xeCJK and its ctexhook dependency, needspace, newunicodechar, xcolor and hyperref. The original title and source pages in the delivered TeX provide the preserved book furniture; all bilingual unit blocks and section headings are rebuilt from JSONL.

The PDF builder runs until auxiliary references are stable, rejects missing glyphs or overfull boxes above 2 pt, and copies the resulting PDF into edition/. Raw build files go into build/; the delivered log is sanitized. Pagination can depend on installed font and TeX versions, so a changed rendering needs renewed visual inspection.

For structural and computational verification, supply the original attachment extracted separately:

```bash
python scripts/final_validate.py --source EXTRACTED_ORIGINAL_ATTACHMENT
```

This requires SymPy, fontTools and PyMuPDF. Image preparation additionally uses Pillow:

```bash
python scripts/prepare_pdf_review.py --aux build/ceyuan-haijing.aux
```

The image script does not invent visual verdicts. It preserves an earlier verdict only for an identical image hash and otherwise marks the page pending. scripts/record_pdf_review.py records inspections actually performed. Historical term_sweep.py and named_terms.py document already-applied editorial operations and should not be reapplied to the final text.

## Provenance and scope

The source of record is the supplied Siku/Wikisource transcription at its recorded revisions. No alternative edition fills missing text or arrays. Hucker’s dictionary supports the two postface official titles; all external source addresses, pages used and checksums are in the provenance records. The three companion translations are used for terminology.

The archive excludes unchanged attachments, external source books/scans, external package source, previous checkpoint ZIPs and private build files. It includes the changed edition, its necessary asset and the complete audit documentation. The final validation report records the individual gates and exact PDF checksum; the package script verifies file hashes, ZIP integrity and the 500 MB size limit.
'''
(root/'README.md').write_text(readme)
print('Wrote complete CHECK_RECORD.md, PDF_CHECK.md and README.md.')
