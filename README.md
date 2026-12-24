# Chinese mathematical classics: the received texts with an English translation

Four classics of Chinese mathematics, each as a bilingual reader: the Chinese text with modern punctuation, the
commentary in small type, and a complete English translation, unit by unit (a problem with its answer, a method, a
passage of commentary).

| Work | Base text | Reader |
|---|---|---|
| 九章算術 *The Nine Chapters on the Mathematical Art*, with the commentary of Liu Hui and the annotations of Li Chunfeng and others | Sibu congkan photo-reprint of the Weiboxie edition; compared with the print (22 December 2026) | [jiuzhang-suanshu-zh-en.pdf](jiuzhang-suanshu-zh-en.pdf), 189 pages, with the diagrams, a Chinese–English glossary, the measures and rates, and a table of the 52 places where the print does not fit the calculation · [with the translator's notes](jiuzhang-suanshu-zh-en-notes.pdf), 192 pages · on Hexagon: [2612.05854](https://hexagonmath.org/abs/2612.05854) |
| 測圓海鏡 *Sea Mirror of Circle Measurements*, Li Ye (1248) | Siku quanshu; compared with the print (22 December 2026) | [ceyuan-haijing-zh-en.pdf](ceyuan-haijing-zh-en.pdf), 221 pages, with its 1,459 expressions in counting rods, the diagram, a Chinese–English glossary, tables of the fifteen triangles and the ten circles, and a table of the 80 passages where the print does not fit the calculation · [with the translator's notes](ceyuan-haijing-zh-en-notes.pdf), 221 pages · on Hexagon: [2612.05878](https://hexagonmath.org/abs/2612.05878) |
| 數書九章 *Mathematical Treatise in Nine Sections*, Qin Jiushao (1247) | Siku quanshu (titled 數學九章 there); compared with the print (22 December 2026) | [shushu-jiuzhang-zh-en.pdf](shushu-jiuzhang-zh-en.pdf), 391 pages, with its 317 counting boards in rods and in figures, the drawings, a Chinese–English glossary, a page on the boards and the measures, and a list of the 355 passages where the print does not fit the calculation or the sense · [with the translator's notes](shushu-jiuzhang-zh-en-notes.pdf), 392 pages · on Hexagon: [2612.05880](https://hexagonmath.org/abs/2612.05880) |
| 孫子算經 *The Mathematical Classic of Master Sun* | Siku quanshu; the whole text compared with the print (22 December 2026) | [sunzi-suanjing-zh-en.pdf](sunzi-suanjing-zh-en.pdf), 37 pages, with a Chinese–English glossary, the measures and the counting-rod numerals · [with the translator's notes](sunzi-suanjing-zh-en-notes.pdf), 38 pages · on Hexagon: [2612.05812](https://hexagonmath.org/abs/2612.05812) |

## The readers and the files

Each work has two readers. One gives the Chinese text and the English translation, with the commentary and the small-print notes of the source (Liu Hui; Li Chunfeng and others; Dai Zhen; the Siku editors; the edition's own notes). The other is the same with the translator's notes, which are AI writing. The Chinese text is that of the edition named in the table. Where a figure in it does not add up, it stays as it is.

Each work has a folder with these files:

- `units-diplomatic.jsonl` and, with the translator's notes, `units.jsonl`: one passage per line, with its identifier, section, Wikisource page and revision, the punctuated Chinese and the English;
- `SOURCES.md`: the pages and revisions used, and the prints;
- `reader/`: the LaTeX source of the reader, for pdfLaTeX. The Chinese characters are drawn from `glyphs.tex`, so no Chinese font is needed. `\notestrue` in `main.tex` prints the translator's notes. `CORRECTIONS_20261222.tsv` lists every correction of December 2026 with its reason. `STYLE.md` has the English chosen for each term (all but *Master Sun*). In the data files of the *Sea Mirror* a sign such as `⟦rods: 1; -680元; 96000⟧` is an expression in counting rods: the numbers of its rows from the top, with the mark 元 or 太 where the print has it. The English gives it as a polynomial in LaTeX.
- for the *Nine Sections*, `boards.jsonl`: its counting boards as data, explained in [BOARDS.md](shushu-jiuzhang/BOARDS.md). A sign such as `⟦a026⟧` marks the place of a board in the passage.

The XeLaTeX sources of November 2026 are in the history of this repository.

To translate a reader into another language, start from `reader/text.tex`. It holds each passage as `\Unit{identifier}{number}{Chinese}{English}`. Build a glossary with references in your language, replace the English passage by passage, for example through a batch API, and compare each passage with the Chinese. `cover.tex`, `contents.tex` and `appendix.tex` are translated in the same way.

## How the editions were made

The Chinese text comes from the transcription on Chinese Wikisource of the editions named above. Claude Opus 5.5 (Anthropic, effort max) punctuated it, divided it into passages and translated it into English in October 2026. A program checked that the punctuated Chinese has each character of the Wikisource text in the same order and that small print stays small print. In the English, commentary stands in square brackets with its author. All of this was done under the coordination of Floris Alderliefste, who checked the text for quality and takes responsibility for it.

On 28 and 29 November 2026 GPT-6 Astra (OpenAI, ChatGPT Pro mode) read the English of all four works against the Chinese a second time, passage by passage, and worked out the numbers and computations. The corrections were mostly of terms, of meaning, and of which layer of commentary a passage belongs to; the Chinese was not changed.

| Work | Passages | Corrected in November | Records |
|---|---|---|---|
| *The Nine Chapters* | 689 | 405 | [second-pass-20261129](jiuzhang-suanshu/second-pass-20261129/), with 1,551 computations replayed by program |
| *Sea Mirror* | 821 | 653 | [second-pass-20261129](ceyuan-haijing/second-pass-20261129/), with exact computations for all 170 problems (the page previews left out) |
| *Nine Sections* | 1,106 | 983 | [second-pass-20261129](shushu-jiuzhang/second-pass-20261129/), 6,663 corrections, each reread |
| *Master Sun* | 166 | 91 | [second-pass-20261129](sunzi-suanjing/second-pass-20261129/) |

On 22 December 2026 Claude Opus 5.6 (Anthropic, effort max) compared the whole Chinese text of *Master Sun* with the print of the Siku quanshu, and in doubtful places with the Song print. The transcription had lost words, figures and one whole question. 31 passages were corrected, with their translation: [CORRECTIONS_20261222.tsv](sunzi-suanjing/CORRECTIONS_20261222.tsv). Six places where the print itself has a slip are marked in the translation. The same model wrote the glossary, whose references were looked up on the pages named, and made the new reader.

On the same day Claude Opus 5.6 compared the *Nine Chapters* with the text of the Siku quanshu by program and looked up every one of the 1,593 places where the two differ in the scans of the print (effort extra high). The transcription was corrected in some forty places, the words around the diagrams were added, and the thirteen diagrams of the print were drawn anew. Then it read the whole English against the Chinese again, with one wording for each term (effort max): [CORRECTIONS_20261222.tsv](jiuzhang-suanshu/CORRECTIONS_20261222.tsv). In 52 passages a figure of the print does not fit the calculation; the translation marks them and a table in the reader gives the calculation.

In the *Sea Mirror* the transcription has empty boxes where the print has expressions in counting rods. Claude Opus 5.6 calculated each of the 1,459 expressions from the text of its problem and compared it with the scans of the print (effort extra high); the reader shows them as rods in the Chinese and as polynomials in the English. The character 叀, which the transcription lacks, was put back in 341 places. The whole English was read against the Chinese again, with one wording for each term (efforts max and extra high): [CORRECTIONS_20261222.tsv](ceyuan-haijing/CORRECTIONS_20261222.tsv). In 80 passages a figure, a stroke or a word of the print, or a note of the Siku editors, does not fit the calculation; the translation marks them and a table in the reader gives the calculation.

The transcription of the *Nine Sections* leaves out every counting board. Claude Opus 5.6 read the 317 boards, 4,951 numbers in 842 frames, in the scans of the print and calculated them (effort extra high); in the reader each stands in rods and beside it in ordinary figures. It looked up in the print every place that the reading of November had marked as doubtful, put back what the transcription had left out, and made the drawings anew. The whole English was read against the Chinese again, with one wording for each term (efforts max and extra high): [CORRECTIONS_20261222.tsv](shushu-jiuzhang/CORRECTIONS_20261222.tsv). In 355 passages a figure or a word of the print does not fit the calculation or the sense; the translation marks them, and the reader ends with a list of them.

## Rights

The works are in the public domain, and a faithful transcription creates no new rights in them; that of the volunteers of Wikisource is credited page by page in each `SOURCES.md`. The punctuation, the division into passages, the English translation, the glossary and the typesetting are dedicated to the public domain under [CC0 1.0](LICENSE). The outlines of the Chinese characters in `reader/glyphs.tex` come from Noto Serif CJK and, for a few rare characters, from Jigmo (CC0). The data of Noto Serif CJK remain under the SIL Open Font License 1.1, whose full text stands at the top of each of these files, and are not covered by this dedication.

---

[Sponsor this work](https://github.com/sponsors/KokunoYumeto)
