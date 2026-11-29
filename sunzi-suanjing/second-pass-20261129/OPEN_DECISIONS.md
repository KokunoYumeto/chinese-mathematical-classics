# Editorial decisions

## D01 — One stream and scope
All 166 units are reviewed by the same model in order; no subagents or parallel readers are used. Computation is distinguished from historical or philological claims merely read. Source witnesses are the supplied revision and files; no alternative edition is silently substituted.

## D02 — SOURCES.md and the no-unchanged-files rule
The requested SOURCES.md is retained with its original attribution verbatim and augmented with audit provenance and checksums. Unmodified input files and the source archive are excluded from returned archives. The original credit and rights paragraphs in the reader are retained verbatim.

## D03 — Parenthesized editorial notes
The supplied source and Chinese units use full-width parentheses for 案 notes, not angle brackets, in numerous places. These are editorial notes. Preserve every Chinese character and the original Chinese strings, set these note spans with the existing zhsmall macro, and render their English in separate [Siku editors: ...] brackets. The Siku abstract is an independently headed prefatory layer, attributed explicitly in its English without changing the source’s Chinese type hierarchy. Every affected unit is recorded.

## D04 — Levels of evidence
A translation comparison does not independently establish historical attribution, metrological practice, or textual genealogy. Such claims are carried as background unless internally checked; no event is called an independent re-proof. Mathematical certificates use exact integers and rational numbers. Approximation rules are checked as stated, not silently replaced by modern exact formulas.

## D05 — Transcript preservation
Chinese strings, IDs, section values, source URLs and revision IDs remain byte-for-byte unchanged in units.jsonl. Suspected received errors are explained only in explicitly attributed translator’s notes and records. The one supplied section value is retained; juan headings remain their original units.


## D06 — Uncertain short instructions
The compressed 十百位 in sunzi-001.17 is retained as tens or hundreds place (medium confidence). The glyph 泰 is not emended to 黍. The opaque rod-arrangement phrases 六不積、五不隻 are translated conservatively; the supplied witness provides no figure that would establish a unique reconstruction. No missing □ is supplied from a grain-conversion parallel.

## D07 — Source mathematics versus literal wording
In sunzi-005.4, 并者 is retained as the ones combined. To reproduce the five daily amounts each individual weight must be multiplied, whereas using only their sum returns the total. In sunzi-006.30, the literal received subtraction order is retained and its consequence explained; reversing the subtraction alone does not repair the head count. These readings remain medium confidence.

## D08 — Dimensional ambiguity
The bird-counting problem in sunzi-006.19 is arithmetically correct under its own stated tenfold steps, but fine area units interpreted as squares of the preceding length units would require hundredfold steps. The note states this condition, rather than declaring one metrology conclusively intended. The decimal fen of sunzi-004.8 means tenths of bu in that calculation and is not the small length fen of the introductory table.

## D09 — Array elimination and 再
Sunzi-006.32 can be reconstructed by subtracting the original right column twice or by subtracting the doubled right column once. The received earlier doubling is retained; 再 is rendered again, and the received 96 in the doubled column is retained with a note that doubling gives 192. No outside textual witness adjudicates these alternatives. The reading is medium confidence.

## D10 — Final prediction
The final parity procedure reproduces the printed answer only if successive subtraction stops before the next subtraction would exceed the remainder. The text does not explicitly state that stopping rule. The note states this limitation; the audit checks the arithmetic and does not validate childbirth prediction.

## D11 — Cross-work vocabulary and homographs
The other three supplied translations serve only as terminology comparators. Their errors, if suspected, are not corrected. Grammatical variants and romanization spacing are identified explicitly. A shared character does not establish a shared technical meaning: 等數 as two equal algebraic quantities in the Sea Mirror differs from a common measure in fraction reduction; 子 as son in Great Expansion differs from numerator in an ordinary fraction; 工 is not substituted for 功. Crop names, dimensional conventions and labour norms are not imported from another work. The existing Millet and Rice chapter title is retained as a title while generic 米 is hulled grain.

## D12 — Font portability
The original rare-character fallback font is not installed in the build environment. The preamble now selects it conditionally and otherwise uses the installed Noto Serif CJK SC family. The actual character repertoire is checked for glyph coverage and the PDF is checked for missing-character warnings. Original macro names, credits and rights text remain intact.


## D13 — Page-edge labels and split juan headings
The first successful PDF has no overfull-box warnings, but image inspection and PDF bounds show unit labels extending about 0.71 pt beyond the paper edge; the Upper Juan heading has Chinese on one page and English on the next. Set the margin-note width to 16 mm and reserve eight baseline skips before each of the three juan heading units. The existing macro names and all unit bodies remain intact; these layout changes are recorded separately. The heading-space protection changes one otherwise unchanged unit, so the final no-difference count includes layout, not just English edits.


## D14 — Label anchoring
A further page review found a label at the foot of physical page 8 while its Chinese begins on page 9. Add leavevmode inside the existing unitlabel macro so its margin note is attached to its own paragraph line. The macro name, label styling, all unit-source fragments and all wording are preserved. This narrowly changes one macro definition for page-layout correctness; it does not replace the layout system.

## D15 — Quotation marks found during visual review

The original TeX font mapping rendered both ASCII double quotation marks as closing marks; analogous opening single quotation marks were also reversed. The options were to change the whole font mapping, introduce a quotation package, or encode the paired marks in the English text. The last option was chosen: 29 units receive explicitly paired Unicode quotation marks, each recorded as a typesetting correction and reread. No word, number, attribution, possessive apostrophe or Chinese character changes. The existing TeX macro definitions and the deterministic escaping routine are untouched by this fix. Units without this or another recorded change retain identical TeX fragments.

## D16 — Final method and its continuation page

The final note originally left two lines on an otherwise empty text page. Rather than compressing the text or moving the Sources section, the existing needspace mechanism is applied before sunzi-007.15. This keeps the final method together on its own last text page. It changes the page break only and is recorded in the correction register; the final two pages are rendered and inspected again.

## D17 — Archive log exclusion corrected at the final inventory check

The first final-archive inventory check found that a blanket exclusion of `.log` files also excluded the required `progress.log`. The package had not been delivered. The filter now explicitly retains `progress.log` while excluding raw TeX logs, and the packager asserts its presence. The same earlier filter had omitted that file from checkpoint 01; that immutable checkpoint is retained unchanged, as instructed. Its dated unit journals remain present. The final archive includes the complete original progress log, all journals and all later work. No extra checkpoint was created outside the scheduled interval. The final archive inventory and manifest hashes are verified after the correction.
