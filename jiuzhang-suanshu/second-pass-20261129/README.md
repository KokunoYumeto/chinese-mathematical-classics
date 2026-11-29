# 九章算術 — completed second-pass bilingual reader

All **689 supplied units** have been reviewed in their original order by **GPT-6 Astra (ChatGPT Pro mode)**, in one stream. The English was compared with the Chinese, mathematical computations and arguments checked, commentary layers separated, terminology reconciled, and the reader rebuilt and inspected. All Chinese text, identifiers, section metadata, source URLs and revision numbers are unchanged. Original credits and rights notices remain verbatim in the reader.

## Final results

| Measure | Result |
|---|---:|
| Units reviewed | 689 / 689 |
| Units with revised / unchanged final English | 405 / 284 |
| Historical correction-ledger rows | 805 |
| Unit-level / document-layout rows | 802 / 3 |
| Rows with completed second reading | 805 / 805 |
| Confirmed / amended / withdrawn dispositions | 787 / 14 / 4 |
| Distinct check events | 2,218 |
| Computation or formal-certificate events | 1,647 |
| Targeted proof checks / independent re-proofs | 277 / 2 |
| Executable numerical checks replayed successfully | 1,551 |
| Prose certificates or contradictions outside replay grammar | 96 |
| Contextual terminology entries | 666 |
| Companion-reader term/work dispositions | 1,998 |
| Recorded crosswork contrasts | 177 |
| Final PDF physical pages | 157 |
| Complete pages visually examined | 39 |
| Distinct supplementary-plane glyphs visually checked | 10 |
| Overfull boxes / missing-character warnings | 0 / 0 |

Ledger rows are historical edit operations, including amendments and reversals; they are not 805 independent errors in the received Chinese. The final JSON and PDF embody the final dispositions. Full totals by correction kind and layer appear in CHECK_RECORD.md. The reader's additional pages accommodate revised English, explicit layer labels and translator notes in the inherited body layout. Its references are settled and no overfull box exceeds the requested 2 pt limit; the log reports none.

## Editorial result and audit history

The English distinguishes named commentators, quoted lemmata, editorial corrections, series and contents notes, memorial formulas, and the postface. Technical vocabulary is controlled by context, including breadth, radius, annular ring breadth, geometric colour areas, solids, grain products, array terminology, and historical offices. Every change has its Chinese evidence and reason in CORRECTIONS.tsv.

When a computation in the received Chinese fails, its wording remains in place and a marked translator note gives the result or describes the missing information. Damaged diagram placeholders remain visible. Modern algebra appears in the audit or an explicitly marked translator note, not as an unmarked modernization of the classic.

The second reading corrected this review's own errors. The received addition of gnomon height in the solar-shadow construction is correct, and Dai Zhen's colour-area count in unit 041.12 closes; the initial fault claims were withdrawn after independent re-proofs. The signed-array commentary's final-blank claim remains literally translated, with its contradiction explained. 武馬 retains “war horse,” supported by the primary Yinyi gloss. These reversals are preserved transparently.

CHECK_EVENTS.tsv distinguishes computation, targeted proof checking, independent re-proof, reuse with rechecking, background reading, and refutation. Background reading is not presented as a proved theorem. NUMERIC_REPLAY.md separates the 1,551 executable checks from 96 prose certificates, elimination summaries or received-text contradictions outside its grammar. The replay checks recorded calculations; it is not a new independent reading of the Chinese or proof that every historical claim is true.

## Files

| File or directory | Purpose |
|---|---|
| `edition/units.jsonl` | Corrected bilingual units with all Chinese and metadata retained. |
| `edition/jiuzhang-suanshu.tex` | Final source regenerated from corrected JSON using the original layout conventions. |
| `edition/jiuzhang-suanshu.pdf` | Completed 157-page reader; physical page 2 is printed page 1. |
| `edition/SOURCES.md` | Original source record followed by primary-source references, consultation locations, capture hashes and dependency citations. |
| `edition/fonts/` | BabelStone Han 16.0.3 and its complete ARPHIC license, needed for nine fallback glyphs. |
| `CORRECTIONS.tsv` | Exact old/new spans, reason, Chinese/computational evidence, kind, layer and final confidence. |
| `SECOND_READING.tsv` | Row-by-row disposition history with dates and review notes; later entries supersede earlier entries for a row. |
| `RECORD_AMENDMENTS.tsv` | Explicit amendment of an earlier source-location pointer. |
| `POSTPASS_RECORD.tsv` | Later corrections and consistency decisions linked to unit IDs and timestamps. |
| `CHECK_RECORD.md` | Final totals, mathematical and terminology-change concordances, and exactly one final entry per unit. |
| `FIRST_PASS_RECORD.md` | Historical first-reading record, explicitly superseded where applicable. |
| `CHECK_EVENTS.tsv` | 2,218 uniquely identified statement-check events, including resolved refined-statement identifiers. |
| `NUMERIC_REPLAY.tsv`, `NUMERIC_REPLAY.md` | Successful executable replay and the explicit prose-certificate exclusion list. |
| `TERMS.md`, `TERMS_DATA.tsv` | Contextual register: Chinese, romanization, chosen rendering, reason and occurrence IDs. |
| `TERMS_CROSSWORK.tsv` | Required six-column crosswork contrast table. |
| `TERMS_CROSSWORK_CHECK.tsv`, `TERMS_CROSSWORK_CHECK.md` | Every term checked against all three companions, including nonmatches and contextual exclusions. |
| `SEARCH_AUDIT.tsv`, `SEARCH_AUDIT.md` | Whole-reader recurring-error queries, matching IDs and adjudications. |
| `SOURCE_ALIGNMENT.tsv` | All 689 units aligned by normalized tokens with the Chinese snapshots. |
| `MANIFEST_CHECK.md` | Successful verification of all 32 manifest-listed input files. |
| `PDF_CHECK.md`, `BUILD_LOG.txt` | Build versions, settled-reference hashes, inspected pages, rare glyphs, layout repairs and sanitized final log. |
| `FINAL_INTEGRITY.md` | Ledger replay, TeX reconstruction, immutable-field, record, term, font, PDF-boundary and privacy checks. |
| `OPEN_DECISIONS.md` | Editorial and packaging decisions, including remaining received-text limitations. |
| `progress.log`, `state.json` | Sequential timestamps and checkpoint state; all 689 done entries are in original order. |
| `scripts/` | Recorded reviews, rational computations, build, comparison, search, verification and packaging support. |
| `MANIFEST.tsv` | Path, byte length and SHA-256 of every delivered file except the manifest itself. |

## Rebuild the reader

Use Python 3 for the standalone builder. The PDF requires a mutually compatible XeLaTeX environment with `fontspec`, `xeCJK`, `geometry`, `xcolor`, and `hyperref`, plus **Noto Serif** and **Noto Serif CJK SC**. **BabelStone Han** is supplied in `edition/fonts` and need not be installed system-wide.

From the extracted package root:

```bash
python3 scripts/build_reader.py
cd edition
xelatex -interaction=nonstopmode -halt-on-error jiuzhang-suanshu.tex
xelatex -interaction=nonstopmode -halt-on-error jiuzhang-suanshu.tex
```

Repeat XeLaTeX if it requests another pass. A clean build may require three passes. References are settled when the auxiliary, contents and outline files stop changing and no rerun warning remains. The verified build used xeCJK 3.9.1 with LaTeX2e 2024-11-01 patch level 2; a newer compatible installation may also be used. Do not combine a package requiring a newer kernel with an older kernel. Font or TeX version changes can affect pagination; the delivered PDF is the inspected edition.

The builder does not require original batch-result files. It retains the original escaping conventions, macro definitions, title credits and rights paragraph. Three recorded preamble adjustments supply the fallback and repair labels. Unchanged unit blocks are identical to the original after line-ending normalization.

## Reproduce supporting checks

The numerical replay and recurring-error search use Python's standard library:

```bash
python3 scripts/verify_math.py
python3 scripts/search_audit.py
```

To verify against the original attachment, extract it separately and pass its directory to the verifier. This additionally requires PyMuPDF and fontTools:

```bash
python3 scripts/verify_final.py ORIGINAL_DIRECTORY
```

Original-source and crosswork comparisons require the supplied files, intentionally excluded here. `scripts/make_crosswork.py` records the comparison workflow, using the companion readers and manually adjudicated choices. Review scripts named `review_*`, second-reading commit helpers, and `finalize_dispositions.py` are historical mutation scripts: **do not rerun them against the completed edition**. Verify their cumulative result through the final ledger replay.

## Source and preservation boundaries

Primary-source APA-style references, URLs, consulted locations and retrieval-capture SHA-256 values appear in SOURCES.md. A capture hash identifies the retrieval result consulted, not the publisher's raw HTML. No downloaded source text, paper, scan or unmodified companion reader is included. The licensed font and its required license are a documented build dependency.

This archive contains all current deliverables and documentary records without a nested checkpoint ZIP or temporary cache. Earlier checkpoints remain separate. The interruption and delayed checkpoint are documented in OPEN_DECISIONS.md; surviving work was resumed and completed after restoration. All unit changes, second readings, terminology comparisons, build checks and visual checks are complete.
