# -*- coding: utf-8 -*-
"""The equations of gate 20: coefficients from the constant up as the calculation gives them (calc/g20.py: every one is zero at the book's root), and all positive roots.
EQ = [(problem, what x is, coefficients, root of the book, remark)].   Claude Opus 5.6 at effort max, 28 December 2026"""
from fractions import Fraction as F
EQ = [('19.9', 'the hypotenuse', (7105, -238, 1), 35), ('20.8', 'the breadth', (-2052, 92, -1), 38), ('20.9', 'the difference of the sides', (324, 0, -1), 18), ('20.10', 'the breadth', (-1176, 25, 1), 24), ('20.11', 'the sum of the sides', (-6724, 0, 1), 82),
 ('20.12', 'the side of the square and the diameter', (-2268, 0, '1.75'), 36), ('20.13', 'the diameter', (-6156, -104, 7), 38), ('20.14', 'the breadth', (-35280, 1512, -16), 42), ('20.15', 'the length', (-348432, -2288, 109), 68), ('20.16', 'the breadth', (-4704, 28, 1), 56),
 ('20.17', 'the diameter of the field', (10647, -208, 1), 91), ('20.18', 'the diameter of the pool', (-56052, 3960, -47), 18), ('20.19', 'breadth divided by length', (1, '-4.25', 1), '0.25'), ('20.19', 'the length', (-1024, 0, '0.25'), 64), ('20.20', 'length divided by breadth', (-1, '-3.75', 1), 4),
 ('20.21', 'the side of the large square', (-3120, -17, 1), 65), ('20.22', 'the side of the small square', (558236, -1, -1496, 0, 1), 28), ('20.23', 'the breadth', (-4264225, 0, 2256, 0, 1), 35), ('20.24', 'the sum of the sides', (68085, -1032, 3), 89), ('20.25', 'the step from square to square', (-512, 0, 2), 16),
 ('20.26', 'the diameter by the old method', (-15340920, 92344, 6498), 42), ('20.27', 'the diameter', (207936, -48, -2736, 0, 9), 12), ('20.28', 'the upper side', (-765, 18, 12, 3), 5), ('20.29', 'the height', (-181440, 10192, -76, 1), 20), ('20.30', 'the square root of the height', (-28224, 0, 484, 44, 1), 6),
 ('20.31', 'the cube root of the height', (-110592, 0, 0, 3721, 122, 1), 3), ('20.32', 'the diameter of the sphere', (-20387136, 8512, 688, 25), 84), ('20.33', 'the diameter of the sphere', (-1995264, 28320, 3224, 175), 16), ('20.34', 'the side of the cube', (-120366432, 339444, 59826, 5625), 24)]
def tex(c):
    o = ''
    for k, v in enumerate(c):
        v = F(str(v))
        if v == 0: continue
        a = abs(v); t = ('{:,}'.format(int(a)) if a.denominator == 1 else str(float(a))).replace(',', '{,}'); x = '' if k == 0 else 'x' if k == 1 else 'x^{%d}' % k; o += ('-' if v < 0 else '+' if o else '') + (x if a == 1 and k else t + x)
    return o + '=0'
OTHER = {'19.9': '203', '20.8': '54, the length', '20.14': '52.5', '20.17': '117', '20.18': '66.26', '20.19': '4, length divided by breadth', '20.22': '26.68', '20.24': '255', '20.27': '12.66'}
def page(go):
    """the table for the page of measures (tools/measures.py)"""
    o = ['\\GlossHead{The equations with an unknown}\n\\noindent Zhu Shijie sets up an unknown for the first time in ', go('19.9'), ', and then in ', go('20.8'), ' to ', go('20.34'), '. In the table \\(x\\) is his unknown, and the value is the one that he gives. He gives one value each time. Nine of the equations have a second positive one; it stands in the last column. In ', go('20.8'), ' and ', go('20.19'),
         ' it is the same field with length and breadth exchanged; in ', go('20.14'), ' it belongs to another field, 52.5 by 44.8, whose ``length\'\' would be the shorter side. The others do not fit their problems.\\par\\vskip 6pt\n\\begingroup\\small\\EqLine{}{\\itshape\\(x\\) is}{\\itshape Equation}{\\itshape Value}{\\itshape Second value}\\vskip1pt\\Rule\\vskip2pt\n']; last = None
    for q, w, c, r in EQ:
        first = q != last; last = q; o.append('\\EqLine{%s}{%s}{\\(%s\\)}{%s}{%s}\n' % (go(q) if first else '', w, tex(c), r, OTHER.get(q, '') if first else ''))
    return ''.join(o) + '\\endgroup\n'
if __name__ == '__main__':
    import numpy as np, sys; sys.path[:0] = ['calc', 'tools']; import json, re, rods
    U = json.load(open('work/units.json', encoding='utf-8')); T = {}
    for x in U:
        if x['part'] == 'T' and x['gate'] in (19, 20) and x['kind'] == 'm': T.setdefault('%d.%d' % (x['gate'], x['no']), []).extend(re.findall(r'開方(?:數)?(?:式)?\{([^}]*)\}', x['zh']))
    seen = {}
    for q, w, c, r in EQ:
        v = sum(F(str(a)) * F(str(r)) ** i for i, a in enumerate(c)); R = [float(z.real) for z in np.roots([float(F(str(a))) for a in c][::-1]) if abs(z.imag) < 1e-7 and z.real > 1e-9]; k = seen.get(q, 0); seen[q] = k + 1
        print(q, w, tex(c), 'zero' if v == 0 else 'NOT ZERO', 'root', r, '| all positive roots', [round(z, 4) for z in sorted(R)], '| print', T.get(q, [None] * 9)[k] if k < len(T.get(q, [])) else '-')
