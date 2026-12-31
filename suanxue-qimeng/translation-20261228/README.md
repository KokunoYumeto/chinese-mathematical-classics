# How the English of the *Introduction to Mathematical Studies* was made

GPT-6.2 Sol (OpenAI, reasoning effort max) translated the whole book, with its prefaces, the notes on mistakes and the afterword, from the Chinese on 28 December 2026, in nine parts through the batch API. Claude Opus 5.6 (Anthropic, effort max) then compared every part with the Chinese, set one word for each term, and settled what the nine parts, which know nothing of each other, had put in different ways. Claude Opus 5.6 (effort medium) read the finished English beside the Chinese from beginning to end.

| File | Content |
|---|---|
| `instruction.txt` | What the translator was told: the prompt for old works of 24 December 2026 with what the old Chinese books say about the loaded words, and the glossary of this book. As tables with English: `../quotations.tsv` and `../glossary.tsv`. |
| `english-as-returned.jsonl` | The translation as the model gave it, one paragraph a line. `\Com{...}` marks what stands in small print, `{{T1}}` an expression in counting rods, `{{B1}}` a counting board. |
| `changes.tsv` | The 204 paragraphs that were changed, before and after, with the reasons. |
| `later-changes.tsv` | The sentences changed since 29 December 2026, each with its reason: among them the words that now have the same English in all the Chinese books of this repository. |
| `notes-of-the-translator.tsv` | 147 remarks of the translator: doubts, terms, and places where the text seemed wrong. Some of them were mistaken. |
| `brief-for-the-reader.md` | What the reader of the finished English was told. |
| `test-with-planted-changes.tsv` | To see how closely the reading was done, 42 words and numbers had been changed in the copy that was read. The reader found all of them. |
| `findings-of-the-reader.tsv` | What the reader found besides. |

The numbers of the paragraphs are those of `paragraphs-of-the-print.jsonl`.
