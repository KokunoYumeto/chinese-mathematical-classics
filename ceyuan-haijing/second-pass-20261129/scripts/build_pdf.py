"""Build the reader until its auxiliary references are stable and check the log.

Requires a consistent XeLaTeX installation and the fonts listed in README.md.
Environment variables such as TEXINPUTS are inherited, never recorded. Raw logs
remain in the chosen build directory; the delivered log has host paths removed.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path
import audit

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def sanitize(log, build):
    # Long TeX paths may wrap after the root; replace roots before generic paths.
    replacements = [
        (str(audit.ROOT.parent), '[project]'),
        (str(build), '[build]'),
    ]
    for old, new in replacements:
        log = log.replace(old, new)
    log = re.sub(r'(?<![:/])[/](?:workspace|home|tmp|opt|var|mnt|usr|etc)[/][^\s)\]}]*',
                 '[local-build-resource]', log)
    return log

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--build-dir', type=Path, default=audit.ROOT/'build')
    p.add_argument('--engine', default='xelatex')
    args = p.parse_args()
    build = args.build_dir.resolve(); build.mkdir(parents=True, exist_ok=True)
    edition = audit.ROOT/'edition'; stem = 'ceyuan-haijing'
    previous = None; history = []
    for n in range(1, 6):
        command = [args.engine, '-interaction=nonstopmode', '-halt-on-error',
                   '-output-directory='+str(build), stem+'.tex']
        with (build/f'pass-{n}.stdout').open('w') as f:
            proc = subprocess.run(command, cwd=edition, stdout=f, stderr=subprocess.STDOUT)
        if proc.returncode:
            raise SystemExit('XeLaTeX failed; inspect the raw build log.')
        log = (build/(stem+'.log')).read_text(errors='replace')
        state = {x: sha(build/(stem+'.'+x)) for x in ('aux', 'toc', 'out')}
        boxes = [float(x) for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt', log)]
        record = dict(pass_number=n, references=state, stable=state == previous,
                      overfull_boxes=len(boxes), maximum_overfull_pt=max(boxes, default=0),
                      missing_characters=log.count('Missing character:'))
        history.append(record)
        print(json.dumps(record), flush=True)
        if state == previous:
            break
        previous = state
    else:
        raise SystemExit('References did not settle in five passes.')
    if record['missing_characters'] or record['maximum_overfull_pt'] > 2:
        raise SystemExit('Glyph or overflow verification failed.')
    if re.search(r'undefined references|Label\(s\) may have changed|Rerun to get', log):
        raise SystemExit('Unsettled reference warning remains.')
    shutil.copy2(build/(stem+'.pdf'), edition/(stem+'.pdf'))
    report = dict(date_utc=audit.now(), engine_banner=log.splitlines()[0],
                  passes=history, final_pdf_sha256=sha(edition/(stem+'.pdf')),
                  tex_sha256=sha(edition/(stem+'.tex')),
                  units_sha256=sha(edition/'units.jsonl'),
                  warnings=re.findall(r'(?:LaTeX|Package [^ ]+) Warning:[^\n]*', log))
    (audit.ROOT/'review/PDF_BUILD.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
    (audit.ROOT/'review/ceyuan-haijing-build.log').write_text(sanitize(log, build))
    print('Stable PDF copied to edition; sanitized log and build evidence written.')

if __name__ == '__main__':
    main()
