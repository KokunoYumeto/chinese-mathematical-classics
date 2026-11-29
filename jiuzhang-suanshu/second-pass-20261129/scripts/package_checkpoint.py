"""Create a scheduled checkpoint from current deliverables only.

The original attachment is required to resume the audit. It is deliberately not
copied here. Earlier checkpoint archives and temporary Python caches are omitted.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,zipfile,hashlib
root=Path(__file__).resolve().parents[1]
s=json.loads((root/'state.json').read_text())
now=datetime.now(timezone.utc)
last=datetime.fromisoformat(s['last_checkpoint_utc'].replace('Z','+00:00'))
assert (now-last).total_seconds()>=45*60,'Checkpoint not yet due'
n=s['checkpoint_number']+1
s['checkpoint_number']=n;s['last_checkpoint_utc']=now.strftime('%Y-%m-%dT%H:%M:%SZ')
(root/'state.json').write_text(json.dumps(s,indent=2)+'\n')
name=f'CHINESE_CLASSICS_SECOND_PASS_JIUZHANG_checkpoint_{n:02d}.zip'
path=root.parent/name
assert not path.exists(),'Never replace an existing checkpoint'
with zipfile.ZipFile(path,'x',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
 for p in sorted(root.rglob('*')):
  if p.is_file() and '__pycache__' not in p.parts and p.suffix not in {'.pyc','.zip'} and not (p.parent == root/'edition' and p.suffix in {'.aux','.toc','.out','.log'}):
   z.write(p,p.relative_to(root).as_posix())
assert path.stat().st_size<500_000_000
print(json.dumps({'filename':name,'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'completed_units':s['next_index']}))
