"""Second contextual terminology sweep; changes are separately second-read."""
from second_read import *

def edit(n,pairs,zh,layer,reason='Use the selected rendering consistently in this technical sense.'):
    postedit(n,'Terminology comparison: '+zh,[change(a,b,reason,zh,'term',layer) for a,b in pairs])

edit(677,[('a oblong','an oblong')],'長方','Dai Zhen','Repair the article after the reviewed terminology substitution.')
mark(721,'high — amended on second reading; see subsequent article correction','The term oblong is retained; the preceding article requires an.')
for n in [196,197]:edit(n,[('tax counts','tax units')],'算／算數','classic and Li Chunfeng et al. commentary' if n==197 else 'classic')
for n in [267,270]:edit(n,[('skipping one rank','skipping one place')],'超一等','classic' if n==267 else 'Li Chunfeng et al. commentary')
edit(269,[('divide back','divide in return')],'報除','classic and Li Chunfeng et al. commentary')
for n in [281,282,285,286]:
    en=units()[n-1]['en']; pairs=[(a,b) for a,b in [('Deliberate','Estimate'),('deliberated','estimated'),('deliberation','estimate')] if a in en]
    edit(n,pairs,'議／上議／折議','classic and Liu Hui commentary' if n<283 else 'Li Chunfeng et al. commentary')
for n in [339,379]:edit(n,[('round fort (yuan baodao)','round fort-mound (yuan baodao)')],'圓堢壔','Liu Hui commentary')
edit(342,[('round cone','circular cone')],'圓錐','classic')
for n in [471,472,478]:
    en=units()[n-1]['en']; pairs=[(a,b) for a,b in [('posits','suppositions'),('small posit','reduced supposition')] if a in en]
    edit(n,pairs,'兩設；設差；少設','Liu Hui commentary','Keep supposition for 設. 少設 is the difference of the trial payments, not the smaller original payment; reduced supposition preserves that distinction.')
edit(524,[('true number','correct number'),('deficient (nü) number','shortfall (nü) number')],'正數；朒數','quoted Liu Hui')
for n in [574,575,579,580]:
    en=units()[n-1]['en'];pairs=[(a,b) for a,b in [('bottom dividend','lower dividend'),('subtracted column','subtraction column')] if a in en]
    edit(n,pairs,'下實；減行','Liu Hui commentary')
for n in [586,587,589,590,591]:
    en=units()[n-1]['en']; pairs=[(a,b) for a,b in [('unlike names','different names'),('like names','same names')] if re.search(r'\b'+a,en)]
    edit(n,pairs,'同名；異名','quoted Liu Hui and Dai Zhen commentary')
edit(600,[('lower position','bottom position')],'下位','quoted Liu Hui')
edit(670,[('saw cut','saw path'),('half-diameter','radius')],'鐻道；半徑','quoted Li Chunfeng et al. and Dai Zhen commentary')
edit(683,[('half-diameters','radii'),('half-diameter','radius')],'半徑','Dai Zhen')
edit(686,[('half-diameter','radius')],'半徑','Dai Zhen')
for n in [80,82,83,89,98,99]:
    en=units()[n-1]['en'];pairs=[(a,b) for a,b in [('hexagon','6-gon'),('dodecagon','12-gon')] if a in en]
    edit(n,pairs,'六觚；十二觚','Liu Hui, Li Chunfeng et al. or Dai Zhen commentary, as separately labelled in the unit')
for n in [419,420]:edit(n,[('bad millet','inferior millet')],'惡粟','classic' if n==419 else 'classic, Liu Hui commentary and translator note')
edit(362,[('autumn norm','autumn standard')],'秋程','classic')
edit(363,[('norm walk','standard travel')],'程行','classic and Liu Hui commentary')
for n in [364,365]:edit(n,[('standard march','standard travel')],'程行','classic and Liu Hui commentary' if n==365 else 'classic')
edit(400,[('standard daily travel','standard travel'),("'Suppose there is' rule","'Suppose there is' method")],'程行；今有術','classic and Li Chunfeng et al. commentary')
for n in [409,411]:edit(n,[('quota (cheng)','standard (cheng)')],'程','Liu Hui commentary' if n==409 else 'classic')
edit(92,[('averaged (zhongping)','mean (zhongping)')],'中平','quoted Liu Hui')
edit(379,[('visible area (jian mi)','given area (jian mi)')],'見羃','Liu Hui commentary','The known cross-sectional area is the input from which the circumference is sought; use given area as in the parallel passage.')
for n in [521,522,523]:edit(n,[('rates of payment','rates paid')],'所出率','quoted classic and Dai Zhen' if n==521 else 'Dai Zhen')
for n in [547,549]:edit(n,[('difference shi','difference dividend'),('Difference shi','Difference dividend')] if 'Difference shi' in units()[n-1]['en'] else [('difference shi','difference dividend')],'差實','Liu Hui commentary')
edit(596,[('general setting-up (shetong 設通)','setting up general [procedures] (shetong 設通)')],'設通','quoted Liu Hui')
edit(78,[('margin at the side (tiao pang 庣旁)','side margin (tiao pang 庣旁)')],'庣旁','Li Chunfeng et al. commentary')
edit(372,[('the margin (tiaopang)','the side margin (tiaopang)')],'庣旁','Liu Hui commentary')
