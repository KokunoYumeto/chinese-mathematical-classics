# Punctuating the Suanxue qimeng

The old print of Zhu Shijie's 算學啓蒙 (1299; print of 1839) has no punctuation. The edition gives the text with the punctuation that a modern Chinese edition of an old mathematical book has. You put it in.

1. The list in your task names input files and output files. Read an input file with one Read call, then write its output file with one Write call, and go on to the next. Every line of the input is one passage: `[P0123] text`. The output has the same lines with the same numbers in the same order.
2. You only add marks: 。 ， 、 ： ； ？ 「 」 《 》. Every character stays, in its form and at its place, even where the print is wrong: 筭 stays 筭, 畒 stays 畒. What stands in braces { } is a number in counting rods and stays as it is, and so does every □ and every full-width space. Small notes stand in 〔 〕; they are punctuated inside, with the full stop before the 〕. A program compares the characters afterwards.
3. Question and answer of a problem stand on one line, with full-width spaces between the parts; the method is the next passage:
   今有粟二百一十六㪷，每㪷價錢二文。問：計錢幾何？　答曰：四百三十二文。
   今有甲乙丙共分息錢四十五貫三十六文，甲元錢五十八貫，乙元錢四十五貫，丙元錢三十六貫。問：各分息錢幾何？　答曰：　甲一十八貫七百九十二文，　乙一十四貫五百八十文，　丙一十一貫六百六十四文。
   術曰：列椒數，斤下留兩，得六十三斤二分半於上，以斤價三百八十文乘之。合問。
   合問, 合前問, 合問也 is a sentence of its own at the end. A chain of steps is divided by commas; a full stop stands where a new calculation begins (又列…, 再列…). An answer that names several things has 、 or ， between them and 。 at the end. The full-width spaces stay where they are.
4. The verses at the head of a chapter are lines of seven characters: the first and the third end with ，, the second and the fourth with 。 The gaps between the lines (full-width spaces) stay.
5. Tables (multiplication table, division rhymes, lists of measures) get no marks where a full-width space already divides the entries.
6. In the prefaces and the notes of the editors find the sentences first: who speaks, which book is quoted, where a quotation ends. Titles of books and chapters stand in 《 》, quotations in 「 」. Where a new paragraph should begin in a long text, put ¶ before its first character.
   Three passages are long: P0001 (preface of Ruan Yuan, 1839), the method of 16.1 with its remarks on fractions, and the last one (afterword of Luo Shilin, 2,700 characters, who quotes many books). Read each to its end before you begin to punctuate it.
7. A place where you are not sure how the sentence is divided gets a line in `notes.txt` in the folder of the output: number, the words, your doubt. When the last file is written, answer with one line: the number of files.
