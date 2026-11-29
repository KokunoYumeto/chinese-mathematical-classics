"""Selected wording refinements after reading every certainty-search match."""
import json,re,sys
import review
us=review.read_units();byid={u['id']:u for u in us};edits=[]
def exact(uid,old,new,reason,evidence,layer="translator's note",kind='received text noted'):
 u=byid[uid];assert u['en'].count(old)==1,(uid,old)
 edits.append(dict(unit=uid,old=old,new=new,layer=layer,kind=kind,reason=reason,evidence=evidence));u['en']=u['en'].replace(old,new,1)
for u in us:
 if u['id']=='shushu-028.1':continue
 for m in reversed(list(re.finditer(r"\[Translator's note:[^\]]*\]",u['en']))):
  note=m[0]
  if 'evidently' not in note:continue
  new=note.replace('evidently','apparently')
  ev=[]
  for h in re.findall(r'[\u3400-\u9fff]+',note):
   if h in u['zh']:
    j=u['zh'].index(h);frag=u['zh'][max(0,j-8):j+len(h)+14]
    if frag not in ev:ev.append(frag)
  evidence='; '.join(ev[:5]) or u['zh'][-90:]
  exact(u['id'],note,new,'Distinguish a contextual reading or conjectural character identification from an established alteration of the received Chinese. The proposed reading is retained as an inference; the Chinese and main translation are unchanged.',evidence)
custom=[
 ('shushu-011.4','the text writes 曰 "say" for 日 "days", here and in the next clause','the text has 曰 "say", where the day-count context suggests 日 "days", here and in the next clause','前測曰刻分，减後測曰刻分'),
 ('shushu-011.11','the text writes 曰 for 日','the text has 曰, where the day-divisor context suggests 日','本厯曰法一萬六千九百'),
 ('shushu-016.14','the text writes 抄 for 杪 in the repeated Yangcheng length.','The repeated Yangcheng length uses 抄 here and 杪 earlier; the calculation treats both as the miao place.','先述一尺四寸七分七十九杪; 後述一尺四寸七分七十九抄'),
 ('shushu-026.2',"竣 'complete' is written for 峻 'steep' here and below","The received text uses 竣 'complete' here and below; the parallel 峻 'steep' supports the contextual rendering 'slope'.",'為竣冪; 為竣實; 025.21 alternates 竣 and 峻 in the same construction'),
 ('shushu-029.11','and writes 百百四十 for 140','and has the irregular 百百四十 where the stated multiplication gives 140','小勾冪四步，以大股冪乗之，得百百四十步; 4×35=140'),
 ('shushu-031.6','the text writes 已 for the stem 己, here and in 已鄉 below','The received label is 已, here and in 已鄉 below; the six-township sequence suggests the stem 己 (Ji).','六鄉，以附郭為甲，最逺為已')]
for uid,old,new,ev in custom:exact(uid,old,new,'Describe the received form and identify the contextual inference explicitly rather than asserting an unproved textual substitution.',ev)
exact('shushu-006.2',"zi [Translator's note:","Zi (子) [Translator's note:",'Use a capitalized romanization for the received label, consistent with the other named entities.','甲子戊庚四庫',layer='classic',kind='term')
exact('shushu-006.2',"[Translator's note: zi 子 is apparently an error for ding 丁, Ding.]","[Translator's note: The received label is 子 (Zi); the product list in this unit and the original question indicate 丁 (Ding) as the intended treasury.]",'State the received name separately from the intended-entity inference and remove the redundant romanization.','甲子戊庚四庫; following 丁得六萬一千六百')
events=[['shushu-001.10','used and rechecked in this run','Whole-edition certainty search read all71 matches in65 units. Retained source-voice sure/must assertions and the Siku claim about cun/zhang. Kept028.1’s error diagnosis because1296−972=324, not224. Qualified translator-note character identifications and distinguished received forms from contextual readings.']]
json.dump(dict(decisions=[],edits=edits,events=events),sys.stdout,ensure_ascii=False,indent=2);print()
