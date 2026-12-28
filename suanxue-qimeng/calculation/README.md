# The calculation

Every problem of the book, worked out from the numbers of its question, and compared with the answer of the print. Run `python calc/run.py` in this folder (Python 3, nothing to install; `tools/equations.py` needs numpy).

- `calc/g01_04.py` to `calc/g21.py`: the problems of the twenty gates and the two of Yang Hui; `calc/g00_tables.py`: the tables and rates of the Essentials.
- `calc/steps.py`, `calc/count_steps.py`: the numbers in the methods.
- `tools/equations.py`: the 29 equations with an unknown, with all their positive roots.
- `text/`: the columns of the print, one file for each half-leaf; `tools/units.py` puts them together to the paragraphs in `work/`.

383 results are compared and 381 agree. The two others: in the rhyme for division (E.2) the print has 四一二十一 where 四一二十二 is needed, and in 7.2 the question has 35 wen while the method and the answer are for 25. The expressions in rods that differ in a sign or a figure are listed with the other places in `../places-where-the-print-does-not-fit.tsv`.
