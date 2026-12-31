# 明安圖 · Minggatu, *Swift Methods for Circle-Division and Precise Rates* (割圜密率捷法, 1774)

> **How the English was checked.** Two AI models typed the 314 pages of the print of 1839 independently of each other. Google Gemini 4 Carbon (effort high) settled their differences and made the first translation in December 2026. Claude Opus 5.6 (effort high) read all of it beside the Chinese; eighteen mistakes had been hidden in the copy to measure the reading, and seventeen were found. Claude Opus 5.6 (effort extra high) typed all calculations as tables and calculated their 4,399 numbers again. Claude Opus 5.6 (effort max) drew the figures, gave the same thing the same name throughout, and set the book. Corrections are welcome in the [issues](https://github.com/KokunoYumeto/chinese-mathematical-classics/issues).

[PDF, Chinese and English](../minggatu-zh-en.pdf), 284 pages · on Hexagon: [2612.12774](https://hexagonmath.org/abs/2612.12774)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Minggatu_Swift_Methods_for_Circle_Division_Chinese_and_English.epub) (EPUB, 0.8 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Minggatu_Swift_Methods_for_Circle_Division_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

How long is an arc when only its chord is known, and how long is the chord when only the arc is known? Around 1701 the French Jesuit Pierre Jartoux brought to Beijing three rules that answer such questions with multiplying, dividing, and adding alone, as closely as one likes. Nobody there was told why they are true. Minggatu, a Mongol at the office of the court astronomers, thought about it for more than thirty years. He divided an arc into two, three, four, and five parts, then into ten, a hundred, a thousand, and ten thousand, and each time he wrote the chord of the whole by means of the chord of one part. In the numbers he saw what is left when the parts become smaller and smaller without end. So he came to the three rules on a way of his own, and to six more. His pupils finished the book in 1774; it was printed in Yangzhou in 1839. Here it is complete, with the prefaces, the postscript, 28 figures, and all calculations as 208 tables. 251 notes explain it and give every rule in today's notation.

Some places to begin with:

| Passages | |
|---|---|
| 1 | His pupil tells how the book came to be |
| 9–19 | The nine rules |
| 23–28 | The sine of 43°21′50″ to seven figures, without a table |
| 34b–38 | From the ecliptic to the equator: the place of Venus |
| 42 | How he found the explanation |
| 43–49 | The chord of a double arc as an endless series; the numbers 1, 1, 2, 5, 14, 42, 132, which are named today after Catalan |
| 74–80 | The passage to the limit: 24, 80, 168, … |
| 81–89a | The series turned around |
| 89b–90 | From the chord to the sine, with one figure |
| 122–125 | The postscript of 1839 on Chinese and European mathematics, and five misprints in the tables of logarithms |

## Who worked on this text before

Luo Jianjin (羅見今) has translated the book into modern Chinese, with notes (《割圓密率捷法》譯注, 1998); it was he who in 1988 recognized the Catalan numbers in it. Catherine Jami has written a study in English ("[Western Influence and Chinese Tradition in an Eighteenth Century Chinese Mathematical Work](https://doi.org/10.1016/0315-0860(88)90024-9)," 1988) and a book in French (*Les Méthodes rapides pour la trigonométrie et le rapport précis du cercle (1774)*, 1990). Yoshio Mikami explained the method in English in *The Development of Mathematics in China and Japan* (1913, pp. 144–148). Of these we could read only the last. More names stand in the book. A complete translation into English is not known to us; searched on 30 December 2026.

## What is here

| File | |
|---|---|
| [passages.tsv](passages.tsv) | the 134 passages: number, part, pages of the print, Chinese, English. `@table:…` and `@figure:…` stand where a table or a figure stands |
| [tables.json](tables.json) | the 208 tables, cell by cell, in Chinese and English, with the right number in brackets where the print has a slip |
| [figures/figures.py](figures/figures.py) | the 28 figures, calculated from the constructions in the text; it writes them as TikZ, with Latin letters or with the old signs |
| [notes.tsv](notes.tsv) | 251 notes, each with the words on which it hangs |
| [readings.tsv](readings.tsv) | 106 places where the print has a slip or a gap |
| [glossary.tsv](glossary.tsv) | 78 words |
| [sections.tsv](sections.tsv) | the 36 sections with their guides |
| [calculation/](calculation/) | the program that calculated every table and every number of the text again (`python verify_minggatu.py checked_tables.json checked_translation.tsv`), and its report; [forty_figures.py](calculation/forty_figures.py) on the circumference in passage 5 |
| [reader/](reader/) | the LaTeX source of the book; compile `main.tex` with pdfLaTeX, three times |
| [translation-20261230/](translation-20261230/) | how the English was made: instructions, findings of the readers, every change |

To translate the book into another language, start from `passages.tsv` and `notes.tsv`; in the LaTeX source the texts stand in `body.tex`, `notes.tex`, `words.tex`, `readings.tex`, `front.tex`, and `backmatter.tex`.

## What the calculation showed

- All last lines of the great tables are right, for the chord down to a number of 52 figures, with one exception: in Book 4 a zero is lost in the eleventh term for a thousand parts (leaf 18), and the wrong number runs on into the tables for ten thousand parts. The quotients that Minggatu needs do not change.
- In 94 cells the print has a slip that the next line does not take over; most are wrong signs, or a figure or a denominator that was cut wrongly.
- In the longitude of Venus (passage 38) a cosine is miscalculated, and the result comes out ten seconds too small.
- Zhu Xiaoliang's forty figures of the circumference in the preface of 1839 are right for 24 decimals and wrong from the 25th on. One slip in one term of the rule does not explain it ([forty_figures.py](calculation/forty_figures.py) tries them all).
- Luo Shilin's five corrections to the printed logarithms are right to within three units of the last place.

## Where the Chinese comes from

The first print, 4 books, by Cen Jiankong of Shiliang, Yangzhou 1839, with a preface of 1840, in the copy of Peking University Library; photographs in the Internet Archive, items `02094101.cn`, `02094102.cn`, and `02094103.cn`. The Chinese has no punctuation, as in the print.

## Rights

The text is in the public domain. Where we hold rights, in the AI-produced translation, notes, tables, figures, programs, and typesetting, they are dedicated to the public domain under [CC0 1.0](../LICENSE). The outlines of the Chinese characters in `reader/sa-glyphs.tex` come from Noto Serif CJK, whose data stay under the SIL Open Font License 1.1 (its text stands in that file), and for a few rare characters from Jigmo (CC0).

Generated under the coordination of Floris Alderliefste. Chinese text transcribed twice from the print: Anthropic Claude Opus 5.6 and Claude Sonnet 5.6 (effort low). Differences settled, glossary, first English translation: Google Gemini 4 Carbon (effort high). Reading of the English beside the Chinese: Claude Opus 5.6 (effort high). Tables, calculations, notes, glossary: Claude Opus 5.6 (effort extra high). Figures, wording, corrections, typesetting: Claude Opus 5.6 (effort max).
