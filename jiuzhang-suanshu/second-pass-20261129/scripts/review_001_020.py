from audit import *
commit(1,'Heading and attribution agree; no mathematical assertion.')
commit(2,'Historical narrative, names, offices, quotations and enumerations compared; 九數 is a curriculum term.',[
 change('the nine numbers (jiushu)','the nine branches of mathematics (jiushu)','九數 names the mathematical curriculum, not nine individual numbers.','周公制禮而有九數，九數之流，則《九章》是矣','term','Liu Hui (preface)'),
 change('the stream of the nine numbers','the tradition of the nine branches of mathematics','流 denotes the transmitted tradition in this context.','九數之流','term','Liu Hui (preface)')])
commit(3,'Preface argument compared: inference across kinds, common root, verbal analysis and diagrams.',[
 change('one knows that they issue from a single end, that is all.','one need only know how to unfold one starting point.','知發其一端 concerns how understanding unfolds an initial point; the former wording made it a second assertion of common origin.','知發其一端而已','meaning','Liu Hui (preface)')])
commit(4,'Six arts, education, transmission and the curriculum term compared.',[
 change('the nine numbers','the nine branches of mathematics','Maintain the curriculum sense of 九數.','雖曰九數','term','Liu Hui (preface)')])
commit(5,'Quotation and every numeral agree: gnomon 8 chi, shadow 1 chi 5 cun, quoted distance 15000 li. The source does not supply observational data that establish the quoted solar distance.')
commit(6,'Surveying purpose and the named double-difference ratio compared.',[
 change('the nine numbers','the nine branches of mathematics','Maintain the curriculum sense of 九數.','徽㝷九數有重差之名','term','Liu Hui (preface)')])
commit(7,'Four surveying constructions followed. Source snapshot confirms 所得加表高. The height discrepancy is stated conditionally on the level-plane geometry of the construction; no observational claim is certified.',[
 change('[one] south and [one] north, each on completely level ground','one as far south and the other as far north as the level ground allows','盡 marks using the extent of level ground, omitted by the former translation.','南北各盡平地','omission','Liu Hui (preface)'),
 change('',"[Translator's note: For equal gnomons on one level plane, similar triangles give the sun's height as the gnomon height times the gnomon separation divided by the difference of the shadows, without the subsequent addition of the gnomon height. That addition is present in the received text.]",'The received extra addition does not follow from the stated level-plane shadow construction.','以景差爲法，表高乘表閒爲實，實如法而一，所得加表高. With h the common gnomon height, d their separation, and sN-sS the shadow difference, H/h=d/(sN-sS), so H=h*d/(sN-sS), not that quantity plus h.','received text noted',"translator's note")],events=[
 event(PROOF,'Solar height: similar triangles yield H/h=d/(sN-sS); the received addition of h is incompatible with equal ground-level shadows. Refined statement: jiuzhang-001.7.s2.'),
 event('refuted, with the refined statement\'s id','jiuzhang-001.7.s1 is refuted under its level-plane shadow interpretation; refined statement jiuzhang-001.7.s2: H=h*d/(sN-sS), without +h.'),
 event(PROOF,'Horizontal distance: x/sS=H/h=d/(sN-sS), so x=sS*d/(sN-sS), agreeing with the second procedure.'),
 event(PROOF,'Distance from observer: base x and vertical altitude H define a right triangle, whose hypotenuse is the stated distance; this requires a consistent H.'),
 event(PROOF,'Tube construction: similar axial triangles give apparent solar diameter D=R*t/L, with tube bore t=1 cun, length L, and distance R, within the text\'s planar diameter model.')])
commit(8,'Incomplete sentence retained and correctly marked [continues]; continuation lies at the start of the next supplied source page.')
