"""Row-by-row review interface and recorded dispositions; no automatic approval."""
from audit import *
from difflib import SequenceMatcher
P=ROOT/'CORRECTIONS.tsv'
def rows():return list(csv.DictReader(P.open(),delimiter='\t'))
def showrows(a,b):
 us={u['id']:u for u in units()};last=None
 for i,r in enumerate(rows()[a-1:b],a):
  if r['unit']!=last:
   print('\nZH '+r['unit']+' '+us[r['unit']]['zh']);last=r['unit']
  print(f"ROW{i} {r['kind']} / {r['layer']}")
  # Long whole-unit changes show each changed span with 65-character context.
  if len(r['old'])>800 and len(r['new'])>800:
   oldwords=r['old'].split();newwords=r['new'].split()
   sm=SequenceMatcher(None,oldwords,newwords,autojunk=False)
   for op,x,y,p,q in sm.get_opcodes():
    if op!='equal':print('OLD',' '.join(oldwords[max(0,x-5):min(len(oldwords),y+5)]));print('NEW',' '.join(newwords[max(0,p-5):min(len(newwords),q+5)]))
  else:print('OLD',r['old']);print('NEW',r['new'])
  print('WHY',r['reason']);print('EVIDENCE',r['evidence'])
def disposition(a,b,medium=(),low=(),notes=None):
 rs=rows();stamp=now();notes=notes or {}
 for i in range(a,b+1):
  r=rs[i-1];assert r['confidence']=='pending second reading',(i,r['confidence'])
  r['confidence']=('low' if i in low else 'medium' if i in medium else 'high')+' — confirmed on second reading'
  with(ROOT/'SECOND_READING.tsv').open('a')as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerow([i,r['unit'],stamp,r['confidence'],notes.get(i,'Compared the changed span, its Chinese context and the stated evidence; retained.')])
 with P.open('w')as f:w=csv.DictWriter(f,fieldnames=FIELDS,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rs)
 print('Reviewed rows',a,b)
def postedit(index,note,changes,events=()):
 us=units();u=us[index-1];before=block(u);rs=[]
 for c in changes:
  if c['old']:
   assert c['old']in u['en'],(index,c['old']);u['en']=u['en'].replace(c['old'],c['new'])
  else:u['en']+=' '+c['new']
  rs.append(dict(unit=u['id'],section=u['section'],confidence='pending second reading',**c))
 (ROOT/'edition/units.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n'for x in us))
 t=(ROOT/'edition/jiuzhang-suanshu.tex').read_text();assert t.count(before)==1
 (ROOT/'edition/jiuzhang-suanshu.tex').write_text(t.replace(before,block(u)))
 with P.open('a')as f:csv.DictWriter(f,fieldnames=FIELDS,delimiter='\t',lineterminator='\n').writerows(rs)
 stamp=now()
 with(ROOT/'POSTPASS_RECORD.tsv').open('a')as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerow([u['id'],stamp,note])
 with(ROOT/'CHECK_EVENTS.tsv').open('a')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  for j,(how,result)in enumerate(events or[(BACKGROUND,note)],1):w.writerow([u['id']+'.r'+str(len(rows()))+'.'+str(j),stamp,WHO,how,result,u['id']+'; '+u['section']])
 with(ROOT/'progress.log').open('a')as f:f.write(u['id']+' postpass '+stamp+'\n')
 print('Postpass',index,len(rs))
if __name__=='__main__':
 import sys
 showrows(int(sys.argv[1]),int(sys.argv[2]))

def withdraw(rowno,explanation,events=()):
 rs=rows();r=rs[rowno-1];us=units();idx=next(i for i,u in enumerate(us,1)if u['id']==r['unit'])
 assert r['old']=='' and r['new']in us[idx-1]['en']
 postedit(idx,explanation,[change(' '+r['new'],'',explanation,r['evidence'],'addition',"translator's note withdrawn")],events)
 rs=rows();rs[rowno-1]['confidence']='high — withdrawn on second reading; see subsequent reversal row'
 with P.open('w')as f:w=csv.DictWriter(f,fieldnames=FIELDS,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rs)
 with(ROOT/'SECOND_READING.tsv').open('a')as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerow([rowno,r['unit'],now(),rs[rowno-1]['confidence'],explanation])

def mark(rowno,status,explanation):
 rs=rows();r=rs[rowno-1];r['confidence']=status
 with P.open('w')as f:w=csv.DictWriter(f,fieldnames=FIELDS,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rs)
 with(ROOT/'SECOND_READING.tsv').open('a')as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerow([rowno,r['unit'],now(),status,explanation])

def reverse(rowno,explanation,events=()):
 r=rows()[rowno-1];idx=next(i for i,u in enumerate(units(),1)if u['id']==r['unit'])
 assert r['old']
 postedit(idx,explanation,[change(r['new'],r['old'],explanation,r['evidence'],r['kind'],r['layer'])],events)
 mark(rowno,'high — withdrawn on second reading; see subsequent reversal row',explanation)
