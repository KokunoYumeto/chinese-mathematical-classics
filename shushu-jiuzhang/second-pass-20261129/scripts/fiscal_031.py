"""Exact certificates from the acreage and quotas personally read in 031.7–13.

This performs arithmetic on the reviewer's recorded data; it does not read or
translate unreviewed units. The Yi reconstruction is explicitly conditional.
Usage: python scripts/fiscal_031.py [Jia|Yi|Bing|Ding|Wu|Ji]
"""
from pathlib import Path
from fractions import Fraction as F
from math import floor
import json, sys

ROOT = Path(__file__).resolve().parents[1]

def calculate():
    reviews = [json.loads(s) for s in (ROOT/'records/reviews.jsonl').read_text().splitlines()]
    data = [r['fiscal_data'] for r in reviews if 'fiscal_data' in r]
    quotas = next(r['fiscal_quotas'] for r in reviews if 'fiscal_quotas' in r)
    assert len(data) == 6
    result = {'basis': 'Manually read data in reviews.jsonl, shushu-031.7 through 031.13',
              'conditional_Yi': 'The other eight grade entries and stated township total are retained; the damaged entry is inferred as19066mu6bu.',
              'units': {'rice': 'shao', 'hemai': 'length li', 'summer': 'length li'},
              'townships': {}}
    weights = {'working': list(map(F, range(10, 1, -1))),
               'question': [10*F(9, 10)**k for k in range(9)]}
    source_base = {}
    for r in reviews:
        for name, values in r.get('fiscal_onepart_data', {}).items():
            if isinstance(values, dict) and 'received_micro' in values:
                source_base[name] = values['received_micro']
    for i, d in enumerate(data):
        literal = ([F(x, 240) for x in d['square_bu']] if 'square_bu' in d
                   else [F(x, 2400) for x in d['tenths_square_bu']])
        controlled = literal.copy()
        if 'inferred_entry' in d:
            e = d['inferred_entry']
            controlled[e['index']] = F(e['square_bu'], 240)
        parts = d['reported_total_parts'] + [0]*(4-len(d['reported_total_parts']))
        reported = F(parts[0]) + F(parts[1], 4) + F(parts[2], 240) + F(parts[3], 2400)
        assert sum(controlled) == reported
        cw = quotas['class_weights'][i]
        totals = {name: F(quotas[key]*cw, quotas['denominator'])
                  for name, key in [('rice','rice_shao'),('hemai','hemai_li'),('summer','summer_li')]}
        town = {'literal_areas_mu': list(map(str, literal)),
                'total_consistent_areas_mu': list(map(str, controlled)),
                'reported_total_mu': str(reported),
                'literal_sum_mu': str(sum(literal)),
                'class_weight': cw, 'total_dues': {k: str(v) for k,v in totals.items()},
                'scenarios': {}}
        for label, areas in [('literal', literal), ('total_consistent', controlled)]:
            scenario = {}
            for method, w in weights.items():
                weighted = sum(a*b for a,b in zip(areas,w))
                rates = {k: [t*x/weighted for x in w] for k,t in totals.items()}
                # Each display number is independently rounded half upward.
                rounded = {k: [floor(x/(1 if k=='rice' else 10)+F(1,2)) for x in vs]
                           for k,vs in rates.items()}
                scenario[method] = {'weights': list(map(str,w)), 'weighted_area_mu': str(weighted),
                                    'one_weight_rates': {k: str(v/weighted) for k,v in totals.items()},
                                    'grade_rates': {k: list(map(str,vs)) for k,vs in rates.items()},
                                    'rounded_shao_or_fen': rounded}
                micro_base = {k: floor(v/weighted*1000+F(1,2)) for k,v in totals.items()}
                scenario[method]['one_part_micro_rounded'] = micro_base
                scenario[method]['method_grade_micro'] = {
                    k: [str(b*x) for x in w] for k,b in micro_base.items()}
                scenario[method]['direct_grade_micro_rounded'] = {
                    k: [floor(v*1000+F(1,2)) for v in vs] for k,vs in rates.items()}
                if d['township'] in source_base and method == 'working':
                    scenario[method]['received_one_part_micro'] = source_base[d['township']]
                    scenario[method]['received_base_grade_micro'] = {
                        k: [str(b*x) for x in w] for k,b in source_base[d['township']].items()}
                # Allocation conserves each township's exact quota before rounding.
                assert all(sum(a*r for a,r in zip(areas,vs)) == totals[k] for k,vs in rates.items())
            town['scenarios'][label] = scenario
        result['townships'][d['township']] = town
    for k,key in [('rice','rice_shao'),('hemai','hemai_li'),('summer','summer_li')]:
        assert sum(F(t['total_dues'][k]) for t in result['townships'].values()) == quotas[key]
    return result

if __name__ == '__main__':
    result = calculate()
    (ROOT/'records/fiscal_031_certificate.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    if len(sys.argv)>1:
        t = result['townships'][sys.argv[1]]
        print(json.dumps({'township':sys.argv[1], 'total_dues':t['total_dues'],
                          'working':t['scenarios']['total_consistent']['working'],
                          'question_rounded':t['scenarios']['total_consistent']['question']['rounded_shao_or_fen']},indent=2))
    else:
        print(json.dumps({'townships':list(result['townships']), 'exact_conservation':'PASS'}))
