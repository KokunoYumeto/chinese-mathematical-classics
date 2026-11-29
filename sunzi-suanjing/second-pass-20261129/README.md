# 孫子算經 — completed second-pass edition and audit

**Status: complete.** Every one of the **166 units** was read against its supplied Chinese in original order, with the numbers and algorithms checked in the same stream. The corrected English, deterministic TeX source and final **29-page PDF** are included. All Chinese strings, identifiers, order, section values, source URLs and revision identifiers remain unchanged. The original credit and rights notices are preserved exactly.

## Counts and completion criteria

| Item | Result |
|---|---:|
| Input-manifest entries verified by bytes and SHA-256 | 12 of 12 |
| Bilingual units checked and recorded | 166 of 166 |
| Units with a recorded English, layer or local typesetting change | 91 |
| Units with no difference; original unit TeX byte-identical | 75 |
| Correction rows, all explicitly reread | 190 |
| Discrete exact computation certificates, all replayed | 833 |
| Check-event records | 1176 |
| Technical glossary entries | 237 |
| Term/work comparison coverage records | 711 |
| Verified cross-work rendering-variant rows | 100 |
| Source parenthetical notes in small print | 20 in 10 units |
| Recurring error families searched | 18 |
| Final PDF pages, all rendered and inspected | 29 |
| Final XeLaTeX overfull boxes / missing glyph warnings | 0 / 0 |

A correction row is not a distinct error or a distinct unit: terminology, layer treatment and typography may require separate rows in one unit. Of the 190 rows, 38 are typesetting changes, including the paired quotation marks in 29 units. Five rows affect the global preamble or existing margin-label macro; the others are unit-specific. The 833 certificates count discrete calculations, not distinct problems. 7 correction rows retain medium confidence where the reading or reconstruction is uncertain; none is awaiting review. Detailed totals by kind and layer are at the top of `CHECK_RECORD.md`.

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
