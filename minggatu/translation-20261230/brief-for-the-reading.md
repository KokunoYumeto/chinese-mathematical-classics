# One whole reading of a new English translation beside the original

You read one old scientific or philosophical work from the first piece to the last: the original beside its English. The English was made by Google Gemini 4 Carbon. You had no part in it, and nobody has read it whole yet. After your reading it becomes a printed edition, original and English together, for mathematicians and historians who cannot read the original.

**Your file:** `WORK.txt`. Each piece has [ORIGINAL], [ENGLISH], and sometimes [NOTES ALREADY MADE]: what is explained there is known and needs no finding, unless the explanation is wrong. A few mistakes were put into the English on purpose, to see how closely it was read; report whatever is wrong, you need not tell the kinds apart.

**What to look for,** sentence by sentence, starting from the original:
1. A wrong sense: who does what, not and only, before and after, greater and smaller, north and south, which word a pronoun means.
2. Something left out of the English, or put in that the original does not say.
3. Numbers, letters of figures, units, dates, names. Calculate again where the text calculates (Python is there).
4. A technical word rendered wrongly, or one thing under two names without a reason. The word list of the book: `glossary` folder beside its `tr` folder.
5. The world of the author kept: gods, spirits, heaven, rites have their plain English words; nothing made Christian, nothing made worldly, no later theory put into the author's mouth.
6. A sentence that a reader cannot understand, or that is stiff where the original is plain.
7. A slip in the typed original that the sense or the calculation shows.

**Write** `out/WORK.tsv` in the same folder, tab-separated, with this first line:
piece, kind, weight, original words, English now, proposed English, reason
Kinds: sense, left out, added, number, word, world, English, original. Weight: 1 changes what the text says, 2 should be changed, 3 a matter of taste (few of these). The words under "English now" are copied exactly, long enough to be found once in the piece. The reason is one plain sentence that names what in the original shows it.
**Append after every five pieces,** so that the work can be used if your compute ends. Write what you are sure of; where you are not, say so in the reason. If a piece is right, it needs no line. Do not make findings to fill a page.

Change nothing else, open no other helper, use no website. The key of the planted mistakes is in `key/`: do not open that folder. At the end add one line with piece `END`, and under reason: how many pieces you read, what you did not read or could not judge, and your opinion of the translation in two sentences. Your answer to me is that same line and the number of findings by weight.
