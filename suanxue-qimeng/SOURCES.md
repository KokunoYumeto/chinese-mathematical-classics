# 算學啓蒙 *Introduction to Mathematical Studies*: sources

Zhu Shijie, printed at Yangzhou in 1299. The Chinese text of this edition was typed from the pages of a print, not taken from an existing transcription.

- The print of Luo Shilin, Yangzhou 1839, in the copy of Peking University at the Internet Archive: [volume 1](https://archive.org/details/02094060.cn), [volumes 2 and 3](https://archive.org/details/02094061.cn). Luo had the Korean print of 1660 cut again page for page. He changed nothing where he held it to be wrong; he marked the characters and listed them at the end.
- Twelve half-leaves are missing in that scan: leaves 29 and 30 of volume 1 and leaves 25, 26, 33 and 34 of volume 3. They were read in a print of 1871, for which that of 1839 was traced and cut anew, in the copy of the [Mathematics Library of Kyoto University](https://rmda.kulib.kyoto-u.ac.jp/en/item/rb00028723). The same copy was used for doubtful places. Its pictures are not reproduced here.

## How the Chinese was made

Claude Opus 5.6 (Anthropic, effort low) and Claude Sonnet 5.6 (Anthropic, effort low) typed every column of the 314 half-leaves, each without the other's work. A program compared the two, and Claude Opus 5.6 (effort max) looked up every place where they differ in both prints. The 60 places where the first reading was changed are in [`reading/decisions-on-the-print.tsv`](reading/decisions-on-the-print.tsv); what the readers were told is beside it. The columns as they stand in the print are in `calculation/text/`, one file for each half-leaf.

The punctuation is ours: Claude Opus 5.6 (effort medium) set it, and a program found the characters of all passages the same before and after.

## Who translated it before

An English translation came before ours: [*Sinp'yŏn Sanhak kyemong*](https://sourcelibrary.org/book/sinp-yon-sanhak-kyemong-zhu), made by AI from a Korean print of about 1660, on the website Source Library since the spring of 2026. The 25 of its pages that are open without a key, from the preface of 1299 to the end of gate 4, were read beside ours and beside the Chinese. [`earlier-translation-compared.tsv`](earlier-translation-compared.tsv) lists the 26 places where the two say something different and what decided: 24 times for ours and twice for the other, and there ours has followed. The rest of it we have not seen. We know of no other English translation of the whole book (searched on 29 December 2026). Takebe Katahiro explained the whole of it in Japanese in 1690.

## Where the print does not fit

[`places-where-the-print-does-not-fit.tsv`](places-where-the-print-does-not-fit.tsv) names 34 places in 33 passages where a figure or a word is at odds with the calculation or the sense, with what is needed and why; Luo's own list has 22 of the places. The Chinese keeps the print, and the English says so in a note beginning "this edition". All problems, the numbers in the methods and the expressions in counting rods were calculated; the programs are in [`calculation/`](calculation/).

## The files

| File | Content |
|---|---|
| `units.jsonl` | The 376 passages of the reader: identifier (`qimeng-007.11` is problem 11 of gate 7), section, Chinese, English. `⟦rods: 0; 1⟧` is an expression in counting rods, its rows from the top; in the English it is a formula in LaTeX. `⟦b03⟧` is the place of a counting board. |
| `boards.jsonl` | The 28 counting boards, row by row. The columns of the print run from right to left; here they are given from left to right as they stand on the page. |
| `paragraphs-of-the-print.jsonl` | The 668 paragraphs in the order of the print, each with the half-leaf and column where it begins. `〔…〕` is small print, `{…}` a number or an expression in rods. |
| `glossary.tsv`, `glossary_works.tsv` | The glossary of the reader as a table, and the works in English that it names. |
| `translation-20261228/` | How the English was made, with the instruction and every change. |
| `reader/` | The LaTeX source of the reader, for pdfLaTeX. |
