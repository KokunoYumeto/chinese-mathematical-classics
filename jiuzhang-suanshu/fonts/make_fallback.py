"""Make the renamed rare-character subset of BabelStone Han used by the reader.
usage: python make_fallback.py BabelStoneHan.ttf (version 16.0.3; see FONT_PROVENANCE.md)"""
import pathlib
import sys
from fontTools import subset
from fontTools.ttLib import TTFont

CHARS = '𡨋𤓰𥳑𥿄𦣱𩔖𫎇𬖂𮮐'
f = TTFont(sys.argv[1])
opts = subset.Options()
opts.name_IDs, opts.name_languages, opts.name_legacy = ['*'], ['*'], True
s = subset.Subsetter(options=opts)
s.populate(unicodes=[ord(' ')] + [ord(c) for c in CHARS])
s.subset(f)
NAMES = {1: 'Jiuzhang Rare Fallback', 3: 'JiuzhangRareFallback-1.0', 4: 'Jiuzhang Rare Fallback', 6: 'JiuzhangRareFallback', 16: 'Jiuzhang Rare Fallback', 17: 'Regular'}
for n in f['name'].names:
    if n.nameID in NAMES:
        n.string = NAMES[n.nameID].encode(n.getEncoding())
f.save(str(pathlib.Path(__file__).with_name('JiuzhangRareFallback.ttf')))
