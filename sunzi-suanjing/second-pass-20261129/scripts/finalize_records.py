"""Build the final one-line-per-unit record and summary from preserved journals."""
from pathlib import Path
from collections import Counter,defaultdict
import csv,json
from audit import ROOT
read=lambda name:[json.loads(x) for x in (ROOT/name).read_text().splitlines()]
first=read('AUDIT_JOURNAL.jsonl');second=read('SECOND_PASS_JOURNAL.jsonl')
rows=list(csv.DictReader((ROOT/'CORRECTIONS.tsv').open(),delimiter='\t'))
verified=json.loads((ROOT/'verification/AUDIT_VERIFICATION.json').read_text())
events=list(csv.DictReader((ROOT/'CHECK_EVENTS.tsv').open(),delimiter='\t'))
by=defaultdict(list);later=defaultdict(list)
for i,r in enumerate(rows,1):by[r['unit']].append((i,r))
for r in second:later[r['unit']].append(r)
math_rows={5,6,7,8,9,10,12,13,14,15,17,18,19,25,26,28,29,30,31,36,37,38,41,42,43,44,45,47,48,49,55,56,57,59,60,61,66,67,68,69,71,72,73,74,75,76,77,79,80,82,83,85,87,88,89,90,91,92,93,94,95,96,99,100,102,103,107,108,109}
lines=['# Complete second-pass check record','',f'All **166 units** were compared in original order by GPT-6 Astra (ChatGPT Pro mode), this run. **{verified["unchanged_units"]} units had no difference** and reproduce their original unit TeX byte for byte; **{verified["changed_units"]} units** have recorded English, layer or local typesetting changes. Chinese strings and every metadata value are unchanged.','',f'There are **{len(rows)} correction rows**, including {sum(r["unit"]=="edition" for r in rows)} global typesetting corrections. All rows have an explicit second reading. The journals contain **{verified["computation_certificates"]} exact computation certificates**, replayed successfully. A certificate is a discrete numerical calculation, not a count of distinct problems. Historical claims read without independent authentication are labelled accordingly.','', '## Correction totals by kind','','| Kind | Rows |','|---|---:|']
for k,n in sorted(Counter(r['kind'] for r in rows).items()):lines.append(f'| {k} | {n} |')
lines+=['','## Correction totals by layer','','| Layer | Rows |','|---|---:|']
for k,n in sorted(Counter(r['layer'] for r in rows).items()):lines.append(f'| {k} | {n} |')
lines+=['','## Check-event totals','','| Evidence level | Events |','|---|---:|']
for k,n in sorted(Counter(r['how'] for r in events).items()):lines.append(f'| {k} | {n} |')
lines+=['','## Corrections affecting numbers or mathematical interpretation','','These entries include clarifying mathematical notes as well as corrections to procedural meaning. Received Chinese numerals are never emended. Uncertain interpretations are marked medium in the correction register; numerical consistency alone is not treated as a new textual witness. Full old/new readings and Chinese evidence are in the referenced correction rows.','']
for i,r in enumerate(rows,1):
 if i in math_rows:
  lines.append(f'- **Correction {i}, {r["unit"]} ({r["layer"]}; {r["kind"]})** — {r["reason"]} Evidence/check: {r["evidence"].replace(chr(10)," ")}')
lines+=['','## Second reading and recurrence searches','','The first 107 corrections were read row by row against their Chinese and full unit context. Five records were amended; one mixed-layer correction was separated into a classic row and an editorial-gloss row. No row was withdrawn. Subsequent terminology and typesetting corrections were also reread explicitly; `SECOND_READING.tsv` gives a decision for every final correction row. The chronological journals are retained as historical transactions, so earlier wording can differ from the final amended correction register. `CORRECTIONS.tsv`, replayed from the supplied input, reproduces the final English exactly.','', 'Recurring error families were searched across all 166 units; the search results and retained contextual exceptions are recorded in `verification/RECURRENCE_CHECK.md`. The three originally flagged short translations were read in full and were not found to omit source material.','', '## Unit records','','Each following bullet is exactly one completed unit, in original order. Its comparison and calculations come from the contemporaneous first-pass journal; later amendments are appended within the same line. All quantities retain the source’s metrology and approximation rules.','']
for j in first:
 uid=j['unit'];rs=by[uid];kinds=Counter(r['kind'] for _,r in rs)
 corr=', '.join(k+(f' ×{n}' if n>1 else '') for k,n in sorted(kinds.items())) or 'none'
 details=' '.join(c['result'] for c in j['checks'])
 late=' '.join(x['explanation']+' '+ ' '.join(c['result'] for c in x['checks']) for x in later[uid])
 index=', '.join(str(i) for i,_ in rs) or 'none'
 text=f'- **{uid}** — {j["comparison"]} Final corrections: {corr}; rows {index}. Checks: {details}'
 if late:text+=' Second-reading/recurrence record: '+late
 if any(r['kind']=='typesetting' for _,r in rs):text+=' Layout: '+' '.join(r['reason'] for _,r in rs if r['kind']=='typesetting')
 text+=f' By GPT-6 Astra (ChatGPT Pro mode), first completed {j["date_utc"]}.'
 if later[uid]:text+=f' Latest amendment {later[uid][-1]["date_utc"]}.'
 lines.append(text.replace('\n',' '))
(ROOT/'CHECK_RECORD.md').write_text('\n'.join(lines)+'\n')
assert sum(s.startswith('- **sunzi-') for s in lines)==166
print('CHECK_RECORD: 166 unit lines, summary totals and mathematical-change register written.')
