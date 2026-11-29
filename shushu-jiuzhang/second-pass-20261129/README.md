# Mathematical Treatise in Nine Sections — second-pass edition and audit

## Status

Updated 2026-11-29T13:56:03Z. The requested review and verification are complete.

- First sequential reading: 1106/1106 units.
- Second reading: 6663/6663 correction rows.
- Terminology comparison: complete.
- PDF verification: passed.

There are **6663 correction-history rows** and **7635 statement/check events**. **123 units** have final English identical to the supplied edition. Counts by kind and layer, all numerical/mathematical corrections, and the 1,106 unit records are in CHECK_RECORD.md. A historical row may have been amended or withdrawn: read its confidence column and second-reading record before treating it as a surviving correction.

## Contents

- `edition/units.jsonl`: corrected complete bilingual edition; Chinese and all non-English fields are preserved.
- `edition/shushu-jiuzhang.tex`: rebuilt matching XeLaTeX source; unchanged unit blocks retain the original rendering.
- `edition/SOURCES.md`: source revisions and unchanged original credits/rights notices, with appended review provenance.
- `edition/shushu-jiuzhang.pdf`: rebuilt reader; see the phase status above and PDF_CHECK.md for verification.
- `CORRECTIONS.tsv`: every change with layer, kind, reason, Chinese/computational evidence and explicit second-reading confidence.
- `CHECK_RECORD.md`: complete per-unit audit, totals and mathematical changes.
- `CHECK_EVENTS.tsv`: statement-level events, distinguishing proofs, computations, rechecks, background reading and refutations.
- `TERMS.md`: reconciled terminology, including methods, operations, measures, offices, works and all problem headings.
- `TERMS_CROSSWORK.tsv`: differences from the supplied companion translations, with lexical evidence and reasons.
- `RECURRENCE_CHECK.md`: searches for error patterns occurring in more than one place, with results.
- `PDF_CHECK.md`: actual builds, overflow counts, font coverage and rendered-page inspection.
- `OPEN_DECISIONS.md`: editorial judgments, uncertainties, refinements and their rationale.
- `progress.log`: actual UTC start, sequential unit completions and later work events.
- `records/`: integrity checks, calculations, review and second-reading history, term-coverage index, source metadata, checkpoint receipts and final validation.
- `scripts/`: audit, calculation, build and packaging utilities. Scripts that applied historical corrections are preserved as records; do not rerun them on the completed edition. No parallel reviewer or external translation model is invoked.

## Build and verification

From `edition`, run `xelatex -interaction=nonstopmode -halt-on-error shushu-jiuzhang.tex` repeatedly until references settle. Install Noto Serif, Noto Serif CJK SC and Noto Sans Math, and a complete XeLaTeX distribution with geometry, fontspec, xeCJK, newunicodechar, xcolor and hyperref. The rare-Han fallback font is bundled under `edition/fonts` with its license and provenance; no separate SimSun installation is required. The exact build status is recorded in PDF_CHECK.md. The supplied layout macro names and all unchanged unit renderings are retained; the documented font and margin-label fixes affect only the preamble.

The audit scripts that compare against the attachment expect its original files in the separate `work` input tree. Source snapshots and unchanged companion translations are not redistributed. The edition itself is complete and builds from its delivered sources once the specified fonts and XeLaTeX packages are available.

The final arithmetic replay reproduces all 5,582 recorded expression results in 791 unit groups. This checks the reproducibility of the arithmetic under its stated inputs; it does not overturn later amendments to an interpretation or a historical claim. Those later refinements remain controlling. The record is `records/CALCULATION_REPLAY.json`.

Terminology coverage comprises 898 glossary entries compared against each of three companion works (2,694 comparisons), including 475 explicit lexical decisions and 297 cross-work difference rows. The final PDF has 286 pages; 64 distinct pages and the rare-character proof were personally inspected. Build and whole-document checks found zero overfull boxes and zero missing-character warnings. Ten underfull spacing diagnostics were visually checked and retained as readable justification.

## Integrity and interpretation

All 48 attached manifest files passed byte-count and SHA-256 verification before reading. Chinese characters, identifiers, sections and other non-English JSON fields remain unchanged. Original title-page credits and rights notices are retained. The audit corrects the English and notes received-text discrepancies; it does not silently emend the Chinese. Conjectures are labeled, and conditional independent calculations are distinguished from claims about the historical author's intended method.

The other three works are used for terminology only. Differences of period, local conversion, grammatical construction or technical sense are recorded rather than forced into false uniformity. Check-event outcomes are claims about the specific statement checked, not blanket endorsements of all commentary.

The archive includes changed deliverables and new audit documentation. It excludes unchanged attachments, outside source copies, earlier checkpoint archives, build caches, absolute local paths and email addresses. OUTPUT_MANIFEST.tsv records the byte count and SHA-256 of every included file except the manifest itself.
