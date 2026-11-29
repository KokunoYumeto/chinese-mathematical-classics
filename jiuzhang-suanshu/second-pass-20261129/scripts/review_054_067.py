from audit import *
def breadth():return change('width','breadth','Use breadth for 廣 consistently.','廣','term')
commit(54,'Fractional rectangular area verified.',[breadth()],events=[calc('F(4,5)*F(5,9)','4/9')])
commit(55,'Heading and Li Chunfeng\'s multiplication statement agree.',events=[event(PROOF,'Multiplying fractions requires the product of numerators over the product of denominators; this is the stated dividend/divisor construction.')])
commit(56,'Fraction multiplication and all horse/gold/person examples recomputed; the alternative formulations have identical rates.',[
 change('width','breadth','Use breadth for 廣 consistently.','廣','term','Liu Hui'),
 change('make uniform the numbers','homogenize the numbers','Maintain 齊 terminology.','齊其金、人之數','term','Liu Hui'),
 change('making the gold uniform','homogenizing the gold','Maintain 齊 terminology.','齊其金','term','Liu Hui'),
 change('making the people uniform','homogenizing the people','Maintain 齊 terminology.','齊其人','term','Liu Hui'),
 change('Making their denominators the same gives 20 horses; there is no business with making the same, one only wishes to seek uniformity','Equalizing their denominators gives 20 horses; there is no need for equalizing here, one only wishes to seek homogenizing','Preserve the contrast of 同 and 齊 in established terms.','同其母爲二十馬，無事於同，但欲求齊而已','term','Liu Hui')],events=[event(PROOF,'Multiplying numerators and then dividing by each denominator is equivalent to dividing by their product; the reciprocal divisions compensate for expanding the numerator counts.'),calc('F(12,35)','12/35'),calc('F(3,5)*F(4,7)','12/35'),calc('F(20,5)*3','12'),calc('7*5','35'),calc('F(3,5)','3/5'),calc('F(4,7)','4/7')])
for i,ex,ans in [(57,'(3+F(1,3))*(5+F(2,5))','18'),(58,'(7+F(3,4))*(15+F(5,9))','1085/9'),(59,'(18+F(5,7))*(23+F(6,11))','4847/11')]:commit(i,'Mixed dimensions multiplied exactly; whole and fractional answer checked (240 square bu per mu).',[breadth()],events=[calc(ex,ans)])
commit(60,'Great broad fields heading and explanation of whole, fractional and mixed cases compared.')
commit(61,'Mixed-number conversion and product-divisor cancellation followed; all three Liu Hui notes remain distinct.',[change('width','breadth','Use breadth for 廣 consistently.','廣','term','Liu Hui')],events=[event(PROOF,'Each mixed dimension becomes an improper numerator by multiplying its whole part by its denominator and adding its fractional numerator. The product of these numerators divided by the product of their denominators gives the area. Both factors introduced during conversion are removed by the final divisor.')])
commit(62,'Triangular field area recomputed; 正從 explicitly denotes the perpendicular dimension.',[breadth(),change('upright length (zhengzong)','perpendicular length (zhengcong)','正 denotes the perpendicular length used with the base; retain cong for 從.','正從','term')],events=[calc('F(12*21,2)','126')])
commit(63,'Fractional triangular dimensions and answer verified.',[breadth()],events=[calc('(5+F(1,2))*(8+F(2,3))/2','143/6')])
commit(64,'Halving either dimension and equal-area rearrangement followed.',[
 change('width','breadth','Use breadth for 廣 consistently in rule and commentary.','廣','term'),
 change('upright length','perpendicular length','Maintain 正從 terminology.','正從','term'),
 change('straight field (zhitian)','rectangular field (zhitian)','直田 names the resulting rectangle, not a field with unspecified straightness.','以盈補虚爲直田也','meaning','Liu Hui'),
 change('middle-level number','mean value','中平 is the averaged breadth.','以取中平之數','meaning','Liu Hui')],events=[event(PROOF,'A triangle of base b and perpendicular height h can be doubled to form a parallelogram and rearranged to a rectangle; its area is bh/2. Halving b or h yields the same product. Cutting and replacing the excess preserves area.')])
commit(65,'Slanted-field mean breadth times perpendicular length recomputed.',[
 change('slanted field (xie tian 邪田)','slanted field (xietian 邪田)','Standardize the method-name romanization.','邪田','term'),
 change('straight length (zheng zong 正從)','perpendicular length (zhengcong 正從)','正從 is the dimension perpendicular to the averaged breadths.','正從','term')],events=[calc('F(30+42,2)*64','2304'),calc('F(2304,240)','48/5')])
commit(66,'Mean length times perpendicular breadth gives 5590 square bu = 23 mu 70 bu.',[change('straight width (zheng guang 正廣)','perpendicular breadth (zhengguang 正廣)','正廣 denotes the perpendicular breadth.','正廣','term')],events=[calc('F(100+72,2)*65','5590')])
commit(67,'Both equivalent mean-dimension procedures and the filling argument checked.',[
 change('straight length or the width','perpendicular length or breadth','Make the shared 正 modifier govern either dimension clearly.','正從若廣','term'),
 change('mu divisor (mu fa 畝法)','mu divisor (mufa 畝法)','Maintain the edition\'s earlier compact romanization.','畝法','term')],events=[event(PROOF,'A trapezoidal region with parallel dimensions a and b and perpendicular separation h has area (a+b)h/2; moving the excess to the deficit gives the mean dimension, and either factor may be halved before multiplication.')])
