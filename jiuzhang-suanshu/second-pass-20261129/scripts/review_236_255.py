from audit import *
commit(236,'Chapter-name explanation and one-mu rectangle checked.',events=[calc('1*240','240'),event(PROOF,'Holding area fixed at 240 square bu, increasing breadth necessarily decreases length; the text\'s cutting-and-adding explanation is consistent with that relation.')])
commit(237,'Fractional breadth reduction, common scale and quotient followed; the explanatory layers are correctly separated.',[
 change('make their denominators the same (tong)','equalize their denominators (tong)','Maintain 同 terminology in fractional arithmetic.','同其母','term','Liu Hui')],events=[event(PROOF,'Let breadth B be the whole part plus the listed fractions. Multiplying both 240 and B by a common denominator M gives length 240M/(MB), with the same value as 240/B. Converted numerators can be added once their units agree. Successive conversion can avoid a needlessly large product of every denominator; M need not be the least common multiple.')])
examples=[(2,2,3,'160'),(3,6,11,'1440/11'),(4,12,25,'576/5'),(5,60,137,'14400/137'),(6,120,294,'4800/49'),(7,420,1089,'11200/121'),(8,840,2283,'67200/761'),(9,2520,7129,'604800/7129'),(10,2520,7381,'604800/7381')]
for k,(n,m,s,answer) in enumerate(examples):
 i=238+2*k
 commit(i,'Every reciprocal breadth term and the mixed-number answer compared; exact division of one mu by the breadth verified.',events=[calc('F(240)/sum(F(1,k) for k in range(1,'+str(n+1)+'))',answer)])
 vals=[m//d for d in range(1,n+1)]
 ev=[calc(f'F({m},{d})',str(v)) for d,v in enumerate(vals,1)]
 ev += [calc('+'.join(map(str,vals)),str(s)),calc(f'F(240*{m},{s})',answer)]
 commit(i+1,'All stated scaled whole and fractional terms, their sum, scaled area and final quotient independently recomputed. The source\'s chosen common scale is preserved even when not minimal.',events=ev)
