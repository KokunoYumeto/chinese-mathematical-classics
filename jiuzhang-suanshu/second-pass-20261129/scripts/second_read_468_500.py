from second_read import *
postedit(572,'Second reading corrected a case-sensitive commodity replacement.',[
 change('Small soybeans, 1 dou: 5 qian.','Small beans, 1 dou: 5 qian.','荅 remains small beans; it must not acquire the soybean rendering of 菽.','荅一斗五錢','term','classic')])
mark(471,'high — amended on second reading; see subsequent correction row','Confirmed the five commodity distinctions; corrected Small soybeans to Small beans in the answer.')
postedit(591,'Second reading restored the literal terminal-empty claim in the quoted lemma.',[
 change('this encounters the empty position of the lower dividend.','this ends with the lower dividend being empty and lacking.','終 means ends here. The first-pass paraphrase concealed the received claim that Dai Zhen critiques.','是終於下實虚缺矣','meaning','quoted Liu Hui')])
mark(495,'high — amended on second reading; see subsequent correction row','The layer separation is retained; the unsupported operational reinterpretation of 終 was reversed.')
oldnote=rows()[454]['new']
newnote="[Translator's note: This second clause governs addition. The comment on red and black rods can be read as allowing their assignments to be reversed throughout a column. Under that interpretation every entry, including the total, must change sign together: the assessment then retains the same meaning. The wording 異算 does not itself spell out that operation, and Dai Zhen later calls this commentary unclear.]"
postedit(543,'Second reading separated a valid sign-reversal derivation from an uncertain interpretation of 異算.',[
 change('even if the red and black counting rods are swapped','even if the red and black counting rods are differently assigned','Render the compressed phrase without making a whole-column reversal explicit inside Liu Hui’s text.','雖復赤黑異算','meaning','Liu Hui'),
 change(oldnote,newnote,'Qualify the textual inference while retaining the mathematically valid conditional statement.','赤黑異算；頭位常相與異名；Dai Zhen: 此注皆不分曉','meaning',"translator's note")],[(PROOF,'Reversing all coefficients and the total multiplies the same assessment by −1. This is mathematically valid; its identification with 異算 is interpretative, not an explicit operation in that phrase.')])
mark(455,'medium — amended on second reading; see subsequent correction row','Recast the whole-column interpretation as conditional and acknowledged Dai Zhen’s explicit uncertainty.')
postedit(590,'Second reading aligned the repeated lemma while keeping its uncertainty visible.',[
 change('even if the red and black rods are interchanged','even if the red and black rods are differently assigned','Keep the compressed 異算 wording without silently supplying a definite sign-reversal operation.','雖復赤黑異算','meaning','quoted Liu Hui')])
mark(494,'medium — amended on second reading; see subsequent correction row','Retained layer brackets but narrowed the interpretation of 異算.')
for a,b in [(468,470),(472,493),(496,500)]:disposition(a,b,medium=(476,479,481,484,489,493))
