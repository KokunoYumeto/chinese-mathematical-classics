"""Verify immutable edition fields and exact per-unit TeX correspondence.

Run after the documented layout changes. An optional first argument supplies the
extracted original source root; by default it is the sibling work directory.
"""
from pathlib import Path
import csv, json, re, sys, hashlib
from review import unit_tex, utc

ROOT=Path(__file__).resolve().parents[1]
SOURCE=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT.parent/'work'
old=[json.loads(s) for s in (SOURCE/'edition/units.jsonl').read_text().splitlines()]
new=[json.loads(s) for s in (ROOT/'edition/units.jsonl').read_text().splitlines()]
assert len(old)==len(new)==1106
for a,b in zip(old,new):
    assert {k:v for k,v in a.items() if k!='en'}=={k:v for k,v in b.items() if k!='en'},a['id']
old_tex=(SOURCE/'edition/shushu-jiuzhang.tex').read_text()
new_tex=(ROOT/'edition/shushu-jiuzhang.tex').read_text()
pattern=re.compile(r'\\begin\{unitzh\}\\unitlabel\{([^}]+)\}.*?\\end\{uniten\}',re.S)
old_blocks={m.group(1):m.group(0) for m in pattern.finditer(old_tex)}
new_blocks={m.group(1):m.group(0) for m in pattern.finditer(new_tex)}
assert len(old_blocks)==len(new_blocks)==1106
unchanged=0
for a,b in zip(old,new):
    assert new_blocks[b['id']]==unit_tex(b),b['id']
    if a['en']==b['en']:
        assert old_blocks[a['id']]==new_blocks[b['id']],b['id']
        unchanged+=1
old_outside=pattern.sub('',old_tex)
new_outside=pattern.sub('',new_tex)
layout_changes=[
 (r'\setCJKfallbackfamilyfont{rm}{SimSun-ExtB}', r'\setCJKfallbackfamilyfont{rm}[Path=fonts/]{ShushuRareFallback.ttf}'),
 ('', '\\usepackage{newunicodechar}\n\\newfontfamily\\reviewmathfont{Noto Sans Math}\n\\newunicodechar{−}{{\\reviewmathfont\\char"2212}}\n\\newunicodechar{√}{{\\reviewmathfont\\char"221A}}\n\\newunicodechar{≈}{{\\reviewmathfont\\char"2248}}\n'),
 ('', '\\setlength{\\marginparsep}{6pt}\n\\setlength{\\marginparwidth}{45pt}\n'),
 (r'\newcommand{\unitlabel}[1]{\marginpar{\raggedleft\tiny\color{gray}#1}}', r'\newcommand{\unitlabel}[1]{\leavevmode\marginpar{\raggedleft\tiny\color{gray}#1}}'),
]
for before,after in layout_changes:
    assert new_outside.count(after)==1,('Documented layout change not uniquely present',after)
    new_outside=new_outside.replace(after,before,1)
assert old_outside==new_outside,'Undocumented non-unit TeX difference.'
assert (ROOT/'edition/SOURCES.md').read_bytes().startswith((SOURCE/'edition/SOURCES.md').read_bytes()),'Original source notices changed.'
state=json.loads((ROOT/'records/state.json').read_text())
reviews=[json.loads(s) for s in (ROOT/'records/reviews.jsonl').read_text().splitlines()]
assert [r['id'] for r in reviews]==[u['id'] for u in new[:state['next_index']]]
progress=(ROOT/'progress.log').read_text().splitlines()[1:]
unit_progress=[s.split()[0] for s in progress if re.match(r'^shushu-\d+\.\d+ done ',s)]
assert unit_progress==[r['id'] for r in reviews]
corrections=list(csv.DictReader((ROOT/'CORRECTIONS.tsv').open(),delimiter='\t'))
second=[json.loads(s) for s in (ROOT/'records/second_reading.jsonl').read_text().splitlines()]
assert sorted(x['row'] for x in second)==list(range(1,len(corrections)+1))
kinds={'omission','addition','meaning','number','term','layer','structure','received text noted','typesetting'}
byid={u['id']:u for u in new}
for i,c in enumerate(corrections,1):
    assert c['unit'] in byid and c['section']==byid[c['unit']]['section'],i
    # Additions have an empty old value; deletions have an empty new value.
    assert c['kind'] in kinds and all(c[k].strip() for k in c if k not in ('old','new')),i
    assert c['old']!=c['new'],i
    assert any(s+' at second reading' in c['confidence'] for s in ['confirmed','amended','withdrawn']),i
for d in second: assert d['unit']==corrections[d['row']-1]['unit']
events=list(csv.DictReader((ROOT/'CHECK_EVENTS.tsv').open(),delimiter='\t'))
legal_how={'targeted proof check','independent re-proof','computation or formal certificate','used and rechecked in this run','carried as background without fault found',"refuted, with the refined statement's id"}
assert len({x['id'] for x in events})==len(events),'Duplicate statement/check event id.'
for e in events:
    assert e['how'] in legal_how and all(e[k].strip() for k in e),e['id']
    if e['how'].startswith('refuted'):assert re.search(r'(?:shushu-\d+\.\d+|SHU\.)',e['result']),e['id']
record_ids=re.findall(r'^- (shushu-\d+\.\d+)\b',(ROOT/'CHECK_RECORD.md').read_text(),re.M)
assert record_ids==[u['id'] for u in new]
rows=[
 ['all immutable JSON fields','PASS','1106 units; Chinese, ids, section, source metadata and work fields unchanged'],
 ['unit TeX correspondence','PASS','All 1106 blocks equal the renderer output for their current units'],
 ['unchanged English unit blocks','PASS',str(unchanged)+' unit blocks remain byte-for-byte identical to the original'],
 ['non-unit TeX and credits','PASS','Only four exact, documented font/margin preamble changes; all other non-unit TeX, title credits and end notices are identical'],
 ['source notices','PASS','Original SOURCES.md is an exact byte prefix of the revised file; review provenance is appended'],
 ['sequential audit prefix','PASS',str(len(reviews))+' review records and progress entries match the original order'],
 ['corrections and second reading','PASS',str(len(corrections))+' changes have evidence and exactly one explicit second-reading decision each'],
 ['statement/check events','PASS',str(len(events))+' unique events use the prescribed categories; every refutation identifies a refinement'],
 ['per-unit check record','PASS','All 1106 unit lines appear exactly once, in source order'],
]
with (ROOT/'records/EDITION_INTEGRITY.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['check','result','details','date_utc'])
    for row in rows:w.writerow(row+[utc()])
print(json.dumps({'units':1106,'completed':len(reviews),'unchanged_english_blocks':unchanged,'correction_rows':len(corrections),'check_events':len(events),'status':'PASS'}))
