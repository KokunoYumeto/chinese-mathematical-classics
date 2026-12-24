# How the English of December 2026 was made

GPT-6.2 Sol (OpenAI, reasoning effort max) translated the corrected Chinese of the Nine Chapters anew on 24 December 2026, in 11 parts, through the batch API. Claude Opus 5.6 (Anthropic, effort high) read the whole translation beside the Chinese, sentence by sentence. Claude Opus 5.6 at effort max decided what was to be changed, and set the names of the commentators, the marks of this edition and the counting-rod expressions.

| File | Content |
|---|---|
| `instruction.txt` | What the translator was told. The glossary at its end is that of the whole book; each part was sent with the lines whose words occur in it. |
| `brief-for-the-readers.md` | What the readers were told. |
| `english-as-returned.jsonl` | The translation as the model gave it, one passage a line. `\Com{...}` marks what stands in small print. |
| `findings-of-the-readers.tsv` | 67 findings of the readers, with their proposals. Some were not followed. |
| `changes.tsv` | 109 changes that were made: the words before and after, and the reason. "reader" stands for a finding of the readers, the rest was found in checks of the whole book. |
| `old-readers.tsv` | Words of the four prefaces, explained by the books from which they come, by the commentators of these books, and by the *Shuowen*, a dictionary of the year 100: the Chinese, where it stands, the page on which it was read, and an English translation. |
| `prefaces-instruction.txt`, `prefaces-verses-instruction.txt` | On 24 December the prefaces of the four works were translated again for comparison, with these explanations beside them, and the verses of Qin Jiushao, with the question which older book each line quotes. What was asked. |
| `prefaces-for-comparison.txt` | What came back, two translations of each by Claude Opus 5.6 (the prefaces at effort medium, the verses at effort high). The words were settled after them; the changes are in `changes.tsv`. |
| `spoken-voice/` | The second translation, by Gemini 4 Neon (Google, extra high effort), on the evening of 24 December: everything but the preface; the passages 14.18 to 17.17 are by Claude Opus 5.6 (effort medium). `request.txt` is what the translator was told, `english-as-returned.tsv` the English after the second reading, `second-reading.tsv` the changes of the second reader. The English of the book follows it; the names of the commentators and the marks of this edition were put in by program. |
| `test-with-planted-changes.tsv` | To see how closely the reading was done, 66 words or numbers had been changed in the copies that were read. The readers knew that there were such changes, but not where or how many. They found all of them. |

## Why we say that the print is wrong

The Chinese keeps every reading of the print. A place is marked "this edition" when two things are settled. It was looked up in the scan, so that the fault is in the book and not in our copy. And the right reading follows from the calculation, from the same words elsewhere in the book, or from the sense; the note says what is needed. Each of the 1,593 places where the text differs from that of the *Siku quanshu* was looked up in the print, 125 of its pages were read whole, and every place of the list was seen there. The table at the end of the reader gives the calculation for each of the 52 passages.

The English of October and November 2026 is in the history of this repository, in the version of 23 December 2026.
