"""Display exact terminology edits alongside the relevant Chinese clauses."""
import sys,re
import audit,second_read
start,end=map(int,sys.argv[1:]);us={u['id']:u for u in audit.load()}
for i,c in enumerate(second_read.corrections(),1):
 if not start<=i<=end:continue
 u=us[c['unit']];zh=u['zh']; old=c['old'];tokens=[]
 if 'diameter' in old:tokens=['半徑','半城徑','半圓徑']
 elif 'square dividend' in old:tokens=['方實']
 elif 'ground' in old:tokens=['在地']
 elif any(t in old for t in ['perimeter','sum of the three']):tokens=['三事']
 elif 'hypotenuse' in old and 'difference' in old:tokens=['弦較']
 elif 'eliminat' in old.lower():tokens=['相消']
 elif old=='paces' or old.startswith('paces ('):tokens=['步']
 elif 'lodged' in old:tokens=['寄','母']
 elif 'fourth power' in old or 'third-multiplication-power' in old:tokens=['三乘方']
 elif 'floating' in old:tokens=['汎','泛']
 elif 'large base' in old:tokens=['大勾']
 elif 'large altitude' in old:tokens=['大股']
 elif '□' in old:tokens=['□']
 if not tokens and 'named triangle' in c['reason']:
  tokens=re.findall(r'[\u3400-\u9fff]{2,}',c['evidence'].split(';')[0])
 chunks=[]
 if tokens:
  for token in tokens:
   for m in list(re.finditer(re.escape(token),zh))[:2]:chunks.append(zh[max(0,m.start()-9):m.end()+14])
 if not chunks:chunks=[zh]
 print(str(i)+' '+c['unit']+' ['+c['layer']+'] ZH '+' / '.join(dict.fromkeys(chunks)))
 print(repr(old)+' → '+repr(c['new']))
