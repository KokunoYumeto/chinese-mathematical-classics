# Tables as cells, and a clean text (30 December 2026)

The five short works are printed whole: every table that stands in the old book stands in ours, in the original and in English. The builder (`small.py`) sets them from one file for each work, `small/WORK/tables.json`. This page says how the file looks and how the text around the tables looks.

## The text
- The text has what the author wrote, and nothing of our workshop: no page codes, no names of our copies, no descriptions like "column headers (22 columns)", no "verified correct". What a reader needs to understand a table goes into the notes; what a copy has otherwise goes into `readings.tsv`.
- What the author himself added in the margin or between the lines with the sign "correct" belongs to his sentence and stands in it without a remark; `readings.tsv` gets a line ("added in the margin"). A real side note of his stays as "(Side note of the author: …)".
- Whatever is ours in the text stands in square brackets. Beside a number the brackets hold the right value where the old book has a slip.
- A table is called by a line of its own in both columns, original and English: `@table:NAME`. Several lines in one cell of the .tsv are divided by the two characters \n.

## tables.json
```
{ "NAME": {
   "title_en": "…", "title_or": "…",              what stands over the table; may be empty
   "cols": [ {"w": 0.08, "a": "r"}, … ],          one entry for each column: width as a part of the text width (all together at most 1), and l, c or r
   "head_en": ["…", …], "head_or": ["…", …],      may be [] if the old table has no heads
   "rows_en": [ ["…", …], "---", {"span": "…"}, … ],   a row is a list of cells; "---" is a rule; {"span": "…"} a line across the whole table
   "rows_or": [ … the same rows in the original … ],
   "note_en": "…",                                  a short remark under the table, only if it is needed
   "small": true                                    for wide tables with many columns: set in small figures
} }
```
Empty cells are "". Inside a cell *italics* and formulas \( … \) are allowed. The order of columns in the English is from left to right; for Arabic originals `rows_or` have the same order as `rows_en`, and the builder turns the table round.

## Before you report
- Every number in every table is calculated or compared with the picture again; say which.
- Every hook in `notes.tsv` stands in the present English (a small program tells you).
- Keep a copy of each file before you change it in `books/read_gemini/before/` under a new name (`WORK_third_…`). Delete only what you made yourself.
