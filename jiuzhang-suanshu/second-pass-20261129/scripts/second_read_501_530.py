from second_read import *
postedit(601,'Second reading corrected the compound form of the small-bean commodity name.',[
 change('small-soybean position','small-bean position','The position contains 荅, not 菽; protect compounds as well as the full small beans phrase.','次以右行去左行荅位','term','quoted Liu Hui')])
mark(506,'high — amended on second reading; see subsequent correction row','Layer and column changes confirmed; the erroneous compound small-soybean was corrected.')
postedit(619,'Second reading made the grouping in the recomputation note explicit.',[
 change('one half of 64/3 plus 3','one half of the sum of 64/3 and 3','Both terms are halved; the original English note could be parsed as halving only the quotient.','(8²/3+3)/2=73/6','meaning',"translator's note")])
mark(518,'high — amended on second reading; see subsequent correction row','The numerical diagnosis is confirmed; wording now states the addition before halving unambiguously.')
postedit(638,'Second reading made explicit the unit interpretation of 一步.',[
 change('[Translator\'s note: "not containing a circle" (不容圓) is evidently corrupt.]','[Translator\'s note: 得方一步 literally says "obtain a square, one bu"; here the quotient gives its side in bu, not a side of exactly 1 bu: 5 times 12 divided by 17 is 60/17 bu. "Not containing a circle" (不容圓) is apparently corrupt, as Dai Zhen discusses later.]','Explain the numerical wording rather than letting the unit interpretation silently erase 一.','得方一步；5×12/(5+12)=60/17；不容圓','received text noted',"translator's note")])
mark(530,'medium — amended on second reading; see subsequent correction row','The proportional proof and layer separation are retained; an explicit note now documents the interpretation of 得方一步.')
for a,b in [(501,505),(507,517),(519,529)]:disposition(a,b,medium=(503,508,516,519,520,524))
