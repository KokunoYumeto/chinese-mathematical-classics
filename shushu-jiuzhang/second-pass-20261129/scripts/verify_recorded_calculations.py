"""Replay the recorded arithmetic without endorsing superseded interpretations."""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
from math import gcd, lcm, isqrt, prod, sqrt, floor, ceil
import json, hashlib
from review import dayan, dayan_trace, atan_bounds, lens_area_bounds

root = Path(__file__).resolve().parents[1]
source = root / 'records/calculations.jsonl'
groups = [json.loads(x) for x in source.read_text().splitlines()]
env = {'__builtins__': {}, 'Fraction': Fraction, 'gcd': gcd, 'lcm': lcm,
       'isqrt': isqrt, 'prod': prod, 'sqrt': sqrt, 'floor': floor, 'ceil': ceil,
       'abs': abs, 'sum': sum, 'range': range, 'int': int, 'len': len,
       'min': min, 'max': max, 'sorted': sorted, 'tuple': tuple, 'list': list,
       'all': all, 'any': any, 'pow': pow, 'dayan': dayan,
       'dayan_trace': dayan_trace, 'atan_bounds': atan_bounds,
       'lens_area_bounds': lens_area_bounds}
failures = []; total = 0
for group in groups:
    for check in group['checks']:
        total += 1
        try:
            actual = str(eval(check['expression'], env, env))
        except Exception as e:
            actual = type(e).__name__ + ': ' + str(e)
        if actual != str(check['result']):
            failures.append({'unit': group['id'], 'expression': check['expression'],
                             'expected': check['result'], 'actual': actual})
record = {'date_utc': datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z'),
          'input_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
          'unit_groups': len(groups), 'expressions': total, 'passed': total-len(failures),
          'failures': failures, 'status': 'PASS' if not failures else 'FAIL',
          'scope': 'Exact reproduction of each recorded arithmetic result under its stated inputs. Later amendments and refutations remain controlling for interpretation.'}
(root / 'records/CALCULATION_REPLAY.json').write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(record, ensure_ascii=False))
raise SystemExit(bool(failures))
