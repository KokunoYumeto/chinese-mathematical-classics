# The instruction for the rules and tables (30 December 2026)

Zu Chongzhi's astronomical system of 462 (大明曆) stands in the Book of Song (宋書), juan 13: first his memorial, then the constants, then the rules of calculation with the tables of the Sun, the Moon, and the five planets, then the debate with Dai Faxing. Our edition (Chinese and English, 40 passages P01 to P40) has the memorial, the constants (P06), the last sentence of the system (P07), and the debate, but it leaves out all the rules and tables between P06 and P07. You supply them, so that the book is complete.

- Pictures of two manuscripts of the imperial library, half leaf by half leaf: `pages_B/` (our base text; the part goes from about B_058 to B_095) and `pages_A/`.
- The punctuated text of Chinese Wikisource: `text/songshu_13_wikisource.txt` (the part begins after 上元甲子至宋大明七年 … 差率三十九 and ends before 上元之歲，歲在甲子; it has the notes of the modern editors in <ref>: read them, do not copy them).
- What exists: `tr/translation.tsv` (the English of the book, its words are the standard for yours), `tr/notes.tsv`, `calc/` (the constants recalculated), `glossary/pre_translation_glossary.tsv`.

Do this:
1. **Text.** Establish the Chinese of this part from the two manuscripts, with the punctuation of our other passages; take the Wikisource text as a guide and look at every number in both pictures. Keep what the base text has; write differences of the witnesses, and numbers that the calculation shows to be wrong, into a list.
2. **English,** passage by passage, in the plain voice of our translation: each rule so that a reader could carry it out. Technical words as in the book: *du*, Era Divisor, Rule Years, solar term, and so on. Nothing left out, nothing added; what has to be supplied stands in square brackets.
3. **Tables** (the 24 solar terms with shadow lengths, day and night marks, and the stars at dusk and dawn; the 28 days of the Moon's motion; the latitude table; the planets) cell by cell, in Chinese and English.
4. **Calculation.** Program the system and run it: the winter solstice and the new moons for 462 and 463, the true new moons with the Moon's table, the four lunar eclipses that he names (436, 437, 451, 459), the synodic periods of the planets in days, each compared with modern values. The tables have to agree with the constants; where they do not, find out which figure is wrong.
5. **Notes** for readers (mathematicians, historians without Chinese): what each rule does, in today's notation, short and plain.

Write into the same folder:
- `tr/system.tsv`: the same columns as translation.tsv (paragraph_id S01, S02 …; section in Chinese; speaker 祖沖之; locator in the base text; Chinese; English). A table is a passage of its own with the text `@table:NAME`.
- `tr/system_tables.json`: {NAME: {"title_zh", "title_en", "head_zh": […], "head_en": […], "rows_zh": [[…]], "rows_en": [[…]], "note": "…"}}
- `tr/system_readings.tsv`: passage, our text, other witness or right number, reason.
- `calc/system_462.py` and `calc/system_462_report.md` (what was calculated, with the results).
- `notes_system.tsv` and `sections_system.tsv`, in the form described in `BRIEF_NOTES.md` (read it: it says how notes are written).
Save after every few passages. Change nothing else, use no website, start no helper. Your answer to me: number of passages, tables, and characters; the numbers that are wrong in the witnesses; how well the system agrees with the sky; and what stayed doubtful.
