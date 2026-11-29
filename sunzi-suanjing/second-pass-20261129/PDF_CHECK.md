# PDF check — complete

**PASS.** The final reader contains **29 A4 pages**. XeLaTeX references settled after **2 passes**. The final build has **zero overfull boxes**, **zero missing-character warnings** and **zero remaining warnings**. All 29 pages were rendered with Poppler at 130 dpi and inspected in this run by GPT-6 Astra (ChatGPT Pro mode).

Review record finalized: 2026-11-28T23:44:55Z. PDF SHA-256: `262bef5cdfc415630cd4f944c85084966c1fa045685e6b48eb6db36ee4fcce8c`.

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
