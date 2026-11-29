"""Record a personally inspected PDF proof; never infers inspection from rendering."""
from pathlib import Path
from datetime import datetime, timezone
import json
import sys
import hashlib

root = Path(__file__).resolve().parents[1]
selection_path = root / 'records' / 'PDF_QA_SELECTION.json'
selection = json.loads(selection_path.read_text())
entry = json.load(sys.stdin)
assert entry['observation'].strip()
assert entry['status'] in ('pass', 'needs correction')
entry['reviewer'] = 'primary assistant; personal visual inspection'
entry['utc'] = datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
entry['pdf_sha256'] = hashlib.sha256((root.parent / 'pdf_build/shushu-jiuzhang.pdf').read_bytes()).hexdigest()
if entry['image'] == 'glyph_proof.png':
    entry['pages'] = sorted({x['first_pdf_page'] for x in selection['glyph_proof']}) if isinstance(selection['glyph_proof'], list) else []
else:
    pair = next(x for x in selection['pairs'] if x['image'] == entry['image'])
    entry['pages'] = pair['pages']
    pair.update(status=entry['status'], reviewed_utc=entry['utc'], observation=entry['observation'])
with (root / 'records' / 'PDF_VISUAL_REVIEW.jsonl').open('a') as f:
    f.write(json.dumps(entry, ensure_ascii=False) + '\n')
selection_path.write_text(json.dumps(selection, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(entry, ensure_ascii=False))
