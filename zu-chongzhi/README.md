# 祖沖之 · Zu Chongzhi, *A New Reckoning of the Heavens* (462)

> **How the English was checked.** The memorial and the debate were translated by Google Gemini 4 Carbon (effort high) in December 2026. Claude Opus 5.6 (effort high) read all of it beside the Chinese; eight mistakes had been hidden in the copy to measure the reading, and all eight were found. The rules and tables were translated by Claude Opus 5.6 (effort extra high) and rebuilt as a program that gives back their numbers. Claude Opus 5.6 (effort max) read the whole once more, compared it with other copies and with the work of other scholars, and translated the later reports. Corrections are welcome in the [issues](https://github.com/KokunoYumeto/chinese-mathematical-classics/issues).

[PDF, Chinese and English](../zu-chongzhi-zh-en.pdf), 86 pages

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Zu_Chongzhi_A_New_Reckoning_of_the_Heavens_Chinese_and_English.epub) (EPUB, 0.3 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Zu_Chongzhi_A_New_Reckoning_of_the_Heavens_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

In 462 an official of thirty-three handed the emperor of China a new astronomical system. He had measured the shadow at the winter solstice himself, had made the year shorter and the cycle of leap months finer, and, as the first to do so, had let the solstice move slowly backward among the stars. The emperor's favorite, Dai Faxing, called it an attack on what the ancients had fixed for all time. Zu Chongzhi answered him point by point. The *Book of Song* has kept the whole debate, and with it every rule and table of the system. This edition has everything of his that stands there, and from three other histories his value of π, his life, and the later fate of the system. 297 notes explain names and words and calculate the numbers again, so that it can be read without any knowledge of Chinese.

Some places to begin with:

| Passages | |
|---|---|
| 1–5 | The memorial: what is wrong with the calendar, and what he changes |
| 9–14 | Dai Faxing's case |
| 22–23 | Four eclipses of the Moon show where the Sun stood, and decide the first question |
| 28–29 | How to find the hour of the winter solstice from three shadows |
| 6.1–6.29 | The whole system: new moons, solstices, the uneven motion of the Moon, eclipses, the five planets. One example, the year 463, runs through the notes. |
| 41 | How large is the circle? 3.1415926 < π < 3.1415927, and 355 to 113 |
| 42–46 | His life: a carriage that always points south, a boat, water mills, a lost book |
| 47–48 | How the system came into use ten years after his death |

## Who worked on these texts before

In Chinese, Yan Dunjie (嚴敦傑) collected and explained the scientific works of Zu Chongzhi: 《祖沖之科學著作校釋》, written until 1957, printed in 2000 and again in 2017. We have not seen it. In English, Yoshio Mikami told in 1913 what the histories say about him, Akira Kobori translated the passage on the circle (*Dictionary of Scientific Biography*, 1976), Daniel Patrick Morgan discusses the memorial and the debate in "[The Annual Difference](https://doi.org/10.3390/rel15010070)" (2024), and the [biography at the MacTutor archive](https://mathshistory.st-andrews.ac.uk/Biographies/Zu_Chongzhi/) has three sentences of the debate in English. In Japanese, Keizō Hashimoto went through both with quotations (1979). A translation of the whole memorial, the rules, or the debate into English or another Western language is not known to us; searched on 30 December 2026.

## What is here

| File | |
|---|---|
| [passages.tsv](passages.tsv) | the 77 passages: number, source, Chinese, English |
| [tables.json](tables.json) | the tables of the Moon, of its distance from the Sun's path, and of the 24 solar terms, in Chinese and English; and the stages of the five planets, put into a table by us |
| [notes.tsv](notes.tsv) | 297 notes, each with the words on which it hangs |
| [readings.tsv](readings.tsv) | 101 places where the copies differ, or where a number is wrong |
| [glossary.tsv](glossary.tsv) | 94 words |
| [sections.tsv](sections.tsv) | the 32 sections with their guides |
| [calculation/](calculation/) | the system as a program (`system_462.py`; Python with numpy and pyerfa) and what it gives |
| [reader/](reader/) | the LaTeX source of the book; compile `main.tex` with pdfLaTeX, three times |
| [translation-20261230/](translation-20261230/) | how the English was made: instructions, findings of the reader, every change |

To translate the book into another language, start from `passages.tsv` and `notes.tsv`; in the LaTeX source the texts stand in `body.tex`, `notes.tex`, `words.tex`, `readings.tex`, `front.tex`, and `backmatter.tex`.

## What the calculation showed

- The four columns of the Moon's table and the 48 star positions each follow from a formula and come out to the last digit. In this way, and by adding up, 21 wrong or missing numbers of the two manuscripts could be set right.
- For the 309 new moons of the years 450 to 474, the system with its table of the Moon is off by 3.1 hours as a rule and by 5.1 at most. It gives the right day 281 times; the average new moon alone does so 228 times.
- In the years 430 to 479 the Moon was eclipsed 80 times in the full shadow of the Earth. The rule announces all of them, and 25 more that did not come about.
- The month is right to a quarter of a second. The year is 44 seconds longer than the average year of the seasons at that time.
- In the manuscripts the eclipse of 8 January 437 happens "at midnight." By calculation it was at its height at about 7:40 in the evening, and the report of the court astronomers in the chapter before says "at the third call of the first watch."

## Where the Chinese comes from

The *Book of Song* (宋書), chapter 13, follows the copy of the Complete Library of the Four Treasuries made for the Chizaotang (1778), compared with the copy of the Wenyuan Pavilion (1782); photographs of both are in the Internet Archive (items `06079135.cn` and `06058834.cn`). Beside them were read the *Book of Southern Qi* (南齊書), chapter 52, and the punctuated text of [Chinese Wikisource](https://zh.wikisource.org), whose notes report the corrections of modern editors; what they correct is named in `readings.tsv`. The later reports come from the *Book of Sui* (隋書), chapters 16 and 17, the *Book of Southern Qi*, chapter 52, and the *History of the Southern Dynasties* (南史), chapter 72, after Chinese Wikisource, compared with the copy of the Wenyuan Pavilion.

## Rights

The old histories are in the public domain. Where we hold rights, in the AI-produced translation, notes, corrections, programs, and typesetting, they are dedicated to the public domain under [CC0 1.0](../LICENSE). The outlines of the Chinese characters in `reader/sa-glyphs.tex` come from Noto Serif CJK, whose data stay under the SIL Open Font License 1.1 (its text stands in that file), and for a few rare characters from Jigmo (CC0).

Generated under the coordination of Floris Alderliefste. Memorial and debate: Chinese text transcribed from the two manuscripts and compared, glossary, calculations, and first English translation by Google Gemini 4 Carbon (effort high); English read beside the Chinese by Anthropic Claude Opus 5.6 (effort high). Rules and tables, and the notes: Claude Opus 5.6 (effort extra high). Later reports, comparisons, corrections, and typesetting: Claude Opus 5.6 (effort max).
