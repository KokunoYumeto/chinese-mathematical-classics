"""Reproducible searches for recurring translation issues; matches require review."""
import argparse, json, re
from pathlib import Path
import audit

PATTERNS = {
    'ground': r'on the ground|earth.{0,15}position',
    'unknown': r'not knowing|does not know|do not know|doesn.t know',
    'square': r'(?:area|areas) of|(?:base|altitude|hypotenuse|difference) area',
    'coefficient': r'joining|following term|follower|subtractiv|empty (?:corner|divisor)|plane dividend|level dividend|square dividend|thrice.multiplied|third.multiplication.power extraction|fifth.multiplied',
    'storage': r'lodg\w*|deposit\w*|floating|general rate|rough rate',
    'radius': r'half.diameter|semi.diameter',
    'names': r'august|Supreme Pole|Imperial|\b(?:[Hh]igh|[Pp]ing|[Gg]ao|[Mm]ing|[Hh]uangji|[Tt]aixu|[Tt]ong|[Xx]u|[Zz]huan) (?:base|altitude|hypotenuse|sum|difference|yellow)|huangimperial|huangji|\b(?:Large|large) (?:base|altitude|hypotenuse)|\bSpecial\b|\bexclusive\b',
    'arrays': r'\[illegible\]|\[Note: [□丨○川]+\]|each □|□ stands|□ marks|row of a counting|\b1 □',
    'units': r'\bpaces\b|\bpace\b',
    'compound': r'hypotenuse.difference (?:sum|difference)|sum of the three (?:things|elements|items)|\b(?:minor|major) difference',
    'other': r'the fourth power|\beliminat\w*|Great Extension|great extension',
    'segments': r'\b(?:pieces?|portions?)\b',
    'fraction': r'half.method|half of the circle|side difference|huangpole|huangimperial|Jia (?:leading|tree)',
}

def scan():
    us=audit.load(); out={}
    for name,pat in PATTERNS.items():
        hits=[]
        for u in us:
            for m in re.finditer(pat,u['en']):
                hits.append(dict(unit=u['id'],match=m.group(),start=m.start(),context=u['en'][max(0,m.start()-65):m.end()+85]))
        out[name]=dict(pattern=pat,matches=len(hits),units=len({h['unit'] for h in hits}),hits=hits)
    return dict(date_utc=audit.now(),categories=out)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('categories',nargs='*');p.add_argument('--save');a=p.parse_args()
    data=scan()
    if a.save:
        (audit.ROOT/'review'/a.save).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    if not a.categories:
        for k,v in data['categories'].items():print(k,v['matches'],'matches;',v['units'],'units')
    for k in a.categories:
        v=data['categories'][k];print('\n###',k,v['matches'],'matches;',v['units'],'units')
        for h in v['hits']:print(h['unit'],'|',h['match'],'|',h['context'])
