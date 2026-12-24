# Reading the new English of the four Chinese classics beside the Chinese (24 December 2026)

You read an English translation of a Chinese mathematical book beside the original, passage by passage, and report what has to be mended. The English is new and good as it stands; most passages need nothing. A few passages contain a mistake that was put in on purpose, to see how carefully they are read.

## The file
- `[P0253] ceyuan-010.5` is the number of a passage and its name in our edition.
- `C:` is the Chinese. `\Com{...}` is commentary that the old books print in small characters. `{{T155: $x^{2}$}}` is an expression laid out in counting rods, already read as a polynomial for you; in the English only its mark `{{T155}}` stands. `{{B:a112}}` is a drawing of the counting board.
- `E:` is the English you check.
- `M:` stands only where our edition has a correction mark in this passage: the number of the mark, its text, and the end of the sentence it stood in, in our older English.

## What you report, by kind
- `meaning`: the English says something else than the Chinese: another meaning, another number, "divide" for "multiply", dividend for divisor, base for altitude, greater for smaller, a condition or a negation lost or added, words of the original left out, something added that is not there, a remark attached to the wrong thing.
- `term`: a technical term that differs from the glossary (`GLOSSARY` in the request file named in your task), or two English words for one term in the same book.
- `unclear`: a sentence that a mathematician who knows no Chinese has to read twice, or English that follows the Chinese word by word.
- `voice`: the author himself speaks (a judgment, a doubt, a sigh, a dry remark) and the English only reports it, or it sounds stiffer or looser than he does.
- `mark`: where a correction mark of `M:` goes in the new English.

## Rules for a new text
It is finished English that can be put in place of the old text as it is. It is at least as easy to understand at the first reading as the old one. It changes nothing that was right. American spelling. No explanation is added and no bracket. **Mistakes of the original stay as they are**: a wrong number or a wrong word that already stands in the Chinese is translated as it stands (that is what our correction marks are for), so it is no finding. The figures of the English (1,640; 3/7; 5 3/7) are the numbers that the Chinese writes in characters. A row that only exchanges one correct word for another is of no use. If you are not sure that the new text is better, leave it out.

## Your answer
Write one file for each part, `read/rows_KEY_NN.tsv` (UTF-8, no heading), five columns separated by TAB:
`P0253<TAB>kind<TAB>the old English, copied character for character, long enough to occur only once in the passage<TAB>the new English<TAB>reason in at most ten words`
For a correction mark: `P0253<TAB>mark<TAB>the words of E after which the mark belongs, copied character for character, long enough to occur only once in the passage<TAB>the number of the mark, for example M17<TAB>`. The mark goes right after the word or number it corrects. Every mark of the part gets a row; if its place no longer exists in the new English, write `none` in the third column and say why in the last.

Work part by part: read the whole part first with the Read tool, then compare every passage with the Chinese, sentence by sentence and number by number; write the file of this part; then take the next part. Do not write a program to do the comparing. Open no other files than the ones named in your task, change nothing else, start no further agents. At the end answer in a few lines: the parts, how many rows of each kind, and what you would tell the person who puts the text into the book.
