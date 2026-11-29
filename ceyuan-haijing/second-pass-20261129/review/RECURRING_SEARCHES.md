# Searches for recurring error patterns

All 821 English units were searched after the ordered reading and again after terminology consolidation. The machine-readable before and after inventories give the pattern, every match, its unit identifier and local context. The “before” column below is the consolidation-stage snapshot of 2026-11-29T05:49:34Z; it is not a count of errors in the untouched batch translation. Matches are candidates and can be legitimate uses.

| Pattern family | Before matches | Final matches | Disposition |
| --- | ---: | ---: | --- |
| 在地 rendered as physical ground | 9 | 0 | Calculation-position wording used where the source gives an operation. |
| 不知 as personal ignorance | 5 | 1 | Problem statements now express an unknown distance; 001.10 is the author’s genuine “I do not know why.” |
| Area versus square | 17 | 9 | Remaining cases are areas of the actual yellow square; squares of lengths and unhalved named products are distinguished. |
| Coefficient/register inconsistencies | 11 | 0 | Following, edge and corner coefficients, dividends and historical power names regularized in context. |
| Deposit/lodged/floating storage language | 15 | 0 | Set-aside position, retained denominator, stored quantity and provisional rate distinguished. |
| Half-diameter/semi-diameter | 119 | 0 | Radius standardized; an explicit operation “half the city diameter” remains legitimate. |
| Named-figure and capitalization candidates | 50 | 33 | Remaining matches are the collection title, sentence-initial capitalization or retained parenthetical huangji, not competing figure names. |
| Placeholder/array explanations | 17 | 17 | All retained explanations checked; missing transcription material is not reconstructed as a definite rod array. |
| Pace/paces versus bu | 46 | 0 | Bu used consistently. |
| Compound sums, differences and perimeter | 58 | 0 | Operand scope made explicit; 三事和 rendered perimeter. |
| Elimination, power gloss and Great Extension | 75 | 5 | Two proper Great Extension names, two justified rectangular-array elimination references in a translator note, and one fourth-power explanation in a translator note remain. |
| Pieces/portions for 段 | 16 | 0 | Mathematical multiplicity stated rather than physical pieces. |
| Fraction/half-circle and person-label artifacts | 3 | 0 | The identified expressions were corrected and their contexts rechecked. |

## Additional whole-work checks

- **Named triangles and compounds.** The complete fifteen-figure inventory in 002.2 and the rates in 002.4–16 control all compound names. The targeted review distinguished a triangle’s leg difference from the independently named great and small hypotenuse–leg differences. The □ and 叀 labels were checked separately, including their leg sums and leg differences. Source abbreviations and romanization were retained.
- **Numerical place value.** The two number-class corrections clarify 五分 as five tenths in 012.15 and 015.19. The same fractional-position issue was checked across all coefficient recipes. The stored exact computations verify the one-half coefficients and the other fractional recipes; named measures are not silently converted into modern physical units.
- **Layers.** All units were searched for leading 按/案 and unbracketed editorial voice. Every unit beginning explicitly 按: or 案: has its English Siku wrapper. The whole abstract in 001.3–6 is identified as the editors’ voice even where the source typography is large. Unattributed small print remains separately bracketed as Note; it is not assigned an author by typography alone. The second reading explicitly repaired the locations of translator notes and the small-print placeholder in 011.10.
- **Modern notation.** A balanced-bracket scan removes marked translator notes before checking for equation signs, radicals, approximation symbols and isolated B/C/x/y/z variables. It finds none in the remaining running translation. The remaining A occurrences were read as English articles, transliterated names or explicitly marked notation; the prior person-label substitution artifacts were separately corrected.
- **Grammar after term replacement.** A final whole-work search for doubled articles and “a half the” found one residual article in 031.4. Correction row 3300 removes it; a second reading confirms that 半段圓徑冪 still means half the square of the diameter.
- **Arithmetic and signs.** All 3,834 stored exact equalities were replayed with rational/symbolic arithmetic. Every stored equality has zero residual. This checks the recorded recomputations and counterexamples; it does not assert that every received rule is correct. Received-text discrepancies remain in the Chinese and running translation, with the computed consequences stated in marked notes and the correction ledger.

## Legitimate residual matches

The nine area matches occur in 007.13, 011.31, 012.4, 014.25, 017.25, 021.2 and 029.34 and refer to the yellow square. The 33 name-search matches are recorded individually in recurring_scan_after.json. The 17 placeholder notes distinguish a missing named character from unreproduced computational material where the local context permits that distinction. None supplies absent coefficients from another edition.

In 022.28, the fourth-power wording occurs only in the translator’s explanation of the received 徑冪 and the following repeated squaring. In 033.19, rectangular-array elimination describes the actual method of 033.6 and qualifies the editors’ broad historical claim. These retained matches were inspected, not merely exempted by a count.

Run scripts/recurring_scan.py to reproduce the inventory. The source-oriented layer and notation checks are also included in the final validation script. Each actual text change has its own correction row and completed second-reading decision.
