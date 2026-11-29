"""Personally selected glossary-to-edition reconciliation plan; apply once.

Each resulting correction requires a separate second-reading decision.
"""
import json,re,sys
import review
units=review.read_units();edits=[]

def replace(u,pattern,new,evidence,reason,kind='term',flags=0):
    for m in reversed(list(re.finditer(pattern,u['en'],flags))):
        s=u['en'];a=max(0,m.start()-50);b=m.end()
        while s.count(s[a:b])!=1:
            a=max(0,a-50);b=min(len(s),b+50)
        val=new(m) if callable(new) else new
        edits.append(dict(unit=u['id'],old=s[a:b],new=s[a:m.start()]+val+s[m.end():b],layer=review.layer_at(s,m.start()+1,'classic'),kind=kind,evidence=evidence,reason=reason))
        u['en']=s[:m.start()]+val+s[m.end():]

linear={'017.12','020.10','024.2','029.6','029.13','055.9','056.18','056.20','056.21','060.20','061.2','061.4'}
for u in units:
    tail=u['id'].split('-')[1]
    if tail=='017.12':
        replace(u,re.escape('The procedural steps must not be skipped'),'The extraction procedure cannot advance to a higher place','歩法不可超','The root is between9 and10, so the extraction cannot advance to a tens-place quotient. This corrects the overgeneral procedural reading in row1599 and agrees with017.9.','meaning')
    if tail in linear:
        replace(u,'subordinate coefficient','subordinate linear coefficient','從方 / 帶從方 / 從法 in the displayed quadratic or fourth-degree extraction','Specify the linear role of 從方 consistently; the main wording retains the traditional subordinate term.')
    if tail=='029.8':
        replace(u,'subordinate coefficient','subordinate edge coefficient','減從亷','Here the source names the edge coefficient, not the linear coefficient; keep that distinction explicit.')
    if tail=='001.9':
        replace(u,'the zhui technique','the Linking Method','綴術','Use the same literal method name as in 綴術推星, retaining zhuishu.')
    if tail=='001.1':
        replace(u,'Masters Branch','Masters division','子部','Use the bibliographic division name consistently throughout the recurring headers.')
    if tail in ('006.17','010.17'):
        replace(u,re.escape('Masters (zi) division'),'Masters division (zibu)','子部','Use the established complete compound romanization and English division name.')
    if tail=='023.3':
        replace(u,'Fields and Territories','Fields and Domains','田域','Use the section name already established in the abstract and first half of the section.')
    if tail=='036.3':
        replace(u,'Taxes and Labour Services','Taxes and Corvée','賦役','Use the established section title; the term corvée denotes the stated compulsory service.')
    if tail=='039.8':
        replace(u,'arrayed graded shares','listed graded shares','列衰','Use the established rendering for the separately listed allocation weights.')
    if tail in ('053.1','053.3'):
        replace(u,r'(li|bu)-rate',lambda m:m[1]+' conversion factor','里法; 歩法','Use the common conversion-factor label, preserving360bu/li and5chi/bu here.')
    if tail=='053.8':
        replace(u,'chi-per-li rate','chi-per-li conversion factor','尺里法二千一百六十','Name the local2160chi/li conversion factor consistently.')
    if tail=='053.13':
        replace(u,'a Polder Field','an Enclosed Field','圍田','Use enclosed field consistently for the same field-category name; the later question supplies its hydraulic details.')
    if tail=='046.8':
        replace(u,'determined round-trip','definite round-trip','定一返','Use the established definite terminology for this adjusted journey distance.')
    if tail in ('008.1','008.2','008.5','008.6'):
        replace(u,r'property assets are','property assessment is','物力','Use singular property assessment for the monetary levy base and preserve subject–verb agreement.')
        replace(u,r'property assets','property assessment','物力','Use property assessment consistently for the monetary levy base.')
        replace(u,r'\bassets\b','assessment','力; 力率','Use assessment for the abbreviated monetary base and assessment rate for its levy threshold.')
    if tail in ('045.11','046.4'):
        replace(u,'capacity rate','assessment rate','力率','Use assessment rate for the proportional fiscal weight; the local divisor and tax-capacity base remain explicit.')

events=[
 ['shushu-017.12','refuted, with the refined statement\'s id','The row1599 opening interpretation as a prohibition on skipping procedural steps is superseded by SHU.PLACE.017.12:9^4=6561<7325<10000=10^4, so no higher quotient place is available. The displayed coefficient updates are unchanged.'],
 ['shushu-017.12','computation or formal certificate','SHU.PLACE.017.12:9^4=6561 and10^4=10000 bracket7325. The completed coefficients2916,486,36,1 sum3439; their terminology does not alter this calculation.'],
 ['shushu-001.1','used and rechecked in this run','Reconciled recurring bibliographic headings, section names, the Linking Method, listed graded shares, local unit conversion factors, enclosed-field terminology and the monetary assessment vocabulary against their Chinese occurrences.'],
 ['shushu-029.8','targeted proof check','Whole-edition subordinate-coefficient search distinguished linear 從方 and method contexts from edge 從亷 in029.8. The latter remains an edge coefficient; no blanket linear replacement was used.']
]
assert 9**4<7325<10**4 and sum([2916,486,36,1])==3439
json.dump(dict(decisions=[],edits=edits,events=events),sys.stdout,ensure_ascii=False,indent=2);print()
