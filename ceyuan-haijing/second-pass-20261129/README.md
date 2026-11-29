# Reviewed bilingual edition: Sea Mirror of Circle Measurements

**Complete second pass: 821 of 821 units.** The English has been read against the received Chinese, every correction has been reread, all 170 numerical questions have computational certificates, the terminology has been compared with all three supplied companion works, and the rebuilt PDF has passed the recorded build and visual checks. The work was performed in one stream by GPT-6 Astra, ChatGPT Pro mode, this run.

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
| Check events | 6,157 |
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
