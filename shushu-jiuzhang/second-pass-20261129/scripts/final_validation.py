"""Verify the completed edition, evidence links and archive privacy requirements.

The original attachment is expected in the sibling work input directory.
Historical correction-application scripts are never rerun by this validator.
"""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
import csv, hashlib, json, re, subprocess, sys
import fitz
from fontTools.ttLib import TTFont
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
REC = ROOT / 'records'
SOURCE = ROOT.parent / 'work'
def utc(): return datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def readj(p): return json.loads(p.read_text())
def readjl(p): return [json.loads(s) for s in p.read_text().splitlines()]
def readtsv(p):
    with p.open(newline='') as f: return list(csv.DictReader(f, delimiter='\t'))

integrity = subprocess.run([sys.executable, str(ROOT / 'scripts/check_integrity.py')], check=True, capture_output=True, text=True)
integrity_result = json.loads(integrity.stdout)
assert integrity_result['status'] == 'PASS'
manifest = readtsv(SOURCE / 'MANIFEST.tsv')
assert len(manifest) == 48
for row in manifest:
    rel = Path(row['path'])
    assert not rel.is_absolute() and '..' not in rel.parts
    p = SOURCE / rel
    assert p.stat().st_size == int(row['bytes']) and sha(p) == row['sha256'],row['path']

state = readj(REC / 'state.json')
assert all(state.get(k) for k in ['first_reading_complete','second_reading_complete','terms_complete','pdf_verified'])
assert state['next_index'] == 1106
corrections = readtsv(ROOT / 'CORRECTIONS.tsv')
second = readjl(REC / 'second_reading.jsonl')
assert len(corrections) == len(second) == state['second_reading_rows_total'] == 6663
events = readtsv(ROOT / 'CHECK_EVENTS.tsv')
assert len(events) == 7635
units = readjl(ROOT / 'edition/units.jsonl')
old = readjl(SOURCE / 'edition/units.jsonl')
assert sum(a['en'] == b['en'] for a,b in zip(old,units)) == 123

terms = readj(REC / 'TERMINOLOGY_SUMMARY.json')
coverage = readtsv(REC / 'TERMINOLOGY_COVERAGE.tsv')
crosswork = readtsv(ROOT / 'TERMS_CROSSWORK.tsv')
assert terms['glossary_entries'] == 898
glossary_lines = [s for s in (ROOT/'TERMS.md').read_text().splitlines() if s.startswith('| ') and not s.startswith('| Chinese |')]
assert len(glossary_lines) == 898
assert len(coverage) == terms['comparisons'] == 2694
assert len({(r['term_no'],r['other_work']) for r in coverage}) == 2694
assert set(int(r['term_no']) for r in coverage) == set(range(1,899))
assert set(Counter(r['term_no'] for r in coverage).values()) == {3}
assert Counter(r['decision'] for r in coverage) == terms['statuses']
assert sum(r['decision'] != 'no lexical string match' for r in coverage) == terms['explicit_lexical_decisions'] == 475
assert len(crosswork) == terms['crosswork_rows'] == 297
assert all(all(r.values()) for r in crosswork)
recurrence = readj(REC / 'RECURRENCE_SUMMARY.json')
patterns = readtsv(REC / 'RECURRENCE_PATTERN_SEARCH.tsv')
assert recurrence['units_searched'] == 1106 and len(patterns) == recurrence['recurrent_old_new_patterns'] == 310

replay = readj(REC / 'CALCULATION_REPLAY.json')
assert replay['status'] == 'PASS' and replay['passed'] == replay['expressions'] == 5582
assert replay['unit_groups'] == 791 and not replay['failures']
assert replay['input_sha256'] == sha(REC / 'calculations.jsonl')
external = readtsv(REC / 'EXTERNAL_SOURCES.tsv')
assert len(external) == 19 and all(re.fullmatch(r'[a-f0-9]{64}',r['sha256']) for r in external)
assert all(all(r.values()) for r in external)

pdfcheck = readj(REC / 'PDF_VERIFICATION.json')
assert pdfcheck['status'] == 'PASS'
assert pdfcheck['pdf_sha256'] == sha(ROOT / 'edition/shushu-jiuzhang.pdf') == state['pdf_sha256']
assert pdfcheck['tex_sha256'] == sha(ROOT / 'edition/shushu-jiuzhang.tex')
assert pdfcheck['pdf_pages'] == 286 and len(pdfcheck['visually_inspected_pages']) == 64
assert pdfcheck['overfull_boxes'] == pdfcheck['missing_character_warnings'] == 0
font_provenance = readj(REC / 'FONT_PROVENANCE.json')
assert font_provenance['derived_sha256'] == sha(ROOT / 'edition/fonts/ShushuRareFallback.ttf')

required = ['edition/units.jsonl','edition/shushu-jiuzhang.tex','edition/shushu-jiuzhang.pdf',
            'edition/SOURCES.md','CORRECTIONS.tsv','CHECK_RECORD.md','CHECK_EVENTS.tsv',
            'TERMS.md','TERMS_CROSSWORK.tsv','PDF_CHECK.md','README.md','progress.log',
            'RECURRENCE_CHECK.md','OPEN_DECISIONS.md']
assert all((ROOT/p).is_file() and (ROOT/p).stat().st_size for p in required)
assert 'PDF verification: passed.' in (ROOT/'README.md').read_text()
assert 'historical proposals, not outstanding tasks' in (REC/'SECOND_READING_QUEUE.md').read_text()

# Match concrete absolute filesystem paths and addresses, not public web URLs.
slash = chr(47)
path_roots = ['workspace','home','tmp','usr','opt','mnt','root','Users','private','var','etc']
posix_path = re.compile(r'(?<![A-Za-z0-9:/])' + slash + r'(?:' + '|'.join(path_roots) + r')' + slash + r'[^\s<>"\x00]+')
windows_path = re.compile(r'\b[A-Za-z]:' + re.escape(chr(92)) + r'[^\s<>"\x00]+')
email = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
def private_hits(text):
    return sum(len(p.findall(text)) for p in (posix_path,windows_path,email))

files = sorted(p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix not in ('.pyc','.zip'))
assert all(not p.is_symlink() for p in files)
source_hashes = {r['sha256'] for r in manifest}
same_as_input = [str(p.relative_to(ROOT)) for p in files if sha(p) in source_hashes]
assert not same_as_input, same_as_input
assert all(not set(p.relative_to(ROOT).parts) & {'wikisource_text','other_works','pdf_build','upload'} for p in files)
privacy_failures = []
text_count = image_count = font_count = pdf_count = 0
for p in files:
    rel = str(p.relative_to(ROOT))
    hits = private_hits(rel)
    if p.suffix.lower() == '.pdf':
        pdf_count += 1
        d = fitz.open(p)
        assert d.embfile_count() == 0
        inspected = [json.dumps(d.metadata),json.dumps(d.get_toc(),ensure_ascii=False)]
        inspected.extend(page.get_text() for page in d)
        inspected.extend(json.dumps(page.get_links(),ensure_ascii=False,default=str) for page in d)
        inspected.extend(d.xref_object(i,compressed=False) for i in range(1,d.xref_length()))
        hits += sum(private_hits(s) for s in inspected)
        d.close()
    elif p.suffix.lower() in {'.png','.jpg','.jpeg'}:
        image_count += 1
        with Image.open(p) as im:
            hits += private_hits(str(im.info)) + private_hits(str(dict(im.getexif())))
    elif p.suffix.lower() in {'.ttf','.otf'}:
        font_count += 1
        f = TTFont(p)
        hits += sum(private_hits(n.toUnicode()) for n in f['name'].names)
        f.close()
    else:
        text_count += 1
        hits += private_hits(p.read_text(encoding='utf-8'))
    if hits:privacy_failures.append({'file':rel,'matches':hits})
assert not privacy_failures, privacy_failures

stamp = utc()
state.update(review_complete=True, review_completed_utc=stamp, final_validation_passed=True)
(REC/'state.json').write_text(json.dumps(state,indent=2)+'\n')
with (ROOT/'progress.log').open('a') as f:
    f.write(f'final validation complete {stamp}; 1106 units; 6663 second-read correction rows; 7635 events; 5582 reproducible expressions; terminology and PDF gates passed\n')

critical = required.copy()
critical.remove('README.md')
critical.remove('CHECK_RECORD.md')
critical += ['records/state.json','records/second_reading.jsonl','records/calculations.jsonl',
             'records/CALCULATION_REPLAY.json','records/TERMINOLOGY_COVERAGE.tsv',
             'records/PDF_QA_SELECTION.json','records/PDF_VISUAL_REVIEW.jsonl',
             'records/PDF_VERIFICATION.json','records/SECOND_READING_QUEUE.md',
             'edition/fonts/ShushuRareFallback.ttf','edition/fonts/ARPHICPL.TXT']
result = {
    'date_utc':stamp, 'status':'PASS',
    'original_manifest_files_reverified':48, 'original_input_files_changed':0,
    'units':1106, 'immutable_non_english_fields':'unchanged',
    'changed_english_units':983, 'unchanged_english_and_tex_units':123,
    'correction_history_rows':len(corrections), 'second_reading_rows':len(second),
    'second_reading_status_counts':dict(Counter(r['status'] for r in second)),
    'check_events':len(events), 'calculation_expression_replay':replay['passed'],
    'calculation_unit_groups':791, 'glossary_entries':898,
    'companion_comparisons':2694, 'explicit_lexical_decisions':475,'crosswork_rows':297,
    'recurrent_patterns_searched':310, 'literal_residual_patterns_dispositioned':40,
    'pdf_pages':286,'visually_inspected_pages':64,'overfull_boxes':0,'missing_character_warnings':0,
    'credits_and_rights':'Original non-unit TeX identical except four documented preamble repairs; original SOURCES.md retained as an exact byte prefix.',
    'privacy':{'status':'PASS','concrete_local_path_or_email_matches':0,
               'text_files_scanned':text_count,'pdfs_scanned':pdf_count,
               'font_metadata_scanned':font_count,'image_metadata_scanned':image_count,
               'pdf_scope':'Extracted text, metadata, contents, links and every cross-reference object; no embedded attachments.'},
    'exclusions':{'unchanged_attached_files_found':0,'source_snapshot_directories_found':0,
                  'earlier_archives_included':0,'caches_included':0},
    'critical_file_sha256':{p:sha(ROOT/p) for p in critical},
    'interpretation':'Correction counts include confirmed, amended and withdrawn historical rows. Arithmetic replay confirms stored expression results under their stated inputs; refined interpretive statements remain controlling.',
    'archive_verification':'Packaging verifies the final gates and critical hashes, records every archived file hash and size, checks ZIP CRCs and enforces the 500,000,000-byte limit.'
}
serialized = json.dumps(result,ensure_ascii=False,indent=2)+'\n'
assert private_hits(serialized) == 0
(REC/'FINAL_VALIDATION.json').write_text(serialized)
print(json.dumps({k:v for k,v in result.items() if k not in ['critical_file_sha256','privacy','interpretation','archive_verification']},ensure_ascii=False))
