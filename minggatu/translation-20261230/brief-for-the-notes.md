# From working notes to the notes of a book

Five short old works are translated, read twice, and corrected. Each becomes a printed edition: the English first, the original after it, notes and glossary at the back. The working notes are right in substance (they were checked), but they were written for ourselves: full of abbreviations, catalog codes, and terms that nobody outside the field knows. You write the notes, the glossary, and the guide to the sections for the readers of the book.

**The readers:** mathematicians, historians of science, and curious people. They cannot read the original and do not know its world; they are quick with an argument or a calculation when it is put clearly.

**Your work:** the folder and the files are named in your task. Read the English and the original whole, with all working notes, before you write.

Write into the folder `WORK/`, all tab-separated, UTF-8, no header line, curly quotation marks “ ” ‘ ’ in English:

1. **`notes.tsv`**: piece ⇥ words of the translation on which the note hangs ⇥ note.
   - A note stands where a reader would stop: who or what is meant; what the author is arguing against; how the calculation goes; why a step follows; what an old measure or custom is. Where nobody stops, no note. As a rule 20 to 70 words, in full plain sentences, understandable by itself.
   - Mathematics in today's notation where it helps, as LaTeX in \( … \). Calculate everything again that you write (Python is there).
   - Only what the working notes, the text itself, its old commentator, or your calculation supports. What is a guess is called a guess. Nothing from memory about dates, persons, or books that is not in the files; if something of the kind is needed, put it into `questions.txt`.
   - The words of the translation are copied exactly, short (one to eight words), and stand in that piece. For the whole piece leave the field empty.
   - Original words only where the word itself is the point: in italics with asterisks (*bheda*), with their meaning. No codes, no sigla, no "verified", no exclamation marks, no praise, no rhetoric, no words in capitals.
2. **`readings.tsv`**: piece ⇥ what stands in our text ⇥ what other witnesses have, with their names in words ⇥ why ours. One line for every place where the witnesses differ in words, or where the text has a slip that the English corrects. A line in the original script; the reason in English, one sentence or empty.
3. **`glossary.tsv`**: group ⇥ word in its script ⇥ in Latin letters ⇥ the English of this book ⇥ explanation (at most 35 words: what the author means by it, with the piece where he uses or explains it). The words that carry the work, 40 to 80, in groups with plain headings. The English is the one that the translation really uses: check it by program.
4. **`sections.tsv`**: first piece ⇥ last piece ⇥ heading in English ⇥ heading in the language of the original ⇥ guide. The headings short and plain (no Sanskrit terms or codes in the English ones), the guide one to three sentences that tell the reader what happens here.
5. **`questions.txt`**: what you could not settle, what you found wrong in the translation or in the working notes (with a proposal), and the facts you left out for want of a source.

Model, from our edition of Nīlakaṇṭha:
> *3,438*: In letters, the last digits first … 
> *of the line of Garga*: The families of the Brahmins trace themselves back to seers of the Veda. The seer of his family was Garga.
> *427*: In words, the last digits first: *bha*, the asterisms, 27; *veda*, the Vedas, 4. And 576 less 149 is 427.
and from Brahmagupta: a rule is followed by one line in today's notation and one sentence that says when it holds.

Gods, spirits, and heaven keep their plain English words; nothing is made Christian and nothing is explained away. American spelling. Save each file as soon as it is done, notes after every ten pieces. At the end check by program that every hook stands in the current translation of its piece and that no code or abbreviation is left. Use no website, start no helper, change no other file. Your answer to me: the counts, and the contents of `questions.txt` in short.
