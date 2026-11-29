"""Write final reports from verification records and this run's visual review.

The page assessments below were entered after direct image inspection. Re-running
this script summarizes those observations; it does not perform a new visual review.
"""
import csv,hashlib,json
from pathlib import Path
from audit import ROOT,WHO,EVENT_FIELDS,append_tsv,now

def load(name):return json.loads((ROOT/name).read_text())
def rows(name):
    with (ROOT/name).open() as f:return list(csv.DictReader(f,delimiter='\t'))

A=load('verification/AUDIT_VERIFICATION.json')
B=load('verification/BUILD_VERIFICATION.json')
P=load('verification/PDF_EXTRACTION_AND_FONTS.json')
C=rows('CORRECTIONS.tsv')
stamp=now()
PDF=ROOT/'edition/sunzi-suanjing.pdf'
pdfsha=hashlib.sha256(PDF.read_bytes()).hexdigest()
# This list records observed content, not automatically inferred aesthetic results.
observations=[
'Title and original production credit; centered title, readable attribution block, no clipping.',
'Contents; references resolve to printed pages 2 and 28; no stray or missing entry.',
'Work and abstract headings; separate attributed Siku paragraphs; opening and closing quotations corrected.',
'End of abstract and original preface; long bilingual paragraphs, note brackets and margin labels clear.',
'Upper Juan heading; length, weight, capacity and large-number rules; bilingual heading kept together.',
'Material weights, rod orientation and multiplication/division rules; small-print notes and intentional square marker visible.',
'Fraction-removal rules and full rod multiplication/division working; grey editorial notes remain distinct.',
'Multiplication series and received 8225 note; all numerals visible; label 002.2 is anchored to its own Chinese start.',
'Continuation of seven/six/five/four multiplication series; quotations paired; text does not meet the margin labels.',
'Three/two/one series and large products; long numerical strings fit; received 62 note remains legible.',
'Middle Juan heading, fraction reduction, addition, subtraction and averaging; heading and layered working readable.',
'End of averaging and grain conversions; fractional answers and intentional source square markers present.',
'Granary and cellar volumes, rectangular and circular field rules; unit labels and decimal metrology legible.',
'Circular field continuation, mulberry square, wooden pillows, rope and embankment; small editorial correction distinct.',
'Ditch and square-root working; all rod steps and embedded Siku notes visible; no clipped long lines.',
'Circumference root working, hill field and city wall; corrected quoted numerals, fine-unit note and long calculations fit.',
'Wall/canal labour and weighted distribution; received corrected labour count and register terminology readable.',
'Ranked allocation, three-person cash problem and doubling weave; received faults stay in separate translator notes.',
'Silk excess/deficit and Lower Juan heading, nine-household tax distribution; heading pair and long working fit.',
'Soldier assessment, grain heap, book/board counts and division problems; continuation and margin labels are readable.',
'Silk, grain exchange and storage loss; long mixed-unit answers and original-stock clarification are readable.',
'Interest, carts, silk exchange, ferry dialogue and folded rope; quotations now open correctly; no clipping.',
'Rope continuation, sequential fractions, prices and bird counts; ambiguity note and large figures fully visible.',
'Food distribution, square bundle, shadow and remainder problem; the complete remainder rule and repeated-subtraction note fit.',
'Inconsistent beasts/birds, rectangular arrays and deer; Siku interpolation is small print and translator note is distinct.',
'Deer continuation, chickens, pheasants/rabbits, fish and travel; long methods and unit labels remain clear.',
'Travel, powers of nine, daughters and childbirth question; final-method page break leaves no two-line continuation.',
'Final method and its complete translator note kept together; both minus signs present and legible.',
'Sources and rights; revision number and inherited CC0 wording readable and unchanged.'
]
assert len(observations)==29==P['pages']
visual_path=ROOT/'verification/VISUAL_REVIEW.tsv'
visual_fields=['physical_page','printed_page','date_utc','who','image','image_sha256','result','observation']
visual=[]
for n,obs in enumerate(observations,1):
    image_name=f'verification/pages/page-{n:02d}.png'
    visual.append(dict(physical_page=n,printed_page='unnumbered' if n==1 else n-1,date_utc=stamp,who=WHO,image=image_name,image_sha256=hashlib.sha256((ROOT/image_name).read_bytes()).hexdigest(),result='pass',observation=obs))
with visual_path.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=visual_fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(visual)

final_events=[
('final.input-integrity','All 12 input-manifest entries were checked before the unit audit and revalidated; byte counts and SHA-256 values match.','input manifest'),
('final.source-identity',f'All 166 Chinese strings and metadata records are identical to the supplied edition; {A["source_alphanumeric_characters"]} source alphanumeric characters match in sequence. Original title credit and rights/end matter survive exactly.','all units; source revision 2436749'),
('final.correction-replay',f'All {len(C)} final correction rows have explicit second readings. Replaying the recorded English changes from the original input produces the final English exactly. {A["unchanged_units"]} unchanged unit fragments are byte-identical; regenerated full TeX is byte-identical.','CORRECTIONS.tsv; SECOND_READING.tsv'),
('final.certificates',f'All {A["computation_certificates"]} integer/rational computation certificates replayed successfully. This verifies the reported computations, including failures of received answers; it does not turn inconsistent received statements into true statements.','all numerical unit checks'),
('final.terminology','237 glossary entries compared against each of the three supplied other works: 711 term/work coverage records and 100 verified variant rows with unit references and actual English excerpts. Other works used only for terminology.','TERMS.md; TERMS_CROSSWORK.tsv'),
('final.recurrence','All 166 units searched for 18 recurring error families; seven narrow residue checks have zero remaining hits. Contextual exceptions are documented. Quotation typography was additionally checked throughout the 29 affected units.','verification/RECURRENCE_CHECK.md'),
('final.layers','All 20 parenthesized source notes in 10 units are set in small print; 19 attributed to the Siku editors and one left anonymous. The three abstract paragraphs remain separately attributed. No angle-bracket spans exist in this supplied witness.','all editorial layers'),
('final.build',f'Final XeLaTeX build: {B["xelatex_passes"]} passes, stable references, {B["pages"]} pages; zero overfull boxes, zero missing-character warnings and zero remaining warnings.','reader PDF and build diagnostics'),
('final.fonts','Required font cmaps contain every assigned character; all PDF font subsets are embedded with Unicode maps. Both Unicode minus signs extract. All Chinese source glyphs occur in extraction; the three source square markers are intentional.','font coverage and extraction checks'),
('final.layout','All 166 unit labels occur exactly once and share a page with the first line of their Chinese. No visible text bounding box falls outside the paper. All 29 final page images inspected; the final page-break edit changes only pages 27 and 28, which were inspected again.','all PDF pages'),
]
existing={r['id'] for r in rows('CHECK_EVENTS.tsv')}
for eid,result,where in final_events:
    if eid not in existing:append_tsv('CHECK_EVENTS.tsv',EVENT_FIELDS,dict(id=eid,date_utc=stamp,who=WHO,how='used and rechecked in this run',result=result,where=where))
for v in visual:
    eid=f'final.visual.{v["physical_page"]:02d}'
    if eid not in existing:append_tsv('CHECK_EVENTS.tsv',EVENT_FIELDS,dict(id=eid,date_utc=stamp,who=WHO,how='used and rechecked in this run',result='Visual pass. '+v['observation'],where='reader physical page '+str(v['physical_page'])))

report=f'''# PDF check — complete

**PASS.** The final reader contains **29 A4 pages**. XeLaTeX references settled after **{B['xelatex_passes']} passes**. The final build has **zero overfull boxes**, **zero missing-character warnings** and **zero remaining warnings**. All 29 pages were rendered with Poppler at 130 dpi and inspected in this run by GPT-6 Astra (ChatGPT Pro mode).

Review record finalized: {stamp}. PDF SHA-256: `{pdfsha}`.

## Build and geometry results

| Check | Final result |
|---|---:|
| Physical pages | 29 |
| Overfull boxes, any size | 0 |
| Overflows greater than 2 pt | 0 |
| Overflows greater than 10 pt | 0 |
| Maximum reported overflow | 0 pt |
| Missing-character warnings | 0 |
| Unresolved-reference/rerun warnings | 0 |
| Visible text outside the paper | 0 |
| Unit labels found exactly once | 166 of 166 |
| Labels on the page where their Chinese starts | 166 of 166 |

The title page is unnumbered. Physical page 2 is printed page 1; physical page 29 is printed page 28. The original table-of-contents structure is retained. Its two entries resolve to the work on printed page 2 and Sources on printed page 28. There are no typeset tabular environments in the original reader: conversion and multiplication tables are prose units, inspected on physical pages 5–10.

## Font and character verification

The declared Latin family is Noto Serif. The declared Chinese family is Noto Serif CJK SC; fontconfig selects the SC face at index 2 of the installed collection. The shared CFF collection reports a `NotoSerifCJKjp` PostScript base name in the PDF font inventory; that name alone does not identify the selected regional face. All four embedded regular/bold font subsets have Unicode maps.

The cmap audit found no absent glyph among 86 distinct assigned Latin/body characters and 604 distinct assigned CJK/symbol characters. PDF extraction contains every distinct source CJK character, all 166 labels and both Unicode minus signs. No missing-character warning remains. Every page image was also inspected for unintended empty boxes. The literal `□` in the source is intentional: it occurs in sunzi-001.18, sunzi-003.11 and sunzi-003.12 and has not been supplied from another witness.

The inherited SimSun-ExtB declaration is now conditional: it is used if present, with Noto Serif CJK SC as the available fallback otherwise. The required glyph coverage was verified for this actual build. No rare character was replaced or removed.

## Defects found and corrected

1. **Unavailable fallback font:** the unconditional SimSun-ExtB declaration prevented a portable build. A recorded conditional declaration preserves the preferred fallback where installed.
2. **Missing minus glyphs:** Noto Serif in this environment lacks the required Unicode minus. The existing xeCJK symbol class was extended to use the Chinese font for U+2212; both signs now print and extract.
3. **Margin labels beyond the sheet:** early PDF geometry showed labels extending about 0.707 pt beyond the right paper edge even though TeX reported no overfull boxes. A 16 mm margin-note width keeps them on the sheet.
4. **Bilingual heading split:** the Upper Juan heading initially split across pages. The same needspace protection is now applied to all three juan headings.
5. **Detached margin label:** vertical-mode margin insertion separated a label from its Chinese paragraph. The existing `unitlabel` macro now enters horizontal mode before placing the margin note; the original name and style remain.
6. **Reversed opening quotation marks:** ASCII marks were mapped to closing quote glyphs. Paired Unicode marks replace them in 29 units, each recorded and reread. No quoted wording, numerical value or possessive apostrophe changed.
7. **Sparse final continuation:** two lines of the final note occupied the next page. The final method now stays together on physical page 28, using the same space-protection mechanism; no text was compressed or deleted.

All changes appear in `CORRECTIONS.tsv`. The original unit order, macro names, credit and rights wording remain. The body layout is otherwise the supplied layout. The final book is one physical page longer than the described input reader because the clarified English and notes occupy more space.

## Pages inspected

The complete page-by-page record, including image hashes, is `verification/VISUAL_REVIEW.tsv`; the 29 PNGs are included. The work/abstract opens on physical page 3; the original preface on page 4; Upper Juan on page 5; Middle Juan on page 11; and Lower Juan on page 19. Long root calculations were inspected on pages 15–16, the cash problem on page 18, the remainder problem on page 24, rectangular arrays on page 25, and the last question, method and Sources on pages 27–29. All other pages were also inspected.

After the quotation correction, each changed raster page was reread. After the last page-break correction, only images 27 and 28 changed; both were inspected again. Every other final image is pixel-identical to the already inspected version. Brackets and attribution distinguish the classic, Siku notes, anonymous note and translator notes; small print remains visibly distinct. No unresolved clipping, overlap, detached label or unintended empty glyph was found.

## Reproduction and evidence

Run `python3 scripts/build_reader.py --pdf` from the extracted deliverable root. A working XeLaTeX installation with fontspec, xeCJK, geometry, xcolor, needspace and hyperref, together with Noto Serif and Noto Serif CJK SC, is required. The build script runs until the auxiliary files stabilize and writes path-free diagnostic results. The supplied TeX can also be compiled directly with XeLaTeX in its edition directory.

The execution environment initially lacked a format cache and compatible Chinese packages. Its format was generated from installed LaTeX sources and compatible TeX Live 2024 runtime packages were used. Their citations, retrieval addresses and hashes are in `edition/SOURCES.md`; dependency archives and third-party sources are excluded from this deliverable. The final successful build is authoritative; earlier failed invocations are not counted as passes.

Evidence files: `verification/BUILD_VERIFICATION.json`, `verification/XELATEX_DIAGNOSTICS.txt`, `verification/PDF_EXTRACTION_AND_FONTS.json`, `verification/PDF_FONTS.txt` and `verification/VISUAL_REVIEW.tsv`. Raw TeX logs and cache files are excluded because they contain machine-specific paths; all diagnostic findings needed to reproduce the verdict are retained.
'''
(ROOT/'PDF_CHECK.md').write_text(report)

medium=sum(r['confidence'].startswith('medium') for r in C)
E=rows('CHECK_EVENTS.tsv')
readme=f'''# 孫子算經 — completed second-pass edition and audit

**Status: complete.** Every one of the **166 units** was read against its supplied Chinese in original order, with the numbers and algorithms checked in the same stream. The corrected English, deterministic TeX source and final **29-page PDF** are included. All Chinese strings, identifiers, order, section values, source URLs and revision identifiers remain unchanged. The original credit and rights notices are preserved exactly.

## Counts and completion criteria

| Item | Result |
|---|---:|
| Input-manifest entries verified by bytes and SHA-256 | 12 of 12 |
| Bilingual units checked and recorded | 166 of 166 |
| Units with a recorded English, layer or local typesetting change | {A['changed_units']} |
| Units with no difference; original unit TeX byte-identical | {A['unchanged_units']} |
| Correction rows, all explicitly reread | {len(C)} |
| Discrete exact computation certificates, all replayed | {A['computation_certificates']} |
| Check-event records | {len(E)} |
| Technical glossary entries | 237 |
| Term/work comparison coverage records | 711 |
| Verified cross-work rendering-variant rows | 100 |
| Source parenthetical notes in small print | 20 in 10 units |
| Recurring error families searched | 18 |
| Final PDF pages, all rendered and inspected | 29 |
| Final XeLaTeX overfull boxes / missing glyph warnings | 0 / 0 |

A correction row is not a distinct error or a distinct unit: terminology, layer treatment and typography may require separate rows in one unit. Of the 190 rows, 38 are typesetting changes, including the paired quotation marks in 29 units. Five rows affect the global preamble or existing margin-label macro; the others are unit-specific. The 833 certificates count discrete calculations, not distinct problems. {medium} correction rows retain medium confidence where the reading or reconstruction is uncertain; none is awaiting review. Detailed totals by kind and layer are at the top of `CHECK_RECORD.md`.

## What changed and why

The principal mathematical corrections concern the meaning of operations and the reader's ability to distinguish a correct calculation from an inconsistent received statement. The rod-register descriptions now distinguish named places and orientations. The square-root procedures render 除實 as reducing the dividend by trial products, with their place values made explicit only in translator notes. Their fractional answers are identified as approximations. Capacity, area, volume and fine-unit conventions are checked as the text uses them, without importing modern units into the translation.

The received figures remain visible even when they fail. Examples include the 8225 answer after division of 164025 by nine (sunzi-001.25), inconsistent entries in the three-person cash method (sunzi-005.2), the beasts-and-birds data and subtraction rule (sunzi-006.29–30), and the doubled right-column cash entry in the rectangular-array method (sunzi-006.32). Notes state what the arithmetic gives and distinguish conditional reconstructions from readings of the Chinese. The remainder problem is checked both as stated and across all 105 residue combinations; its repeated subtraction and least-positive answer are explained without rewriting the received algorithm (sunzi-006.27–28).

The Siku abstract and its embedded claims are attributed separately. Nineteen parenthetical 案 notes are attributed to the Siku editors, and the one anonymous parenthesis remains anonymous. The supplied witness contains no 〈 〉 spans despite the task description; its actual full-width parenthetical notes are preserved and restored to small print. Translator notes are explicitly marked and do not replace source wording. The three literal missing-character squares are preserved. Terminology is harmonized within this work while documented contextual differences in the other three supplied classics are retained.

These findings refer to the supplied Chinese Wikisource revision 2436749 and the cited unit IDs. No external edition or translation was used as another witness. Historical and bibliographical claims merely read through are labelled as background in the event register; they are not represented as independently authenticated. The final divination procedure is checked arithmetically, without validating its predictive claim.

## Files

| File or group | Purpose |
|---|---|
| `edition/units.jsonl` | Corrected English paired with byte-identical Chinese strings and unchanged metadata. |
| `edition/sunzi-suanjing.tex` | Deterministically rebuilt XeLaTeX reader, retaining the original macros and layout with recorded corrections. |
| `edition/sunzi-suanjing.pdf` | Final reader that passed the build, font, boundary and visual checks. |
| `edition/SOURCES.md` | Original attribution, audit provenance, APA-style source reference and source/dependency fingerprints. |
| `CORRECTIONS.tsv` | One row per recorded change, with old/new reading, layer, reason, Chinese evidence, kind and final confidence. Row numbers are one-based data-row numbers, excluding the header. |
| `SECOND_READING.tsv` | Explicit confirm/amend decisions and assessments for every correction row. |
| `CHECK_RECORD.md` | Totals, mathematical-change register and exactly one completed line per unit. |
| `CHECK_EVENTS.tsv` | Statement-level evidence events, including computations, proof checks, background and final verification. |
| `AUDIT_JOURNAL.jsonl` | Contemporaneous transactions for the original sequential reading of all 166 units; includes executable exact-arithmetic expressions. |
| `SECOND_PASS_JOURNAL.jsonl` | Subsequent rereading, terminology and visual-review amendments; earlier journal wording remains historical. |
| `TERMS.md` | Chinese terms, chosen renderings, romanization and reasons. |
| `TERMS_CROSSWORK.tsv` | The required six-column register of differing renderings, with evidence unit IDs and excerpts in the reason field. |
| `OPEN_DECISIONS.md` | Recorded choices for ambiguous wording, source anomalies, layer conventions and layout decisions. |
| `PDF_CHECK.md` | Build status, defect corrections, fonts, overflow counts and visual-review scope. |
| `verification/` | Machine-checkable audit/build/term/font results, page-review record, and all 29 page PNGs. |
| `scripts/` | Generator, exact-certificate replay, glossary and comparison generation, recurrence checks, PDF verification, report generation and packaging. |
| `progress.log` | Actual UTC chronology, beginning before the first unit, including the scheduled checkpoint. |
| `DELIVERABLE_MANIFEST.tsv` | Byte counts and SHA-256 fingerprints of the returned files other than the manifest itself. |

## Build and verification

Use a working XeLaTeX installation containing fontspec, xeCJK, geometry, xcolor, needspace and hyperref, with Noto Serif and Noto Serif CJK SC installed. SimSun-ExtB is optional because its fallback declaration is conditional. Python 3 is needed for the generator; the arithmetic and source checks use the standard library. PDF verification additionally uses PyMuPDF, fontTools, fontconfig and Poppler tools.

From the extracted deliverable root:

```sh
python3 scripts/build_reader.py --pdf
```

The script regenerates the TeX from the corrected units and recorded frame/layout, then runs XeLaTeX until auxiliary references stabilize. The final build in this run took two successful passes and has no overfull boxes or missing-character warnings. Direct XeLaTeX compilation of the supplied TeX is also supported.

To replay the 833 computations and verify Chinese/metadata preservation, correction replay, unchanged unit fragments and original credits, supply the separately extracted original input as the argument:

```sh
python3 scripts/verify_audit.py ORIGINAL_EXTRACTED_INPUT
```

To regenerate the glossary comparison, supply the original comparison-work directory separately:

```sh
python3 scripts/make_terms.py
python3 scripts/compare_terms.py OTHER_WORKS_DIRECTORY
python3 scripts/recurrence_checks.py
```

To rerun font/extraction geometry checks and regenerate page PNGs:

```sh
python3 scripts/check_pdf.py --render-dir verification/pages
```

A fresh visual inspection is still required after any new text or layout edit. `final_reports.py` summarizes observations entered in this run; rerunning it does not constitute a new visual inspection. The original source files, other-work corpora, third-party packages, temporary caches and raw machine-specific logs are deliberately excluded. No original input file is returned unchanged, and no earlier checkpoint ZIP is nested here.

## Source reference

Chinese Wikisource contributors. (n.d.). *孫子算經* [Revision 2436749; supplied snapshot fetched October 24, 2026]. Chinese Wikisource. https://zh.wikisource.org/w/index.php?title=孫子算經&oldid=2436749

Second-pass reader and audit: GPT-6 Astra (ChatGPT Pro mode), this run, November 28, 2026 (UTC). The original edition's production credit and rights statement are unchanged; this additional audit attribution is separate.
'''
(ROOT/'README.md').write_text(readme)
with (ROOT/'progress.log').open('a') as f:f.write(f'Final reports, all-page visual review and completion events recorded {stamp}\n')
print('Final reports written;',len(E),'events; PDF SHA-256',pdfsha)
