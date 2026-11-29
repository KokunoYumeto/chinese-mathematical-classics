"""Rebuild every unit block from JSONL while retaining the delivered layout template."""
from pathlib import Path
import re, json
from review import unit_tex

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / 'edition/shushu-jiuzhang.tex'
units = [json.loads(l) for l in (ROOT / 'edition/units.jsonl').read_text().splitlines()]
byid = {u['id']: u for u in units}
pattern = re.compile(r'\\begin\{unitzh\}\\unitlabel\{([^}]+)\}.*?\\end\{uniten\}', re.S)
text = path.read_text()
ids = [m.group(1) for m in pattern.finditer(text)]
assert ids == [u['id'] for u in units]
new = pattern.sub(lambda m: unit_tex(byid[m.group(1)]), text)
path.write_text(new)
print(json.dumps({'unit_blocks_rebuilt': len(ids), 'layout_preserved': True, 'bytes': len(new.encode())}))
