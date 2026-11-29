"""Create a uniquely numbered checkpoint only when a 45-minute interval is due.
Uploads are performed separately by the authorized persistence service.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, zipfile
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT.parent
start=datetime.fromisoformat((ROOT/'progress.log').read_text().splitlines()[0].replace('Z','+00:00'))
now=datetime.now(timezone.utc)
interval=int((now-start).total_seconds()//2700)
state_path=BASE/'.checkpoint_state.json'
state=json.loads(state_path.read_text()) if state_path.exists() else {'created':0}
if interval<=state.get('interval',state['created']):
    print(json.dumps({'due':False,'elapsed_minutes':round((now-start).total_seconds()/60,2),'next_interval':state.get('interval',state['created'])+1}));raise SystemExit
source=BASE/'source'
if not (ROOT/'MANIFEST_CHECK.tsv').exists():
    rows=list(csv.DictReader((source/'MANIFEST.tsv').open(),delimiter='\t'))
    with (ROOT/'MANIFEST_CHECK.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['path','expected_bytes','actual_bytes','expected_sha256','actual_sha256','status'])
        for r in rows:
            d=(source/r['path']).read_bytes();sha=hashlib.sha256(d).hexdigest();assert len(d)==int(r['bytes']) and sha==r['sha256']
            w.writerow([r['path'],r['bytes'],len(d),r['sha256'],sha,'PASS'])
reviews=[json.loads(l) for l in (ROOT/'review/unit_reviews.jsonl').read_text().splitlines()]
# Preserve the current authoritative README and review reports unchanged.
archive_dir=BASE/'archives';archive_dir.mkdir(exist_ok=True)
n=state['created']+1
name=f'CHINESE_CLASSICS_SECOND_PASS_CEYUAN_checkpoint_{n:02d}.zip';out=archive_dir/name
assert not out.exists()
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in sorted(ROOT.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts or p.suffix in {'.pyc','.zip'}:continue
        rel=p.relative_to(ROOT);original=source/rel
        if original.exists() and p.read_bytes()==original.read_bytes():continue
        z.write(p,str(rel))
assert out.stat().st_size<500_000_000
state={'created':n,'interval':interval,'created_utc':now.isoformat(),'name':name,'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'size_bytes':out.stat().st_size,'last_unit':reviews[-1]['id'],'saved':False}
state_path.write_text(json.dumps(state,indent=2)+'\n')
print(json.dumps({'due':True,'path':str(out),'metadata':state}))
