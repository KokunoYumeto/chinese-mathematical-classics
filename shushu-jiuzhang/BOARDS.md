# The counting boards of the Nine Sections as data

`boards.jsonl` holds the 317 counting boards of the print (Siku quanshu, Wenyuan copy, volume 797 of the reprint), one board a line. The electronic transcription on Chinese Wikisource leaves them out; they were read in the page images in December 2026 by Claude Opus 5.6 (Anthropic, effort extra high), and all that can be calculated were calculated. In `units.jsonl` and `units-diplomatic.jsonl` a sign such as ⟦a026⟧ marks the place of the board a026 in the passage.

| Key | What it holds |
|---|---|
| `id`, `unit` | the name of the board and the passage it belongs to |
| `pages` | where it stands: page of the DjVu file of volume 797 on Wikimedia Commons and of the scans on archive.org |
| `title` | the heading in the print and its English, if it has one |
| `frames` | the frames in the order of reading; each has `rows` from top to bottom, with cells from left to right as on the page, and, if the print has a sentence under the frame, `zh` and `en` |
| a cell | `n`: the number in rods, in ordinary digits, as the print has it, with a point where the text gives a decimal place; `label` and `unit`: the words beside it, with `label_en` and `unit_en`; `shift`: the number stands so many places further left (in a written multiplication or division) |
| `rules` | rows of a frame with a horizontal line under them, counted from 0 |
| `lines` | the dotted lines between numbers: `[[frame, row, cell], [frame, row, cell], meaning]`, counted from 0 |
| `explain` | how the board is to be read, by this edition |
| `check` | what was calculated, and where the print differs from it |
| `mark` | the line printed under the board where the print has a wrong number or word; frames and rows are counted from 1, with the row of headings |

The data are dedicated to the public domain under CC0 1.0.
