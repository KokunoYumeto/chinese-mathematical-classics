# PDF and typesetting check

## Result

**Passed.** The completed reader contains 157 physical pages (title, then printed pages 1–156). XeLaTeX completed successfully; its final log contains **0 overfull horizontal or vertical boxes, 0 missing-character warnings, and 0 unresolved-reference or rerun warnings**. No overflow exceeds 2 pt. The maximum reported overfull amount is 0 pt; therefore no page required the special over-10-pt inspection.

The final PDF SHA-256 is `b53d426b32a213a0ae6f968aef4fb7db742852a420f975645a9e530ab08985a1`. `BUILD_LOG.txt` preserves the final complete build log with machine-specific paths replaced by descriptive placeholders.

## Build and settled references

The build used XeTeX 0.999996 (TeX Live 2025/dev/Debian), LaTeX2e 2024-11-01 patch level 2, the L3 programming layer dated 2025-01-18, xeCJK 3.9.1 (2022-08-05), Noto Serif, Noto Serif CJK SC, and the supplied BabelStone Han 16.0.3 fallback. The environment lacked a usable XeLaTeX format and xeCJK installation; these were supplied as build dependencies. The newer downloaded xeCJK release required a newer LaTeX kernel and was not used. The source citations and dependency hashes are in `edition/SOURCES.md`.

After the layout fixes, passes 7, 8 and 9 each completed at 157 pages. Passes 8 and 9 produced identical reference files:

| File | SHA-256 on both final passes |
|---|---|
| `jiuzhang-suanshu.toc` | `40a1fa44a9f101ece7047a97f16df0682b6dbe8799cfbb49d1564ddd1393cfd7` |
| `jiuzhang-suanshu.aux` | `3342a4072ad1b4d3d007bbfb8282c577d19edc446477221e10f574b4933bba39` |
| `jiuzhang-suanshu.out` | `916ff8374b151c540bb0895dbea5fc521ae08932fb088e2e60db40256f661130` |

## Layout changes

Correction rows 803–805 document all three global changes. The Chinese, English unit content, original unit macro definitions, credits and rights paragraphs are unaffected.

1. Replace the unavailable SimSun-ExtB fallback with the supplied, licensed BabelStone Han font and select the active CJK roman family correctly.
2. Set the margin-label width to 50 pt and separation to 8 pt. The inherited label position extended to x=595.987 pt on a 595.280 pt page. The final rightmost label ends at x=585.028 pt, within the page.
3. Enter horizontal mode before the existing `unitlabel` command using a command hook. This keeps the margin label with the opening Chinese line. In particular, `jiuzhang-007.1` no longer appears alone at the foot of the preceding page. Its label and Chinese now begin together on physical page 21.

All 689 distinct unit labels were recovered from the final PDF. All are inside the page, and no extracted word bounding box extends outside any page. These mechanical checks supplement the visual review; they do not substitute for it.

## Pages rendered and visually examined

Poppler rendered the following **39 complete pages at 105 dpi**. Each was opened and visually examined for clipping, collisions, detached labels, spacing, long numerical passages, and Chinese/English layer presentation:

1, 2, 3, 4, 5, 17, 18, 20, 21, 23, 24, 35, 38, 44, 49, 53, 54, 59, 63, 69, 73, 76, 81, 99, 103, 113, 117, 123, 129, 133, 135, 143, 148, 150, 153, 154, 155, 156, 157.

This includes the title, contents, every supplied section opening, circle refinements, square- and cube-root algorithms, sphere and solid-volume arguments, metrology, multi-county transport calculations, signed-array commentary, simultaneous assessments, geometrical dissections, the publication colophon, final postface, and sources. The reader has running numerical prose rather than newly introduced display tables; no tables or modern equations were added to the translation.

| Section | Physical page | Printed page |
|---|---:|---:|
| 序 | 3 | 2 |
| 目録 | 4 | 3 |
| 卷第一 | 5 | 4 |
| 卷第二 | 24 | 23 |
| 卷第三 | 35 | 34 |
| 卷第四 | 44 | 43 |
| 卷第五 | 59 | 58 |
| 卷第六 | 76 | 75 |
| 卷第七 | 99 | 98 |
| 卷第八 | 113 | 112 |
| 卷第九 | 135 | 134 |
| Sources | 157 | 156 |

The supplied section metadata is retained. Consequently, an editorial correction of the preceding juan can appear just after the next metadata section heading. This is inherited organization, not a missing or reordered unit. Long units continue naturally across pages. The hook corrects detached labels without forcing whole units onto a single page or changing the text.

## Rare-character inspection

Ten distinct supplementary-plane characters occur in the PDF. Nine require the fallback font. For every occurrence of those nine, the final PDF text data identifies BabelStoneHan as the font. Its character map resolves each code point to a glyph with a nonempty outline. Enlarged Poppler crops at 300 dpi, covering all nine fallback glyphs, were inspected visually; none is a missing-glyph box. All five PDF font resources are embedded, subsetted, and supplied with Unicode mappings.

| Character | Code point | Occurrences in PDF | Physical pages | Result |
|---|---|---:|---|---|
| 𡨋 | U+21A0B | 4 | 69, 70, 71 | Visible; embedded fallback |
| 𤓰 | U+244F0 | 3 | 103 | Visible; embedded fallback |
| 𥳑 | U+25CD1 | 2 | 6, 17 | Visible; embedded fallback |
| 𥿄 | U+25FC4 | 2 | 143, 154 | Visible; embedded fallback |
| 𦣱 | U+268F1 | 1 | 3 | Visible; embedded fallback |
| 𩔖 | U+29516 | 2 | 3, 143 | Visible; embedded fallback |
| 𫎇 | U+2B387 | 3 | 23 | Visible; embedded fallback |
| 𬖂 | U+2C582 | 1 | 38 | Visible; embedded fallback |
| 𮮐 | U+2EB90 | 17 | 123, 124, 125, 126, 132, 133, 134 | Visible; embedded fallback |

The tenth supplementary-plane character, **𠏉 (U+203C9)**, occurs once on physical page 3 and is provided by the main Noto font. It was also inspected in an additional 300-dpi crop and is visibly formed. Thus all ten distinct supplementary-plane characters were visually checked.

The dashed rectangles beside the first two examples are the intentionally printed ideographic description characters **⿱** and **⿰**, present in the immutable source strings `⿱冝八 -- 𡨋谷` and `⿰夸𤓰 -- 瓠`. They describe character composition; they are not missing-glyph boxes. Likewise, the many literal **□** characters in lost or illegible diagrams belong to the supplied Chinese and are preserved. Their English counterparts explicitly mark illegibility. No absent diagram has been reconstructed or silently replaced.

## Scope of the result

The visual sample is 39 complete pages plus ten enlarged glyph samples; it is not a claim that all 157 pages were individually inspected as images. The full-document log, reference, font, label and boundary checks cover every page. This satisfies the requested section-start, long-computation, ending and rare-character checks without claiming that damaged source diagrams have been recovered.
