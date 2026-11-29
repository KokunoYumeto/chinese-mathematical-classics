"""Append the final correction and decision totals to each historical unit record."""
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime, timezone
import json, csv, re

ROOT = Path(__file__).resolve().parents[1]
stamp = datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
units = [json.loads(l) for l in (ROOT / 'edition/units.jsonl').read_text().splitlines()]
original = {u['id']: u for u in map(json.loads, (ROOT.parent / 'work/edition/units.jsonl').read_text().splitlines())}
corrections = list(csv.DictReader((ROOT / 'CORRECTIONS.tsv').open(), delimiter='\t'))
decisions = {d['row']: d for d in map(json.loads, (ROOT / 'records/second_reading.jsonl').read_text().splitlines())}
assert set(decisions) == set(range(1, len(corrections) + 1))
byunit = defaultdict(list)
for i, r in enumerate(corrections, 1):
    byunit[r['unit']].append((i, r))
notes = {
 'shushu-003.41': 'The premature-combination claim was withdrawn; the final text follows the source order.',
 'shushu-006.2': 'The premature-combination claim was withdrawn; the final text follows the source order.',
 'shushu-011.4': 'The source opening order is retained literally; a note distinguishes the order actually used in the working.',
 'shushu-011.5': 'The literal method and the working order are distinguished rather than silently reconciled.',
 'shushu-017.12': 'The opening reading is superseded by row 6554 and SHU.PLACE.017.12: no higher quotient place is available. The coefficient-update calculation remains confirmed.',
 'shushu-022.4': 'The companion-work formula identification is withdrawn. Independent circular-segment values remain explicitly conditional on that geometrical model.',
 'shushu-027.20': 'The place-advance wording follows the position of the coefficient in the extraction; it is not an added procedural step.',
 'shushu-031.15': 'The 169-fen base-first rounding is valid. Jia rice 969 shao still requires the noted 970-shao correction; the broader earlier rounding criticism is withdrawn.',
 'shushu-038.1': 'Oxen-and-seed provision is retained; the earlier exclusion of seed ownership is withdrawn.',
 'shushu-041.1': 'Overbroad letter-prefix substitutions were withdrawn and repaired; label changes preserve Again and Commandery.',
 'shushu-042.3': '僦直 is Rent Charge in this building-rental context; the transport-hire premise is withdrawn.',
 'shushu-043.19': 'The heading concerns recovery of transport costs, as explicit in the following question; it does not describe a return journey.',
 'shushu-045.5': 'Construction-stage fractions follow the Chinese; terrace site is the travel destination 臺所.',
 'shushu-045.11': 'The county-wise ceilings sum to 45,686, distinct from the aggregate ceiling 45,685; the source figures remain visible.',
 'shushu-046.11': 'The hauling-weight alternative is conditional and is distinguished from the received height-weighted apportionment.',
 'shushu-053.11': '68,040 daily workers is exact within the equal-work-portions model used by the working; that assumption is stated.',
 'shushu-058.14': 'The source states rounding; agreement with a largest-remainder allocation in these data does not establish that algorithm as the stated method.',
 'shushu-061.8': 'SHU.FRUSTUM.SCALE.1 gives 63,031,875/10,418 dan, about 6050.28556345. The original and Siku normalizations differ from this by factors 4/3 and 1/3 respectively.'
}
path = ROOT / 'CHECK_RECORD.md'
text = path.read_text()
lines = [l for l in text.splitlines() if l.startswith('- shushu-')]
assert len(lines) == len(units)
out = []
for u, line in zip(units, lines):
    assert line.startswith('- ' + u['id'] + ' ' ) or line.startswith('- ' + u['id'] + ':'), u['id']
    line = line.split(' | Final reconciliation:')[0]
    rr = byunit[u['id']]
    kinds = Counter(r['kind'] for _, r in rr)
    statuses = Counter(decisions[i]['status'] for i, _ in rr)
    detail = '; '.join(f'{k} {n}' for k, n in sorted(kinds.items())) or 'no correction rows'
    ds = '; '.join(f'{k} {n}' for k, n in sorted(statuses.items())) or 'no changes requiring a second reading'
    same = u['en'] == original[u['id']]['en']
    line += (f' | Final reconciliation: {len(rr)} correction-history rows ({detail}); {ds}; '
             f'final English {"unchanged" if same else "changed"} from the attachment. ' + notes.get(u['id'], '') +
             f' GPT-6 Astra, ChatGPT Pro mode, this run; {stamp}.')
    out.append(line)
prefix = text.split('## Unit records')[0]
path.write_text(prefix + '## Unit records\n\n' + '\n'.join(out) + '\n')
state = json.loads((ROOT / 'records/state.json').read_text())
state.update(second_reading_complete=True, second_reading_reconciled_utc=stamp,
             second_reading_rows_completed=len(corrections), second_reading_rows_total=len(corrections),
             final_unchanged_units=sum(u['en'] == original[u['id']]['en'] for u in units))
state.setdefault('second_reading_completed_utc', stamp)
(ROOT / 'records/state.json').write_text(json.dumps(state, indent=2) + '\n')
print(json.dumps({'unit_records_reconciled': len(out), 'correction_rows': len(corrections), 'date_utc': stamp}))
