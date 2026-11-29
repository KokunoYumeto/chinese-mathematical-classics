# Final validation

Status: PASS. Completed 2026-11-29T06:54:46Z.

## Counts

- units: 821
- ordered_unit_records: 821
- english_changed_units: 653
- english_unchanged_units: 168
- first_reading_units_without_correction: 187
- correction_rows: 3306
- global_typesetting_rows: 6
- second_readings: 3306
- check_events: 6157
- exact_certificates: 3834
- units_with_certificates: 720
- explicit_question_or_setup_units: 170
- glossary_headwords: 214
- named_figure_families: 15
- crosswork_coverage_rows: 687
- crosswork_differences: 97
- companion_units: 1961
- pdf_pages: 185
- visually_inspected_pages: 33
- rare_character_instances: 18

## Gates

- PASS — All supplied manifest byte counts and hashes verified.
- PASS — All Chinese and metadata fields unchanged and in original order.
- PASS — All English edits replay exactly from the original through the ledger.
- PASS — Every correction has a matching second-reading digest and confidence.
- PASS — All 821 unit bodies synchronized with TeX; unchanged units retain original TeX.
- PASS — Original title credits and source/rights notice unchanged.
- PASS — Every unit has check events; all stored certificates have computation events.
- PASS — Every exact certificate replayed with residual zero.
- PASS — Every explicitly marked question/setup unit has exact certificates.
- PASS — English brackets balanced; no scanned unmarked modern notation or unwrapped explicit Siku heading.
- PASS — All glossary/work coverage cells present; every comparison anchor validated.
- PASS — Final PDF matches the current TeX and JSONL hashes; references stable.
- PASS — No missing glyph, overfull box above 2 pt or text span outside the page.
- PASS — All visual verdicts match the delivered image hashes.
- PASS — Every rare-character occurrence present in PDF; subset cmap exact.
- PASS — No detected email address, absolute host path or unchanged attachment copy.
- PASS — All 821 margin identifiers match the settled unit-to-page index.
- PASS — All 821 human-readable unit records are present in original order.

The exact equalities include recomputations that demonstrate received-text discrepancies. Zero residual in these certificates does not assert that the received wording is invariably correct. Historical claims carried as background retain that check status.
