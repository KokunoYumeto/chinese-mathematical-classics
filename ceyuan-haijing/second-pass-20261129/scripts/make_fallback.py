"""Create the edition’s renamed rare-character subset from BabelStone Han.
Usage: python scripts/make_fallback.py ORIGINAL_FONT.ttf
The source URL, original hash, license, and modifications are in FONT_PROVENANCE.md.
"""
import sys
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
root=Path(__file__).resolve().parents[1]
f=TTFont(sys.argv[1]);opts=subset.Options();opts.name_IDs=['*'];opts.name_languages=['*'];opts.name_legacy=True
s=subset.Subsetter(options=opts);s.populate(unicodes=[ord(c) for c in ' 𧁑𫝊𢃄𤣥']);s.subset(f)
for n in f['name'].names:
 if n.nameID in [1,3,4,6,16,17]:
  val={1:'Ceyuan Rare Fallback',3:'CeyuanRareFallback-1.0',4:'Ceyuan Rare Fallback',6:'CeyuanRareFallback',16:'Ceyuan Rare Fallback',17:'Regular'}[n.nameID]
  n.string=val.encode(n.getEncoding())
f.save(root/'edition/fonts/CeyuanRareFallback.ttf')
print('Saved four rare characters and the required space glyph:',(root/'edition/fonts/CeyuanRareFallback.ttf').stat().st_size,'bytes')
