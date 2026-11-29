"""Reproduce the edition's structural, arithmetic, provenance and PDF gates.

Usage: python scripts/final_validate.py --source EXTRACTED_ORIGINAL_ATTACHMENT
The supplied source archive is required for comparison but is never repackaged.
"""
import argparse
import collections
import csv
import hashlib
import json
import re
from pathlib import Path
import fitz
import sympy as sp
from fontTools.ttLib import TTFont
import audit
import second_read

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def table(path):return list(csv.DictReader(path.open(),delimiter='\t'))
def jsonlines(path):return list(map(json.loads,path.open()))
def without_translator_notes(text):
    result=[];position=0
    while position<len(text):
        match=re.search(r'\[Translator[’\']s note:',text[position:])
        if not match:result.append(text[position:]);break
        start=position+match.start();result.append(text[position:start]);end=start;depth=0
        while end<len(text):
            if text[end]=='[':depth+=1
            elif text[end]==']':
                depth-=1
                if depth==0:end+=1;break
            end+=1
        assert depth==0,'Unclosed translator note'
        position=end
    return ''.join(result)

def main():
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);a=p.parse_args()
    root=audit.ROOT;source=a.source
    manifest=table(source/'MANIFEST.tsv')
    for r in manifest:
        file=source/r['path'];assert file.stat().st_size==int(r['bytes']),r['path'];assert sha(file)==r['sha256'],r['path']
    original=jsonlines(source/'edition/units.jsonl');units=audit.load();assert len(units)==len(original)==821
    for old,new in zip(original,units):
        assert {k:v for k,v in old.items() if k!='en'}=={k:v for k,v in new.items() if k!='en'},new['id']
    by={u['id']:u for u in units};original_by={u['id']:u for u in original}
    reviews=audit.ledger();assert [r['id'] for r in reviews]==[u['id'] for u in units]
    for r in reviews:
        assert r['review'].strip()
        assert r['zh_sha256']==hashlib.sha256(by[r['id']]['zh'].encode()).hexdigest(),r['id']
    corrections=table(root/'CORRECTIONS.tsv');rereads=table(root/'review/correction_reread.tsv')
    assert list(corrections[0])==audit.FIELDS
    assert len(rereads)==len(corrections)
    assert sorted(int(r['row']) for r in rereads)==list(range(1,len(corrections)+1))
    for r in rereads:
        c=corrections[int(r['row'])-1]
        assert second_read.digest(c)==r['after_sha256'],('reread digest',r['row'])
        assert r['confidence'] in ('high','medium','low') and r['notes'].strip()
        assert c['confidence']==r['confidence']+'; '+r['action']+' on second reading'
    replay={u['id']:u['en'] for u in original};global_rows=[]
    for n,c in enumerate(corrections,1):
        assert c['unit'] in by and c['section']==by[c['unit']]['section']
        assert all(c[k].strip() for k in audit.FIELDS if k!='new'),(n,'empty required field')
        if c['layer']=='edition typography (global)':global_rows.append(n);continue
        old=c['old'];new=c['new'];uid=c['unit']
        if old=='__APPEND__':replay[uid]+='\n\n'+new
        else:
            assert old in replay[uid],('correction replay',n,uid)
            replay[uid]=replay[uid].replace(old,new)
    assert all(replay[u['id']]==u['en'] for u in units),'Unlogged or unreplayable English change'
    tex=(root/'edition/ceyuan-haijing.tex').read_text();oldtex=(source/'edition/ceyuan-haijing.tex').read_text()
    for u in units:assert tex.count(audit.unit_tex(u))==1,('TeX synchronization',u['id'])
    zhblocks=lambda text:re.findall(r'\\begin\{unitzh\}.*?\\end\{unitzh\}',text,re.S)
    assert zhblocks(tex)==zhblocks(oldtex),'Chinese TeX block changed'
    unchanged=[u for u in units if u['en']==original_by[u['id']]['en']]
    for u in unchanged:assert audit.unit_tex(u) in oldtex,('Unchanged unit TeX',u['id'])
    title=lambda text:text[text.index('\\begin{titlepage}'):text.index('\\end{titlepage}')+len('\\end{titlepage}')]
    end=lambda text:text[text.index('\\clearpage\\section*{Sources}'):]
    assert title(tex)==title(oldtex),'Original credits changed'
    assert end(tex)==end(oldtex),'Original source/rights notice changed'
    assert (root/'edition/SOURCES.md').read_text().startswith((source/'edition/SOURCES.md').read_text().rstrip())
    events=table(root/'CHECK_EVENTS.tsv');assert list(events[0])==audit.EVENTS
    assert len({e['id'] for e in events})==len(events),'Duplicate check event identifier'
    event_by=collections.defaultdict(list)
    for e in events:
        uid=e['where'].split()[0];assert uid in by;event_by[uid].append(e)
        assert e['who']==audit.WHO and e['result'].strip()
    assert all(event_by[u['id']] for u in units)
    certificates=jsonlines(root/'review/computations.jsonl')
    ctx={k:getattr(sp,k) for k in ('Rational','sqrt','Symbol','symbols','factor','expand','simplify')}
    ctx.update({k:sp.sympify(v) for k,v in json.loads((root/'review/geometry.json').read_text()).items()})
    for n,c in enumerate(certificates,1):
        assert sp.simplify(sp.sympify(c['lhs'],locals=ctx)-sp.sympify(c['rhs'],locals=ctx))==0,(n,c['unit'],c['label'])
        assert c['residual']=='0'
        assert any(e['how']=='computation or formal certificate' and e['result'].startswith(c['label']+':') for e in event_by[c['unit']]),('Missing computation event',n)
    certcounts=collections.Counter(c['unit'] for c in certificates)
    # 006.5 defines the four-gate diagram and announces the later questions;
    # it supplies no numerical problem, answer or computational instruction.
    setups=[u['id'] for u in units if re.match(r'^(?:或問|問曰|假令有圓城|今有圓城)',u['zh']) and u['id']!='ceyuan-006.5']
    assert all(certcounts[x] for x in setups),('Question without certificate',[x for x in setups if not certcounts[x]])
    for u in units:
        body=without_translator_notes(u['en'])
        assert not re.search(r'[=√≈]|\b[BCxyz]\b',body),('Unmarked modern notation',u['id'])
        if re.match(r'^[按案][：:]',u['zh']):assert u['en'].startswith('[Siku editors:'),('Editorial layer',u['id'])
        depth=0
        for char in u['en']:
            if char=='[':depth+=1
            elif char==']':depth-=1
            assert depth>=0,('Unbalanced bracket',u['id'])
        assert depth==0,('Unbalanced bracket',u['id'])
    catalog=table(root/'review/terms_catalog.tsv');coverage=table(root/'review/CROSSWORK_COVERAGE.tsv')
    assert len(coverage)==(len(catalog)+15)*3
    other={u['id']:u for f in (source/'other_works').glob('*.jsonl') for u in jsonlines(f)}
    decisions=table(root/'review/crosswork_decisions.tsv');cross=table(root/'TERMS_CROSSWORK.tsv')
    assert len(cross)==len(decisions)
    assert list(cross[0])==['zh','this_work','other_work','rendering_there','ours','reason']
    for r in decisions:
        assert any(z in by['ceyuan-'+r['ceyuan_unit']]['zh'] for z in r['zh'].split('、')),r
        assert any(z in other[r['other_unit']]['zh'] for z in r['zh'].split('、')),r
    build=json.loads((root/'review/PDF_BUILD.json').read_text());geometry=json.loads((root/'review/PDF_GEOMETRY.json').read_text())
    assert build['final_pdf_sha256']==sha(root/'edition/ceyuan-haijing.pdf')==geometry['pdf_sha256']
    assert build['tex_sha256']==sha(root/'edition/ceyuan-haijing.tex')
    assert build['units_sha256']==sha(root/'edition/units.jsonl')
    last=build['passes'][-1];assert last['stable'] and not last['missing_characters'] and last['maximum_overfull_pt']<=2
    assert geometry['margin_labels']==821 and not geometry['outside_page_spans']
    visual=table(root/'review/PDF_VISUAL_REVIEW.tsv')
    for r in visual:
        assert r['status']=='visually inspected; pass',r['pdf_page']
        filename='rare-characters.png' if r['pdf_page']=='rare-character contact sheet' else 'page-'+r['pdf_page'].zfill(3)+'.png'
        assert sha(root/'review/pdf_previews'/filename)==r['image_sha256']
    doc=fitz.open(root/'edition/ceyuan-haijing.pdf');assert len(doc)==geometry['page_count']
    # Compare actual tiny margin labels with the settled auxiliary page index;
    # references to other units in translator notes are not margin labels.
    label_pages=collections.defaultdict(list)
    for page_number,page in enumerate(doc,1):
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines',[]):
                for span in line['spans']:
                    if re.fullmatch(r'ceyuan-\d{3}\.\d+',span['text']) and span['size']<7:
                        label_pages[span['text']].append(page_number)
    unit_pages=table(root/'review/PDF_UNIT_PAGES.tsv')
    assert [r['unit'] for r in unit_pages]==[u['id'] for u in units]
    assert set(label_pages)==set(by)
    for r in unit_pages:
        assert r['section']==by[r['unit']]['section']
        assert label_pages[r['unit']]==[int(r['pdf_page'])],('Margin label/page index',r)
        assert int(r['printed_page'])==int(r['pdf_page'])-1
    record_ids=re.findall(r'^- (ceyuan-\d{3}\.\d+) \|', (root/'CHECK_RECORD.md').read_text(),re.M)
    assert record_ids==[u['id'] for u in units],'Ordered human-readable unit records incomplete'
    rare='𧁑𫝊𢃄𤣥';expected=collections.Counter(''.join(u['zh']+u['en'] for u in units))
    for c in rare:assert sum(len(page.search_for(c)) for page in doc)==expected[c],('Rare character count',c)
    font=TTFont(root/'edition/fonts/CeyuanRareFallback.ttf')
    assert set(font.getBestCmap())=={ord(c) for c in ' '+rare}
    texts=[(p.relative_to(root).as_posix(),p.read_text(errors='replace')) for p in root.rglob('*') if p.is_file() and p.suffix in ('.md','.tsv','.json','.jsonl','.log','.py','.txt','.tex') and '__pycache__' not in p.parts]
    texts.append(('PDF extracted text and metadata','\n'.join(page.get_text() for page in doc)+json.dumps(doc.metadata)))
    texts.append(('fallback font names','\n'.join(n.toUnicode() for n in font['name'].names)))
    privacy=[]
    for name,text in texts:
        stripped=re.sub(r'https?://[^\s<>]+','[URL]',text)
        if re.search(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',stripped):privacy.append((name,'email'))
        if re.search(r'(?<!\w)[/](?:workspace|home|mnt|tmp|usr|etc|var|opt)[/]|(?<!\w)[A-Za-z]:\\',stripped):privacy.append((name,'absolute host path'))
    assert not privacy,privacy
    source_hashes={r['sha256'] for r in manifest}
    copied=[p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts and sha(p) in source_hashes]
    assert not copied,('Unchanged attached file copied',copied)
    counts=dict(units=len(units),ordered_unit_records=len(reviews),english_changed_units=len(units)-len(unchanged),english_unchanged_units=len(unchanged),first_reading_units_without_correction=sum(not r['changes'] for r in reviews),correction_rows=len(corrections),global_typesetting_rows=len(global_rows),second_readings=len(rereads),confidence=dict(collections.Counter(r['confidence'] for r in rereads)),kinds=dict(collections.Counter(c['kind'] for c in corrections)),layers=dict(collections.Counter(c['layer'] for c in corrections)),check_events=len(events),event_types=dict(collections.Counter(e['how'] for e in events)),exact_certificates=len(certificates),units_with_certificates=len(certcounts),explicit_question_or_setup_units=len(setups),glossary_headwords=len(catalog),named_figure_families=15,crosswork_coverage_rows=len(coverage),crosswork_differences=len(decisions),companion_units=len(other),pdf_pages=len(doc),visually_inspected_pages=len(visual)-1,rare_character_instances=sum(expected[c] for c in rare))
    result=dict(status='PASS',date_utc=audit.now(),counts=counts,checks=['All supplied manifest byte counts and hashes verified','All Chinese and metadata fields unchanged and in original order','All English edits replay exactly from the original through the ledger','Every correction has a matching second-reading digest and confidence','All 821 unit bodies synchronized with TeX; unchanged units retain original TeX','Original title credits and source/rights notice unchanged','Every unit has check events; all stored certificates have computation events','Every exact certificate replayed with residual zero','Every explicitly marked question/setup unit has exact certificates','English brackets balanced; no scanned unmarked modern notation or unwrapped explicit Siku heading','All glossary/work coverage cells present; every comparison anchor validated','Final PDF matches the current TeX and JSONL hashes; references stable','No missing glyph, overfull box above 2 pt or text span outside the page','All visual verdicts match the delivered image hashes','Every rare-character occurrence present in PDF; subset cmap exact','No detected email address, absolute host path or unchanged attachment copy'],source_manifest_sha256=sha(source/'MANIFEST.tsv'),final_pdf_sha256=sha(root/'edition/ceyuan-haijing.pdf'),certificate_file_sha256=sha(root/'review/computations.jsonl'))
    result['checks'].extend(['All 821 margin identifiers match the settled unit-to-page index','All 821 human-readable unit records are present in original order'])
    (root/'review/FINAL_VALIDATION.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    lines=['# Final validation','',f"Status: PASS. Completed {result['date_utc']}.",'','## Counts','']+[f'- {k}: {v}' for k,v in counts.items() if not isinstance(v,dict)]+['','## Gates','']+['- PASS — '+x+'.' for x in result['checks']]+['','The exact equalities include recomputations that demonstrate received-text discrepancies. Zero residual in these certificates does not assert that the received wording is invariably correct. Historical claims carried as background retain that check status.','']
    (root/'review/FINAL_VALIDATION.md').write_text('\n'.join(lines))
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
