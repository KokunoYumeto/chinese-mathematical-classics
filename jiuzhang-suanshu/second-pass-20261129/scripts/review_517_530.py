from audit import *
evs=[]
for principal,expected in [(30000,[39000,32500,25350,17355,F(16523,2)]),(40000,[52000,49400,47320,45916,F(226954,5)])]:
 b=F(principal)
 for k,withdraw in enumerate([14000,13000,12000,11000,10000]):
  before=b*F(13,10);assert before==expected[k]
  evs.append(event(COMPUTE,f'Trial principal {principal}, return {k+1}: prior balance {b} ×13/10 = {before}; withdraw {withdraw}; remainder {before-withdraw}.'))
  b=before-withdraw
commit(517,'Every balance before and after all ten trial remittances recomputed exactly.',events=evs)
b=F(0);evs=[]
for w in [10000,11000,12000,13000,14000]:
 old=b;b=(b+w)*F(10,13);evs.append(event(COMPUTE,f'Reverse step: ({old}+{w})×10/13 = {b}.'))
assert b==F(30468)+F(84876,371293)
bal=b
for w in [14000,13000,12000,11000,10000]:bal=bal*F(13,10)-w
assert bal==0
evs.extend([event(COMPUTE,'Forward substitution of the recovered principal gives exactly zero after the fifth remittance.'),calc(f'60000-F({b.numerator},{b.denominator})',str(F(29531)+F(286417,371293)))])
commit(518,'Reverse compound-profit construction checked and the recovered principal verified by forward substitution.',events=evs)
commit(519,'Juan colophon compared.',[change('Chapter (juan) 7','Juan 7','Consistent 卷 rendering.','卷七','term')])
commit(520,'Supplement heading, author and series note compared.',[change('Chapter (juan) 7','Juan 7','Consistent 卷 rendering.','卷七','term'),change('(dinge)',"(ding'e)",'Consistent romanization of 訂訛.','訂訛','term'),change('[Note:','[Series note:','Identify the small-print series designation.','算經十書之二','layer','series note')])
def quote(i,who='classic'):
 e=units()[i-1]['en'];a,b=e.split(' [Dai Zhen:',1)
 return [change(e,'[Quoted '+who+': '+a+'] [Dai Zhen:'+b,'Distinguish the reprinted lemma from the named editor’s note.','卷七訂訛…戴震；〈…〉','layer','quoted '+who+' and Dai Zhen')]
commit(521,'Dai’s general-to-special explanation and all intermediate chicken-purchase numbers checked.',quote(521),[calc('16*9','144'),calc('11*6','66'),calc('144+66','210'),calc('11+16','27'),calc('9-6','3'),calc('F(210,3)','70'),calc('F(27,3)','9'),event(PROOF,'The first purchase has contribution difference one, explaining why its price and people are obtained without an apparent final division; the second requires division by three.')])
commit(522,'Dai’s denominator clearing for half/third contributions checked.',events=[calc('2*3','6'),calc('4*2','8'),calc('3*3','9'),calc('8+9','17'),calc('(4+3)*6','42'),calc('3-2','1'),event(PROOF,'Contributions 1/2 and 1/3 become 3 and 2 over six; weighted price numerator is 17 and population numerator 42. Their scaled contribution difference is one, so no further reduction is needed.')])
commit(523,'Every household and contribution cross-product in Dai’s fourth example checked.',events=[calc('9*190','1710'),calc('7*270','1890'),calc('7*9','63'),calc('30*1710','51300'),calc('330*1890','623700'),calc('51300+623700','675000'),calc('(30+330)*63','22680'),calc('1890-1710','180'),calc('F(675000,180)','3750'),calc('F(22680,180)','126')])
commit(524,'Quoted Liu passage and Dai’s judgement kept distinct; no reconstruction of the corrupt wording is imported.',quote(524,'Liu Hui'),[event(BACKGROUND,'The quotation reproduces the earlier same-sign discussion; Dai explicitly rejects its wording. The valid algebra was independently checked in the main passage, but this critical judgement is retained as his own.')])
q=quote(525);q[0]['new']=q[0]['new'].replace('rice','hulled grain')
commit(525,'Dai’s proposed missing interpolation instructions checked and kept in the editorial layer.',q,[calc('F(2*2+3*2,2+2)','5/2')])
commit(526,'Proposed completion for the vines checked.',quote(526),[calc('F(5*12+6*5,12+5)','90/17')])
q=quote(527);q[0]['new']=q[0]['new'].replace('what is grown on the last day','what is grown on the following day')
commit(527,'Proposed completion for changing daily plant growth checked; following-day reference clarified.',q,[calc('(2*F(7,4)+3*F(3,2))/(F(7,4)+F(3,2))','32/13'),calc('F(9,2)+F(3,4)*F(6,13)','63/13'),calc('3+4*F(6,13)','63/13')])
q=quote(528);q[0]['new']=q[0]['new'].replace('common wine','ordinary wine')
commit(528,'Dai’s separate interpolation of both wine components checked; ordinary-wine term harmonized.',q,[calc('F(5*2+2*10,12)','5/2'),calc('F(15*2+18*10,12)','35/2')])
q=quote(529);q[0]['new']=q[0]['new'].replace('the definite travel (dingxing) of the last day','the definite travel (dingxing) of the following day')
commit(529,'Dai’s proposed arithmetic-series and fractional-sixteenth-day completion checked.',q,[calc('(193+(193+14*13))*F(15,2)','4260'),calc('(97+(97-F(14,2)))*F(15,2)','2805/2'),calc('4260+388*F(135,191)','866040/191'),calc('F(2805,2)+F(179,2)*F(135,191)','279960/191')])
commit(530,'Quoted defective opening and Dai’s two-step restoration separated; both restored quantities verified.',quote(530,'Liu Hui'),[calc('(193+F(14*13,2))*15','4260'),calc('193+15*13','388'),event(PROOF,'Dai’s proposed missing text supplies exactly the multiplication by fifteen and the distinct sixteenth-day rate needed in the earlier defective passage. It remains a quoted editorial proposal, not an alteration of the classic.')])
