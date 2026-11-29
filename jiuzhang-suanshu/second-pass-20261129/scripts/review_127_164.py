from audit import *
def commterms(i):
 en=units()[i-1]['en']; out=[]
 for old,new,zh in [('coarse hulled grain','coarse grain','糲米'),('fine hulled grain','fine grain','粺米'),('refined hulled grain','polished grain','糳米'),('imperial hulled grain','imperial grain','御米'),('cooked beans','cooked soybeans','熟菽'),('small groats','fine wheat meal','小䵂'),('large groats','coarse wheat meal','大䵂'),('paddy','paddy rice','稻')]:
  if old in en:out.append(change(old,new,'Maintain the commodity terminology established in the rate table.',zh,'term','classic and commentary'))
 return out
for i,q,rate,ans in [(127,'55','F(9,5)','99'),(129,'40','F(207,100)','414/5'),(131,'2','F(7,2)','7'),(133,'155+F(2,5)','F(5,3)','259'),(135,'20','F(50,27)','1000/27'),(137,'30+F(1,3)','F(25,12)','2275/36'),(139,'140','F(50,21)','1000/3'),(141,'126+F(14,15)','F(5,6)','952/9'),(143,'192+F(1,7)','F(9,10)','2421/14'),(145,'64+F(3,5)','F(5,2)','323/2'),(147,'76+F(4,7)','F(6,5)','3216/35')]:
 # Process intervening method units in order, each with its own complete commit.
 while __import__('json').loads((ROOT/'state.json').read_text())['next_index'] < i-1:
  j=__import__('json').loads((ROOT/'state.json').read_text())['next_index']+1
  ratios={128:('90','50','9/5'),130:('207','100','207/100'),132:('175','50','7/2'),134:('50','30','5/3'),136:('50','27','50/27'),138:('25','13','25/13'),140:('50','21','50/21'),142:('50','60','5/6'),144:('27','30','9/10'),146:('75','30','5/2')}
  a,b,exp=ratios[j]; cs=commterms(j); ev=[calc('F('+a+','+b+')',exp)]
  note='Method factors and any rate-reduction explanation checked against the rate table; inversion exchanges target and source rates.'
  if j==138:
   old='[Translator\'s note: the text writes 術日 for 術曰; the answer above corresponds to division by 12.]'
   cs.append(change(old,"[Translator's note: The text writes 術日 for 術曰 and gives the divisor as 13. Applied to the preceding quantity, the printed rule gives 5 dou 8 1/3 sheng. The stated answer, 6 dou 3 7/36 sheng, follows from division by 12, as required by the table's rates 50 and 24.]",'Expand the existing warning to give the actual outcome of the received rule.','二十五之，十三而一. (30+1/3)*25/13=58+1/3 sheng; division by 12 gives 63+7/36.','received text noted',"translator's note"))
   ev.extend([calc('(30+F(1,3))*F(25,13)','175/3'),calc('(30+F(1,3))*F(25,12)','2275/36')]);note='Received divisor 13 confirmed in the supplied snapshot; incompatible with both rate table and stated answer. Chinese retained.'
  if j==130:ev.extend([calc('2*(103+F(1,2))','207'),calc('2*50','100')])
  commit(j,note,cs,events=ev)
 commit(i,'Commodity quantity, unit subdivisions and full answer recomputed exactly; for unit 137 the table ratio verifies the answer while the following rule has a separately noted source error.',commterms(i),events=[calc('('+q+')*('+rate+')',ans)])
commit(148,'Conversion of cooked coarse grain to soaked cooked grain and reduction by 15 agree.',events=[calc('F(90,75)','6/5'),calc('F(90,15)','6'),calc('F(75,15)','5')])
commit(149,'Soybean-to-cooked-soybean quantity recomputed.',commterms(149)+[change('beans (shu)','soybeans (shu)','Maintain 菽 terminology.','菽','term')],events=[calc('10*F(23,10)','23')])
commit(150,'Classic conversion is correct; the commentary names the wrong source commodity and its reduction counts do not follow its stated doubling sequence.',commterms(150)+[
 change('from beans','from soybeans','Maintain 菽 terminology.','菽','term'),
 change('',"[Translator's note: The quantity to multiply is that of the uncooked soybeans; the commentary instead names cooked soybeans. After doubling the rates, division by 9 gives 23 and 10. The printed 11 1/2 and 5 result from dividing the original, undoubled rates by 9; the two pairs nevertheless give the same conversion ratio.]",'The commentary\'s literal sequence and named input do not match the correct rule.','宜以熟菽數乘此率；各以母二通之；等數九約之；得一十一半、五. 103.5/45=207/90=23/10=11.5/5.','received text noted',"translator's note")],events=[calc('F(207,90)','23/10'),calc('F(207,9)','23'),calc('F(90,9)','10'),calc('F(207,2)/9','23/2'),calc('F(45,9)','5')])
commit(151,'Soybean-to-fermented-bean conversion checked.',[change('of beans','of soybeans','Maintain 菽 terminology.','菽','term')],events=[calc('20*F(7,5)','28')])
commit(152,'Rate reduction by 9 checked.',[change('from beans','from soybeans','Maintain 菽 terminology.','菽','term'),change('the beans','the soybeans','Maintain 菽 terminology.','菽','term')],events=[calc('F(63,45)','7/5'),calc('F(63,9)','7'),calc('F(45,9)','5')])
commit(153,'Fine wheat-meal conversion and fractional answer checked.',commterms(153),events=[calc('(86+F(3,7))*F(3,10)','363/14')])
commit(154,'Fractional rate cleared, then both rates divided by 9.',commterms(154),events=[calc('F(27,90)','3/10'),calc('F(27,9)','3'),calc('F(90,9)','10')])
commit(155,'Coarse wheat-meal conversion checked.',commterms(155),events=[calc('10*F(6,5)','12')])
commit(156,'Classic rule correct; commentary literally substitutes the target commodity for the known wheat quantity.',commterms(156)+[
 change('',"[Translator's note: The commentary says to multiply the quantity of coarse wheat meal; the known quantity in this conversion is wheat. Using the wheat quantity with the ratio 54 to 45 gives the stated rule and answer.]",'Keep the received target/source substitution visible.','合以大䵂數乘此率；以麥求大䵂. Source rate 45, target rate 54.','received text noted',"translator's note")],events=[calc('F(54,45)','6/5'),calc('F(54,9)','6'),calc('F(45,9)','5')])
commit(157,'Price per brick verified; unsupported floor-use qualification removed.',[change('18 pieces of floor tiles (lingpi)','18 bricks (lingpi)','The source and its gloss say bricks, without specifying flooring.','瓴甓十八枚；瓴甓，甎也','meaning')],events=[calc('F(160,18)','80/9')])
commit(158,'Price per bamboo stem verified.',events=[calc('F(13500,2350)','270/47')])
commit(159,'Li Chunfeng\'s unit-price application of the general rule followed.',[change('floor tile','brick','Use the source\'s brick gloss without adding a floor use.','瓴甓','term','Li Chunfeng et al.')],events=[event(PROOF,'The sought rate is one item and the source rate is the purchased item count; cost times one divided by count is the unit price. Omitting multiplication by 1 changes no value, and reduction by the common factor preserves any fractional remainder.')])
commit(160,'Unit-price method checked; corrected an English result that misleadingly equated the quotient to 1.',[change('one obtains 1.','one obtains the price of 1 item.','得一 means the value for one purchased item, not that the numerical quotient is 1.','實如法得一','meaning')],events=[event(PROOF,'Purchased count divides total cash to yield cash per item; the preceding checks give 80/9 and 270/47, not the number 1.')])
commit(161,'Lacquer quantity converted using 10 dou per hu and 10 sheng per dou; per-dou price checked.',events=[calc('10+6+F(7,10)+F(2,30)','503/30'),calc('F(5785)*30/503','173550/503')])
commit(162,'Silk bolt converted at 4 zhang per pi and 10 chi per zhang; per-zhang price verified.',[change('fine silk','double-thread silk (jian)','縑 identifies fabric made with doubled threads; fine alone loses the distinction.','縑; Li Ji, Yinyi: 并絲繒也 (Siku image p.136).','term')],events=[calc('4+2+F(1,10)','61/10'),calc('F(720)*10/61','7200/61')])
commit(163,'Cloth converted at 4 zhang per pi; per-pi price checked.',events=[calc('9+F(2,4)+F(7,40)','387/40'),calc('F(2370)*40/387','31600/129')])
commit(164,'Silk weight converted at 120 jin per dan and 30 jin per jun; per-dan price checked.',events=[calc('120+2*30+17','197'),calc('F(13670)*120/197','1640400/197')])
