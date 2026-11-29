"""Export the explicitly reviewed lexical comparisons and complete coverage table."""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
import csv, json

ROOT = Path(__file__).resolve().parents[1]
stamp = datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
terms = {}
for line in (ROOT / 'TERMS.md').read_text().splitlines():
    if line.startswith('| ') and not line.startswith('| Chinese'):
        z, e, why = [v.strip() for v in line.strip('|').split('|')]
        assert z not in terms, z
        terms[z] = (e, why)
candidates = [json.loads(l) for l in (ROOT / 'records/term_candidates.jsonl').read_text().splitlines()]
decisions = [json.loads(l) for l in (ROOT / 'records/term_comparisons.jsonl').read_text().splitlines()]
keyed = {(d['zh'], d['other_work']): d for d in decisions}
assert len(keyed) == len(decisions)
assert len(candidates) == 3 * len(terms)
assert {(x['zh'], x['other_work']) for x in candidates if x['count']} == set(keyed)

cross, coverage = [], []
for x in candidates:
    key = (x['zh'], x['other_work'])
    ours, evidence_here = terms[x['zh']]
    d = keyed.get(key)
    status = d['status'] if d else 'no lexical string match'
    refs = '; '.join(d['evidence']) if d else ''
    if d:
        assert d['evidence'], key
        assert d['rendering_there'] and d['reason'], key
    coverage.append([x['term_no'], x['zh'], x['other_work'], x['count'], status,
                     refs, d['rendering_there'] if d else '', d['reason'] if d else
                     'No exact or explicitly normalized variant of this headword in the supplied companion units.'])
    if status in ('different rendering', 'different sense'):
        reason = status.capitalize() + ': ' + d['reason']
        reason += ' This-work evidence: ' + evidence_here
        reason += ' Companion units: ' + refs + '.'
        cross.append([x['zh'], 'shushu-jiuzhang', x['other_work'], d['rendering_there'], ours, reason])

def tsv(path, fields, rows):
    with path.open('w', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(fields)
        w.writerows(rows)

tsv(ROOT / 'TERMS_CROSSWORK.tsv', ['zh', 'this_work', 'other_work', 'rendering_there', 'ours', 'reason'], cross)
tsv(ROOT / 'records/TERMINOLOGY_COVERAGE.tsv',
    ['term_no', 'zh', 'other_work', 'candidate_unit_count', 'decision', 'evidence_units', 'rendering_there', 'reason'], coverage)
summary = {'date_utc': stamp, 'glossary_entries': len(terms), 'comparisons': len(coverage),
           'explicit_lexical_decisions': len(decisions), 'crosswork_rows': len(cross),
           'statuses': dict(Counter(r[4] for r in coverage)),
           'normalization_scope': 'Search only; no Chinese text is changed. A normalized match is not itself proof of the same lexical sense.',
           'variant_supplement': 'records/term_variant_review.jsonl',
           'mathematical_scope': 'The companion works were used only for terminology.'}
(ROOT / 'records/TERMINOLOGY_SUMMARY.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
state = json.loads((ROOT / 'records/state.json').read_text())
state.update(terms_complete=True, terms_completed_utc=stamp)
(ROOT / 'records/state.json').write_text(json.dumps(state, indent=2) + '\n')
print(json.dumps(summary, ensure_ascii=False))
