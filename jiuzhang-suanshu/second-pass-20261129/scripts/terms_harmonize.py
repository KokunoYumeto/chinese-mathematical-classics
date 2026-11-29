"""Reviewed terminology changes, with complete per-unit correction history."""
from second_read import *
import re
start=len(rows())+1
for index,u in enumerate(units(),1):
 en=u['en'];changes=[]
 def sub(pattern,replacement,zh,reason,layer='classic and named commentary',kind='term'):
  global en
  new=re.sub(pattern,replacement,en)
  if new!=en:
   assert any(c in u['zh']for c in zh.split('；')),(index,zh)
   changes.append(change(en,new,reason,zh,kind,layer));en=new
 sub(r'Double Differences','Double Difference','重差','Use one title for the named surveying method and work.')
 sub(r'Millet and Rice','Millet and Grain','粟米','米 in the chapter title is generic processed grain; use the established chapter title.')
 if index in range(10,20):sub(r'\[Note:','[Contents note:','附；凡','Identify the anonymous contents annotation without assigning an unsupported author.','contents annotation','layer')
 if '算經十書'in u['zh']:sub(r'\[Note:','[Series note:','算經十書','Identify the anonymous series note consistently.','series note','layer')
 sub(r'Court Counsel','Court Discussion','朝議大夫','Use one rendering for the same civil rank in the Tang headings and Song colophon.','official title')
 sub(r'\bwidth\b','breadth','廣；徑','Use breadth for 廣; the annular gloss likewise names the breadth of the ring.')
 sub(r'\bWidth\b','Breadth','廣','Use breadth for 廣 with sentence capitalization.')
 sub(r'joined divisor','appended divisor','從法','Use the established functional rendering of the extra divisor in root extraction.')
 if index in [89,628,636,638,641]:sub(r'\bred\b','vermilion','朱','Reserve vermilion for 朱 and red for 赤 counting rods or blocks.','Liu Hui')
 if index in [632,636,638,641]:sub(r'\bblue\b(?!-green)','blue-green','靑','Use blue-green consistently for the diagram colour 靑.','Liu Hui')
 if index==665:sub(r'\bgreen\b','blue-green','靑線','Match the repeated description of the diagram thread.','quoted Liu Hui')
 if index>=610:
  sub(r"carpenter's-square|carpenter's square",'gnomon','矩','Use gnomon for the geometric 矩, distinct from the physical measuring set-square; the glossary explains the rearranged rectangular form.')
 sub(r'\(xiu mi\)','(xiumi)','修幂；脩幂','Use one romanized form for the oblong-area term.')
 sub(r'\(lie cui\)','(liecui)','列衰','Use the same romanization of the arrayed proportional terms.')
 sub(r'arranged proportions','arrayed proportions','列衰','Use one rendering for 列衰.')
 sub(r'listed shares','arrayed proportions','列衰','Distinguish the arranged rate entries from final allocated shares.')
 if index in [184,192,193]:
  sub(r'(?<=\d) cash\b',' qian','錢','Use qian for numbered monetary units, retaining cash for the currency as a general noun.')
  sub(r'qian \(qian\)','qian','錢','Remove the redundant romanization created by unit-name harmonization.')
 if index==187:sub(r'the proportions are separate','the proportional parts are separate','衰别','Use proportional parts for 衰; the divisor is their sum.','Liu Hui')
 if index==189:sub(r'its own proportion \(cui\)','its own proportional part (cui)','各自爲衰','Use proportional part for a single weighting entry.')
 if index==203:
  sub(r'the proportions \(cui 衰\)','the proportional parts (cui 衰)','齊卽衰','Use proportional parts for the weighting entries.','Liu Hui')
  sub(r'becomes the proportion of','becomes the proportional part of','爲不動者衰','Use proportional part for 衰.','Liu Hui')
 if index==401:
  sub(r'the proportions \(cui\)','the proportional parts (cui)','爲衰','Use proportional parts for 衰.')
  sub(r"([A-F])'s proportion",r"\1's proportional part",'衰','Use proportional part for each county’s weight.','Liu Hui')
 if index==432:
  sub(r'\bshare\b','proportional part','衰','Use proportional part for each position in the arithmetic progression.')
  sub(r'\bshares\b','proportional parts','衰','Use proportional parts for the progression entries.')
 if index in [462,463]:sub(r'graded shares','proportional parts','衰','Use proportional parts for the repeated levy weights, including quoted variants.','quoted commentary and Dai Zhen')
 sub(r'inverse grading','inverse proportions','反衰','Use the same name for 反衰 as for the equivalent heading 返衰.')
 sub(r'inverse graded shares','inverse proportions','反衰','Use the same collective rendering for 反衰.')
 sub(r'inverse proportion(?= \(fancui\))','inverse proportions','反衰','Use the same method name in citations to its commentary.')
 sub(r'proportional distribution \(cuifen\)','graded distribution (cuifen)','衰分','Distinguish the named method 衰分 from a generic act of proportioning.')
 sub(r"rule of 'Suppose'","rule of 'Suppose there is'",'今有','Give the full established name of the proportional rule.')
 if index==574:sub(r'make them uniform \(qi 齊\)','homogenize them (qi 齊)','齊之','Use homogenize for the technical rate operation 齊.','Liu Hui')
 if index==551:sub(r'homogenizes and equalizes them \(tong qi\)','equalizes and homogenizes them (tong qi)','同齊','Preserve the Chinese order of the two distinct operations.','Liu Hui')
 if changes:postedit(index,'Full-reader terminology reconciliation: '+', '.join(dict.fromkeys(c['evidence']for c in changes)),changes)
print('New correction rows',start,len(rows()))
