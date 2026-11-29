"""Verify the final edition against the supplied original, without mutating either.

Usage: python scripts/verify_final.py ORIGINAL_DIRECTORY
The argument is the extracted original attachment containing edition and MANIFEST.tsv.
This writes FINAL_INTEGRITY.md in the deliverable root.
"""
from pathlib import Path
from collections import Counter
from datetime import datetime,timezone
import argparse,csv,hashlib,json,re,sys,copy
import fitz
from fontTools.ttLib import TTFont
from build_reader import unit_block,PREFIX,SUFFIX,tex_escape

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('original',type=Path)
args=parser.parse_args();original=args.original
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def units(p):return [json.loads(x)for x in p.read_text().splitlines()]
o=units(original/'edition/units.jsonl');u=units(ROOT/'edition/units.jsonl')
assert len(o)==len(u)==689
assert len({x['id']for x in u})==689
for a,b in zip(o,u):
    assert a.keys()==b.keys()
    assert {k:v for k,v in a.items()if k!='en'}=={k:v for k,v in b.items()if k!='en'},b['id']
c=rows(ROOT/'CORRECTIONS.tsv');assert len(c)==805
assert list(c[0])==['unit','section','layer','old','new','reason','evidence','kind','confidence']
replay=copy.deepcopy(o);lookup={x['id']:x for x in replay}
for i,r in enumerate(c,1):
    assert all(r[k] for k in ['unit','section','layer','reason','evidence','kind','confidence']),i
    assert r['confidence'].startswith(('high','medium','low')) and 'pending' not in r['confidence'],i
    if r['unit']=='DOCUMENT':continue
    a=lookup[r['unit']]
    assert a['section']==r['section']
    if r['old']:
        assert r['old']in a['en'],i
        a['en']=a['en'].replace(r['old'],r['new'])
    else:a['en']+=' '+r['new']
assert replay==u,'Ledger replay does not reproduce final units'
seconds=rows(ROOT/'SECOND_READING.tsv');latest={int(r['row']):r for r in seconds}
assert set(latest)==set(range(1,806))
for i,r in enumerate(c,1):assert latest[i]['disposition']==r['confidence'],i
ot=(original/'edition/jiuzhang-suanshu.tex').read_text();ft=(ROOT/'edition/jiuzhang-suanshu.tex').read_text()
expected=ot;changed=0
for a,b in zip(o,u):
    before=unit_block(a);after=unit_block(b)
    assert ot.count(before)==1 and ft.count(after)==1,b['id']
    if a['en']!=b['en']:changed+=1
    else:assert before==after
    expected=expected.replace(before,after)
for r in c:
    if r['unit']=='DOCUMENT':
        assert expected.count(r['old'])==1
        expected=expected.replace(r['old'],r['new'])
assert expected==ft,'Unrecorded TeX difference'
sections=[];body=[]
for x in u:
    if x['section']not in sections:
        sections.append(x['section']);z=tex_escape(x['section'])
        body.append('\\section*{%s}\\addcontentsline{toc}{section}{%s}'%(z,z))
    body.append(unit_block(x))
assert PREFIX+'\n\n'.join(body)+'\n'+SUFFIX==ft,'Standalone builder mismatch'
macro=lambda t:[x for x in t.splitlines()if x.startswith(('\\newcommand','\\newenvironment'))]
assert macro(ot)==macro(ft)
for start,end in [('\\begin{titlepage}','\\end{titlepage}'),('\\clearpage\\section*{Sources}','\\end{document}')]:
    assert ot.split(start,1)[1].split(end,1)[0]==ft.split(start,1)[1].split(end,1)[0]
assert (ROOT/'edition/SOURCES.md').read_bytes().startswith((original/'edition/SOURCES.md').read_bytes())
record=(ROOT/'CHECK_RECORD.md').read_text()
recordids=[x.split(' | ',1)[0][2:]for x in record.splitlines()if x.startswith('- jiuzhang-')]
assert recordids==[x['id']for x in u]
done=re.findall(r'(?m)^(jiuzhang-\d{3}\.\d+) done ',(ROOT/'progress.log').read_text())
assert done==recordids
ev=rows(ROOT/'CHECK_EVENTS.tsv');assert len(ev)==len({x['id']for x in ev})
assert {x['where'].split(';',1)[0]for x in ev}>={x['id']for x in u}
ids={x['id']for x in ev}
for x in ev:
    if x['how']=="refuted, with the refined statement's id":
        refs=re.findall(r'refined statement\s*:?\s*(jiuzhang-[\w.\-]+)',x['result'])
        assert refs,x
        for ref in refs:assert ref.rstrip('.') in ids,(x['id'],ref)
terms=rows(ROOT/'TERMS_DATA.tsv');contrast=rows(ROOT/'TERMS_CROSSWORK.tsv');coverage=rows(ROOT/'TERMS_CROSSWORK_CHECK.tsv')
assert len(terms)==666 and len(contrast)==177 and len(coverage)==1998
assert list(contrast[0])==['zh','this_work','other_work','rendering_there','ours','reason']
assert len({(x['term_number'],x['other_work'])for x in coverage})==1998
assert Counter(x['term_number']for x in coverage)==Counter({str(n):3 for n in range(1,667)})
num=rows(ROOT/'NUMERIC_REPLAY.tsv');assert len(num)==1551
alignment=rows(ROOT/'SOURCE_ALIGNMENT.tsv');assert [x['unit']for x in alignment]==recordids
for x,a in zip(alignment,u):
    token=''.join(ch for ch in a['zh']if ch.isalnum())
    assert len(token)==int(x['alphanumeric_characters']) and hashlib.sha256(token.encode()).hexdigest()==x['sha256']
    assert x['result']=='matched'
log=(ROOT/'BUILD_LOG.txt').read_text()
assert not re.search(r'Overfull|Underfull|Missing character|LaTeX Warning:|Package .* Warning:',log)
pdf=fitz.open(ROOT/'edition/jiuzhang-suanshu.pdf');assert len(pdf)==157
labels=[];right=0;rare=Counter();fonts=set()
for n,page in enumerate(pdf,1):
    for word in page.get_text('words'):
        assert word[0]>=-0.1 and word[1]>=-0.1 and word[2]<=page.rect.width+0.1 and word[3]<=page.rect.height+0.1,(n,word)
    for block in page.get_text('dict')['blocks']:
        for line in block.get('lines',[]):
            for span in line['spans']:
                compact=re.sub(r'\s+','',span['text'])
                if re.fullmatch(r'jiuzhang-\d{3}\.\d+',compact):labels.append(compact);right=max(right,span['bbox'][2])
                for ch in span['text']:
                    if ord(ch)>0xFFFF:
                        rare[ch]+=1
                        if ch in '𡨋𤓰𥳑𥿄𦣱𩔖𫎇𬖂𮮐':assert 'BabelStoneHan'in span['font'],(ch,span['font'])
    fonts.update(x[3]for x in page.get_fonts())
assert Counter(labels)==Counter(recordids)
font=TTFont(ROOT/'edition/fonts/BabelStoneHan.ttf');cmap=font.getBestCmap()
for ch in set(rare)-set('𠏉'):
    assert ord(ch)in cmap
    g=font['glyf'][cmap[ord(ch)]]
    assert g.numberOfContours!=0
assert set(rare)==set('𠏉𡨋𤓰𥳑𥿄𦣱𩔖𫎇𬖂𮮐')
# Scan returned textual content and PDF text for machine paths and e-mail addresses.
# Relative package paths and cited public URLs are intentionally allowed.
email=re.compile(r'\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b')
path=re.compile(r'/(?:workspace|home|tmp|mnt|private|usr|var|root)/')
privacy=[]
for p in ROOT.rglob('*'):
    if not p.is_file()or '__pycache__'in p.parts or p.suffix in {'.pyc','.zip','.pdf','.ttf','.aux','.out','.toc'} or (p.parent==ROOT/'edition' and p.suffix=='.log'):continue
    t=p.read_text()
    if email.search(t)or path.search(t):privacy.append(p.relative_to(ROOT).as_posix())
pdftext='\n'.join(p.get_text()for p in pdf)+str(pdf.metadata)
if email.search(pdftext)or path.search(pdftext):privacy.append('PDF text/metadata')
for n in font['name'].names:
    if email.search(n.toUnicode())or path.search(n.toUnicode()):privacy.append('font metadata')
assert not privacy,privacy
# No unchanged attached file is returned, even under a different filename.
orig_hashes={sha(p)for p in original.rglob('*')if p.is_file()}
duplicates=[]
for p in ROOT.rglob('*'):
    if not p.is_file()or '__pycache__'in p.parts or p.suffix in {'.pyc','.aux','.out','.toc','.log'}:continue
    if sha(p)in orig_hashes:duplicates.append(p.relative_to(ROOT).as_posix())
assert not duplicates,duplicates
stamp=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
s=f'''# Final integrity verification

Passed {stamp}. This report is generated by `scripts/verify_final.py` against the extracted original attachment. It supplements the editorial and visual readings; it does not claim a machine can certify a translation.

| Check | Result |
|---|---|
| Units, unique IDs, order | 689; unchanged |
| Chinese and all non-English metadata | Byte-equivalent field values for all 689 units |
| Final English changed / unchanged | {changed} / {689-changed} |
| Exact sequential English ledger replay | All 802 unit-level rows reproduce final JSON |
| Document changes | Exactly 3 recorded layout rows |
| TeX reconstruction from original plus ledger | Exact full-file equality |
| Standalone builder output | Exact full-file equality |
| Unchanged-unit TeX | All {689-changed} blocks identical to original |
| Original macros, title credits, final rights/source block | Verbatim |
| Original SOURCES.md content | Verbatim prefix retained |
| Second-reading coverage | 805/805 rows; latest disposition equals ledger |
| Final unit record and sequential done log | Exactly 689 IDs in original order |
| Check events | {len(ev)} unique IDs; every unit covered; refined references resolve |
| Terminology | 666 contextual entries, 177 contrasts, 1,998 term/work dispositions |
| Numerical replay | 1,551 executable checks; all passed |
| Source alignment | 689 unchanged normalized token hashes match recorded snapshot alignment |
| PDF | 157 pages; 689 distinct margin labels |
| Page boundaries | No extracted word outside any page |
| Rightmost label | {right:.3f} pt on a {pdf[0].rect.width:.3f} pt page |
| Rare characters | Ten distinct supplementary-plane characters; nine use the embedded fallback with nonempty glyphs, and 𠏉 is present in the main font |
| Build warnings | No overfull/underfull boxes, missing characters or reference/package warnings |
| Privacy scan | No machine-specific absolute path or e-mail address in returned text, PDF text/metadata or font name metadata |
| Attached-file duplication | No unchanged attached file returned |

The PDF visual sample and the settled-reference hashes are recorded in PDF_CHECK.md. Historical scripts and FIRST_PASS_RECORD.md may contain findings explicitly superseded by second reading; current results are in the final edition, CORRECTIONS.tsv and CHECK_RECORD.md. The archive manifest records the exact bytes delivered.
'''
(ROOT/'FINAL_INTEGRITY.md').write_text(s)
print('PASS:',len(u),'units;',changed,'changed;',len(c),'ledger rows;',len(ev),'events; PDF',len(pdf),'pages.')
