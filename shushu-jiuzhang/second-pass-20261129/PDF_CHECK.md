# PDF verification — final reader

Completed 2026-11-29T13:52:15Z. **PASS.** The delivered reader has **286 pages**, **zero overfull boxes** and **zero missing-character warnings**.

## Build and reference stability

XeLaTeX pass06 completed successfully on 2026-11-29 at 13:32:02 UTC. Its aux, toc and out hashes equal those from pass05, so references and contents pagination have settled. The delivered PDF and TeX match the recorded pass06 hashes. The engine was XeTeX 0.999996 (TeX Live 2025/dev/Debian); the PDF producer was xdvipdfmx 20240305.

| Pass | Ended (UTC) | Exit | Overfull | Missing characters | Interpretation |
|---|---|---:|---:|---:|---|
| pass01 | 2026-11-29T13:13:09Z | 0 | 0 | 85 | Rare Han fallback worked; three mathematical signs still required font selection. |
| pass02 | 2026-11-29T13:15:00Z | 0 | 0 | 0 | Mathematical signs fixed; initial references settled. |
| pass03 | 2026-11-29T13:26:20Z | 1 | 0 | 0 | Runtime font lookup failed while making the optional runtime search portable; no final PDF was accepted from this pass. |
| pass04 | 2026-11-29T13:27:03Z | 0 | 0 | 0 | Explicit margin dimensions put all unit labels inside the page. |
| pass05 | 2026-11-29T13:31:10Z | 0 | 0 | 0 | Labels anchored to their first Chinese lines; pagination updated. |
| pass06 | 2026-11-29T13:32:02Z | 0 | 0 | 0 | Final accepted build; references stable against pass05. |

The full pass history is in `records/PDF_BUILD_PASSES.jsonl`. `records/PDF_BUILD_DIAGNOSTICS.txt` retains every final warning and box diagnostic, with the raw log hash. Routine environment-path lines are omitted for privacy.

## Overflow and page boundaries

| Check | Final result |
|---|---:|
| Overfull horizontal or vertical boxes | 0 |
| Overflow above 2 pt | 0 |
| Overflow above 10 pt | 0 |
| Largest overflow | 0 pt |
| Missing-character warnings | 0 |
| Text spans outside physical page (0.01 pt numerical tolerance) | 0 |
| Unit identifiers located | 1,106 of 1,106 |
| Minimum right-edge clearance of unit-label spans | 17.226 pt |

Ten underfull horizontal boxes remain on six pages. These report loose justification, not text protruding from the page. Every affected page was personally inspected: long numerals cause wider spaces in some lines, but the text remains legible, contained and non-overlapping. The supplied justified layout is retained.

| Physical PDF page | Unit | Badness values |
|---:|---|---|
| 66 | shushu-013.15 | 4634, 1917 |
| 83 | shushu-017.1 | 1199 |
| 187 | shushu-042.14 | 2680 |
| 236 | shushu-054.9 | 6252, 7595 |
| 238 | shushu-054.13 | 1895, 1107 |
| 270 | shushu-062.13 | 1077, 1005 |

## Documented layout repairs

Only four exact preamble changes were made. Each has a correction-ledger row and a confirmed second reading; no unit content was changed to solve a layout issue.

| Correction row | Repair | Reason |
|---:|---|---|
| 6660 | Select bundled ShushuRareFallback.ttf for CJK fallback | Print the 15 Han characters absent from the selected primary face without requiring SimSun. |
| 6661 | Select Noto Sans Math for −, √ and ≈ | Eliminate the 85 missing-sign occurrences reported by the first pass. |
| 6662 | Set margin separation to 6 pt and margin width to 45 pt | Move unit labels inside the physical page; the inherited setting extended 0.706 pt beyond it. |
| 6663 | Add leavevmode inside the existing unitlabel macro | Keep each label with the first line of its Chinese unit. The observed split for shushu-031.2 across pages 142–143 is resolved. |

Macro names and the bilingual unit structure are retained. All 123 units whose final English is unchanged retain byte-identical TeX blocks. All other non-unit TeX, including credits and rights notices, matches the original after removing these four documented changes. See `records/EDITION_INTEGRITY.tsv`.

## Fonts and character coverage

All seven PDF fonts are embedded, subsetted and have Unicode mappings. `pdffonts` reports the following names:

- NotoSerifCJKjp-Regular-Identity-H
- NotoSerif-Regular
- NotoSerif-Bold
- NotoSerifCJKjp-Bold-Identity-H
- ShushuRareFallback
- NotoSansMath-Regular
- CMSY10

The CJK font collection exposes a shared internal CFF name containing “jp”. Inspection of both selected regional faces confirms Noto Serif CJK SC, collection index 2, with the SC PostScript names in the name tables. The shared CFF name alone does not establish Japanese-face selection. Evidence is retained in `records/PDF_FONT_SELECTION.json`.

The 15-character fallback is a renamed subset of BabelStone Han 16.0.3. Its character mappings and glyph outlines were preserved. The original Arphic Public License is included unaltered in `edition/fonts/ARPHICPL.TXT` and in the font. This font has its own license, separate from the edition’s unchanged rights notices. Source and derivative hashes are in `records/FONT_PROVENANCE.json`.

West, A. (2025). *BabelStone Han* (Version 16.0.3) [Font]. BabelStone. [Font source and licensing information](https://www.babelstone.co.uk/Fonts/Han.html).

Each count below agrees between the complete unit text and extracted PDF text. The corresponding rendered glyph proof was personally inspected on 2026-11-29 at 13:40:20 UTC; every glyph is visibly formed.

| Character | Unicode | Unit-text count | PDF count | First physical PDF page |
|---|---|---:|---:|---:|
| 𠉀 | U+20240 | 1 | 1 | 168 |
| 𠕂 | U+20542 | 4 | 4 | 11 |
| 𡚁 | U+21681 | 1 | 1 | 7 |
| 𢃄 | U+220C4 | 3 | 3 | 132 |
| 𢡖 | U+22856 | 1 | 1 | 7 |
| 𣹰 | U+23E70 | 4 | 4 | 5 |
| 𣺌 | U+23E8C | 5 | 5 | 7 |
| 𤣥 | U+248E5 | 1 | 1 | 5 |
| 𦕈 | U+26548 | 1 | 1 | 6 |
| 𨳩 | U+28CE9 | 9 | 9 | 215 |
| 𫎇 | U+2B387 | 2 | 2 | 16 |
| 𬋩 | U+2C2E9 | 1 | 1 | 249 |
| 𭣄 | U+2D8C4 | 1 | 1 | 33 |
| 𭣣 | U+2D8E3 | 1 | 1 | 151 |
| 𮅕 | U+2E155 | 2 | 2 | 193 |
| − | U+2212 | 62 | 62 | 52 |
| √ | U+221A | 12 | 12 | 78 |
| ≈ | U+2248 | 11 | 11 | 78 |

The 52 square placeholders (□) and 96 circle placeholders (○) also match exactly. They are received content, not missing-font boxes. No replacement character U+FFFD occurs in either the unit text or the PDF text.

## Personal visual inspection

**64 distinct physical PDF pages** were rendered and personally inspected in 32 image pairs. Selection includes the title and contents, the first page of all 19 text sections and Sources, the eight longest English units and their continuations, representative extended calculations, every fallback/sign proof location, all six underfull-warning pages, and the final two pages. No overflow-above-10-pt pages existed to add.

This is a distributed visual inspection, not a claim that every one of the 286 pages was visually read. Build-log, text-boundary, label-presence and character-count checks cover the whole PDF. Dates, observations, selection reasons and exact PDF hashes are retained in `records/PDF_VISUAL_REVIEW.jsonl` and `records/PDF_QA_SELECTION.json`; inspected images and the glyph proof are in `records/pdf_qa`.

| Physical PDF pages | Personal inspection (UTC) | Result |
|---|---|---|
| 1, 2 | 2026-11-29T13:33:46Z | Pass |
| 3, 5 | 2026-11-29T13:33:57Z | Pass |
| 6, 7 | 2026-11-29T13:34:07Z | Pass |
| 8, 11 | 2026-11-29T13:34:13Z | Pass |
| 16, 21 | 2026-11-29T13:34:22Z | Pass |
| 28, 33 | 2026-11-29T13:34:29Z | Pass |
| 35, 51 | 2026-11-29T13:34:36Z | Pass |
| 52, 77 | 2026-11-29T13:35:03Z | Pass |
| 78, 86 | 2026-11-29T13:35:28Z | Pass |
| 91, 95 | 2026-11-29T13:35:42Z | Pass |
| 105, 115 | 2026-11-29T13:36:48Z | Pass |
| 118, 119 | 2026-11-29T13:36:55Z | Pass |
| 129, 131 | 2026-11-29T13:37:04Z | Pass |
| 132, 142 | 2026-11-29T13:33:36Z | Pass |
| 145, 151 | 2026-11-29T13:37:12Z | Pass |
| 160, 168 | 2026-11-29T13:37:20Z | Pass |
| 176, 184 | 2026-11-29T13:37:32Z | Pass |
| 193, 195 | 2026-11-29T13:37:40Z | Pass |
| 197, 198 | 2026-11-29T13:37:48Z | Pass |
| 199, 200 | 2026-11-29T13:37:57Z | Pass |
| 215, 221 | 2026-11-29T13:38:05Z | Pass |
| 232, 237 | 2026-11-29T13:38:17Z | Pass |
| 238, 248 | 2026-11-29T13:38:24Z | Pass |
| 249, 251 | 2026-11-29T13:38:33Z | Pass |
| 252, 254 | 2026-11-29T13:38:49Z | Pass |
| 255, 259 | 2026-11-29T13:38:57Z | Pass |
| 262, 263 | 2026-11-29T13:39:06Z | Pass |
| 266, 268 | 2026-11-29T13:39:16Z | Pass |
| 270, 271 | 2026-11-29T13:39:26Z | Pass |
| 285, 286 | 2026-11-29T13:39:46Z | Pass |
| 66, 83 | 2026-11-29T13:43:40Z | Pass |
| 187, 236 | 2026-11-29T13:43:53Z | Pass |

Checks covered clipping and collisions; bilingual pairing and paragraph continuations; unit labels; commentary brackets and small-print hierarchy; long integers, fractions, exponents and mathematical signs; section headings and footer placement. The final contents has 20 destinations, and the Sources page contains 19 source URI links. The last unit is on physical page 285; Sources is on page 286. Printed body page numbers are one less than physical PDF page numbers because the title page is unnumbered.

The earlier label-separation defect and its image are retained in `records/pdf_qa_history` as historical evidence. Final acceptance uses only inspection records carrying the final PDF hash.

## Reproducibility and file identity

From `edition`, run `xelatex -interaction=nonstopmode -halt-on-error shushu-jiuzhang.tex` until the references settle. Required installed fonts are Noto Serif, Noto Serif CJK SC and Noto Sans Math; the rare-Han fallback is bundled. A complete XeLaTeX installation must include geometry, fontspec, xeCJK, newunicodechar, xcolor and hyperref. `scripts/build_reader.py` records an individual build pass and accepts an optional complete runtime directory.

- Final TeX SHA-256: `5e497a31ac8be3ffdcf34f2e8a165dce8442f6484988a9e00d43f9b5f866fcb5`.
- Final PDF SHA-256: `8dec804ce4f6bcc69da131e260e4bf5bda15ffd60d87e9fccd2f714c841895bd`.
- Final raw TeX log SHA-256: `5afbb86fe97fa0c31078d60aae78e8c1b5f207cbd304605f4793d06af31179c5`.

The machine-readable final verification is `records/PDF_VERIFICATION.json`. The archive manifest records the exact sizes and hashes of all delivered files.
