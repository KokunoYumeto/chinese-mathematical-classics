# Reading the English of Zhu Shijie's *Introduction to Mathematical Studies* beside the Chinese (28 December 2026)

You read the whole English translation of 算學啓蒙 (1299, in the print of 1839 with its prefaces, notes and afterword) beside the Chinese, passage by passage, and report what has to be mended. The English is new and good as it stands; most passages need nothing. A few passages contain a mistake that was put in on purpose, to see how carefully they are read.

## The files
`tr/read/part_1.txt` to `part_7.txt`, together 668 passages; `tr/read/GLOSSARY.txt`, the words of the book, first what the old Chinese books say about the loaded words, then the technical terms with their English.
- `[P0253] gate 8, problem 2` is the number of a passage and its place.
- `C:` is the Chinese, checked character by character with the print. 〔…〕 is what the print has in small characters. `{{T2: 92*x - x**2}}` is an expression laid out in counting rods, read as a polynomial for you; `{{B1: 3 元酒;3 不足 | 32 元酒;2 有餘}}` is a drawing of the counting board, its columns from right to left (the first is the right column), each with its numbers from top to bottom and the words beside them. In the English only the marks `{{T2}}` and `{{B1}}` stand.
- `E:` is the English you check. `\Com{…}` is small print. ` / ` separates the lines of a verse. `[this edition: …]` is a remark of ours at a place where the print itself is wrong; the English before it says what the print has. Check that what the remark says is right.

## What you report, by kind
- `meaning`: the English says something else than the Chinese: another meaning, another number, "divide" for "multiply", dividend for divisor, breadth for length, greater for smaller, a condition or a negation lost or added, words of the original left out, something added that is not there, a remark attached to the wrong thing.
- `term`: a technical term that differs from the glossary, or two English words for one term in the same book.
- `unclear`: a sentence that a mathematician who knows no Chinese has to read twice, or English that follows the Chinese word by word.
- `voice`: the author himself speaks (a judgment, a doubt, a dry remark, a compliment) and the English only reports it, or it sounds stiffer or looser than he does.
- `slip`: a place where the Chinese itself cannot be right (a number, a word, a unit) and no remark of ours stands there. Column 4 then has what is needed.

## Rules for a new text
It is finished English that can be put in place of the old text as it is. It is at least as easy to understand at the first reading as the old one. It changes nothing that was right. American spelling. No explanation is added and no bracket. **Mistakes of the original stay as they are**: a wrong number or a wrong word that already stands in the Chinese is translated as it stands; report it as `slip`. The figures of the English (1,640; 3/7; 5 3/7) are the numbers that the Chinese writes in characters; numbers of things counted stand in figures, small numbers in the prefaces and the afterword in words. A row that only exchanges one correct word for another is of no use. If you are not sure that the new text is better, leave it out.

## Your answer
Write one file for each part, `tr/read/rows_1.tsv` to `rows_7.tsv` (UTF-8, no heading), five columns separated by TAB:
`P0253<TAB>kind<TAB>the old English, copied character for character, long enough to occur only once in the passage<TAB>the new English<TAB>reason in at most twelve words`

Work part by part: read the whole part first with the Read tool (in several pieces if it is long), then compare every passage with the Chinese, sentence by sentence and number by number; write the file of this part; then take the next part. Do not write a program to do the comparing. Open no other files than the ones named here, change nothing else, start no further agents. At the end answer in a few lines: how many rows of each kind in each part, and what you would tell the person who puts the text into the book. Say openly if you could not read a part or a passage as carefully as the rest.
