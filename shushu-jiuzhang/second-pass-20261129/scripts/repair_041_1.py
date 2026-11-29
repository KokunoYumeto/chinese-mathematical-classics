"""Immediately repair two unintended word-prefix substitutions in unit 041.1.

The numerical and semantic review remains the same; this records the mechanical
repair separately so that the mandatory second reading can reconcile every row.
"""
from pathlib import Path
import json
from review import unit_tex, append_tsv, utc, WHO

ROOT = Path(__file__).resolve().parents[1]
uid = 'shushu-041.1'
path = ROOT / 'edition/units.jsonl'
lines = path.read_text().splitlines()
units = [json.loads(x) for x in lines]
i = next(i for i, u in enumerate(units) if u['id'] == uid)
u = units[i]
before = dict(u)
dt = utc()
repairs = [('Bingommandery', 'Commandery'), ('Jiagain', 'Again')]
rows = []
for old, new in repairs:
    assert u['en'].count(old) == 2
    u['en'] = u['en'].replace(old, new)
    for occurrence in (1, 2):
        rows.append([uid, u['section'], 'classic', old, new,
                     f'Immediately repair an unintended prefix match during commandery-name normalization; occurrence {occurrence} of 2.',
                     '郡 and 又/亦: only isolated A, B, C, D names were intended for replacement.',
                     'typesetting', 'pending second reading'])
assert u['zh'] == before['zh']
tp = ROOT / 'edition/shushu-jiuzhang.tex'
t = tp.read_text()
assert t.count(unit_tex(before)) == 1
lines[i] = json.dumps(u, ensure_ascii=False)
path.write_text('\n'.join(lines) + '\n')
tp.write_text(t.replace(unit_tex(before), unit_tex(u), 1))
append_tsv('CORRECTIONS.tsv', rows)
append_tsv('CHECK_EVENTS.tsv', [[uid + '.repair1', dt, WHO,
    'targeted proof check',
    'Immediate mechanical repair restored two Commandery and two Again occurrences after overbroad initial-letter substitution; all numerical data are unchanged.',
    uid + '; ' + u['section']]])
rp = ROOT / 'records/reviews.jsonl'
rl = rp.read_text().splitlines()
for j, line in enumerate(rl):
    r = json.loads(line)
    if r['id'] == uid:
        r['immediate_repairs'] = {'date_utc': dt, 'pairs': repairs, 'occurrences_each': 2}
        rl[j] = json.dumps(r, ensure_ascii=False)
rp.write_text('\n'.join(rl) + '\n')
cp = ROOT / 'CHECK_RECORD.md'
cl = cp.read_text().splitlines()
for j, line in enumerate(cl):
    if line.startswith('- ' + uid + ' —'):
        cl[j] = line.replace(' Corrections: ', ' Immediate mechanical repair restored two Commandery and two Again occurrences after an overbroad prefix replacement. Corrections: typesetting, typesetting, typesetting, typesetting, ')
cp.write_text('\n'.join(cl) + '\n')
with (ROOT / 'records/SECOND_READING_QUEUE.md').open('a') as f:
    f.write('\n- Unit 041.1: four initial-letter replacement occurrences accidentally affected Commandery and Again and were repaired immediately. During row-by-row second reading, identify and withdraw those four overbroad occurrences (old ` C` or ` A`) and confirm the four mechanical repair rows; ensure the final English remains Commandery/Again.\n')
print('Immediate repair complete:', uid, dt)
