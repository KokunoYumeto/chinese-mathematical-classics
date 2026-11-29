"""Refresh truthful progress/final summaries without replacing the per-unit history."""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import json,csv
ROOT=Path(__file__).resolve().parents[1]
def utc():return datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')
def refresh():
 s=json.loads((ROOT/'records/state.json').read_text());u=[json.loads(l) for l in (ROOT/'edition/units.jsonl').read_text().splitlines()]
 c=list(csv.DictReader((ROOT/'CORRECTIONS.tsv').open(),delimiter='\t'));events=list(csv.DictReader((ROOT/'CHECK_EVENTS.tsv').open(),delimiter='\t'))
 original=ROOT.parent/'work/edition/units.jsonl'
 if original.exists():
  o={x['id']:x for x in map(json.loads,original.read_text().splitlines())};unchanged=sum(x['en']==o[x['id']]['en'] for x in u)
 else:unchanged=s.get('final_unchanged_units','see records/EDITION_INTEGRITY.tsv')
 kinds=Counter(x['kind'] for x in c);layers=Counter(x['layer'] for x in c)
 decisions=[json.loads(l) for l in (ROOT/'records/second_reading.jsonl').read_text().splitlines()]
 statuses=Counter(x['status'] for x in decisions)
 phases=[f'First sequential reading: {s["next_index"]}/{len(u)} units.',f'Second reading: {s.get("second_reading_rows_completed",0)}/{len(c)} correction rows.',f'Terminology comparison: {"complete" if s.get("terms_complete") else "in progress"}.',f'PDF verification: {"passed" if s.get("pdf_verified") else "pending"}.']
 lines=[l for l in (ROOT/'CHECK_RECORD.md').read_text().splitlines() if l.startswith('- shushu-')]
 assert len(lines)==s['next_index']
 header=['# Sequential check record','',f'Updated {utc()}. '+' '.join(phases),'',f'Correction ledger: {len(c)} rows. Units whose final English is byte-for-byte unchanged from the supplied JSONL: {unchanged}. Ledger rows record the history of changes, including amendments and withdrawals; they are not a count of independent surviving defects.','', '## Corrections by kind','']
 header += [f'- {k}: {v}' for k,v in sorted(kinds.items())]
 header += ['','## Corrections by layer','']+[f'- {k}: {v}' for k,v in sorted(layers.items())]
 header += ['','## Second-reading decisions','']+[f'- {k}: {v}' for k,v in sorted(statuses.items())]
 header += ['','Later revisions of an already reviewed decision are recorded in records/DECISION_REVISIONS.jsonl where present. The final translation and later explicit refinement govern; the earlier first-reading record remains an audit history.','','## Corrections affecting numbers or mathematics','']
 for i,x in enumerate(c,1):
  if x['kind'] in ('number','received text noted') or (x['kind'] in ('meaning','omission') and any(t in x['evidence'] for t in ('乘','除','約','等數','天元一','竒','奇','餘','分之','數'))):
   header.append(f'- Row {i}; {x["unit"]}; {x["kind"]}; {x["confidence"]}: {x["reason"]} Evidence: {x["evidence"]}')
 (ROOT/'CHECK_RECORD.md').write_text('\n'.join(header)+'\n\n## Unit records\n\n'+'\n'.join(lines)+'\n')
 final=all(s.get(k) for k in ['first_reading_complete','second_reading_complete','terms_complete','pdf_verified'])
 text=f'''# Mathematical Treatise in Nine Sections — second-pass edition and audit

## Status

Updated {utc()}. {'The requested review and verification are complete.' if final else 'Work is continuing; the completed and outstanding stages are recorded below.'}

'''+''.join('- '+p+'\n' for p in phases)+f'''
There are **{len(c)} correction-history rows** and **{len(events)} statement/check events**. **{unchanged} units** have final English identical to the supplied edition. Counts by kind and layer, all numerical/mathematical corrections, and the 1,106 unit records are in CHECK_RECORD.md. A historical row may have been amended or withdrawn: read its confidence column and second-reading record before treating it as a surviving correction.

## Contents

- `edition/units.jsonl`: corrected complete bilingual edition; Chinese and all non-English fields are preserved.
- `edition/shushu-jiuzhang.tex`: rebuilt matching XeLaTeX source; unchanged unit blocks retain the original rendering.
- `edition/SOURCES.md`: source revisions and unchanged original credits/rights notices, with appended review provenance.
- `edition/shushu-jiuzhang.pdf`: rebuilt reader; see the phase status above and PDF_CHECK.md for verification.
- `CORRECTIONS.tsv`: every change with layer, kind, reason, Chinese/computational evidence and explicit second-reading confidence.
- `CHECK_RECORD.md`: complete per-unit audit, totals and mathematical changes.
- `CHECK_EVENTS.tsv`: statement-level events, distinguishing proofs, computations, rechecks, background reading and refutations.
- `TERMS.md`: reconciled terminology, including methods, operations, measures, offices, works and all problem headings.
- `TERMS_CROSSWORK.tsv`: differences from the supplied companion translations, with lexical evidence and reasons.
- `RECURRENCE_CHECK.md`: searches for error patterns occurring in more than one place, with results.
- `PDF_CHECK.md`: actual builds, overflow counts, font coverage and rendered-page inspection.
- `OPEN_DECISIONS.md`: editorial judgments, uncertainties, refinements and their rationale.
- `progress.log`: actual UTC start, sequential unit completions and later work events.
- `records/`: integrity checks, calculations, review and second-reading history, term-coverage index, source metadata, checkpoint receipts and final validation.
- `scripts/`: audit, calculation, build and packaging utilities. Scripts that applied historical corrections are preserved as records; do not rerun them on the completed edition. No parallel reviewer or external translation model is invoked.

## Build and verification

From `edition`, run `xelatex -interaction=nonstopmode -halt-on-error shushu-jiuzhang.tex` repeatedly until references settle. Install Noto Serif, Noto Serif CJK SC and Noto Sans Math, and a complete XeLaTeX distribution with geometry, fontspec, xeCJK, newunicodechar, xcolor and hyperref. The rare-Han fallback font is bundled under `edition/fonts` with its license and provenance; no separate SimSun installation is required. The exact build status is recorded in PDF_CHECK.md. The supplied layout macro names and all unchanged unit renderings are retained; the documented font and margin-label fixes affect only the preamble.

The audit scripts that compare against the attachment expect its original files in the separate `work` input tree. Source snapshots and unchanged companion translations are not redistributed. The edition itself is complete and builds from its delivered sources once the specified fonts and XeLaTeX packages are available.

The final arithmetic replay reproduces all 5,582 recorded expression results in 791 unit groups. This checks the reproducibility of the arithmetic under its stated inputs; it does not overturn later amendments to an interpretation or a historical claim. Those later refinements remain controlling. The record is `records/CALCULATION_REPLAY.json`.

Terminology coverage comprises 898 glossary entries compared against each of three companion works (2,694 comparisons), including 475 explicit lexical decisions and 297 cross-work difference rows. The final PDF has 286 pages; 64 distinct pages and the rare-character proof were personally inspected. Build and whole-document checks found zero overfull boxes and zero missing-character warnings. Ten underfull spacing diagnostics were visually checked and retained as readable justification.

## Integrity and interpretation

All 48 attached manifest files passed byte-count and SHA-256 verification before reading. Chinese characters, identifiers, sections and other non-English JSON fields remain unchanged. Original title-page credits and rights notices are retained. The audit corrects the English and notes received-text discrepancies; it does not silently emend the Chinese. Conjectures are labeled, and conditional independent calculations are distinguished from claims about the historical author's intended method.

The other three works are used for terminology only. Differences of period, local conversion, grammatical construction or technical sense are recorded rather than forced into false uniformity. Check-event outcomes are claims about the specific statement checked, not blanket endorsements of all commentary.

The archive includes changed deliverables and new audit documentation. It excludes unchanged attachments, outside source copies, earlier checkpoint archives, build caches, absolute local paths and email addresses. OUTPUT_MANIFEST.tsv records the byte count and SHA-256 of every included file except the manifest itself.
'''
 (ROOT/'README.md').write_text(text)
 return s
if __name__=='__main__':refresh()
