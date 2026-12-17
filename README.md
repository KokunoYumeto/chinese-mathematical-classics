# Chinese mathematical classics: the received texts with an English translation

Four classics of Chinese mathematics, each as a bilingual reader: the Chinese text with modern punctuation, the
commentary in small type, and a complete English translation, unit by unit (a problem with its answer, a method, a
passage of commentary).

| Work | Base text | Reader |
|---|---|---|
| 九章算術 *The Nine Chapters on the Mathematical Art*, with the commentary of Liu Hui and the annotations of Li Chunfeng and others | Sibu congkan photo-reprint of the Weiboxie edition | [jiuzhang-suanshu-zh-en.pdf](jiuzhang-suanshu-zh-en.pdf), diplomatic, 152 pages · [with the translator's notes](jiuzhang-suanshu-zh-en-notes.pdf), 157 pages; the English read against the Chinese a second time (29 November 2026) |
| 測圓海鏡 *Sea Mirror of Circle Measurements*, Li Ye (1248) | Siku quanshu | [ceyuan-haijing-zh-en.pdf](ceyuan-haijing-zh-en.pdf), diplomatic, 174 pages · [with the translator's notes](ceyuan-haijing-zh-en-notes.pdf), 185 pages; the English read against the Chinese a second time (29 November 2026) |
| 數書九章 *Mathematical Treatise in Nine Sections*, Qin Jiushao (1247) | Siku quanshu (titled 數學九章 there) | [shushu-jiuzhang-zh-en.pdf](shushu-jiuzhang-zh-en.pdf), diplomatic, 254 pages · [with the translator's notes](shushu-jiuzhang-zh-en-notes.pdf), 286 pages; the English read against the Chinese a second time (29 November 2026) |
| 孫子算經 *The Mathematical Classic of Master Sun* | Chinese Wikisource text, with the Siku quanshu abstract | [sunzi-suanjing-zh-en.pdf](sunzi-suanjing-zh-en.pdf), diplomatic, 28 pages · [with the translator's notes](sunzi-suanjing-zh-en-notes.pdf), 29 pages; the English read against the Chinese a second time (29 November 2026) |

Each work has two readers. The diplomatic reader gives the received Chinese text and the English translation, with the commentary and the small-print notes of the source (Liu Hui; Li Chunfeng and others; Dai Zhen; the Siku editors; the edition's own notes), and nothing else: no translator's notes. The second reader is the same with the translator's notes, which are AI writing. The Chinese text is never corrected: where a figure of the received text does not add up, the diplomatic reader prints it as received.

Each work's folder holds the XeLaTeX sources of both readers (`<work>-diplomatic.tex` and `<work>.tex`), `units.jsonl` and, without the translator's notes, `units-diplomatic.jsonl` (one unit per line: identifier, section,
Wikisource page and revision, punctuated Chinese, English) and `SOURCES.md` (the Wikisource pages and revisions used).
The readers use Noto Serif and Noto Serif CJK SC. For the rare characters Noto Serif CJK SC lacks, the readers of the *Nine Chapters*, the *Sea Mirror* and the *Nine Sections* use a renamed subset of BabelStone Han (Arphic Public License), which is in their `fonts/` folders with its licence and provenance; *Master Sun* uses SimSun-ExtB. The *Nine Sections* also sets three signs (−, √, ≈) in a renamed subset of Noto Sans Math (SIL Open Font License), in the same folder.

## How the editions were made

The Chinese text is the transcription on Chinese Wikisource of the editions named above; `SOURCES.md` lists every page
and revision. Punctuation, division into units and the English translation are AI-produced by Claude Opus 5.5
(Anthropic) at effort max, October 2026. A program checked every unit: the punctuated Chinese reproduces each character of the
Wikisource text in the same order, and small print stays small print. In the English, commentary is given in square
brackets with its author (Liu Hui; Li Chunfeng and others; the Siku editors), and the translator's notes are marked as
such. The punctuation, the division into units and the English translation were made by AI models under the coordination of Floris Alderliefste, who has checked them and takes responsibility for their quality. On 29 November 2026 the English of *The Mathematical Classic of Master Sun* was read against the Chinese a second time, unit by unit, with every number and computation worked out, by GPT-6 Astra (OpenAI, ChatGPT Pro mode): 91 of its 166 units were corrected (the meaning of operations, the rod-numeral rules, the layers of commentary and the Siku editors' notes); where a figure of the received text does not add up, it is kept and a note says what the arithmetic gives. The records are in [sunzi-suanjing/second-pass-20261129](sunzi-suanjing/second-pass-20261129/). On the same day the English of *The Nine Chapters* and of the *Sea Mirror* was read against the Chinese a second time in the same way, by the same model: 405 of the 689 units of *The Nine Chapters* were corrected, with 1,551 of its computations replayed by program, and 653 of the 821 units of the *Sea Mirror*, with exact computations for all 170 of its problems; the corrections are mostly of terms, of meaning, and of which layer of commentary a passage belongs to. The Chinese of both was not changed. Their records are in [jiuzhang-suanshu/second-pass-20261129](jiuzhang-suanshu/second-pass-20261129/) and [ceyuan-haijing/second-pass-20261129](ceyuan-haijing/second-pass-20261129/) (the Sea Mirror's page previews left out). The *Mathematical Treatise in Nine Sections* followed the same day, read the same way: 983 of its 1,106 units were corrected (6,663 correction rows, each reread), again mostly terms and meaning, and its Chinese was not changed; its records are in [shushu-jiuzhang/second-pass-20261129](shushu-jiuzhang/second-pass-20261129/). Claude Opus 5.5 (Anthropic, effort max) rebuilt and checked each of these readers before publication.

## Rights

The works are in the public domain. The Wikisource transcription is credited above, page by page; Wikisource offers
its texts under CC BY-SA 4.0 where any rights exist in them. The punctuation, the division into units and the English
translation are dedicated to the public domain under [CC0 1.0](LICENSE).

---

[Sponsor this work](https://github.com/sponsors/KokunoYumeto)
