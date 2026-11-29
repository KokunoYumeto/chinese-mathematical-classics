# Comparison with the three supplied companion translations

The comparison uses the supplied machine-readable translations as its evidence. The 214 curated headword entries and 15 families of named-figure compounds were searched against each companion file: 687 term/work coverage records. The companion corpus contains 1,961 units: 689 from the *Nine Chapters*, 1,106 from Qin Jiushao’s work, and 166 from *Master Sun*. Stable unit identifiers in the decision table locate the passages actually used to establish a different rendering.

## Coverage and results

| Companion work | Units searched | Headwords with a lexical candidate | Named-compound families with a candidate | Recorded differences |
| --- | ---: | ---: | ---: | ---: |
| The Nine Chapters on the Mathematical Art | 689 | 76 | 0 | 27 |
| Mathematical Treatise in Nine Sections | 1,106 | 118 | 4 | 62 |
| Master Sun’s Mathematical Manual | 166 | 51 | 0 | 8 |

TERMS_CROSSWORK.tsv contains **97 reviewed differences**, with the six requested columns. A difference can concern a competing English headword, a distinct mathematical sense, a procedural register, or an inherited title convention. It does not by itself establish an error in the companion translation. The chosen Sea Mirror rendering and the reason for retaining it are given separately in every row.

The source table is review/crosswork_decisions.tsv. scripts/build_crosswork.py generates the six-column deliverable. scripts/crosswork_scan.py reproduces the coverage inventory when given the extracted original attachment. The coverage file lists all matching unit identifiers, including negative results, and the occurrence inventory records the corresponding Sea Mirror locations.

## Contextual decisions

1. **A square, an area and a product have different roles.** 冪 of a named length is its square; named triangle 積 in this work is the unhalved base–altitude product. Companion renderings such as area, content or volume are retained in the comparison as evidence of their own contexts. The glossary does not make a triangular area equal to the unhalved product.
2. **Root-extraction registers are described by their roles.** 實 is dividend, 法 divisor, and 從/縱, 廉/亷 and 隅 name coefficient positions where the rule uses them that way. The comparison records companion forms such as length, side, square, standing content and corner. Ordinary geometric uses remain ordinary geometry. Thus 方 in jiuzhang-017.8 is a cube’s side, while 從方 in ceyuan-008.9 identifies the following coefficient.
3. **Division and removal are distinguished.** The Sea Mirror’s 以法除之 in 006.14 divides 150000 by 625 to obtain 240. The companion at jiuzhang-026.12 expressly explains 除 as 減 in subtracting fractions. Sunzi-007.4 removes corresponding rod digits; shushu-055.8 describes elimination of the dividend during extraction. These contexts do not warrant one mechanically uniform English verb.
4. **Historical power names remain historical.** The Sea Mirror uses third-multiplication and fifth-multiplication power consistently. The companion’s thrice-multiplied and five-times-multiplied forms are recorded. Modern degree descriptions appear in the audit and marked translator notes, with the coefficients checked independently of the English method name.
5. **Storage and fraction operations preserve the stated denominator.** 寄左 is set aside on the left; 寄母 retains a denominator; a stored position is not an unspecified deposit. 通分 can describe bringing an expression to a retained denominator, making fractions common, or the broader topic of working with fractions. The broad sense in ceyuan-033.19 is therefore not narrowed to a single denominator-clearing operation.
6. **Figure names are local names.** 底股 is also bottom altitude in shushu-045.13, 047.9, 047.10 and 048.3, although those passages concern a different construction. 通積分 in shushu-013.17 and 013.20 means total accumulated calendrical fen; it is not the Sea Mirror’s through rectangular product in 031.4. 虚積 in shushu-050.9, 051.5 and 051.15 is empty volume, whereas the Sea Mirror’s void rectangular product belongs to its named void triangle. The character sequence 極和 in shushu-002.5 crosses a word boundary in “carry the use of sums and differences to the utmost”; it does not name the pole leg sum.
7. **Persons, measures and titles are indexed explicitly.** Jia, Yi, Bing and Ding retain the Chinese person labels; the alternative A/B/C/D forms are recorded. Bu is used consistently for 步. Fen and li are distinguished as named fractional places or units according to the rule. Collection headings, juan, official titles and personal names retain the chosen forms of this edition. Hucker’s title entries supply the separately cited lexical reference for the postface.

## Agreements and exclusions

The comparison also found shared headwords: base, altitude and hypotenuse in right-triangle contexts; dividend and divisor; rate; celestial unknown; rectangular arrays; self-multiplication; halving and doubling; reducing fractions; numerator and denominator; and bu. The cited comparison contexts include jiuzhang-017.8 and 026.12, shushu-002.4–5, 017.9, 055.8 and 064.17, and sunzi-007.4. The same English word can still have a different mathematical referent, so a lexical agreement is not an assertion that the constructions are identical.

Common inherited spelling variants were included in searching: 頋/顧, 虚/虛, 髙/高, 乗/乘, 歩/步, 亷/廉, 寔/實, 幂/冪/羃, 圎/圓, 内/內 and 逺/遠. This normalization affects only retrieval; it changes no received text. Romanization spacing variants were grouped for retrieval. Homophones were then rejected where the Chinese or sense differed: for example, jian for firm earth is not 減, and a ji remainder is not a 寄 storage instruction.

Coverage counts are lexical search counts, not a claim that every substring is a technical occurrence. Every difference row was checked in its Chinese and English context; the final anchor validation finds the stated Chinese term, including the recorded variant, in both cited units. The supplied companion works remain source evidence for terminology.

## References

The supplied *Sea Mirror of Circle Measurements*, *Nine Chapters on the Mathematical Art*, *Mathematical Treatise in Nine Sections*, and *Master Sun’s Mathematical Manual*, units identified in TERMS_CROSSWORK.tsv; source revision provenance is retained with the supplied files.

Hucker, C. O. (1985). *A dictionary of official titles in imperial China*. Stanford University Press. Entries 467 and 2614. The consulted scan, its checksum and the exact pages used are recorded in edition/SOURCES.md and review/EXTERNAL_REFERENCES.tsv.
