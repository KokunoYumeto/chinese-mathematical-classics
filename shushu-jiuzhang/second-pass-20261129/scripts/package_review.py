"""Prepare a timed, self-contained work-product checkpoint or a final archive.

Unchanged input files, source snapshots, caches, and older ZIPs are excluded.
The original attached archive supplies the retained source material on resume.
This script creates bytes only; successful durable upload is recorded separately.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv, hashlib, json, sys, zipfile

ROOT=Path(__file__).resolve().parents[1]

def utc():
    return datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')

from refresh_reports import refresh


def package(kind):
    state=refresh();now=datetime.now(timezone.utc)
    if kind=='checkpoint':
        last=datetime.fromisoformat(state['last_checkpoint_utc'].replace('Z','+00:00'))
        if (now-last).total_seconds()<2700:
            raise SystemExit('Checkpoint is not yet due; no archive created.')
        nn=state['checkpoints']+1
        name=f'CHINESE_CLASSICS_SECOND_PASS_SHUSHU_checkpoint_{nn:02d}.zip'
    elif kind=='final':
        assert state['next_index']==1106,'Every unit must be complete before a final archive.'
        assert state.get('second_reading_complete') and state.get('terms_complete') and state.get('pdf_verified'),'Final verification gates are not complete.'
        validation=json.loads((ROOT/'records/FINAL_VALIDATION.json').read_text())
        assert validation['status']=='PASS','Final integrity and privacy validation must pass.'
        for rel,digest in validation['critical_file_sha256'].items():
            assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==digest,('A verified deliverable changed',rel)
        name='CHINESE_CLASSICS_SECOND_PASS_SHUSHU.zip'
    else:raise SystemExit('Expected checkpoint or final')
    out=ROOT.parent/'deliverables';out.mkdir(exist_ok=True)
    dest=out/name
    assert not dest.exists(),'Never overwrite an earlier archive.'
    files=sorted(p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix not in ('.pyc','.zip'))
    contents={str(p.relative_to(ROOT)):p.read_bytes() for p in files}
    if kind=='checkpoint':
        snapshot_state=dict(state)
        snapshot_state['checkpoints']=nn
        snapshot_state['last_checkpoint_utc']=utc()
        snapshot_state['checkpoint_filename']=name
        contents['records/state.json']=(json.dumps(snapshot_state,indent=2)+'\n').encode()
    manifest='path\tbytes\tsha256\n'+''.join(f'{n}\t{len(b)}\t{hashlib.sha256(b).hexdigest()}\n' for n,b in sorted(contents.items()))
    with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for n,b in sorted(contents.items()):z.writestr(n,b)
        z.writestr('OUTPUT_MANIFEST.tsv',manifest)
    assert dest.stat().st_size<500_000_000
    with zipfile.ZipFile(dest) as z:assert z.testzip() is None
    print(json.dumps({'filename':name,'bytes':dest.stat().st_size,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'completed_units':state['next_index'],'created_utc':utc()},ensure_ascii=False))

if __name__=='__main__':
    if sys.argv[1]=='refresh':refresh()
    else:package(sys.argv[1])
