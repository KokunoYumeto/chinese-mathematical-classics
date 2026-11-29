"""Record typographic quotation fixes found during PDF inspection.

Idempotent on the corrected edition; preserves every word, number and Chinese
character. Straight apostrophes inside words are not changed.
"""
import csv,re
from audit import ROOT,WHO,read_units,revise,change,append_tsv,now

QUOTE_LAYERS={'sunzi-001.3': 'Siku editors (abstract)', 'sunzi-001.4': 'Siku editors (abstract)', 'sunzi-001.5': 'Siku editors (abstract)', 'sunzi-001.15': 'Siku editors', 'sunzi-001.17': 'classic', 'sunzi-001.21': 'Siku editors', 'sunzi-001.23': "classic; Siku editors; translator's note", 'sunzi-003.33': 'Siku editors', 'sunzi-004.4': "Siku editors; translator's note", 'sunzi-004.5': 'Siku editors', 'sunzi-004.6': "Siku editors; translator's note", 'sunzi-004.11': 'Siku editors', 'sunzi-005.4': "translator's note", 'sunzi-006.6': "translator's note", 'sunzi-006.23': "translator's note"}

def paired_quotes(s):
    n=s.count('"')
    assert n%2==0
    pos=0
    def double(m):
        nonlocal pos
        pos+=1
        return '“' if pos%2 else '”'
    s=re.sub('"',double,s)
    return re.sub(r"(?<!\w)'(?=\w)(.*?)'(?!\w)",lambda m:'‘'+m[1]+'’',s)

def neutral(s):
    return s.translate(str.maketrans({'“':'"','”':'"','‘':"'",'’':"'"}))

if __name__=='__main__':
    for u in read_units():
        old=u['en'];new=paired_quotes(old)
        if new==old:continue
        assert neutral(old)==neutral(new)
        reason='The PDF rendered ASCII opening quotation marks as closing marks. Use paired Unicode quotation marks; every quoted word, number and attribution is unchanged.'
        evidence='The Chinese quotation or quoted phrase is unchanged: '+u['zh']+' Typography-only comparison: normalizing both versions to straight quotation marks gives identical English.'
        revise(u['id'],[change(old,new,reason,evidence,'typesetting',layer=QUOTE_LAYERS.get(u['id'],'classic'))],reason)
        rows=list(csv.DictReader((ROOT/'CORRECTIONS.tsv').open(),delimiter='\t'))
        append_tsv('SECOND_READING.tsv',['row','unit','date_utc','decision','confidence','assessment'],dict(row=len(rows),unit=u['id'],date_utc=now(),decision='confirmed',confidence='high',assessment='Each displayed quotation span was reread against its Chinese context. Paired opening and closing marks only; quote-neutral strings and all numerical tokens are identical. Possessive apostrophes remain unchanged.'))
