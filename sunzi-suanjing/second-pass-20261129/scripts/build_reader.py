"""Rebuild from corrected units and compile until auxiliary references settle.

Requires a working XeLaTeX installation with xeCJK, fontspec, geometry, xcolor,
needspace, hyperref, and the Noto Serif and Noto Serif CJK SC font families.
"""
from audit import ROOT,rebuild
import argparse,hashlib,json,re,subprocess
p=argparse.ArgumentParser();p.add_argument('--pdf',action='store_true');a=p.parse_args()
rebuild()
if a.pdf:
    previous=None;history=[];stable=False
    for n in range(1,6):
        result=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','sunzi-suanjing.tex'],cwd=ROOT/'edition',text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if result.returncode:
            print(result.stdout);raise SystemExit(result.returncode)
        current={ext:hashlib.sha256((ROOT/f'edition/sunzi-suanjing.{ext}').read_bytes()).hexdigest() for ext in ('aux','toc','out') if (ROOT/f'edition/sunzi-suanjing.{ext}').exists()}
        history.append(dict(pass_number=n,auxiliary_hashes=current))
        if n>=2 and current==previous:stable=True;break
        previous=current
    assert stable,'Auxiliary files failed to settle after five passes'
    log=(ROOT/'edition/sunzi-suanjing.log').read_text()
    over=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([0-9.]+)pt too (?:wide|high)\)',log)]
    missing=re.findall(r'Missing character:[^\n]*',log)
    warnings=re.findall(r'(?:LaTeX|Package[^\n]*|Font[^\n]*) Warning:[^\n]*',log)
    rerun=bool(re.search(r'Rerun to get|Label\(s\) may have changed',log))
    pages=re.search(r'Output written on .*?\((\d+) pages?\)',log)
    record=dict(xelatex_passes=n,stable_references=stable,rerun_warning=rerun,pages=int(pages[1]) if pages else None,overfull_boxes=len(over),overfull_above_2pt=sum(x>2 for x in over),overfull_above_10pt=sum(x>10 for x in over),maximum_overflow_pt=max(over,default=0),missing_character_warnings=missing,warnings=warnings,passes=history)
    (ROOT/'verification/BUILD_VERIFICATION.json').write_text(json.dumps(record,indent=2)+'\n')
    # Return only diagnostic lines, not installation paths from the raw log.
    excerpts=[s for s in log.splitlines() if re.search(r'^(This is XeTeX|LaTeX2e|L3 programming|Overfull|Underfull|Missing character|Output written|LaTeX Warning|Package .* Warning)',s)]
    (ROOT/'verification/XELATEX_DIAGNOSTICS.txt').write_text('Selected diagnostic lines from the final XeLaTeX log. Installation paths are omitted.\n\n'+'\n'.join(excerpts)+'\n\n'+json.dumps({k:v for k,v in record.items() if k!='passes'},indent=2)+'\n')
    print(json.dumps(record))
    assert not rerun and not missing and max(over,default=0)<=2,'PDF has unresolved diagnostics'
