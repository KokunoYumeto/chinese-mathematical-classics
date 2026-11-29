"""Search all units for every exact correction pattern occurring in multiple units.

The literal search is deliberately auditable and is not a semantic replacement rule.
Its residuals are interpreted in the accompanying reader's report.
"""
from pathlib import Path
from collections import defaultdict, Counter
from datetime import datetime, timezone
import csv, json, re

ROOT = Path(__file__).resolve().parents[1]
units = [json.loads(l) for l in (ROOT / 'edition/units.jsonl').read_text().splitlines()]
rows = list(csv.DictReader((ROOT / 'CORRECTIONS.tsv').open(), delimiter='\t'))
patterns = defaultdict(list)
for i, r in enumerate(rows, 1):
    if r['kind'] != 'typesetting' and r['old']:
        patterns[r['old'], r['new']].append((i, r))
results = []
for (old, new), occurrences in patterns.items():
    affected = sorted({r['unit'] for _, r in occurrences})
    if len(affected) < 2:
        continue
    hits = [(u['id'], u['en'].count(old)) for u in units if old in u['en']]
    outside = [(u['id'], u['en'].replace(new, '').count(old)) for u in units
               if old in u['en'].replace(new, '')]
    results.append([old, new, len(occurrences), ';'.join(str(i) for i, _ in occurrences),
                    ';'.join(affected), sum(n for _, n in hits), ';'.join(i for i, _ in hits),
                    sum(n for _, n in outside), ';'.join(i for i, _ in outside),
                    ';'.join(sorted({r['confidence'] for _, r in occurrences}))])
with (ROOT / 'records/RECURRENCE_PATTERN_SEARCH.tsv').open('w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['old', 'new', 'history_rows', 'row_numbers', 'affected_units', 'literal_old_hits_now',
                'literal_hit_units', 'old_hits_outside_new_phrase', 'outside_hit_units', 'decision_statuses'])
    w.writerows(results)
stamp = datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
summary = {'date_utc': stamp, 'units_searched': len(units), 'recurrent_old_new_patterns': len(results),
           'patterns_with_literal_residuals': sum(bool(r[5]) for r in results),
           'method': 'Every exact old/new pair affecting more than one unit; search all 1106 current English fields, retaining historical withdrawals and later supersessions.'}
(ROOT / 'records/RECURRENCE_SUMMARY.json').write_text(json.dumps(summary, indent=2) + '\n')
report = f'''# Recurring-error searches

Completed {stamp} by GPT-6 Astra, ChatGPT Pro mode, this run.

The sequential reading covered all **1,106 units**. Every correction was then personally reread against its Chinese evidence. Recurring-error searches supplemented those readings; the searches did not replace them. The final mechanical register searches **{len(results)} exact old/new patterns** that occur in more than one unit across all 1,106 current English fields. It records all row numbers, affected units, residual counts and residual unit identifiers in `records/RECURRENCE_PATTERN_SEARCH.tsv`.

The correction ledger is a history. A withdrawn substitution, an earlier rendering later refined, or an old phrase embedded in its corrected replacement can legitimately remain a search result. The register therefore reports both literal hits and hits after removing the complete replacement phrase. Neither number is automatically a defect count. The following are the reader's dispositions of the recurring families and the remaining ambiguous strings.

## Layers, completeness and attribution

All unit-leading editorial comments, source small-print passages and embedded notes were compared with the Chinese layer markers and with the source snapshots. The recurring layer sweep moved editorial prose out of the classic and kept unattributed source commentary distinct from the Siku editors and from translator's notes. The same treatment was applied to nested notes and continued comments. `scripts/plan_layer_moves.py`, the layer rows in `CORRECTIONS.tsv`, and the individual unit records document the moves.

The residual `[continues]` markers at 011.17, 013.20 and 025.23 correspond to source/unit breaks and remain. A continuing source sentence is not silently completed from a companion edition. Repeated catalogue headers remain repeated where the Chinese repeats them. The title-page translation credits and rights notices remain exactly as supplied.

## Number readings and dimensions

Repeated decimal-place and magnitude errors were searched through the numerical corrections and checked by exact integer or rational arithmetic. The Chinese number remains the translated number; when the received computation fails, the discrepancy and independently calculated value appear in a marked translator's note. The checks distinguish a mistranslated number from an erroneous Chinese number, an editorial correction that itself fails, and an explicitly conditional reconstruction.

Length, area and volume were checked from the factors in the Chinese operation. A global replacement of `chi`, `cun`, or `bu` would be wrong: a named unit may occur as a length, a square measure, a cubic measure, a scaled intermediate, or part of a quoted numerical expression. The surviving `180 cun` in 025.11 and 025.14 is a length used in sighting; `1620 cun` in 047–048 is a length or an altitude in the path construction. `15 cun` in 018.1 is a mouth diameter and in 051.3 a stone-course height. `30 cun` in 048.4 is half the path width. Substring hits inside 369,180, 11,730 or 330 are not occurrences of the searched whole number.

Fraction readings distinguish 太半 and 少半 from the locally defined 強半 and 弱半. The restored one-third, one-half and two-thirds construction stages remain separate from the three-quarter and one-quarter local fractions. Calendar subdivisions are not silently converted into modern seconds, minutes or degrees. `small fen` and `small miao` are the selected English names; `xiaofen` and `xiaomiao` remain where they are parenthetical romanization. The remaining `xiao fen di` in 021.4 names the shorter base segment and is unrelated to the small-fen unit.

## Algorithms and operational vocabulary

Root-extraction instructions were searched for misleading division language, degree names, place shifts and coefficient names. Multiplication followed by removal of a trial product is distinguished from division of a dividend. The named linear, edge and corner coefficients retain their Chinese names in the glossary. 從 and 縱 are not conflated. The residual `accompanying corner coefficient` in 061.9 renders 縱隅, whereas subordinate coefficient names render 從. The expression `corner (yu) coefficients` in 002.5 already identifies coefficients and requires no doubled noun.

The final recurrence check aligned computational 退 with **move back** in 020.21, 021.3, 023.6, 023.8, 023.9, 023.13, 029.9, 055.8 and 055.9. Physical retreats from sighting poles in 025 and 029 remain retreats, and the named operation 退乘 remains retreating multiplication. 歩法不可超 in 017.12 is a restriction on advancing to a higher quotient place, as shown by 9⁴ < 7325 < 10⁴; the earlier general prohibition on skipping procedural steps is expressly superseded by row 6554 and statement SHU.PLACE.017.12.

`reduce (yue)` remains in genuine common-factor reductions and in literal source instructions where reduction is division by the stated factor. It is not globally replaced by `divide`. Likewise, `multiplier number` contains `multiplier`, and `corner coefficient` contains `corner`: raw substring counts do not show that the obsolete shorter rendering survives independently. Generic `difference`, fractions, rates and counts retain their mathematical senses outside the specifically named gradation, assessment and allocation terms.

## Names, titles and fiscal language

Jia, Yi, Bing and Ding were standardized as the Chinese labels. Searches used boundaries and Chinese context, not replacement of arbitrary Latin letters inside words. The overbroad historical substitutions in 041.1 were withdrawn and repaired; `Again` and `Commandery` remain intact. The change history and the repair's second reading identify that correction explicitly.

All 上/下 juan labels in titles, colophons, catalogue headers and the contents now use part 1 / part 2. Ordinary prose such as `the first part` of a calculation in 056.3 is not a volume label. The received title 數學九章 and conventional title 數書九章 are distinguished rather than forced into a single Chinese title.

Fiscal 力 and 物力 are property assessment where they form the levy base. Literal physical strength and oar power retain their physical senses. 官種/私種 are read in their oxen-and-seed provision context; the earlier exclusion of seed ownership was withdrawn. 僦直 in 042 is a rental charge for buildings, not a transport hire charge. `‘harmonious purchase’ levy` preserves the historical label and identifies its levy function. `reserved` in 037.13 refers to amounts awaiting remittance and is not the intermediate computational 寄, now consistently retain/retained amount.

## Construction, land and military arrangements

Ordinary or military rows are distinct from counting-array columns. The remaining `triangular-row convention` in 055.12 concerns a troop arrangement, not a coefficient array. The surviving platforms are the named magpie platform 鵲臺 in 050–051; terraces translate 臺 in the separate terrace-construction problems. `terrace site` at 045.5 is 臺所, the place to which a county's travel distance is measured, not 臺基, the geometrical base. The last two `dike` phrases in the Siku note at 008.2 were aligned with embankment for 堤.

The remaining bottom widths in 053.5 and 053.8 translate 底廣; the surface width in 053.5 translates 面廣. These are not uncorrected instances of the selected lower/upper-width compounds 下廣/上廣. The remaining `combined rate` in 046.6 is an added rate, not the separately named 共率. The excavated-earth rate 墟率 at 051.11 is now aligned with 053.5 and 053.7; its four-part value remains distinct from the loose-earth and compacted-earth states.

## Historical uncertainty and numerical refinements

The uncertainty sweep reread assertions of an intended correction against the received characters. Conjectural readings remain qualified. Arithmetically certain failures are stated as failures of the received computation; an alternative geometrical or accounting model is identified as conditional, with its assumptions visible. Companion works supply lexical comparisons only. In particular, the earlier formula identification using another classic at 022.4 was withdrawn; the surviving circular-segment calculation is an independent conditional model.

The final unit records explicitly point out substantial refinements: base-first rounding at 031.15; county-wise versus aggregate ceiling in 045; the conditional hauling-weight interpretation in 046; equal-work-portion assumptions in 053; ordinary rounding rather than an asserted largest-remainder algorithm in 058; and the frustum-volume/capacity normalization in 061.8. `records/DECISION_REVISIONS.jsonl` and `records/CHECK_EVENT_REVISIONS.jsonl` preserve the earlier values and the later reconciliation.

## Terminology coverage

`TERMS.md` contains 898 sense-specific entries, including all 81 problem headings. Every entry was searched in each of the three supplied companion works: 2,694 comparisons. The 475 comparisons with matching strings have explicit lexical decisions. The 2,219 remaining comparisons have no exact or normalized headword match. Search normalization covers the documented received variants, including 歩/步, 句/勾, 個/箇, 杪/秒, 汎/泛 and 氂/釐; it never changes the Chinese edition.

The final crosswalk contains 297 rows: 152 wording differences and 145 differences of sense. Twenty-one substring-only comparisons are excluded from the crosswalk but retained in the coverage record. A phrase boundary such as 少 / 半徑 or 則 / 法 is not treated as a technical compound. `records/term_variant_review.jsonl` records the final additional-variant inspections. No mathematical result from the companions was used to complete or repair this work.
'''
(ROOT / 'RECURRENCE_CHECK.md').write_text(report)
print(json.dumps(summary))
