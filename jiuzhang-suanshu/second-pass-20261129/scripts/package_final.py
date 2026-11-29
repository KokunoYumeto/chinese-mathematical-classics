"""Package the completed deliverables and verify every archived manifest entry.

Earlier checkpoints and original attachments are never modified or nested.
"""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,io,json,zipfile
ROOT=Path(__file__).resolve().parents[1]
def include(p):
    return p.is_file() and '__pycache__'not in p.parts and p.suffix not in {'.pyc','.zip'} and not(p.parent==ROOT/'edition' and p.suffix in {'.aux','.toc','.out','.log'})
def digest(data):return hashlib.sha256(data).hexdigest()
state=json.loads((ROOT/'state.json').read_text());assert state['next_index']==689
assert 'Passed 'in (ROOT/'FINAL_INTEGRITY.md').read_text()
assert '**Passed.**'in (ROOT/'PDF_CHECK.md').read_text()
assert 'pending second reading'not in (ROOT/'CORRECTIONS.tsv').read_text()
stamp=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
state['status']='complete';state['completed_utc']=stamp
state['final_counts']={'units':689,'changed_units':405,'unchanged_units':284,'correction_rows':805,'check_events':2218,'terms':666,'crosswork_contrasts':177,'pdf_pages':157}
(ROOT/'state.json').write_text(json.dumps(state,indent=2)+'\n')
with (ROOT/'progress.log').open('a')as f:f.write('final gates passed; packaging completed deliverables '+stamp+'\n')
files=sorted(p for p in ROOT.rglob('*')if include(p)and p.name!='MANIFEST.tsv')
manifest=io.StringIO();w=csv.writer(manifest,delimiter='\t',lineterminator='\n');w.writerow(['path','bytes','sha256'])
for p in files:w.writerow([p.relative_to(ROOT).as_posix(),p.stat().st_size,digest(p.read_bytes())])
(ROOT/'MANIFEST.tsv').write_text(manifest.getvalue())
files.append(ROOT/'MANIFEST.tsv')
target=ROOT.parent/'CHINESE_CLASSICS_SECOND_PASS_JIUZHANG.zip'
assert not target.exists(),'Do not overwrite an existing final archive'
with zipfile.ZipFile(target,'x',zipfile.ZIP_DEFLATED,compresslevel=8)as z:
    for p in sorted(files):
        assert not p.is_symlink()
        z.write(p,p.relative_to(ROOT).as_posix())
assert target.stat().st_size<500_000_000
with zipfile.ZipFile(target)as z:
    assert z.testzip() is None
    names=set(z.namelist());assert len(names)==len(z.namelist())==len(files)
    assert not any(x.startswith('/')or '..'in Path(x).parts or x.endswith('.zip')for x in names)
    entries=list(csv.DictReader(io.StringIO(z.read('MANIFEST.tsv').decode()),delimiter='\t'))
    assert {x['path']for x in entries}|{'MANIFEST.tsv'}==names
    for r in entries:
        data=z.read(r['path']);assert len(data)==int(r['bytes'])and digest(data)==r['sha256']
    for checkpoint in ROOT.parent.glob('CHINESE_CLASSICS_SECOND_PASS_JIUZHANG_checkpoint_*.zip'):
        with zipfile.ZipFile(checkpoint)as old:
            assert set(old.namelist())<=names,(checkpoint.name,set(old.namelist())-names)
print(json.dumps({'filename':target.name,'files':len(files),'bytes':target.stat().st_size,'sha256':digest(target.read_bytes()),'manifest_verified':True,'all_checkpoint_deliverable_paths_retained':True}))
