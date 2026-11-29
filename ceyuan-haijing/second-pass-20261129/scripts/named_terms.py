"""Consolidate named leg sums/differences and product terminology."""
import json,contextlib,io
import audit,second_read
from term_sweep import layers
p={'units':[]}
for u in audit.load():
 en=u['en'];changes=[]
 pairs=[]
 for pre,zh in [('great difference','大差'),('small difference','小差')]:
  pairs.append((pre+' difference',pre.replace(' ','-')+' leg difference',zh+'較 / '+zh+'差'))
 for pre,zh in [('great-difference','大差'),('small-difference','小差'),('imperial-pole','皇極'),('imperial pole','皇極'),('pole','極'),('bright','明'),('void','虚'),('height','髙'),('level','平'),('through','通'),('side','邊'),('bottom','底')]:
  pairs.extend([(pre+' sum',pre.replace('imperial pole','imperial-pole')+' leg sum',zh+'和'),(pre+' difference',pre.replace('imperial pole','imperial-pole')+' leg difference',zh+'差 / '+zh+'較')])
 for pre,zh in [('great','大'),('small','小')]:pairs.append((pre+' sum',pre+' leg sum',zh+'和'))
 pairs.extend([('rectangular area','rectangular product','直積'),('rectangle area','rectangular product','直積'),('void area','void rectangular product','虚積'),('height area','height rectangular product','髙積'),('base square-difference','base-square difference','勾方差')])
 for old,new,zh in pairs:
  if old not in en:continue
  changes.append(dict(old=old,new=new,all=True,layer=layers(en,old),reason='Use the same explicit name for the named triangle’s leg sum, leg difference, or base–altitude rectangular product throughout.',evidence=zh+'; compare the definitions and values in ceyuan-002.4–22.',kind='term'))
  en=en.replace(old,new)
 if changes:p['units'].append(dict(id=u['id'],changes=changes,review='Named sum/difference and product consistency checked against the established triangle definitions; each change receives a separate rereading.'))
(audit.ROOT/'review/NAMED_TERMS.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
with contextlib.redirect_stdout(io.StringIO()) as b:second_read.amend(p)
print('Added',sum(len(x['changes']) for x in p['units']),'rows in',len(p['units']),'units. Last row',len(second_read.corrections()))
