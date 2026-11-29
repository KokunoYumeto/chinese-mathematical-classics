# PDF build and visual check

**Status: passed.** The delivered reader has 185 PDF pages: an unnumbered title page and printed pages 1–184. PDF page references below are one-based physical page numbers. The original A4 layout, 24 mm text margins, main fonts and unit interfaces remain.

## Rebuild and stable references

All 821 bilingual blocks and all 13 work-section headings were regenerated from the corrected JSONL. Every unchanged unit has exactly its original TeX block. Every Chinese TeX block, the title-page credit text and the closing source/rights notice match the supplied source. The six separately recorded typography changes concern the preamble.

The final build required 2 passes in the final sequence. The auxiliary, contents and outline files were identical on the last two passes. Final PDF SHA-256: `27864bddfe97a59ddca0e7336ea5b0bfbe54823c37ed84906a587ad8a84d0788`.

| Final build check | Result |
| --- | --- |
| Overfull horizontal or vertical boxes | 0 |
| Maximum overfull extent | 0 pt |
| Boxes over 2 pt | 0 |
| Pages with a box over 10 pt | None; no additional overflow-page render was required |
| Missing-character messages | 0 |
| Unsettled-reference warnings | 0 |
| Visible margin identifiers | 821 |
| Text spans outside the paper | 0 |

The delivered sanitized build log preserves the diagnostics with host paths removed. PDF_BUILD.json records the hashes of the exact TeX and JSONL inputs and the stable auxiliary files. PDF_UNIT_PAGES.tsv maps every unit to its PDF page and printed folio. Every entry was matched against the actual tiny margin identifier on the final PDF page; cross-references inside translator notes were excluded from that identifier count.

## Repairs verified

- Replaced the unavailable SimSun-ExtB fallback with the bundled renamed subset; included its required space glyph.
- Mapped the Unicode minus, radical and approximation symbols to standard TeX glyphs after the first full build exposed their absence from the installed Latin font.
- Reduced the margin-label box to 15 mm so the identifiers lie fully inside the paper.
- Attached the identifier and PDF anchor to the first text line, repairing an identifier that had been stranded on the preceding page.
- Kept the Chinese and English postface heading together with its text on PDF page 184.

These repairs change no Chinese or English wording. Each has its typesetting row and a completed second reading. The final postface repair changed only two inspection images; both were inspected again. The other 32 inspection images, including the rare-character contact sheet, were regenerated and had identical image hashes.

## Visual inspection coverage

Thirty-three complete pages were rendered and inspected individually, covering the title, contents, every work-section/juan start, rate listings, long computations, layered notes and the closing pages. All 18 occurrences of the four rare fallback characters were also inspected in enlarged crops. The actual inspected PNG files and their hashes are included.

| PDF page | Printed page | Inspection reason | Result |
| ---: | --- | --- | --- |
| 1 | unnumbered | Title and original credits | visually inspected; pass |
| 2 | 1 | Table of contents | visually inspected; pass |
| 3 | 2 | Section start: 測圓海鏡 | visually inspected; pass |
| 5 | 4 | Section start: 卷01 | visually inspected; pass |
| 6 | 5 | Rates, long working, layers or mathematical note: ceyuan-002.4 | visually inspected; pass |
| 7 | 6 | Rates, long working, layers or mathematical note: ceyuan-002.13 | visually inspected; pass |
| 9 | 8 | Rates, long working, layers or mathematical note: ceyuan-002.22 | visually inspected; pass |
| 29 | 28 | Section start: 卷02 | visually inspected; pass |
| 37 | 36 | Rates, long working, layers or mathematical note: ceyuan-007.13 | visually inspected; pass |
| 38 | 37 | Section start: 卷03 | visually inspected; pass |
| 40 | 39 | First printed occurrence of U+220C4 | visually inspected; pass |
| 54 | 53 | Section start: 卷04; Rates, long working, layers or mathematical note: ceyuan-011.10 | visually inspected; pass |
| 69 | 68 | Section start: 卷05 | visually inspected; pass |
| 80 | 79 | Rates, long working, layers or mathematical note: ceyuan-015.17 | visually inspected; pass |
| 87 | 86 | Section start: 卷06 | visually inspected; pass |
| 97 | 96 | Rates, long working, layers or mathematical note: ceyuan-018.10 | visually inspected; pass |
| 103 | 102 | Section start: 卷07 | visually inspected; pass |
| 110 | 109 | Rates, long working, layers or mathematical note: ceyuan-021.2 | visually inspected; pass |
| 111 | 110 | Rates, long working, layers or mathematical note: ceyuan-021.4 | visually inspected; pass |
| 121 | 120 | Rates, long working, layers or mathematical note: ceyuan-022.28 | visually inspected; pass |
| 122 | 121 | Section start: 卷08 | visually inspected; pass |
| 139 | 138 | Section start: 卷09 | visually inspected; pass |
| 149 | 148 | Rates, long working, layers or mathematical note: ceyuan-027.13 | visually inspected; pass |
| 150 | 149 | Section start: 卷10 | visually inspected; pass |
| 156 | 155 | Section start: 卷11 | visually inspected; pass |
| 160 | 159 | Rates, long working, layers or mathematical note: ceyuan-029.25 | visually inspected; pass |
| 171 | 170 | Rates, long working, layers or mathematical note: ceyuan-031.4 | visually inspected; pass |
| 172 | 171 | Section start: 卷12 | visually inspected; pass |
| 179 | 178 | Rates, long working, layers or mathematical note: ceyuan-033.6 | visually inspected; pass |
| 182 | 181 | Rates, long working, layers or mathematical note: ceyuan-033.19 | visually inspected; pass |
| 183 | 182 | Final commentary and postface | visually inspected; pass |
| 184 | 183 | Postface and rare character | visually inspected; pass |
| 185 | 184 | Sources and document end; Section start: Sources | visually inspected; pass |
| rare-character contact sheet | multiple | Every printed occurrence of the four fallback characters | visually inspected; pass |

The page-specific observations and times are in review/PDF_VISUAL_REVIEW.tsv. The final pages are legible, with no observed overlapping text, cropped identifiers or missing glyphs. The source’s intentional □ placeholders remain visible; they are received transcription symbols, not font failures.

## Rare-character coverage

| Character | Unicode | Printed occurrences | PDF pages |
| --- | --- | ---: | --- |
| 𧁑 | U+27051 | 1 | 3 |
| 𫝊 | U+2B74A | 2 | 29, 183 |
| 𢃄 | U+220C4 | 14 | 40, 49, 51, 53, 59, 62, 70, 89, 95, 96, 129 |
| 𤣥 | U+248E5 | 1 | 184 |

The final validation also compares every occurrence count in the PDF with the Chinese and English input, and checks the bundled fallback cmap. The subset contains exactly the four required characters plus space. Glyph provenance and the source-font checksum are in edition/fonts/FONT_PROVENANCE.md.

## Build environment

This is XeTeX, Version 3.141592653-2.6-0.999996 (TeX Live 2025/dev/Debian) (preloaded format=xelatex 2026.11.29)  29 NOV 2026 07:33

LaTeX kernel 2024-11-01, L3 layer 2025-01-18, and compatible xeCJK 3.9.1/ctexhook source from the cited release tag were used. The restored environment’s missing format and Chinese package were repaired for the build. The remaining package warning reports an unknown package name because the Git source retains an unexpanded `$Id$` metadata keyword; it is not a glyph, layout or reference warning. The exact tagged source and checksum are recorded in edition/SOURCES.md. A normal packaged, internally consistent XeLaTeX installation supplies these dependencies directly.

The main font families are Noto Serif and Noto Serif CJK SC. The bundled fallback replaces only the unavailable rare-character fallback; the original font sizes and text margins are preserved. The corrected translation and notes reflow to the 185-page result.
