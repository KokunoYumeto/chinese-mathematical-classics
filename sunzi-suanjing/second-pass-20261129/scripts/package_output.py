"""Package current deliverables without caches, source inputs or prior archives."""
from pathlib import Path
import argparse,hashlib,json,zipfile
from audit import ROOT
p=argparse.ArgumentParser();p.add_argument('destination',type=Path);a=p.parse_args()
assert not a.destination.exists(),'Never overwrite an existing archive'
files=[]
for q in sorted(ROOT.rglob('*')):
    if not q.is_file() or '__pycache__' in q.parts or q.suffix in ('.pyc','.zip','.aux','.out','.toc') or (q.suffix=='.log' and q.name!='progress.log') or q.name.endswith('.synctex.gz') or any(part.startswith('.') for part in q.relative_to(ROOT).parts):continue
    files.append(q)
assert ROOT/'progress.log' in files, 'The required audit progress log must be included'
# Every delivery has a self-contained file manifest; its own hash is omitted.
manifest=ROOT/'DELIVERABLE_MANIFEST.tsv'
if manifest in files:files.remove(manifest)
manifest.write_text('path\tbytes\tsha256\n'+''.join(f'{q.relative_to(ROOT)}\t{q.stat().st_size}\t{hashlib.sha256(q.read_bytes()).hexdigest()}\n' for q in files))
files.append(manifest)
with zipfile.ZipFile(a.destination,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for q in files:z.write(q,q.relative_to(ROOT))
assert a.destination.stat().st_size<500_000_000
with zipfile.ZipFile(a.destination) as z:assert z.testzip() is None
print(json.dumps({'filename':a.destination.name,'bytes':a.destination.stat().st_size,'sha256':hashlib.sha256(a.destination.read_bytes()).hexdigest(),'files':len(files)}))
