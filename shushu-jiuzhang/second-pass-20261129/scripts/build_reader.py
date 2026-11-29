"""Run and record one XeLaTeX pass; keep intermediate build products outside the deliverable.

With a normal complete TeX installation, no runtime option is needed. An optional
--runtime directory may supply texmf-home, texmf-dist and texmf-var/web2c/xetex.
No runtime path is written into the audit record.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse, os, subprocess, json, re, hashlib, shutil

ROOT = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument('--runtime', type=Path)
ap.add_argument('--label', required=True)
args = ap.parse_args()
build = ROOT.parent / 'pdf_build'
build.mkdir(exist_ok=True)
env = os.environ.copy()
if args.runtime:
    r = args.runtime
    # Permit ordinary file searches when a host's filename database is absent.
    system_texmf = subprocess.check_output(['kpsewhich', '-var-value=TEXMF'], text=True).strip().replace('!!', '')
    env['TEXMF'] = '{' + str(r / 'texmf-home') + ',' + str(r / 'texmf-dist') + ',' + system_texmf + '}'
    env['TEXFORMATS'] = str(r / 'texmf-var/web2c/xetex') + ':'
start = datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
command = ['xelatex', '-interaction=nonstopmode', '-halt-on-error', '-synctex=1',
           '-output-directory=' + str(build), 'shushu-jiuzhang.tex']
with (build / (args.label + '.console.log')).open('w') as out:
    proc = subprocess.run(command, cwd=ROOT / 'edition', env=env, stdout=out, stderr=subprocess.STDOUT)
logpath = build / 'shushu-jiuzhang.log'
log = logpath.read_text(errors='replace') if logpath.exists() else ''
if logpath.exists(): shutil.copy2(logpath, build / (args.label + '.tex.log'))
over = [{'kind': m.group(1), 'pt': float(m.group(2)), 'context': log[m.start():m.start()+240]}
        for m in re.finditer(r'Overfull \\([hv])box \(([\d.]+)pt too (?:wide|high)\)', log)]
missing = [l for l in log.splitlines() if l.startswith('Missing character:')]
state = {'label': args.label, 'started_utc': start,
         'ended_utc': datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z'),
         'exit_code': proc.returncode, 'overfull_boxes': len(over),
         'overfull_above_2pt': sum(x['pt'] > 2 for x in over),
         'overfull_above_10pt': sum(x['pt'] > 10 for x in over),
         'largest_overflow_pt': max([x['pt'] for x in over], default=0),
         'missing_character_warnings': len(missing),
         'aux_sha256': {}, 'runtime': 'complete runtime supplied' if args.runtime else 'system TeX',
         'tex_sha256': hashlib.sha256((ROOT / 'edition/shushu-jiuzhang.tex').read_bytes()).hexdigest()}
pdf_path = build / 'shushu-jiuzhang.pdf'
if proc.returncode == 0 and pdf_path.exists(): state['pdf_sha256'] = hashlib.sha256(pdf_path.read_bytes()).hexdigest()
for suffix in ['aux', 'toc', 'out']:
    p = build / ('shushu-jiuzhang.' + suffix)
    if p.exists(): state['aux_sha256'][suffix] = hashlib.sha256(p.read_bytes()).hexdigest()
# Warnings and paths are inspected in scratch. The public record contains no local paths.
with (ROOT / 'records/PDF_BUILD_PASSES.jsonl').open('a') as f:
    f.write(json.dumps(state) + '\n')
(build / (args.label + '.warnings.json')).write_text(json.dumps({'overfull': over, 'missing': missing}, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(state))
raise SystemExit(proc.returncode)
