"""Reconcile check-event vocabulary and expressly superseded audit decisions.

Original values and the reconciliation timestamp are preserved in revision ledgers.
This does not recertify earlier calculations or alter the bilingual text.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, json

ROOT = Path(__file__).resolve().parents[1]
stamp = datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
who = 'GPT-6 Astra, ChatGPT Pro mode, this run'
path = ROOT / 'CHECK_EVENTS.tsv'
rows = list(csv.DictReader(path.open(), delimiter='\t'))
fields = list(rows[0])
allowed = {'targeted proof check', 'independent re-proof', 'computation or formal certificate',
           'used and rechecked in this run', 'carried as background without fault found',
           "refuted, with the refined statement's id"}
proofs = {'shushu-020.14.sr1656_4', 'shushu-021.4.sr1783_1',
          'shushu-023.15.sr1853_3', 'shushu-024.2.sr1853_5'}
revisions = []
for r in rows:
    old = dict(r)
    if r['how'] not in allowed:
        if r['how'].startswith('refuted'):
            r['how'] = "refuted, with the refined statement's id"
        else:
            detail = r['how']
            r['how'] = ('independent re-proof' if r['id'] in proofs else
                        'targeted proof check' if r['id'] == 'shushu-020.22.sr1731_3' else
                        'computation or formal certificate')
            r['result'] = 'Check detail: ' + detail + '. ' + r['result']
    if r['id'] == 'shushu-005.6.s2' and 'Refined statements:' not in r['result']:
        r['result'] += (' Refined statements: shushu-005.6.s6 (exact daily amount), '
                        'shushu-005.6.s7 (large month), shushu-005.6.s8 (small month), '
                        'shushu-005.6.s9, shushu-005.6.s10 and shushu-005.6.s11 '
                        '(internal consequences of the Siku daily correction).')
    if old != r:
        revisions.append({'date_utc': stamp, 'who': who, 'id': r['id'], 'before': old,
                          'after': r, 'reason': 'Normalize the requested event category and make the refinement links explicit; retain the original result and check detail.'})
assert all(r['how'] in allowed for r in rows)
with path.open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
    w.writeheader(); w.writerows(rows)
with (ROOT / 'records/CHECK_EVENT_REVISIONS.jsonl').open('a') as f:
    for r in revisions:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')

path = ROOT / 'CORRECTIONS.tsv'
corrections = list(csv.DictReader(path.open(), delimiter='\t'))
r = corrections[1598]
assert r['unit'] == 'shushu-017.12'
decision_revisions = []
if 'opening superseded by row 6554' not in r['confidence']:
    old = dict(r)
    r['confidence'] = 'high; amended at second reading; opening superseded by row 6554'
    r['reason'] += (' Final reconciliation: the opening prohibition on skipping procedural steps '
                    'is superseded by row 6554 and SHU.PLACE.017.12. The coefficient updates remain confirmed.')
    decision_revisions.append({'row': 1599, 'unit': r['unit'], 'date_utc': stamp, 'who': who,
        'status': 'amended', 'confidence': 'high', 'before': old, 'after': r,
        'reason': '9^4 = 6561 < 7325 < 10000 = 10^4: the extraction cannot advance to the next quotient place.',
        'refined_row': 6554, 'refined_statement': 'SHU.PLACE.017.12'})
with path.open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(corrections[0]), delimiter='\t', lineterminator='\n')
    w.writeheader(); w.writerows(corrections)
with (ROOT / 'records/DECISION_REVISIONS.jsonl').open('a') as f:
    for r in decision_revisions:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print(json.dumps({'event_revisions': len(revisions), 'decision_revisions': len(decision_revisions), 'date_utc': stamp}))
