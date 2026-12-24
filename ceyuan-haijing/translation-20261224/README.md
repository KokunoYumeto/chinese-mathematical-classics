# How the English of December 2026 was made

GPT-6.2 Sol (OpenAI, reasoning effort max) translated the corrected Chinese of the Sea Mirror anew on 24 December 2026, in 11 parts, through the batch API. Claude Opus 5.6 (Anthropic, effort high) read the whole translation beside the Chinese, sentence by sentence. Claude Opus 5.6 at effort max decided what was to be changed, and set the names of the commentators, the marks of this edition and the counting-rod expressions.

| File | Content |
|---|---|
| `instruction.txt` | What the translator was told. The glossary at its end is that of the whole book; each part was sent with the lines whose words occur in it. |
| `english-as-returned.jsonl` | The translation as the model gave it, one passage a line. `\Com{...}` marks what stands in small print. |
| `findings-of-the-readers.tsv` | 41 findings of the readers, with their proposals. Some were not followed. |
| `changes.tsv` | 161 changes that were made: the words before and after, and the reason. "reader" stands for a finding of the readers, the rest was found in checks of the whole book. |
| `test-with-planted-changes.tsv` | To see how closely the reading was done, 66 words or numbers had been changed in the copies that were read, without a word to the readers. They found 65; the other was corrected as well. |

The English of October and November 2026 is in the history of this repository, in the version of 23 December 2026.
