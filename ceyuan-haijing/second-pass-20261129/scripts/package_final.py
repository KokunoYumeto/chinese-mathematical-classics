"""Package the completed edition and verify every delivered file's digest.

Usage: python scripts/package_final.py --source EXTRACTED_ORIGINAL_ATTACHMENT
The input attachment and external source material are not copied into the ZIP.
An existing final archive is never overwritten.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile
import audit


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path,required=True)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    root=audit.ROOT
    validation=json.loads((root/'review/FINAL_VALIDATION.json').read_text())
    assert validation['status']=='PASS'
    assert validation['final_pdf_sha256']==sha(root/'edition/ceyuan-haijing.pdf')
    assert validation['counts']['units']==821
    assert validation['counts']['correction_rows']==validation['counts']['second_readings']
    with (args.source/'MANIFEST.tsv').open() as f:
        original=list(csv.DictReader(f,delimiter='\t'))
    source_hashes={r['sha256'] for r in original}
    assert sha(args.source/'MANIFEST.tsv')==validation['source_manifest_sha256']
    output=args.output or root.parent/'archives/CHINESE_CLASSICS_SECOND_PASS_CEYUAN.zip'
    output=output.resolve()
    assert not output.exists(),'Final archive already exists; no overwrite performed.'
    assert not output.is_relative_to(root.resolve()),'Keep the archive outside the deliverable tree.'
    output.parent.mkdir(parents=True,exist_ok=True)
    manifest=root/'DELIVERABLE_MANIFEST.tsv'
    files=[]
    for path in sorted(root.rglob('*')):
        if not path.is_file():
            continue
        relative=path.relative_to(root)
        if '__pycache__' in relative.parts or relative.parts[0]=='build' or path.suffix in {'.pyc','.zip'} or path==manifest:
            continue
        assert not path.is_symlink(),relative.as_posix()
        assert sha(path) not in source_hashes,('Unchanged attachment',relative.as_posix())
        assert relative.parts[0] in {'edition','review','scripts'} or len(relative.parts)==1,relative.as_posix()
        files.append(path)
    names={p.relative_to(root).as_posix() for p in files}
    required={'edition/units.jsonl','edition/ceyuan-haijing.tex','edition/ceyuan-haijing.pdf',
              'edition/SOURCES.md','CORRECTIONS.tsv','CHECK_RECORD.md','CHECK_EVENTS.tsv',
              'TERMS.md','TERMS_CROSSWORK.tsv','PDF_CHECK.md','README.md','OPEN_DECISIONS.md',
              'progress.log','review/FINAL_VALIDATION.json','scripts/package_final.py'}
    assert required<=names,sorted(required-names)
    with manifest.open('w',newline='') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['path','bytes','sha256'])
        for path in files:
            writer.writerow([path.relative_to(root).as_posix(),path.stat().st_size,sha(path)])
    files.append(manifest)
    expected={p.relative_to(root).as_posix():p for p in files}
    temporary=output.with_name(output.name+'.building')
    assert not temporary.exists(),'A previous unfinished package needs inspection.'
    with zipfile.ZipFile(temporary,'x',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name,path in sorted(expected.items()):
            z.write(path,name)
    assert temporary.stat().st_size<500_000_000,'Archive exceeds the user size limit.'
    with zipfile.ZipFile(temporary) as z:
        assert z.testzip() is None,'ZIP integrity failure'
        assert len(z.namelist())==len(set(z.namelist()))
        assert set(z.namelist())==set(expected)
        for name,path in expected.items():
            pure=PurePosixPath(name)
            assert not pure.is_absolute() and '..' not in pure.parts
            data=z.read(name)
            assert len(data)==path.stat().st_size
            assert hashlib.sha256(data).hexdigest()==sha(path),name
        rows=list(csv.DictReader(z.read('DELIVERABLE_MANIFEST.tsv').decode().splitlines(),delimiter='\t'))
        assert {r['path'] for r in rows}==set(expected)-{'DELIVERABLE_MANIFEST.tsv'}
        for row in rows:
            data=z.read(row['path'])
            assert len(data)==int(row['bytes']) and hashlib.sha256(data).hexdigest()==row['sha256']
    temporary.rename(output)
    record=dict(status='PASS',date_utc=audit.now(),filename=output.name,
                size_bytes=output.stat().st_size,sha256=sha(output),
                file_count=len(files),manifest_entries=len(files)-1,
                uncompressed_bytes=sum(p.stat().st_size for p in files),
                zip_integrity='PASS',all_file_hashes='PASS',unchanged_attachments=0,
                earlier_archives=0,maximum_bytes=500_000_000)
    (root.parent/'.final_package.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(record))


if __name__=='__main__':
    main()
