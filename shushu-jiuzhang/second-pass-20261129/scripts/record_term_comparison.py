"""Record the reader's explicit lexical decisions, keyed by term and companion work."""
from pathlib import Path
from datetime import datetime,timezone
import json,sys
ROOT=Path(__file__).resolve().parents[1]
c=[json.loads(l) for l in (ROOT/'records/term_candidates.jsonl').read_text().splitlines()]
p=ROOT/'records/term_comparisons.jsonl'
existing=[json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []
keys={(x['zh'],x['other_work']) for x in existing}
new=[]
for item in json.load(sys.stdin):
    nums=item['terms'] if isinstance(item['terms'],list) else [item['terms']]
    works=item.get('works',['ceyuan-haijing','jiuzhang-suanshu','sunzi-suanjing'])
    for x in c:
        if x['term_no'] not in nums or x['other_work'] not in works or not x['count']:continue
        key=x['zh'],x['other_work'];assert key not in keys,key
        ids=item.get('evidence',[])
        if not ids:
            ids=sorted(set(k for v in x['matches'].values() for k in v))[:1]
        ids=[k for k in ids if k.startswith({'ceyuan-haijing':'ceyuan-','jiuzhang-suanshu':'jiuzhang-','sunzi-suanjing':'sunzi-'}[x['other_work']])]
        r={k:x[k] for k in ['term_no','zh','ours','this_evidence','other_work','count']}
        r.update(status=item['status'],rendering_there=item.get('there',''),reason=item['reason'],evidence=ids,date_utc=datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z'),who='GPT-6 Astra, ChatGPT Pro mode, this run')
        new.append(r);keys.add(key)
with p.open('a') as f:
    for x in new:f.write(json.dumps(x,ensure_ascii=False)+'\n')
print(json.dumps({'added':len(new),'total':len(existing)+len(new)}))
