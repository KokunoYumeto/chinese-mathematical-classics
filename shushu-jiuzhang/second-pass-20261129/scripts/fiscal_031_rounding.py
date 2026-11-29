"""Compare the 162 manually reviewed answers under explicit rounding orders.

Uses only data already personally read and recorded in reviews.jsonl. This
certificate supplements the individual reviews; it does not review new units.
"""
from pathlib import Path
from fractions import Fraction as F
from math import floor
import json
from fiscal_031 import calculate

ROOT = Path(__file__).resolve().parents[1]

def calculate_rounding():
    certificate = calculate()
    reviews = [json.loads(s) for s in (ROOT/'records/reviews.jsonl').read_text().splitlines()]
    answers = {}
    details = {}
    for r in reviews:
        if 'fiscal_answer' in r:
            d = r['fiscal_answer']
            indices = d.get('grade_indices', list(range(9)))
            for category, values in d['received'].items():
                for index, value in zip(indices, values):
                    answers[d['township'], category, index] = (value, r['id'])
        if 'fiscal_detailed_data' in r:
            d = r['fiscal_detailed_data']
            for category, values in d['received_micro'].items():
                for index, value in zip(d['grade_indices'], values):
                    details[d['township'], category, index] = (value, r['id'])
    assert len(answers) == len(details) == 162
    mismatches = {k: [] for k in ['direct_exact', 'corrected_base_first', 'printed_base_first', 'literal_detailed']}
    rows = []
    for (town, category, index), (received, unit) in answers.items():
        w = certificate['townships'][town]['scenarios']['total_consistent']['working']
        divisor = 1000 if category == 'rice' else 10000
        detail, detail_unit = details[town, category, index]
        values = {
            'direct_exact': w['rounded_shao_or_fen'][category][index],
            'corrected_base_first': floor(F(w['method_grade_micro'][category][index])/divisor+F(1,2)),
            'printed_base_first': floor(F(w['received_base_grade_micro'][category][index])/divisor+F(1,2)),
            'literal_detailed': (floor(F(detail, divisor)+F(1,2)) if isinstance(detail, int) else None),
        }
        row = {'township': town, 'category': category, 'grade_index': index,
               'received_answer': received, 'answer_unit': unit, 'detailed_unit': detail_unit,
               'received_detailed_micro': detail, **values}
        rows.append(row)
        for model, value in values.items():
            if value is not None and value != received:
                mismatches[model].append(row)
    return {'basis': 'All 162 answers and 162 detailed amounts personally recorded in the sequential review.',
            'condition': 'Yi uses the township-total-consistent reconstruction, as explicitly documented in fiscal_031_certificate.json.',
            'rounding': 'Nearest integer, exact half rounded upward; rice to shao and cloth to fen.',
            'unparseable_literal': [r for r in rows if r['literal_detailed'] is None],
            'mismatch_counts': {k: len(v) for k,v in mismatches.items()},
            'mismatches': mismatches, 'rows': rows}

if __name__ == '__main__':
    result = calculate_rounding()
    (ROOT/'records/fiscal_031_rounding_certificate.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'rows'},indent=2))
