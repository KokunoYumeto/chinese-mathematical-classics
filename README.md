# Chinese mathematical classics: the received texts with an English translation

Five works of Chinese mathematics, whole, in Chinese and English: the Chinese text with modern punctuation, the commentary in small type, and the English under each passage (a problem with its answer, a method, a piece of commentary). The English was made anew in December 2026. It says in the words of today what the author says and keeps his images.

**For the phone:** [*The Nine Chapters on the Mathematical Art*](https://kokunoyumeto.github.io/mathematical-classics-epub/#jiuzhang) · [*The Mathematical Classic of Master Sun*](https://kokunoyumeto.github.io/mathematical-classics-epub/#sunzi) · [*Mathematical Treatise in Nine Sections*](https://kokunoyumeto.github.io/mathematical-classics-epub/#shushu) · [*Sea Mirror of Circle Measurements*](https://kokunoyumeto.github.io/mathematical-classics-epub/#ceyuan) · [*Introduction to Mathematical Studies*](https://kokunoyumeto.github.io/mathematical-classics-epub/#qimeng) (each to read, and to be read aloud) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

| Work | Base text | Reader |
|---|---|---|
| 九章算術 *The Nine Chapters on the Mathematical Art*, with the commentary of Liu Hui and the annotations of Li Chunfeng and others | Sibu congkan photo-reprint of the Weiboxie edition | [jiuzhang-suanshu-zh-en.pdf](jiuzhang-suanshu-zh-en.pdf), 190 pages, with the diagrams, a Chinese–English glossary, the measures and rates, and a table of the 52 passages where the print does not fit the calculation · [with the translator's notes](jiuzhang-suanshu-zh-en-notes.pdf), 192 pages · on Hexagon: [2612.05854](https://hexagonmath.org/abs/2612.05854) |
| 測圓海鏡 *Sea Mirror of Circle Measurements*, Li Ye (1248) | Siku quanshu | [ceyuan-haijing-zh-en.pdf](ceyuan-haijing-zh-en.pdf), 219 pages, with its 1,459 expressions in counting rods, the diagram, a Chinese–English glossary, tables of the fifteen triangles and the ten circles, and a table of the 80 passages where the print does not fit the calculation · [with the translator's notes](ceyuan-haijing-zh-en-notes.pdf), 219 pages · on Hexagon: [2612.05878](https://hexagonmath.org/abs/2612.05878) |
| 數書九章 *Mathematical Treatise in Nine Sections*, Qin Jiushao (1247) | Siku quanshu (titled 數學九章 there) | [shushu-jiuzhang-zh-en.pdf](shushu-jiuzhang-zh-en.pdf), 386 pages, with its 317 counting boards in rods and in figures, the drawings, a Chinese–English glossary, a page on the boards and the measures, and a list of the 352 passages where the print does not fit the calculation or the sense · [with the translator's notes](shushu-jiuzhang-zh-en-notes.pdf), 390 pages · on Hexagon: [2612.05880](https://hexagonmath.org/abs/2612.05880) |
| 孫子算經 *The Mathematical Classic of Master Sun* | Siku quanshu | [sunzi-suanjing-zh-en.pdf](sunzi-suanjing-zh-en.pdf), 40 pages, with a Chinese–English glossary, the measures and the counting-rod numerals · [with the translator's notes](sunzi-suanjing-zh-en-notes.pdf), 41 pages · on Hexagon: [2612.05812](https://hexagonmath.org/abs/2612.05812) |
| 算學啓蒙 *Introduction to Mathematical Studies*, Zhu Shijie (1299) | Luo Shilin's print of 1839, after the Korean one of 1660 | [suanxue-qimeng-zh-en.pdf](suanxue-qimeng-zh-en.pdf), 144 pages, with the prefaces and Luo's notes, the counting boards and the expressions in rods, the drawings, a Chinese–English glossary, the measures and the equations, and a table of the 33 passages where the print does not fit the calculation or the sense |

The appendix of each reader shows what the translator was asked, and what the old books say about some words of the preface. For three of the works it also sets passages of older English translations, by Alexander Wylie (1852) and Yoshio Mikami (1913), beside the new one; for the *Sea Mirror* and for Zhu Shijie's book we know of none.

**Corrections, a better word, or a change to the instruction for the translator: write an [issue](https://github.com/KokunoYumeto/chinese-mathematical-classics/issues).** Suggestions from people who know these works are tried out and gladly taken up.

## The readers and the files

The first four works have two readers each, Zhu Shijie's has one so far. One gives the Chinese and the English, with the commentary and the small-print notes of the source (Liu Hui; Li Chunfeng and others; Dai Zhen; the Siku editors; notes without a name). The other also has the translator's notes, which are AI writing. The Chinese is that of the edition named in the table. Where a figure in it does not add up, it stays as it is, and a note in the English beginning "this edition" says what is needed.

Each work has a folder. Zhu Shijie's was typed from the print itself, and its files are explained in [suanxue-qimeng/SOURCES.md](suanxue-qimeng/SOURCES.md). The other four have these files:

- `units-diplomatic.jsonl` and, with the translator's notes, `units.jsonl`: one passage a line, with its identifier, section, Wikisource page and revision, the punctuated Chinese and the English;
- `translation-20261224/`: how the English was made: the instruction for the translator with the glossary, the translation as the model returned it, the findings of the readers, every change that was made and why, a test of how closely the reading was done, and the explanations of some words of the prefaces in the old books (`old-readers.tsv`);
- `glossary.tsv`: the glossary of the reader as a table: Chinese, pinyin, English, remark, passages, works in English; `glossary_works.tsv` names these works; `quotations.tsv` (Zhu Shijie; for the prefaces of the others `jiuzhang-suanshu/translation-20261224/old-readers.tsv`): what the old books say about the words that carry a history, with English;
- `CORRECTIONS_20261222.tsv`: every correction of the Chinese against the print, with the reason. Its rows on the English belong to the older translation;
- `second-pass-20261129/`: the records of the reading of November 2026, with the calculations for all problems. They too belong to the older translation;
- `SOURCES.md`: the pages and revisions used, and the prints;
- `reader/`: the LaTeX source of the reader, for pdfLaTeX. The Chinese characters are drawn from `glyphs.tex`, so no Chinese font is needed. `\notestrue` in `main.tex` prints the translator's notes;
- for the *Nine Sections*, `boards.jsonl`: its counting boards as data, explained in [BOARDS.md](shushu-jiuzhang/BOARDS.md). A sign such as `⟦a026⟧` marks the place of a board in the passage.

In the data files of the *Sea Mirror* a sign such as `⟦rods: 1; -680元; 96000⟧` is an expression in counting rods: the numbers of its rows from the top, with the mark 元 or 太 where the print has it. The English gives it as a polynomial in LaTeX.

To translate a reader into another language, start from `reader/text.tex`. It holds each passage as `\Unit{identifier}{number}{Chinese}{English}`. Build a glossary with references in your language, replace the English passage by passage, for example through a batch API, and compare each passage with the Chinese. `cover.tex`, `contents.tex` and `appendix.tex` are translated in the same way. The instruction in `translation-20261224/` can be used for it.

## How the editions were made

All of this was done under the coordination of Floris Alderliefste, who takes responsibility for it.

**The Chinese.** The text comes from the transcription on Chinese Wikisource of the editions named above. In October 2026 Claude Opus 5.5 (Anthropic, effort max) punctuated it and divided it into passages; a program checked that every character of the transcription is there, in the same order. In December Claude Opus 5.6 (Anthropic, efforts max and extra high) compared it with the prints:

- *Master Sun*: the whole text was compared with the print of the Siku quanshu, and in doubtful places with the Song print. The transcription had lost words, figures and one whole question; 31 passages were corrected.
- *Nine Chapters*: each of the 1,593 places where the text differs from that of the Siku quanshu was looked up in the scans of the print. Some forty places were corrected, the words around the diagrams were added, and the thirteen diagrams were drawn anew.
- *Sea Mirror*: the transcription has empty boxes where the print has expressions in counting rods. Each of the 1,459 expressions was calculated from the text of its problem and compared with the print. The character 叀, which the transcription lacks, was put back in 341 places.
- *Nine Sections*: the transcription leaves out every counting board. The 317 boards, 4,951 numbers in 842 frames, were read in the scans of the print and calculated. The other gaps of the transcription were filled from the print, and the drawings were made anew.
- Zhu Shijie's *Introduction*: there was no text to start from that could be trusted. Claude Opus 5.6 and Claude Sonnet 5.6 (both effort low) typed every column of the print, each without the other's work; Claude Opus 5.6 (effort max) looked up every difference in two prints, read the rods, and calculated all 259 problems, the numbers in the methods and every expression in rods.

**The English.** GPT-6.2 Sol (OpenAI, reasoning effort max) translated the first four works anew from the corrected Chinese on 24 December 2026, and Zhu Shijie's book on 28 December ([how](suanxue-qimeng/translation-20261228/)). It was told how the author's voice is to be kept and given a glossary for each book; that instruction is in `translation-20261224/`. Claude Opus 5.6 (effort high) then read every passage beside the Chinese, and Claude Opus 5.6 (effort max) decided the findings, set one word for each term, wrote the glossaries, whose references were looked up on the pages named, and made the readers. To see how closely the reading was done, 258 words and numbers had been changed in the copies that were read; the readers found 257 of them, and the last was corrected as well. Some words of the prefaces, such as 神明 or 性命, have no English word of the same reach. They were settled by what the books from which they come and the commentators of these books say.

**The voice.** That translation was right, and it still read like a paper. On the evening of 24 December Gemini 4 Neon (Google, extra high effort) translated once more from the Chinese all of *Master Sun* and of the *Nine Chapters* except the prefaces, and from the two other books the passages in which somebody explains or argues, 46 of the *Sea Mirror* and 129 of the *Nine Sections*: 1,012 passages in sixteen parts. A second reader of the same model read each part beside the Chinese and said it over, aloud, wherever it sounded written. The passages 14.18 to 17.17 of the *Nine Chapters* were translated by Claude Opus 5.6 (effort medium). Claude Opus 5.6 (effort max) chose the technical words, read samples of every part beside the Chinese, and put the English into the books. A program found the names of the speakers, the marks of this edition, the counting boards and the formulas the same as before in every passage. The technical words are English now, with the pictures they have in Chinese: *moat bank*, *corner pyramid* and *turtle's forearm* for 壍堵, 陽馬 and 鼈臑, *bring into step* for 齊, *measures side by side* for 方程. The glossary in each reader has the Chinese names and says what they are. The request, the English as returned and the changes of the second readers are in `translation-20261224/spoken-voice/` of each work.

**Why we say that the print is wrong.** The Chinese keeps every reading of the print. A place is marked "this edition" when two things are settled. It was looked up in the scan, so that the fault is in the book and not in our copy. And the right reading follows from the calculation, from the same words elsewhere in the book, or from the sense; the note says what is needed. How the prints were read is told for each work in `translation-20261224/README.md`.

**What we learned.** To ask a translator for the author’s voice is not enough. The first result kept the turns of a paper: hence, thereupon, "one obtains", three thoughts in one sentence. What helped was a second reader who had to say every passage once more, as to a pupil at the counting board, and a small program that counts the words of a paper. The four works were translated in 43 parts that know nothing of each other. The same unit came back with different names in different books: 石 was *dan* in the *Nine Sections* and *shi* in the *Nine Chapters*, 匹 was *pi* in two works and *bolt* in *Master Sun*. A list of every term and unit with its English over all four works showed it. And who speaks in a note is told only by the layout of the Chinese. The names of the commentators were first carried over from the older English by program; in about fifty passages a name was missing or stood in the wrong place, until the two texts were compared name by name.

| Work | Passages | Changes to the new English |
|---|---|---|
| *Master Sun* | 166 | [65](sunzi-suanjing/translation-20261224/changes.tsv) |
| *Nine Chapters* | 685 | [109](jiuzhang-suanshu/translation-20261224/changes.tsv) |
| *Sea Mirror* | 817 | [162](ceyuan-haijing/translation-20261224/changes.tsv) |
| *Nine Sections* | 1,100 | [289](shushu-jiuzhang/translation-20261224/changes.tsv) |
| Zhu Shijie's *Introduction* | 376 | [204](suanxue-qimeng/translation-20261228/changes.tsv) |

**The older English** was made by Claude Opus 5.5 (effort max) in October 2026, read against the Chinese and corrected by GPT-6 Astra (OpenAI, ChatGPT Pro mode) on 28 and 29 November, and corrected again by Claude Opus 5.6 on 22 December. It kept close to the Chinese and read stiffly. It is in the history of this repository, last in [the version of 23 December](https://github.com/KokunoYumeto/chinese-mathematical-classics/tree/12be7cb).

## The word list, and an invitation to check it

Each book has a list of its technical words, chosen before the translation: `glossary.tsv` in its folder. It does not stand alone: [the Chinese words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/chinese.md) shows where the same word occurs in several of them, what each has for it, and why, where they differ.

Nobody behind these editions is an expert on the language. They were made by a person who checks whether things make sense, and by AI models that know something about the language and about the mathematics. If you know better, please tell us in an [issue](https://github.com/KokunoYumeto/chinese-mathematical-classics/issues): a word that is wrong or should be chosen differently, a mistake, a better way to do this. One line is enough.

## Rights

The works are in the public domain, and a faithful transcription creates no new rights in them; that of the volunteers of Wikisource is credited page by page in each `SOURCES.md`. The punctuation, the division into passages, the English translation, the glossary and the typesetting are dedicated to the public domain under [CC0 1.0](LICENSE). The outlines of the Chinese characters in `reader/glyphs.tex` come from Noto Serif CJK and, for a few rare characters, from Jigmo (CC0). The data of Noto Serif CJK remain under the SIL Open Font License 1.1, whose full text stands at the top of each of these files, and are not covered by this dedication.

---

[Sponsor this work](https://github.com/sponsors/KokunoYumeto)
