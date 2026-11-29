"""Subset an explicitly supplied BabelStone Han font for this edition's missing Han glyphs.

Usage: python scripts/prepare_font.py FONT_FILE
The source font is not copied into the deliverable. The derived font retains its
copyright and unaltered Arphic Public License and is renamed as requested by its author.
"""
from pathlib import Path
from datetime import datetime, timezone
from fontTools.ttLib import TTFont
from fontTools import subset
import json, hashlib, sys, subprocess

ROOT = Path(__file__).resolve().parents[1]
source = Path(sys.argv[1])
font = TTFont(source)
stamp = datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
main_path = subprocess.check_output(['fc-match', '-f', '%{file}', 'Noto Serif CJK SC'], text=True)
main = TTFont(main_path, fontNumber=2)
chars = set(''.join(u['zh'] + u['en'] for u in map(json.loads, (ROOT / 'edition/units.jsonl').read_text().splitlines())))
missing = sorted(c for c in chars if ord(c) >= 0x2E80 and ord(c) not in main.getBestCmap())
assert all(ord(c) in font.getBestCmap() for c in missing)
folder = ROOT / 'edition/fonts'
folder.mkdir(exist_ok=True)
license_text = next(n.toUnicode() for n in font['name'].names if n.nameID == 13)
(folder / 'ARPHICPL.TXT').write_text(license_text + '\n')
opts = subset.Options()
opts.name_IDs = ['*']
opts.name_legacy = True
opts.name_languages = ['*']
opts.notdef_glyph = True
opts.notdef_outline = True
sub = subset.Subsetter(options=opts)
sub.populate(unicodes=[ord(c) for c in missing] + [32])
sub.subset(font)
name = 'Shushu Rare Fallback'
modification = f'Subset on {stamp} for the 15 Han characters absent from Noto Serif CJK SC in this edition. No glyph outlines or Unicode mappings changed. Derived from BabelStone Han 16.0.3; distributed under the retained Arphic Public License.'
for record in font['name'].names:
    replacement = {1: name, 2: 'Regular', 3: name + ':' + stamp,
                   4: name + ' Regular', 6: 'ShushuRareFallback',
                   16: name, 17: 'Regular', 10: modification}.get(record.nameID)
    if replacement is not None:
        record.string = replacement.encode(record.getEncoding(), errors='replace')
dest = folder / 'ShushuRareFallback.ttf'
font.save(dest)
meta = {'date_utc': stamp, 'source_name': 'BabelStone Han', 'source_version': '16.0.3',
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'source_bytes': source.stat().st_size,
        'source_url': 'https://www.babelstone.co.uk/Fonts/Han.html',
        'source_citation': 'West, A. (2025). BabelStone Han (Version 16.0.3) [Font]. BabelStone.',
        'license': 'Original Arphic Public License, retained unaltered in ARPHICPL.TXT and in the font.',
        'modification': modification,
        'characters': [{'character': c, 'unicode': f'U+{ord(c):04X}'} for c in missing],
        'derived_sha256': hashlib.sha256(dest.read_bytes()).hexdigest(), 'derived_bytes': dest.stat().st_size}
(ROOT / 'records/FONT_PROVENANCE.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2) + '\n')
(folder / 'README.md').write_text('# Rare-character fallback\n\n' + modification + '\n\n' +
    'The unchanged copyright notice is retained in the font. ARPHICPL.TXT is the complete unaltered license.\n\n' +
    'Source: West, A. (2025). *BabelStone Han* (Version 16.0.3) [Font]. BabelStone. https://www.babelstone.co.uk/Fonts/Han.html\n\n' +
    'The subset, its modification script, and its provenance are freely available in this archive under the same font license.\n')
print(json.dumps(meta, ensure_ascii=False))
