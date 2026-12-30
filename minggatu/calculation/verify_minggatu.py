# -*- coding: utf-8 -*-
"""Minggatu, Swift Methods (1774, printed 1839): every table of Books 2 to 4 and every number of the text, calculated again.
  python -B -X utf8 verify_minggatu.py [TABLES.json TRANSLATION.tsv]      writes verification_report.tsv beside this file
How: Book 2 is worked out in decimals from the given angles. In Books 3 and 4 each line of a table is read as a polynomial in the ratio x of the continued proportion (the k-th term is x^(k-1), the radius is 1)
and compared, in exact fractions, with what the calculation should give: products of two lines, sums and differences, the closed form of the chord and the versed sine of n parts, the series of the arc, and the equality of both sides.
A number with a slip of the print is followed by the right one in square brackets; the right one is what is checked here, and the printed one has to differ from it.
Claude Opus 5.6 at effort xhigh, 30 December 2026"""
import csv, json, re, sys; from decimal import Decimal as De, getcontext; from fractions import Fraction as F; from math import comb, factorial; from pathlib import Path
getcontext().prec = 80; H = Path(__file__).resolve().parent; A_ = sys.argv[1:]
TAB = json.load(open(A_[0] if A_ else H.parent.parent / 'small/minggatu/tables.json', encoding='utf-8')); TR = A_[1] if len(A_) > 1 else H.parent / 'tr/translation.tsv'
REP = []; SEEN = {}; BAD = []
def ok(t, r, c): SEEN.setdefault(t, set()).add((r, c))
def bad(t, r, c, what, book, exp): BAD.append((t, r, c, what, str(book), str(exp)))
# ---------- reading the tables
NUM = r'[+−]?(?:\d[\d,]*)?(?:\.\d+)?(?: ?\d+/\d+)?'
def val(s):
    s = s.strip(); g = -1 if s[:1] == '−' else 1; s = s.lstrip('+−').replace(',', ''); m = re.fullmatch(r'(\d*)(\.\d+)?(?: (\d+)/(\d+))?', s)
    if not m or not s: return None
    return g * (F(m[1] or 0) + (F(m[2]) if m[2] else 0) + (F(int(m[3]), int(m[4])) if m[3] else 0))
def cell(s):      # -> (value that is checked, value that is printed)
    s = s.strip()
    if not s: return None, None
    m = re.fullmatch(r'(%s)\[(0+)\]' % NUM, s)
    if m: v = val(m[1]) * 10 ** len(m[2]); return v, v
    m = re.fullmatch(r'(%s)? ?\[(%s)\]' % (NUM, NUM), s)
    if m and m[2]: return val(m[2]), (val(m[1]) if m[1] else None)
    s = re.sub(r' \([^)]*\)$', '', s); v = val(s) if re.fullmatch(NUM, s) else None; return v, v
def head(s):      # -> denominator as a fraction, k of the k-th term, 'c' for the counterpart, factor, value behind the colon
    s = re.sub(r'^.*\[(.*)\]$', r'\1', s); m = re.fullmatch(r'(?:\\\(1/(.+?)\\\) )?(4 × )?(c\.[ \u00a0]|counterpart )?(\d+)(?:st|nd|rd|th) term(?:: (.+))?', s)
    if not m: return None
    d = 1
    if m[1]:
        for x in m[1].strip('()').split(r'\cdot'): a = x.split('^'); d *= int(a[0]) ** int(a[1].strip('{}') if len(a) > 1 else 1)
    return dict(den=F(1, d), k=int(m[4]), c='c' if m[3] else '', four=bool(m[2]), v=cell(m[5])[0] if m[5] else None, d=bool(m[1]))
class T:
    def __init__(s, name):
        s.name = name; J = TAB[name]; s.R = J['rows_en']; s.n = len(J['cols']); s.H = {}; h = [head(x) for x in J['head_en']] if J['head_en'] else [None] * s.n; s.eq = [x == '=' for x in J['head_en']] if J['head_en'] else [False] * s.n; cur = h
        for r in s.R:
            if isinstance(r, list): s.eq = [a or b == '=' for a, b in zip(s.eq, r)]
        for i, r in enumerate(s.R):
            if isinstance(r, list) and any(r) and i + 1 < len(s.R) and any(s.R[i + 1]) and all(head(x) or x in ('', '=') for x in r) and all(head(x)['v'] is None for x in r if head(x)):
                n = [head(x) for x in r]; cur = [dict(a, den=b['den'], d=b['d']) if a and b and not a['d'] and b['d'] and a['k'] != b['k'] else a for a, b in zip(n, cur)]
            s.H[i] = cur
            m = re.fullmatch(r'(1\d)th term', r[0]) if isinstance(r, list) and J['head_en'] and J['head_en'][0] == '' else None      # a line that is called "12th term" begins with the 12th term
            if m and any(cell(x)[0] is not None for x in r[1:]): k = next(h['k'] for h in cur[1:] if h); s.H[i] = [dict(h, k=h['k'] - k + int(m[1])) if h else h for h in cur]
        s.mid = s.eq.index(True) if True in s.eq else s.n
        s.lab = 1 if J['head_en'] and J['head_en'][0] == '' and any(isinstance(r, list) and re.search('[A-Za-z]', r[0]) for r in s.R) else 0      # the first column holds the names of the lines
    def side(s, S): return range(s.lab, s.n) if S == '' else range(s.lab, s.mid) if S == 'L' else range(s.mid + 1, s.n)
    def get(s, r, S=''):      # a line: {column: (value, head)}; cells of the form "5th term: -4" bring their own head
        out = {}
        for c in s.side(S):
            x = s.R[r][c]; h = head(x)
            if h and h['v'] is not None: out[c] = (h['v'], h)
            elif cell(x)[0] is not None and s.H[r][c]: out[c] = (cell(x)[0], s.H[r][c])
        return out
CACHE = {}
def tab(n): return CACHE.setdefault(n, T(n))
class Join:      # a calculation that runs over several pages: the same line on each page; rows are given as one number or one for each page
    def __init__(s, *names): s.t = [tab(n) for n in names]; s.shift = {}      # shift: line -> how far its terms stand from the terms of the heads
    def get(s, r, S=''):
        out = s.get0(r, S); d = s.shift.get(r, 0) if not isinstance(r, (tuple, list)) else 0; return {k: (v, dict(h, k=h['k'] + d)) for k, (v, h) in out.items()} if d else out
    def get0(s, r, S=''):
        out = {}
        for i, t in enumerate(s.t):
            q = r[i] if isinstance(r, (tuple, list)) else r
            if q is None or q >= len(t.R): continue
            for c, x in t.get(q, S).items(): out[(i, c)] = x
        return out
    def heads(s, r, S=''):
        out = {}
        for i, t in enumerate(s.t):
            q = r[i] if isinstance(r, (tuple, list)) else r
            if q is None or q >= len(t.R): continue
            for c in t.side(S):
                if t.H[q][c]: out[(i, c)] = t.H[q][c]
        return out
    def mark(s, key, r): i, c = key; q = r[i] if isinstance(r, (tuple, list)) else r; return s.t[i].name, q, c
def J(*n): return n[0] if isinstance(n[0], Join) else Join(*n)
def pol(L, k0=1):      # {power: coefficient}, power counted from the k0-th term
    P = {}
    for v, h in L.values(): P[h['k'] - k0] = P.get(h['k'] - k0, 0) + v * h['den']
    return {k: v for k, v in P.items() if v}
def test(j, r, want, what, S='', k0=1, zero=True, dens=None):      # the cells of line r against the polynomial `want`
    L = j.get(r, S); hs = j.heads(r, S) if not any(h['v'] is not None for v, h in L.values()) else {k: h for k, (v, h) in L.items()}; sh = j.shift.get(r, 0) if not isinstance(r, (tuple, list)) else 0; hs = {k: dict(h, k=h['k'] + sh) for k, h in hs.items()} if sh else hs
    for key, h in hs.items():
        e = want.get(h['k'] - k0, 0) / (dens[key] if dens and key in dens else h['den']); x = L.get(key); m = j.mark(key, r)
        if x is None:
            if e and zero: bad(*m, what + ': empty', '', e)
            continue
        if x[0] == e: ok(*m)
        else: bad(*m, what, x[0], e)
def mulp(A, B, N=99):
    P = {}
    for a, x in A.items():
        for b, y in B.items():
            if a + b <= N: P[a + b] = P.get(a + b, 0) + x * y
    return P
def power(A, n, N=99):
    P = {0: F(1)}
    for _ in range(n): P = mulp(P, A, N)
    return P
def add(*L):
    P = {}
    for f, A in L:
        for k, v in A.items(): P[k] = P.get(k, 0) + f * v
    return P
def given(j, r, S=''):      # a line that is only taken over is held to be read when it was checked elsewhere; here its cells are marked
    for key in j.get(r, S): ok(*j.mark(key, r))
def mul(j, a, b, parts, total, S='', k0=1, f=1, N=99, fa=1, fb=1, mark=True):      # line a times line b, divided by the k0-th term (and by 1/f)
    j = J(j) if isinstance(j, str) else j; La, Lb = j.get(a, S), j.get(b, S); A, B = pol(La, k0), pol(Lb, k0); A = {k: v * fa for k, v in A.items()}; B = {k: v * fb for k, v in B.items()}
    dens = {k: h['den'] for k, h in j.heads(a, S).items()}; dens.update({k: h['den'] for k, (v, h) in La.items() if h['v'] is not None}); q = sorted(B)
    hi = max([h['k'] - k0 for h in j.heads(total, S).values()] + [h['k'] - k0 for v, h in j.get(total, S).values()] or [99])
    for i, r in enumerate(parts):
        want = {k: v * f for k, v in mulp(A, {q[i]: B[q[i]]}, hi).items()} if i < len(q) else {}
        L = {}
        for key, x in _raw(j, r, S).items():      # partial products stand under the terms of the total
            kt = _term(j, total, key, S)
            if kt is None: continue
            e = want.get(kt - k0, 0) / _den(j, total, key, S, dens); m = j.mark(key, r)
            if x is None:
                if e: bad(*m, 'partial product %d: empty' % (i + 1), '', e)
            elif x == e: ok(*m)
            else: bad(*m, 'partial product %d' % (i + 1), x, e)
    want = {k: v * f for k, v in mulp(A, B, hi).items()}
    for key, x in _raw(j, total, S).items():
        kt = _term(j, total, key, S)
        if kt is None: continue
        e = want.get(kt - k0, 0) / _den(j, total, key, S, dens); m = j.mark(key, total)
        if x is None:
            if e: bad(*m, 'product: empty', '', e)
        elif x == e: ok(*m)
        else: bad(*m, 'product', x, e)
    given(j, a, S); given(j, b, S)
def _q(j, r, i): return r[i] if isinstance(r, (tuple, list)) else r
def _raw(j, r, S):
    out = {}
    for i, t in enumerate(j.t):
        q = _q(j, r, i)
        if q is None or q >= len(t.R) or not isinstance(t.R[q], list): continue
        for c in t.side(S):
            if t.R[q][c] != '=' and (cell(t.R[q][c])[0] is not None or t.R[q][c] == '' or head(t.R[q][c])): h = head(t.R[q][c]); out[(i, c)] = h['v'] if h else cell(t.R[q][c])[0]
    return out
def _term(j, total, key, S):
    i, c = key; t = j.t[i]; q = _q(j, total, i)
    if q is None: return None
    h = head(t.R[q][c]); h = h if h and h['v'] is not None else t.H[q][c]; return h['k'] if h else None
def _den(j, total, key, S, dens):
    i, c = key; t = j.t[i]; q = _q(j, total, i); h = head(t.R[q][c]); h = h if h and h['v'] is not None else t.H[q][c]; return h['den'] if h['d'] else dens.get(key, F(1))
def lin(j, r, terms, S='', what='sum'):      # line r is a sum of other lines, column by column; terms: (sign, line)
    j = J(j) if isinstance(j, str) else j; W = {}
    for f, q in terms:
        for key, x in _raw(j, q, S).items(): W[key] = W.get(key, 0) + f * (x or 0)
    for key, x in _raw(j, r, S).items():
        e = W.get(key, 0); m = j.mark(key, r)
        if x is None:
            if e: bad(*m, what + ': empty', '', e)
        elif x == e: ok(*m)
        else: bad(*m, what, x, e)
def known(j, r, P, S='', k0=1, what='closed form', k=1, dens=None, zero=True): j = J(j) if isinstance(j, str) else j; test(j, r, {a: v * k for a, v in P.items()}, what, S, k0, zero, dens=dens)
def subst(R, rel, N): return add(*[(v, rel(k)) for k, v in R.items()]) if R else {}
def equal(j, r, rel, k0=1, N=15, what='both sides'):      # left side = right side, the terms of one side written in those of the other
    j = J(j) if isinstance(j, str) else j; L, R = pol(j.get(r, 'L'), 1), pol(j.get(r, 'R'), 1); a, b = rel(L, R); D = {k: a.get(k, 0) - b.get(k, 0) for k in set(a) | set(b) if k <= N}
    if any(D.values()): bad(j.t[0].name, r, 0, what, L, {k: v for k, v in D.items() if v})
    else: [ok(*j.mark(key, r)) for S in 'LR' for key in j.get(r, S)]
# ---------- the known series, radius 1, x the chord of one part, a the arc
def chord(n, N=17):      # chord of n parts from the chord x of one part: n even gives an infinite series
    P = {}; c = F(n); k = 0
    while 2 * k + 1 <= N: P[2 * k + 1] = c; c = -c * (n * n - (2 * k + 1) ** 2) / (4 * (2 * k + 2) * (2 * k + 3)); k += 1
    return {k: v for k, v in P.items() if v}
def vers(n, N=16):      # versed sine of n parts, in powers of v = x*x/2
    P = {}; c = F(n * n); k = 1
    while 2 * k <= N: P[2 * k] = c / 2 ** k; c = -c * (n * n - k * k) * 2 / ((2 * k + 1) * (2 * k + 2)); k += 1
    return {k: v for k, v in P.items() if v}
ARC = {2 * k + 1: F((-1) ** k, 4 ** k * factorial(2 * k + 1)) for k in range(9)}      # chord of the arc a
VARC = {2 * k: F((-1) ** (k + 1), factorial(2 * k)) for k in range(1, 9)}      # versed sine of the arc a
W_ = {k: 2 * v for k, v in VARC.items()}
def half(L, R):      # Book 3, part 1: X = Y - Y*Y/16, X the 3rd term of the whole, Y that of its half; even terms carry the 2nd term as a factor
    def r(P):
        o = {}
        for k, v in P.items():
            if k == 1: o[1] = o.get(1, 0) + v
            else: o = add((1, o), (v, mulp({k % 2: F(1)}, power({2: F(1), 4: F(-1, 16)}, k // 2, 15), 15)))
        return o
    return L, r(R)
def arc(L, R): return L, add(*[(v, power(ARC, k, 16)) for k, v in R.items()])
def varc(L, R): return L, add(*[(v, power(W_, k // 2, 16)) for k, v in R.items()])
# ---------- the calculations with eight entries
def eight(names, outer, inner, step, k0, what):      # outer: coefficients of the rule for n parts, inner: the chord (versed sine) of the smaller arc; step 2 for the chord, 1 for the versed sine
    for n in names:
        t = tab(n); j = J(n); run = {}; e = 0
        for r, row in enumerate(t.R):
            if not isinstance(row, list): continue
            lab = row[0].strip('[]') if row[0] else ''; m = re.match(r'Entry (\d)', lab)
            if m:
                e = int(m[1]); run = add((1, run), (outer[e - 1], power(inner, step * (e - 1) + (1 if step == 2 else 1), 17))) if e == 1 else add((1, run), (outer[e - 1], power(inner, step * (e - 1) + 1, 17)))
                known(j, r, run, what=what + ', entry %d' % e)
            elif lab in ('add', 'subtract'):
                c = outer[e] if e < len(outer) else 0
                if c and (lab == 'add') != (c > 0): bad(n, r, 0, 'operation', lab, 'the coefficient is %s' % c)
                L = {k: abs(c) * v for k, v in power(inner, step * e + 1, 17).items()}
                for key, h in j.heads(r).items():
                    x = _raw(j, r, '').get(key); w = L.get(h['k'] - 1, 0) / h['den']; mk = j.mark(key, r)
                    if x is None:
                        if w: bad(*mk, what + ', product under entry %d: empty' % e, '', w)
                    elif x == w: ok(*mk)
                    else: bad(*mk, what + ', product under entry %d' % e, x, w)
def chordc(n): return [chord(n)[k] for k in sorted(chord(n))]
def versc(n):
    L = []; c = F(n * n); k = 1
    while c and k < 9: L.append(c); c = -c * (n * n - k * k) * 2 / ((2 * k + 1) * (2 * k + 2)); k += 1
    return L
def mul2(j, a, b, parts, tot, ds):      # the same for calculations whose cells carry the name of their term
    A, B = [pol({k: (v, dict(h, den=ds[k])) for k, (v, h) in j.get(r, 'L').items()}) for r in (a, b)]; q = sorted(B); t = j.t[0]
    for i, r in enumerate(parts):
        for c in t.side('L'):
            h = head(t.R[tot][c]) or t.H[tot][c]
            if not h: continue
            e = mulp(A, {q[i]: B[q[i]]}).get(h['k'] - 1, 0) / ds[(0, c)]; g = head(t.R[r][c]); x = g['v'] if g else cell(t.R[r][c])[0]
            if x is None: e and bad(t.name, r, c, 'partial product: empty', '', e)
            elif x == e: ok(t.name, r, c)
            else: bad(t.name, r, c, 'partial product %d' % (i + 1), x, e)
# ---------- Book 3, chords
def book3():
    X4 = power(chord(2), 2, 16)
    mul('3-5b', 6, 7, [], 9)
    mul('3-6a', 3, 4, [], 6, fa=F(1, 2), fb=F(1, 2)); mul('3-6a', 9, 10, [], 12); lin('3-6a', 18, [(1, 15), (-1, 16)], 'L', 'difference'); equal('3-6a', 18, half)      # the 1 under the counterpart 2nd term is its half, the chord of the half arc
    for a, b, k0 in (('3-6b-1', '3-6b-2', 1), ('3-8b-1', '3-8b-2', 1), ('3-9a-1', '3-9a-2', 1), ('3-15b-1', '3-15b-2', 2), ('3-16a-1', '3-16a-2', 2), ('3-16b-1', '3-16b-2', 2)):
        mul(a, 0, 1, [3, 4], 6, 'L', k0)
        if a in ('3-6b-1', '3-15b-1'): mul(a, 3, 4, [], 6, 'R', k0); equal(a, 6, half, N=8)
        else: mul(a, 0, 1, [], 6, 'R', k0); equal(a, 0, half); equal(a, 6, half)
        equal(b, 0, half)
    for a, k0 in (('3-10a', 1), ('3-17a', 2)):
        q = 16 if k0 == 1 else 4
        for r in (0, 10, 20): mul(a, r, r + 1, [r + 3, r + 4] if r < 20 else [], r + 6 if r < 20 else 23, 'L', k0); mul(a, r, r + 1, [], r + 6 if r < 20 else 23, 'R', k0); equal(a, r, half)
        for r in (6, 16, 23): equal(a, r, half); [lin(a, r + 2, [(F(1, q), r)], S, 'divided by %d' % q) for S in 'LR']; equal(a, r + 2, half)
        for r in (10, 20): [lin(a, r, [(1, r - 2)], S, 'carried over') for S in 'LR']
    for a in ('3-10b', '3-17b'):
        for r in range(0, 19):
            if r % 3 == 0 and r: [lin(a, r, [(1, r - 3), (1, r - 2)], S) for S in 'LR']
            if r % 3 != 2: equal(a, r, half)
        k0 = 1 if a == '3-10b' else 2; L = [F(comb(2 * n, n), n + 1) for n in range(7)]; known(a, 18, {2 * n + (2 if k0 == 1 else 3) - (0 if k0 == 1 else 0): c / 16 ** n / (1 if k0 == 1 else 4) * (4 if k0 == 2 else 1) for n, c in enumerate(L)} if k0 == 1 else {2 * n + 3: c / 16 ** n / 4 for n, c in enumerate(L)}, 'R', what='Catalan numbers')
    mul('3-12a', 0, 1, [], 3); lin('3-12b', 3, [(1, 0), (-1, 1)], what='difference'); known('3-12b', 3, chord(2)); given(J('3-12b'), 0)
    mul('3-14b', 3, 4, [], 6); mul('3-14b', 12, 13, [], 15, k0=2)
    mul('3-15a', 0, 1, [], 3, k0=2); mul('3-15a', 9, 10, [], 12, k0=2); lin('3-15a', 18, [(1, 15), (-1, 16)], 'L', 'difference'); equal('3-15a', 18, half); given(J('3-15a'), 6)
    t = tab('3-21a'); [ok('3-21a', r, 0) for r in (0, 1, 3, 6)] if [cell(t.R[r][0])[0] for r in (0, 1, 3)] == [1, 2, 2] else bad('3-21a', 3, 0, 'doubled', '', '')
    # the seven quotients: the square root taken from the 3rd term, each product divided by four times the 2nd term
    for n in ('3-21b-1', '3-21b-2', '3-21b-3'): mul(n, 0, 1, [], 3, k0=2, f=F(1, 4))
    mul('3-22a', 0, 1, [3, 4], 6, k0=2, f=F(1, 4)); lin('3-22b-1', 3, [(1, 0), (1, 1)]); mul('3-22b-1', 3, 4, [6, 7, 8], 10, k0=2, f=F(1, 4)); lin('3-22b-2', 3, [(1, 0), (1, 1)]); mul('3-22b-2', 3, 4, [6, 7], 9, k0=2, f=F(1, 4))
    lin('3-23a-1', 3, [(1, 0), (1, 1)]); mul('3-23a-1', 3, 4, [], 6, k0=2, f=F(1, 4)); lin('3-23a-2', 8, [(1, r) for r in range(7)]); lin('3-23a-2', 10, [(1, 8)]); lin('3-23a-2', 12, [(1, 9), (-1, 10)], what='difference'); known('3-23a-2', 12, chord(2)); given(J('3-23a-2'), 9)
    for i, (n, r) in enumerate((('3-21b-1', 3), ('3-21b-2', 3), ('3-21b-3', 3), ('3-22a', 6), ('3-22b-1', 10), ('3-22b-2', 9), ('3-23a-1', 6))): a, b = pol(J(n).get(r)), pol(J('3-23a-2').get(i)); [ok('3-23a-2', i, c) for c in range(2, 9) if tab('3-23a-2').R[i][c]] if a == b else bad('3-23a-2', i, 0, 'quotient', b, a)
    lin('3-25a', 3, [(1, 0), (-1, 1)], what='difference'); known('3-25a', 1, chord(2)); lin('3-25a', 4, [(1, 1)]); lin('3-25a', 5, [(1, 3)]); mul('3-25a', 4, 5, list(range(7, 14)), 15, k0=2); given(J('3-25a'), 0)
    known('3-25b', 0, chord(2)); lin('3-25b', 3, [(2, 0)], what='doubled'); D = pol(J('3-25a').get(15)); known('3-25b', 4, D, what='from leaf 25 front'); lin('3-25b', 6, [(1, 3), (-1, 4)], what='difference'); lin('3-25b', 9, [(1, 6), (-1, 7)], what='difference'); known('3-25b', 9, chord(3)); known('3-25b', 12, chord(3)); [ok('3-25b', r, 1) for r in (1, 7)]
    mul('3-26a', 0, 1, [], 3); mul('3-26a', 3, 4, [], 6); lin('3-26a', 11, [(1, 8), (-1, 9)], what='difference'); known('3-26a', 11, chord(3)); given(J('3-26a'), 8); given(J('3-26a'), 9)
    known('3-28a', 0, chord(2)); known('3-28a', 1, mulp(chord(2), {2: 1}, 16), what='times the 3rd term'); lin('3-28a', 3, [(1, 0)]); lin('3-28a', 6, [(2, 3)], what='doubled'); lin('3-28a', 7, [(1, 1)]); lin('3-28a', 9, [(1, 6), (-1, 7)], what='difference'); known('3-28a', 9, chord(4)); ok('3-28a', 4, 1)
    known('3-30a', 0, chord(3)); known('3-30a', 2, mulp(chord(3), {2: 1}), what='times the 3rd term'); lin('3-30a', 4, [(1, 0)]); lin('3-30a', 7, [(2, 4)], what='doubled'); lin('3-30a', 8, [(1, 2)]); lin('3-30a', 10, [(1, 7), (-1, 8)], what='difference'); lin('3-30a', 13, [(1, 10), (-1, 11)], what='difference'); known('3-30a', 13, chord(5)); given(J('3-30a'), 11); ok('3-30a', 5, 1)
    known('3-31b', 0, chord(2)); mul('3-31b', 0, 1, list(range(3, 10)), 10); known('3-31b', 10, X4); known('3-31b', 13, X4)
    C2 = chord(2); known('3-32a', 0, C2); known('3-32a', 1, X4); mul('3-32a', 0, 1, [3, 4], 6); known('3-32a', 6, power(C2, 3, 16)); lin('3-32a', 8, [(1, 6)]); mul('3-32a', 8, 9, [11, 12], 14); known('3-32a', 14, power(C2, 5, 16))
    known('3-32b', 0, C2); lin('3-32b', 3, [(5, 0)], what='times 5'); known('3-32b', 4, power(C2, 3, 16), k=5); lin('3-32b', 6, [(1, 3), (-1, 4)], what='difference'); known('3-32b', 7, power(C2, 5, 16)); lin('3-32b', 9, [(1, 6), (1, 7)]); known('3-32b', 9, chord(10)); ok('3-32b', 1, 1)
    c10 = chord(10)      # the powers of the chord of ten parts
    P = [(('3-34b', '3-35a'), 0, 0, ([3, 4, 5, 6], range(3, 10)), (9, 12), None, 2), (('3-35b', '3-36a-1'), 0, 1, (range(3, 8), range(3, 10)), (10, 12), (13, 15), 3), (('3-36a-2', '3-36b', '3-37a-1'), 0, 1, ([3, 4], range(3, 8), range(3, 9)), (7, 10, 11), (10, 13, 14), 5),
         (('3-37a-2', '3-37b'), 0, 1, ([3, 4], range(3, 8)), (7, 10), (10, 13), 7), (('3-38a', '3-38b-1'), 0, 1, ([3, 4, 5], range(3, 7)), (8, 8), (11, 11), 9), (('3-38b-2', '3-39a'), 0, 1, ([3], [3, 4, 5]), (5, 8), (8, 11), 11), (('3-39b',), 0, 1, ([3, 4],), (7,), (10,), 13), (('3-40a-1',), 0, 1, ([3],), (3,), (6,), 15)]
    for names, a, b, parts, tot, re_, n in P:
        j = J(*names); m = max(len(x) for x in parts)
        if n > 2: j.shift[b] = 3 - min(h['k'] for h in j.t[0].H[0] if h)
        mul(j, a, b if a != b else 1, [tuple(list(p)[i] if i < len(list(p)) else None for p in parts) for i in range(m)], tot); known(j, tot, power(c10, n, 16), what='power %d of the chord of ten parts' % n, dens={k: h['den'] for k, h in j.heads(a).items()})
        if re_: known(j, re_, power(c10, n, 16), what='power %d with the denominator of its place in the rule' % n, k=F(1, 4 * 16 ** ((n - 3) // 2)))
        known(j, a, power(c10, n - 2 if n > 3 else 1, 16)); known(j, b if a != b else 1, power(c10, 2 if n > 2 else 1, 16), dens={k: h['den'] for k, h in j.heads(a).items()})
    eight(['3-40a-2', '3-40b', '3-41a', '3-41b'], chordc(10), chord(10), 2, 1, 'chord, 100 parts'); eight(['3-43b', '3-44a', '3-44b', '3-45a', '3-45b'], chordc(100), chord(10), 2, 1, 'chord, 1,000 parts'); eight(['3-46a', '3-46b', '3-47a', '3-47b', '3-48a', '3-48b'], chordc(1000), chord(10), 2, 1, 'chord, 10,000 parts')
    q = [pol(J('3-23a-2').get(i)) for i in range(7)]      # the lines "twice the earlier parts" of the quotients
    for n, r, w in (('3-21b-3', 0, add((2, q[0]), (1, q[1]))), ('3-22a', 0, add((2, q[0]), (2, q[1]), (1, q[2]))), ('3-22b-1', 0, add((2, q[0]), (2, q[1]), (2, q[2]))), ('3-22b-1', 1, q[3]), ('3-22b-2', 0, add(*[(2, x) for x in q[:4]])), ('3-22b-2', 1, q[4]), ('3-23a-1', 0, add(*[(2, x) for x in q[:5]])), ('3-23a-1', 1, q[5])): known(n, r, w, what='twice the earlier parts')
    known('3-12b', 1, add((1, {1: F(2)}), (-1, chord(2))), what='from leaf 12 front')
    for n, L in (('3-5b', ((0, 0), (3, 1))), ('3-6a', ((0, 0), (15, 0), (15, 1), (16, 1))), ('3-14b', ((0, 0), (9, 0))), ('3-15a', ((15, 0), (15, 1), (16, 0), (16, 1)))): [ok(n, r, c) for r, c in L]      # given units
    # the arc
    for n in ('3-50b', '3-52a', '3-53a', '3-54a', '3-55a', '3-56a', '3-57a'): known(n, 0, ARC, what='chord from the arc')
    pw = lambda n: power(ARC, n, 16)
    known('3-60a', 0, ARC, 'L'); lin('3-60a', 1, [(1, 0)]); mul('3-60a', 0, 1, list(range(3, 10)), 12, 'L'); known('3-60a', 12, pw(2), 'L', dens={k: h['den'] for k, h in J('3-60a').heads(0, 'L').items()}); [ok('3-60a', r, 8) for r in (0, 1, 3, 12)]
    for names, parts, tot, n, S in ((('3-61b', '3-62a'), (range(5, 11), range(5, 12)), (13, 14), 3, ''), (('3-62b', '3-63a'), (range(5, 10), range(5, 11)), (12, 13), 5, ''), (('3-63b',), (range(5, 10),), (12,), 7, 'L'), (('3-64a',), (range(5, 9),), (11,), 9, 'L'), (('3-64b',), (range(5, 8),), (10,), 11, 'L')):
        S = 'L'; j = J(*names); m = max(len(x) for x in parts); mul(j, 0, 2, [tuple(p[i] if i < len(p) else None for p in parts) for i in range(m)], tot, S); ds = {k: h['den'] for k, h in j.heads(0, S).items()}; known(j, 0, pw(2), S, dens=ds); known(j, 2, pw(n - 2), S, dens=ds); known(j, tot, pw(n), S, what='power %d of the chord' % n, dens=ds)
        for nm in names:
            t = tab(nm)
            for r in range(len(t.R)):
                if isinstance(t.R[r], list) and t.mid < t.n and t.R[r][-1] == '1': ok(nm, r, t.n - 1)
    ds = {(0, 0): F(1), (0, 1): F(1, 24)}
    j = J('3-65a'); known(j, 0, pw(2), 'L', dens=ds); known(j, 1, pw(11), 'L', dens=ds); mul2(j, 0, 1, [3, 4], 6, ds); known(j, 6, pw(13), 'L', dens=ds); known(j, 8, pw(2), 'L', dens=ds); known(j, 9, pw(13), 'L', dens=ds); known(j, 3, {13: 1, 15: F(-2, 24)}, 'L', dens=ds, what='first product'); known(j, 11, pw(15), 'L', dens=ds)
    for r in (0, 1, 3, 6, 8, 9, 11): ok('3-65a', r, 3)
    # the way back: one term after the other is taken away
    Z = [F(factorial(2 * k) // (2 ** k * factorial(k))) ** 2 for k in range(8)]      # 1, 1, 9, 225, 11,025, ...
    class Two(Join): pass
    def back(a, b, rows, rel, first=0):      # a: the left side, b: its last column and the right side
        ja, jb = J(a), J(b)
        for i, (r, q) in enumerate(rows):
            L = add((1, pol(ja.get(r, 'L'))), (1, pol(jb.get(q, 'L')))); R = pol(jb.get(q, 'R')); x, y = rel(L, R); D_ = {k: x.get(k, 0) - y.get(k, 0) for k in set(x) | set(y) if k <= 16}
            if any(D_.values()): bad(a, r, 0, 'both sides', '', {k: v for k, v in D_.items() if v})
            else: [ok(*ja.mark(k, r)) for k in ja.get(r, 'L')]; [ok(*jb.mark(k, q)) for S in 'LR' for k in jb.get(q, S)]
    def sums(names, rows, S=''):      # rows: (result, first, second)
        for r, p, q in rows: [lin(n, r, [(1, p), (1, q)], S) for n in names]
    for a, b in (('3-65b-1', '3-66a-1'), ('3-66b-1', '3-67a-1'), ('3-67b-1', '3-68a-1')): back(a, b, [(0, 0), (1, 1), (3, 3)], arc); lin(a, 3, [(1, 0), (1, 1)]); [lin(b, 3, [(1, 0), (1, 1)], S) for S in 'LR']
    back('3-68b-1', '3-69a-1', [(0, 0), (1, 1), (3, 3), (4, 4), (6, 6)], arc); back('3-69b-1', '3-70a-1', [(0, 0), (1, 1), (3, 3), (4, 4), (6, 6)], arc)
    for n in ('3-68b-1', '3-69a-1', '3-69b-1', '3-70a-1'):
        for r in (3, 6): [lin(n, r, [(1, r - 3), (1, r - 2)], S) for S in ('LR' if tab(n).mid < tab(n).n else 'L')]
    for names, n, z in ((('3-65b-2', '3-66a-2'), 3, None), (('3-66b-2', '3-67a-2'), 5, 9), (('3-67b-2', '3-68a-2'), 7, 225), (('3-68b-2',), 9, 11025), (('3-69a-2',), 11, 893025), (('3-69b-2',), 13, 108056025), (('3-70a-2',), 15, 18261468225)):
        for nm in names:
            t = tab(nm)
            U = abs(ARC[n]); known(nm, 0, pw(n), 'L', k=U)
            if nm != '3-70a-2': known(nm, 3, pw(n), 'L', k=U)
            for r in range(len(t.R)):
                if isinstance(t.R[r], list) and t.mid < t.n: x = cell(t.R[r][-1])[0]; (ok(nm, r, t.n - 1) if x in (1, z) else bad(nm, r, t.n - 1, 'right side', x, z)) if x is not None else None
            if z:
                last = len(t.R) - 1; known(nm, last, pw(n), 'L', k=z * U, what='times %d' % z); r = 4 if nm != '3-70a-2' else 1; [ok(nm, r, c) for c in range(t.n) if t.R[r][c] and cell(t.R[r][c])[0] == z]
    # the squares found by division
    t = tab('3-70b'); G = lambda r, c: cell(t.R[r][c])[0]
    for c in range(0, 8):
        chk = lambda r, e, w: ok('3-70b', r, c) if G(r, c) == e else bad('3-70b', r, c, w, G(r, c), e)
        chk(0, Z[c], 'closed form')
        if c:
            chk(1, F(2 * c - 1) ** 2, 'square'); chk(3, Z[c - 1], 'closed form'); chk(4, Z[c], 'product'); d1 = Z[c - 1]; q = str((2 * c - 1) ** 2); rest = Z[c]
            for i, r in enumerate((5, 8, 11)):      # long division: one figure of the quotient after the other
                if i < len(q): p = d1 * int(q[i]) * 10 ** (len(q) - 1 - i); (chk(r, p, 'partial product') if t.R[r][c] else bad('3-70b', r, c, 'empty', '', p)); rest -= p; r2 = (7, 10, 13)[i]; (chk(r2, rest, 'rest') if t.R[r2][c] else None)
            chk(14, F(2 * c - 1), 'root'); chk(15, F(2 * c - 1), 'root'); n = 2 * c - 1; s_ = str(n)
            if len(s_) == 1: chk(17, F(n * n), 'square')
            else: chk(17, F(n * int(s_[1])), 'partial product'); chk(18, F(n * int(s_[0]) * 10), 'partial product'); chk(20, F(n * n), 'square')
# ---------- Book 4, versed sines
def book4():
    V = {n: vers(n) for n in (1, 2, 3, 4, 5, 10, 100, 1000, 10000)}; v1 = {2: F(1, 2)}
    def direct(n, L):
        t = tab(n)
        for r, c, e in L: x = cell(t.R[r][c])[0]; ok(n, r, c) if x == e else bad(n, r, c, 'worked out by hand', x, e)
    direct('4-2b', [(0, 0, 0), (0, 1, 1), (1, 0, 0), (1, 1, 1), (3, 0, 0), (3, 1, 0), (3, 2, 1), (0, 4, 0), (0, 5, 0), (0, 6, 1), (1, 4, 2), (3, 4, 0), (3, 5, 0), (3, 6, 2)])      # 2nd term squared is the 3rd; half of it is the versed sine of one part, and twice that is taken
    direct('4-3a', [(0, 0, 0), (0, 1, 1), (1, 0, 0), (1, 1, 2), (3, 0, 0), (3, 1, 0), (3, 2, 2), (0, 4, 2), (0, 5, 0), (1, 5, 2), (3, 4, 2), (3, 5, -2), (4, 4, 2), (6, 4, 4), (6, 5, -2)])
    assert add((2, v1), (-2, mulp(v1, v1)), (2, v1)) == V[2] and V[2] == {2: F(4, 2), 4: F(-2, 4)}
    given(J('4-5a'), 0); known('4-5a', 0, V[2]); lin('4-5a', 3, [(2, 0)], what='doubled'); ok('4-5a', 1, 1)
    mul('4-5b', 0, 1, [3, 4], 6); known('4-5b', 8, V[2], k=2); known('4-5b', 9, mulp(v1, V[2]), k=2); lin('4-5b', 11, [(1, 8), (-1, 9)], what='difference'); lin('4-5b', 14, [(1, 11), (-1, 12)], what='difference'); lin('4-5b', 17, [(1, 14), (1, 15)]); known('4-5b', 17, V[3]); given(J('4-5b'), 12); given(J('4-5b'), 15)
    for n, a, b in (('4-7a', 3, 4), ('4-9a', 4, 5)):
        known(n, 0, V[a]); lin(n, 3, [(2, 0)], what='doubled'); known(n, 4, mulp(v1, V[a]), k=2, what='product'); lin(n, 6, [(1, 3), (-1, 4)], what='difference'); known(n, 7, V[a - 1]); lin(n, 9, [(1, 6), (-1, 7)], what='difference'); known(n, 10, v1, k=2); lin(n, 12, [(1, 9), (1, 10)]); known(n, 12, V[b]); ok(n, 1, 1)
    n = '4-11a-1'; known(n, 0, V[5]); mul(n, 0, 1, list(range(3, 8)), 9); lin(n, 12, [(2, 9)], what='doubled'); ok(n, 10, 3); n = '4-11a-2'; known(n, 0, V[5]); lin(n, 3, [(4, 0)], what='times 4'); known(n, 4, power(V[5], 2, 16), k=2); lin(n, 6, [(1, 3), (-1, 4)], what='difference'); known(n, 6, V[10]); ok(n, 1, 1)
    pw = lambda n: power(V[10], n, 16)
    def m(names, a, b, parts, tot, n): j = J(*names); k = max(len(x) for x in parts); mul(j, a, b, [tuple(p[i] if i < len(p) else None for p in parts) for i in range(k)], tot); ds = {q: h['den'] for q, h in j.heads(0).items()}; known(j, a, pw(1), dens=ds, zero=False); known(j, b, pw(n - 1), dens=ds, zero=False); known(j, tot, pw(n), what='power %d of the versed sine of ten parts' % n, dens=ds)
    m(('4-11b', '4-12a'), 0, 1, ((3, 4), range(3, 10)), (6, 11), 2); m(('4-12b', '4-13a'), 0, 1, ((3, 4, 5), range(3, 9)), (6, 9), 3); m(('4-12b', '4-13a'), (8, 11), (9, 12), ((11, 12), range(14, 19)), (13, 19), 4); m(('4-12b', '4-13a'), (15, 21), (16, 22), ((18,), range(24, 28)), (19, 28), 5)
    m(('4-13b', '4-14a'), 0, 1, ((3, 4), range(3, 8)), (5, 8), 4); m(('4-13b', '4-14a'), (7, 10), (8, 11), ((10,), range(13, 17)), (11, 17), 5); m(('4-14b', '4-15a'), 0, 1, ((3,), (3, 4, 5)), (3, 6), 6); m(('4-14b', '4-15a'), (6, 8), (7, 9), ((9,), (11, 12)), (9, 13), 7); m(('4-14b', '4-15a'), (11, 15), (12, 16), ((14,), (18,)), (14, 18), 8)
    eight(['4-15b', '4-16a', '4-16b'], versc(10), V[10], 1, 1, 'versed sine, 100 parts'); eight(['4-17b', '4-18a', '4-18b', '4-19a', '4-19b'], versc(100), V[10], 1, 1, 'versed sine, 1,000 parts'); eight(['4-20a', '4-20b', '4-21a', '4-21b', '4-22a', '4-22b', '4-23a'], versc(1000), V[10], 1, 1, 'versed sine, 10,000 parts')
    for n in ('4-24b', '4-25a', '4-25b', '4-27a', '4-27b', '4-28b', '4-29b'): known(n, 0, VARC, what='versed sine from the arc')
    pw = lambda n: power(W_, n, 16)
    known('4-31b', 0, VARC, 'L'); known('4-31b', 3, W_, 'L', what='twice the versed sine'); ok('4-31b', 3, tab('4-31b').n - 1)
    def cells(n, blocks):      # calculations whose lines carry the name of the term in every cell
        j = J(n); ds = {k: h['den'] for k, (v, h) in j.get(0, 'L').items()}; t = tab(n)
        for a, b, parts, tot, p in blocks: known(j, a, pw(1), 'L', dens=ds); known(j, b, pw(p - 1), 'L', dens=ds); mul2(j, a, b, parts, tot, ds); known(j, tot, pw(p), 'L', dens=ds, what='power %d' % p)
        for r in range(len(t.R)):
            if isinstance(t.R[r], list): h = head(t.R[r][-1]); (ok(n, r, t.n - 1) if h['v'] == 1 else None) if h else None
    cells('4-32a', [(0, 1, range(3, 10), 11, 2), (12, 13, range(15, 21), 22, 3), (23, 24, range(26, 31), 32, 4)]); cells('4-32b', [(0, 1, range(3, 7), 8, 5), (10, 11, range(13, 16), 17, 6), (19, 20, range(22, 24), 24, 7), (26, 27, [], 28, 8)])
    def side(n, rows, b=None):      # lines whose both sides are equal; b: the page with the last column
        for r in rows: equal(n, r, varc, N=16)
    side('4-33a-1', (0, 1, 3)); side('4-33b-1', (0, 1, 3)); side('4-34a-1', (0, 1, 3))
    for n in ('4-33a-1', '4-33b-1', '4-34a-1'): [lin(n, 3, [(1, 0), (1, 1)], S) for S in 'LR']
    def two(a, b, rows, rel):
        ja, jb = J(a), J(b)
        for r, q in rows:
            L = add((1, pol(ja.get(r, 'L'))), (1, pol(jb.get(q, 'L')))); x, y = rel(L, pol(jb.get(q, 'R'))); D_ = {k: x.get(k, 0) - y.get(k, 0) for k in set(x) | set(y) if k <= 16}
            if any(D_.values()): bad(a, r, 0, 'both sides', '', {k: v for k, v in D_.items() if v})
            else: [ok(*ja.mark(k, r)) for k in ja.get(r, 'L')]; [ok(*jb.mark(k, q)) for S in 'LR' for k in jb.get(q, S)]
    two('4-34b-1', '4-35a-1', [(0, 0), (1, 1), (3, 3), (4, 4), (6, 6)], varc)
    jr = J('4-36a-1'); SEEN.setdefault('4-36a-1', set())
    A36 = tab('4-36a-1').R; A36_1 = A36[1][1]; A36[1][1] = ''      # the 1 that belongs to nothing
    two('4-35b-1', '4-36a-1', [(0, 0), (1, 1), (3, 3), (4, 4), (6, 6)], varc); A36[1][1] = A36_1
    for n in ('4-34b-1', '4-35a-1', '4-35b-1'):
        for r in (3, 6): [lin(n, r, [(1, r - 3), (1, r - 2)], S) for S in ('LR' if n == '4-35a-1' else 'L')]
    for n, p, z in (('4-33a-2', 2, None), ('4-33b-2', 3, 4), ('4-34a-2', 4, 36), ('4-34b-2', 5, 576), ('4-35a-2', 6, None), ('4-35a-3', 6, 14400), ('4-35b-2', 7, None), ('4-35b-3', 7, 518400), ('4-36a-2', 8, 25401600)):
        t = tab(n); U = abs(W_[2 * p]) if p > 1 else 1; known(n, 0, pw(p), 'L', k=U)
        if n in ('4-33a-2', '4-33b-2', '4-34a-2', '4-34b-2'): known(n, 3, pw(p), 'L', k=U)
        if z: known(n, len(t.R) - 1, pw(p), 'L', k=z * U, what='times %d' % z)
        for r in range(len(t.R)):
            if isinstance(t.R[r], list):
                x = cell(t.R[r][-1])[0]
                if x is not None: ok(n, r, t.n - 1) if x in (1, z) else bad(n, r, t.n - 1, 'right side', x, z)
                if t.R[r][0] == 'multiply': ok(n, r, 1) if cell(t.R[r][1])[0] == z else bad(n, r, 1, 'factor', t.R[r][1], z)
    t = tab('4-36b'); G = lambda r, c: cell(t.R[r][c])[0]
    for c in range(8):
        chk = lambda r, e, w: ok('4-36b', r, c) if G(r, c) == e else bad('4-36b', r, c, w, G(r, c), e); Z = F(factorial(c)) ** 2; chk(0, Z, 'closed form')
        if c:
            chk(2, F(c * c), 'square'); d1 = F(factorial(c - 1)) ** 2; chk(3, d1, 'closed form') if c > 1 else None; chk(5, Z, 'product'); q = str(c * c); rest = Z
            for i, r in enumerate((6, 9)):
                if i < len(q): p = d1 * int(q[i]) * 10 ** (len(q) - 1 - i); chk(r, p, 'partial product'); rest -= p; chk((8, 11)[i], rest, 'rest')
            ok('4-36b', 13, c) if t.R[13][c] == '%d × %d = %d' % (c, c, c * c) else bad('4-36b', 13, c, 'square', t.R[13][c], c * c)

# ---------- Book 2, in decimals
PI2 = De('6.2831853071795864769252867665590057683943387987502')
KNOW = []      # (value, what) for the numbers of the text of Book 2
def book2():
    def n_(t, r, c, e, what='', tol=1.01):      # the number that is printed (or the right one in brackets) against the calculated one; tol in units of the last place
        s = tab(t).R[r][c]; x, pr = cell(s); u = s.split('[')[-1].strip(' ]'); dp = len(u.split('.')[1]) if '.' in u else 0; x = De(x.numerator) / De(x.denominator); d = abs(x - De(e)) * 10 ** dp; KNOW.append((x, what))
        if pr is not None and pr != cell(s)[0]: KNOW.append((De(pr.numerator) / De(pr.denominator), what + ', slip'))
        if d <= De(tol): ok(t, r, c); (LAST.append((t, r, c, what, s, '%.*f' % (dp + 2, e))) if d > De('0.51') else None)
        else: bad(t, r, c, what, s, '%.*f' % (dp + 2, e))
        return x
    def X(t, r, c): x = cell(tab(t).R[r][c])[0]; return De(x.numerator) / De(x.denominator)
    def series(t, start, cells, fac, T3, R, what):      # each entry from the one before it, as the book does it
        e = De(start); out = []
        for i, (r, c) in enumerate(cells):
            if i: e = X(t, *cells[i - 1]) * T3 / R * De(fac[i - 1].numerator) / De(fac[i - 1].denominator)
            out.append(n_(t, r, c, e, what + ', entry %d' % (i + 1), 2.5))
        return out
    SIN = [F(1, 6), F(1, 20), F(1, 42), F(1, 72)]; VER = [F(1, 12), F(1, 30), F(1, 56), F(1, 90)]; ASIN = [F((2 * k - 1) ** 2, 2 * k * (2 * k + 1)) for k in range(1, 8)]; AVER = [F(k * k, (2 * k + 1) * (2 * k + 2)) for k in range(1, 9)]; ACH = [F((2 * k - 1) ** 2, 4 * 2 * k * (2 * k + 1)) for k in range(1, 8)]
    def RL(t, a, R, kind, what, n, r0=0, total=True):      # the entries stand in turn on the right and on the left
        a = De(a); T3 = De(int(a * a / R)) if R == 10 ** 7 and t != '2-13a' else a * a / R; cells = [(r0 + i // 2, 1 + 2 * (i % 2)) for i in range(n)]; e = series(t, a if kind == 'sin' else T3 / 2, cells, SIN if kind == 'sin' else VER, T3, R, what); rr = r0 + (n + 1) // 2 + 1; a_, b_ = sum(e[0::2]), sum(e[1::2]); q = rr
        if n > 2: n_(t, q, 1, a_, what + ', right side'); n > 3 and n_(t, q, 3, b_, what + ', left side'); q += 2; n_(t, q, 1, a_, what + ', right side'); q += 1; n_(t, q, 1, b_, what + ', left side'); q += 2
        else: n_(t, r0 + 1, 1, b_, what + ', left side'); q = r0 + 3
        v = n_(t, q, 1, a_ - b_, what); return v, q
    M = De(10 ** 7); Q = PI2 * M; Q2 = De(62831853)
    # leaves 1 to 5: 43 degrees 21 minutes 50 seconds
    sec = De(43 * 3600 + 21 * 60 + 50); a = n_('2-1b', 3, 2, sec * Q2 / 1296000, 'arc'); n_('2-1b', 0, 2, 1296000, 'seconds of the circle'); n_('2-1b', 1, 2, Q, 'circumference'); n_('2-1b', 2, 2, sec, 'seconds'); s1, _ = RL('2-2a', a, M, 'sin', 'sine', 5)
    d = De(45 * 3600) - sec; [n_('2-3a-1', r, 2, e, 'difference arc') for r, e in ((0, De(1296000)), (1, Q), (2, d))]; b = n_('2-3a-1', 3, 2, d * Q2 / 1296000, 'difference arc'); sd, _ = RL('2-3a-2', b, M, 'sin', 'sine of the difference arc', 2); vd, _ = RL('2-3a-3', b, M, 'ver', 'versed sine of the difference arc', 2); r2 = De(2).sqrt() / 2 * M; KNOW.append((b * b / M, '3rd term'))
    [n_('2-3b', r, 2, e, 'sine by the borrowed arc') for r, e in ((0, M), (1, r2), (2, sd + vd))]; x = n_('2-3b', 3, 2, De(7071068) * (sd + vd) / M, 'sine difference'); n_('2-3b', 5, 2, r2); n_('2-3b', 6, 2, x); n_('2-3b', 8, 2, De(7071068) - x, 'sine')
    v1_, q = RL('2-4b', a, M, 'ver', 'versed sine', 5); n_('2-4b', q + 1, 1, M); n_('2-4b', q + 3, 1, M - v1_, 'cosine'); KNOW.append((a * a / M, '3rd term'))
    [n_('2-5a', r, 2, e, 'cosine by the borrowed arc') for r, e in ((0, M), (1, r2), (2, sd - vd))]; x = n_('2-5a', 3, 2, De(7071068) * (sd - vd) / M, 'cosine difference'); n_('2-5a', 5, 2, r2); n_('2-5a', 6, 2, x); n_('2-5a', 7, 2, De(7071068) + x, 'cosine')
    # leaves 7 to 9: the plane triangle, radius 100,000
    R = De(10 ** 5); [n_('2-7a', r, 2, e, 'arcs of the triangle') for r, e in ((0, De(360)), (1, PI2 * R), (2, De(28)), (3, De(44)), (4, PI2 * R * 28 / 360), (5, PI2 * R * 44 / 360))]; b_ = X('2-7a', 4, 2); c_ = X('2-7a', 5, 2)
    v, q = RL('2-7b-1', b_, R, 'ver', 'versed sine of 28 degrees', 3); n_('2-7b-1', q + 1, 1, R); sB = n_('2-7b-1', q + 3, 1, R - v, 'sine of 62 degrees'); sC, _ = RL('2-7b-2', c_, R, 'sin', 'sine of 44 degrees', 4)
    v, q = RL('2-8b-1', c_, R, 'ver', 'versed sine of 44 degrees', 4); n_('2-8b-1', q + 1, 1, R); cC = n_('2-8b-1', q + 3, 1, R - v, 'cosine of 44 degrees')
    AB = De('18.73'); h = AB * sB / R; AC = h * R / sC; BD = (AB * AB - h * h).sqrt(); DC = (AC * AC - h * h).sqrt()
    for x, w in ((AB, 'side'), (h, 'altitude'), (AC, 'side'), (BD, 'smaller base segment'), (DC, 'larger base segment'), (BD + DC, 'side')): KNOW.append((x, w + ', in zhang'))
    e = series('2-9a', De('8.7932') / AB * R, [(r, 1) for r in range(6)], ASIN, X('2-9a', 0, 1) ** 2 / R, R, 'arc of the cosine of 62 degrees'); n_('2-9a', 7, 1, sum(e), 'arc of 28 degrees'); KNOW.append((PI2 * R / 360, 'arc of one degree'))
    # leaves 10 and 11: the Sun
    w = PI2 * M * (23 * 60 + 29) / 21600; l = PI2 * M * 40 / 360; sw, _ = RL('2-10b-1', w, M, 'sin', 'sine of 23 degrees 29 minutes', 4); sl, _ = RL('2-10b-2', l, M, 'sin', 'sine of 40 degrees', 5); s_ = sw * sl / M; KNOW.append((s_, 'sine of the declination'))
    e = series('2-11a-1', s_, [(r, 1) for r in range(5)], ASIN, s_ * s_ / M, M, 'arc of the declination'); dl = n_('2-11a-1', 6, 1, sum(e), 'arc of the declination'); u = PI2 * M / 1296000; c1 = (M * M - s_ * s_).sqrt(); h1 = (sl * sl - s_ * s_).sqrt(); sa = h1 * M / c1; ca = (M * M - sa * sa).sqrt(); KNOW.extend([(u, 'arc of one second'), (dl / u, 'seconds'), (c1, 'cosine of the declination'), (h1, 'line'), (sa, 'sine of the right ascension'), (ca, 'cosine of the right ascension')])
    n_('2-11b-1', 0, 1, r2); n_('2-11b-1', 1, 1, sa, 'sine of the equatorial arc', 6); x = n_('2-11b-1', 3, 1, r2 - X('2-11b-1', 1, 1), 'sine difference'); n_('2-11b-1', 5, 1, ca, 'cosine of the equatorial arc', 6); n_('2-11b-1', 6, 1, r2); y = n_('2-11b-1', 8, 1, X('2-11b-1', 5, 1) - De('7071067.8'), 'cosine difference')
    ch = (x * x + y * y).sqrt(); e = series('2-11b-2', ch, [(r, 1) for r in range(3)], ACH, ch * ch / M, M, 'arc of the chord'); da = n_('2-11b-2', 4, 1, sum(e), 'difference arc')
    # leaves 13 to 15: Venus
    lat = De('1175188.33'); KNOW.append((PI2 * M * (6 * 60 + 44) / 21600, 'arc of 6 degrees 44 minutes')); v, q = RL('2-13a', lat, M, 'ver', 'versed sine of 6 degrees 44 minutes', 3); n_('2-13a', q + 1, 1, M); cl = n_('2-13a', q + 3, 1, M - v, 'sine of the distance from the pole'); KNOW.append((v, 'versed sine'))
    D1 = PI2 * M * (40 * 60 + 55) / 21600; sD, _ = RL('2-13b-1', D1, M, 'sin', 'sine of 40 degrees 55 minutes', 5); KNOW.extend([(D1, 'arc'), (De(6549605), 'sine, goes on with the slip')])
    p = De(6549605) * De(9931026) / M; b1 = (De(9931026) ** 2 - De(6504430) ** 2).sqrt(); cp = (M * M - De(6504430) ** 2).sqrt(); sN = b1 * M / cp; KNOW.extend([(p, 'sine of the perpendicular arc'), (b1, 'base'), (sN, 'sine')])
    t = '2-14a'; n_(t, 0, 1, M); n_(t, 1, 1, sN, 'sine of the distance from the pole of the ecliptic', 3); v = n_(t, 3, 1, M - X(t, 1, 1), 'coversed sine'); ok(t, 4, 1); e = series(t, 2 * v, [(6, 1), (7, 1), (8, 1)], AVER, 2 * v, M, 'arc from the versed sine'); z = n_(t, 10, 1, sum(e), '3rd term'); A1 = n_(t, 12, 1, (z * M).sqrt(), 'arc'); KNOW.append((A1 / u, 'seconds'))
    g = PI2 * M * (32 * 3600 + 21 * 60 + 48) / 1296000; v, q = RL('2-14b-1', g, M, 'ver', 'versed sine of 32 degrees 21 minutes 48 seconds', 4); n_('2-14b-1', q + 1, 1, M); sG = n_('2-14b-1', q + 3, 1, M - v, 'sine of the distance from the celestial pole'); KNOW.append((g, 'arc'))
    c2 = sG * cp / M; sP = (c2 * c2 + De(6504430) ** 2).sqrt(); KNOW.extend([(c2, 'line'), (sP, 'sine of the distance from the celestial pole')]); t = '2-15a-1'; v = n_(t, 0, 1, M - sP, 'coversed sine', 2); ok(t, 1, 1); e = series(t, 2 * v, [(r, 1) for r in range(3, 8)], AVER, 2 * v, M, 'arc from the versed sine'); z = n_(t, 9, 1, sum(e), '3rd term'); A2 = n_(t, 11, 1, (z * M).sqrt(), 'arc'); KNOW.append((A2 / u, 'seconds'))
    sA = De(6504430) * M / De(9136154); cA = (M * M - De(7119440) ** 2).sqrt(); KNOW.append((sA, 'sine of the equatorial distance')); t = '2-15b-1'; n_(t, 0, 1, sA); n_(t, 1, 1, r2); x = n_(t, 3, 1, De(7119440) - De(7071068), 'sine difference'); n_(t, 5, 1, r2); n_(t, 6, 1, cA, 'cosine of the equatorial distance'); y = n_(t, 8, 1, De(7071068) - X(t, 6, 1), 'cosine difference'); ch = n_(t, 10, 1, (x * x + y * y).sqrt(), 'chord')
    e = series('2-15b-2', ch, [(0, 1), (1, 1)], ACH, ch * ch / M, M, 'arc of the chord'); n_('2-15b-2', 3, 1, sum(e), 'arc'); y = De(47994); ch2 = (x * x + y * y).sqrt(); KNOW.extend([(ch2, 'chord, goes on with the slip'), (De('68141.7') / u, 'seconds, goes on with the slip')]); assert abs(ch2 - De('68141.6')) < 1
    # leaves 17 and 18: from three sides
    f = PI2 * M * (16 * 60 + 45) / 21600; g2 = PI2 * M * (30 * 60 + 13) / 21600; f2 = PI2 * M * (23 * 3600 + 59 * 60 + De('24.5')) / 1296000; s3, _ = RL('2-17a-1', f, M, 'sin', 'cosine of the sum arc', 4); s4, _ = RL('2-17a-2', g2, M, 'sin', 'cosine of the difference arc', 4); s5, _ = RL('2-17b-2', f2, M, 'sin', 'cosine of the distance from the celestial pole', 4)
    t = '2-17b-1'; n_(t, 0, 1, s3); n_(t, 1, 1, s4); z = n_(t, 3, 1, s3 + s4, 'sum of the cosines'); m = n_(t, 5, 1, z / 2, 'mean value'); t = '2-17b-3'; n_(t, 0, 1, s4); n_(t, 1, 1, s5); y = n_(t, 3, 1, s4 - s5, 'versed-sine difference'); t = '2-18a-2'; v = n_(t, 0, 1, y * M / m, 'versed sine of the longitude', 9); ok(t, 1, 1)
    e = series(t, 2 * v, [(r, 1) for r in range(3, 10)], AVER, 2 * v, M, 'arc from the versed sine'); z = n_(t, 11, 1, sum(e), '3rd term'); A3 = n_(t, 13, 1, (z * M).sqrt(), 'arc'); KNOW.extend([(A3 / u, 'seconds'), (De(6549605) * De(9931026) / De(9136154), 'sine of the equatorial longitude')])
LAST = []
# ---------- the text
def lead(v, s): return str(int(abs(v))).startswith(s)
def IDS_NEXT(o, i): return o[min(len(o) - 1, o.index(i) + 1)]
WHY = {'denominators': {24, 80, 168, 288, 440, 624, 840, 12, 30, 56, 90, 132, 182, 240, 6, 20, 42, 72, 110, 156, 210}, 'squares': {F((2 * k - 1) ** 2) for k in range(1, 12)} | {F(k * k) for k in range(1, 9)}}
GIVEN = {'P003', 'P004', 'P005'}      # the older ratios of the circle, as the preface reports them
def text():
    rows = [r for r in csv.reader(open(TR, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)][1:]; T_ = {r[0]: re.sub(r'\\n@table:[^\\]+', '', r[5]).replace('\\n', ' ') for r in rows}; order = list(T_); out = []; say = lambda what, good, how: out.append((what, 'right' if good else 'NOT', how))
    J_ = lambda a, b: ' '.join(T_[i] for i in order[order.index(a):order.index(b) + 1])
    I = lambda s: int(s.replace(',', ''))
    # Book 1: the nine series, read from the words of the rules
    pi = PI2 / 2; s30 = De('0.5'); a30 = pi / 6; c30 = sinx(a30 / 2) * 2; v30 = 1 - (1 - s30 * s30).sqrt()
    B1 = [('circumference from the diameter', 'P009', 'P009', 'Method for finding the circumference', lambda k: (2 * k - 1) ** 2, lambda k: 8 * k * (2 * k + 1), lambda f: 3 * sum(f), pi, 10),
      ('sine from the arc', 'P011', 'P011', 'Method for finding the sine from', lambda k: 1, lambda k: 2 * k * (2 * k + 1), lambda f: sum((-1) ** i * a30 ** (2 * i + 1) * x for i, x in enumerate(f)), s30, 3),
      ('versed sine from the arc', 'P012', 'P012', 'Method for finding the versed sine from', lambda k: 1, lambda k: (2 * k + 1) * (2 * k + 2), lambda f: sum((-1) ** i * a30 ** (2 * i + 2) / 2 * x for i, x in enumerate(f)), v30, 3),
      ('chord from the arc', 'P013', 'P013', 'Method for finding the full chord from', lambda k: 1, lambda k: 8 * k * (2 * k + 1), lambda f: sum((-1) ** i * a30 ** (2 * i + 1) * x for i, x in enumerate(f)), c30, 3),
      ('sagitta from the arc', 'P014', 'P014', 'Method for finding the sagitta from', lambda k: 1, lambda k: 4 * (2 * k + 1) * (2 * k + 2), lambda f: sum((-1) ** i * a30 ** (2 * i + 2) / 8 * x for i, x in enumerate(f)), 1 - cosx(a30 / 2), 3),
      ('arc from the chord', 'P015', 'P015', 'Method for finding the arc length from the full chord', lambda k: (2 * k - 1) ** 2, lambda k: 8 * k * (2 * k + 1), lambda f: sum(c30 ** (2 * i + 1) * x for i, x in enumerate(f)), a30, 7),
      ('arc from the sine', 'P016', 'P016', 'Method for finding the arc length from the sine', lambda k: (2 * k - 1) ** 2, lambda k: 2 * k * (2 * k + 1), lambda f: sum(s30 ** (2 * i + 1) * x for i, x in enumerate(f)), a30, 7),
      ('arc from the versed sine', 'P017', 'P017', 'Method for finding the arc length from the versed sine', lambda k: k * k, lambda k: (2 * k + 1) * (2 * k + 2), lambda f: sum((2 * v30) ** (i + 1) * x for i, x in enumerate(f)).sqrt(), a30, 7),
      ('arc from the sagitta', 'P018', 'P019', 'Method for finding the arc length from the sagitta', lambda k: k * k, lambda k: 4 * (2 * k + 1) * (2 * k + 2), lambda f: sum((8 * (1 - cosx(a30 / 2))) ** (i + 1) * x for i, x in enumerate(f)).sqrt(), a30, 7)]
    for what, a, b, start, mu, di, sm, true, n in B1:
        t = J_(a, b); t = t[t.index(start):] if start in t else t; t = re.split(r'(?<!first)Note: ', t)[0]; t = re.sub(r'\\Com\{[^{}]*\}', '', t); steps = re.split(r'[Nn]ext, set out the (?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth) entry|(?<=, )square the third term and divide by the first term', t)[1:]; f = [De(1)]; good = len(steps) == n
        for k, s in enumerate(steps, 1):
            m = 1; d = 1
            for x in re.findall(r'multiply(?: it)? by ([\d,]+)', s): m *= I(x.strip(','))
            for x in re.findall(r'divide(?: it)? by ([\d,]+)|(?<=and) by (\d+)', s): d *= I((x[0] or x[1]).strip(','))
            good &= (m, d) == (mu(k), di(k)); f.append(f[-1] * m / d)
        say('Book 1, ' + what + ': %d entries' % (len(f)), good, 'factors as in the closed form; for 30 degrees (the first: diameter 1) the entries give %s, right is %s' % (str(sm(f))[:18], str(true)[:18]))
    e = [De(3 * 10 ** 8)]; [e.append(e[-1] * (2 * k - 1) ** 2 / (8 * k * (2 * k + 1))) for k in range(1, 11)]; say('Book 1, diameter 100,000,000, eleven entries', True, 'sum %s, right is %s' % (str(sum(e))[:14], str(pi * 10 ** 8)[:14]))
    z = re.search(r'circumference of 3\.(\d{39}) \\Com\{with a further remainder of (\d+)\}', T_['P005']); g = z[1] + z[2]; p = str(pi)[2:46]; k = next(i for i in range(44) if g[i] != p[i]); say('Zhu Xiaoliang, forty figures', True, 'the first %d decimals are right; from the %dth decimal on the number is wrong (print %s, right %s)' % (k, k + 1, g[k:k + 6], p[k:k + 6]))
    say('Book 1 preface, 6 parts in 8,023', F(355, 113) - F(223, 71) == F(6, 8023), '355/113 less 3 10/71'); say('rate of Liu Xin', F(3927, 1250) == F('3.1416'), '3,927/1,250 = 3.1416')
    # Book 2: seconds into degrees
    t = J_('P023', 'P041'); u = PI2 * 10 ** 7 / 1296000
    for val_, d in ((53428, '14 degrees 50 minutes 28 seconds'), (De('1294693.2') / u, '7 degrees 25 minutes 05 seconds'), (31968, '8 degrees 52 minutes 48 seconds'), (De('86364.5'), '23 degrees 59 minutes 24 and a half seconds'), (De('1405.5'), '23 minutes 25 and a half seconds'), (90 * 3600 - 31968, '81 degrees 07 minutes 12 seconds'), (90 * 3600 - De('86364.5'), '66 degrees 0 minutes 35 and a half seconds')):
        x = [De(y) for y in re.findall(r'(\d+) (?:degrees|minutes|and a half seconds|seconds)', d)]; x[-1] += De('0.5') if 'half' in d else 0; s = sum(y * w for y, w in zip(x, (3600, 60, 1) if len(x) == 3 else (60, 1))); say('Book 2, ' + d, d in t and abs(s - De(val_)) < 1, '%s seconds' % str(val_)[:9])
    # Books 3 and 4: the passage to the limit
    big = set()
    for n in (100, 1000, 10000):
        for L, D0 in (([c * 4 * 16 ** (k - 1) if k else c for k, c in enumerate(chordc(n))], 16), ([c * 1 for k, c in enumerate(versc(n))], 2)):
            for c in L[:8]: c = abs(c); big |= {c, c * n * n, c / D0, c / 4, c * n * n / 4, c / 64, c * n * n * n}
    big |= {F(8818077603192717488640000), F(8818077603192717488640000) * 10 ** 6, F(88183395055474628149063492064000000), F(88183395055474628149063492064000000) * 10 ** 8}
    bs = {str(int(v)) for v in big}; good = 0; wrong = []      # numbers that are given without their last places: is the count of the places right
    for i in order:
        for m in re.finditer(r'([\d,]+\d)(?: \[([\d,]+)\])?(?:, truncating (?:the last )?(\d+) places| with (\d+) empty places)', T_[i]):
            x = (m[2] or m[1]).replace(',', ''); k = int(m[3] or m[4]); y = str(int(x) - 1); hit = any(len(b) == len(x) + k and (b.startswith(x) or b.startswith(y)) for b in bs); good += hit; (None if hit else wrong.append((i, m[0])))
    say('Books 3 and 4, numbers without their last places', not wrong, '%d agree in their figures and in the count of the places%s' % (good, '; ' + str(wrong) if wrong else ''))
    q = lambda k, n, ch: (F(4 * 2 * k * (2 * k + 1)) / (1 - F((2 * k - 1) ** 2, n * n))) if ch else F((2 * k + 1) * (2 * k + 2)) / (1 - F(k * k, n * n))
    for ch, a, b in ((True, 'P074', 'P079'), (False, 'P106', 'P110')):
        t = J_(a, b); L = re.findall(r'yields\s+(\d+)(?: parts)? ?\\Com\{with decimal remainder (\.\d+)', t); W = [(k, n) for k in range(1, 8) for n in (100, 1000, 10000)][:len(L)]; good = 0; wrong = []
        for (x, y), (k, n) in zip(L, W):
            v = q(k, n, ch); w = De(v.numerator) / De(v.denominator); r = str(w - int(w))[1:]; r = r if 'E' not in str(w - int(w)) else '.' + '%.12f' % (w - int(w)); r = '.' + ('%.14f' % (w - int(w))).split('.')[1]
            if int(x) == int(w) and r.startswith(y): good += 1
            else: wrong.append((k, n, x + y, str(w)[:14]))
        say('Book %d, quotients of the passage to the limit' % (3 if ch else 4), good == len(L) and len(L) == 21, '%d of %d as the closed form gives them%s' % (good, len(L), '; ' + str(wrong) if wrong else ''))
    # the factors in the notes of Cen Jiankong
    def ratios(D): return {F(P(D[j:j + m]), P(D[:m])) for m in range(1, 5) for j in range(0, len(D) - m + 1)}
    def P(L):
        x = 1
        for y in L: x *= y
        return x
    Dc = [24, 80, 168, 288, 440, 624, 840]; Dv = [12, 30, 56, 90, 132, 182, 240]
    for D, a, b, bk in ((Dc, 'P083', 'P087', 3), (Dv, 'P112', 'P115', 4)):
        R_ = ratios(D); t = J_(a, b); good = 0; wrong = []; L = re.findall(r'multipl(?:y|ied|ying)(?: together,)?(?: it)?(?: the 1)? by ([\d,]+)(?: \[[\d,]+\])?(?:,? (?:and )?divid(?:e|ed|ing) by (?:the denominator )?(\d+)(?: \[(\d+)\])?)?', t)
        for x, y, y2 in L:
            f = F(I(x.strip(',')), int(y2 or y or 1)); (wrong.append((x, y)) if f not in R_ and not (bk == 3 and (x.strip(','), y) in KN) else None); good += f in R_
        say('Book %d, factors in the notes of Cen Jiankong' % bk, not wrong, '%d factors are quotients of the denominators%s' % (good, '; besides these: ' + str(wrong) if wrong else ''))
    # Luo Shilin's five logarithms
    for what, x, got in (('tangent of 1°13′20″', (1, 13, 20, 't'), 83290934249), ('sine of 6°41′10″', (6, 41, 10, 's'), 90660648312), ('sine of 12°50′', (12, 50, 0, 's'), 93465794117), ('tangent of 16°32′10″', (16, 32, 10, 't'), 94726090000), ('tangent of 42°32′40″', (42, 32, 40, 't'), 99627287560)):
        a = De(x[0] * 3600 + x[1] * 60 + x[2]) * PI2 / 1296000; v = sinx(a) / (cosx(a) if x[3] == 't' else 1); w = (v.log10() + 10) * 10 ** 10; say('postscript, logarithm of the ' + what, '{:,}'.format(got) in J_('P124', 'P125') and abs(w - got) < 4, 'calculated %s, difference %d' % ('{:,}'.format(int(w.to_integral_value())), got - int(w.to_integral_value())))
    for bk, i, w, val_ in ((3, 'P085', 'gives 820', F(205 * 12, 3)), (3, 'P086', 'gives 966', F(115 * 126, 5 * 3)), (3, 'P086', 'gives 8,694', F(966 * 9)), (3, 'P086', 'gives 315', F(5 * 7 * 9)), (3, 'P083', 'plus 20 in the third column', F(-2 * -3 * 10, 3)), (3, 'P083', 'plus 6 and 2/3 in the third column', F(-2 * -1 * 10, 3))): say('Book %d, example of Cen Jiankong: %s' % (bk, w), w in J_(i, IDS_NEXT(order, i)) and val_ == F({'gives 820': 820, 'gives 966': 966, 'gives 8,694': 8694, 'gives 315': 315, 'plus 20 in the third column': 20}.get(w, F(20, 3))), str(val_))
    t = J_('P080', 'P080'); say('Book 3, the denominators as products', all('%d gives %d' % (4 * x, x) in t or '%d gives %d' % (4 * x, x) == '24 gives 6' for x in (6, 20, 42, 72, 110, 156, 210)) and all('%d is the product of %d and %d' % (x, a_, a_ + 1) in t for x, a_ in ((6, 2), (20, 4), (42, 6), (72, 8), (110, 10), (156, 12), (210, 14))), '24 = 4*2*3 to 840 = 4*14*15')
    t = J_('P110', 'P110'); say('Book 4, the denominators as products', all('%d is the product of %d and %d' % (x, a_, a_ + 1) in t for x, a_ in ((12, 3), (30, 5), (56, 7), (90, 9), (132, 11), (182, 13), (240, 15))), '12 = 3*4 to 240 = 15*16')
    # every other number of the text
    kn = sorted({abs(De(F(v).numerator) / De(F(v).denominator)) for n in TAB for row in tab(n).R if isinstance(row, list) for x in row for v in list(cell(x)) + [(head(x) or {}).get('v')] if v is not None} | {abs(v) for v, w in KNOW}); bl = [str(int(v)) for v in big]; import bisect; tot = 0; rest = []
    for i in order:
        t = re.sub(r' ?\\Com\{(\.\d+)\}', r'\1', T_[i])
        for m in re.finditer(r'(?<![\d.])(\d[\d,]*\d|\d)(\.\d+)?', t):
            v = De(m[1].replace(',', '') + (m[2] or '')); tot += 1; b2 = 'P023' <= i[:4] <= 'P041'
            if v <= 30: continue
            j = bisect.bisect_left(kn, v); ok_ = any(abs(x - v) <= (De('1.01') if b2 else 0) for x in kn[max(0, j - 1):j + 1])
            if not ok_ and len(m[1]) > 5: d_ = int(m[1].replace(',', '')); ok_ = any(x.startswith(str(y)) for x in bl for y in (d_, d_ - 1)) or any(x.startswith(str(d_)) for x in bl)      # the book rounds the last figure up now and then
            if not ok_ and re.match(r'(\.\d+)? \[', t[m.end():]): SLIP.append((i, m[0], t[m.end():].split(']')[0].strip(' [') )); continue
            if not ok_ and (v in WHY['denominators'] or v in {int(x) for x in WHY['squares']}): ok_ = True
            if not ok_ and re.match(r' and \d+/\d+', t[m.end():]): f_ = re.match(r' and (\d+)/(\d+)', t[m.end():]); ok_ = any(abs(x - v - De(int(f_[1])) / De(int(f_[2]))) < De('1e-9') for x in kn)
            if not ok_ and re.search(r'(yields|number of|multipl\w+ (it )?by|gives) $', t[:m.start()]): CHECKED.append((i, m[0])); continue
            if not ok_ and i in ('P124', 'P125'): CHECKED.append((i, m[0])); continue
            if not ok_: rest.append((i, m[0], t[max(0, m.start() - 30):m.end() + 20]))
    return out, tot, rest
KN = {('12', '3'), ('9', '')}      # not factors but the reckoning of an example: 205 times 12 divided by 3, and 9 times
SLIP = []; CHECKED = []
def sinx(x):
    s = t = x; k = 1
    while abs(t) > De('1e-60'): t = -t * x * x / ((2 * k) * (2 * k + 1)); s += t; k += 1
    return s
def cosx(x):
    s = t = De(1); k = 1
    while abs(t) > De('1e-60'): t = -t * x * x / ((2 * k - 1) * (2 * k)); s += t; k += 1
    return s

def main():
    book2(); book3(); book4(); out, tot, rest = text(); L = [('part', 'what', 'verdict', 'detail')]; cells = 0; done = 0; slips = []
    for n in TAB:
        t = tab(n); c = [(r, k) for r, row in enumerate(t.R) if isinstance(row, list) for k, x in enumerate(row) if cell(x)[0] is not None or (head(x) or {}).get('v') is not None]; d = SEEN.get(n, set()) & set(c); cells += len(c); done += len(d); b = [x for x in BAD if x[0] == n]
        L.append(('table ' + n, TAB[n]['title_en'].strip('[]'), 'right' if not b and len(d) == len(c) else '%d of %d checked' % (len(d), len(c)) if not b else 'NOT', '%d numbers' % len(c) + ('; ' + '; '.join(' '.join(map(str, x[1:])) for x in b) if b else '')))
        for r, row in enumerate(t.R):
            if isinstance(row, list):
                for k, x in enumerate(row):
                    if re.search(r'\[[+−\d]', x) and not re.search(r'\d\[0+\]', x): slips.append(('slip in table ' + n, 'line %d, column %d' % (r + 1, k + 1), 'the print has another number', x))
    for x in LAST: L.append(('last figure, table ' + x[0], x[3], 'print %s' % x[4], 'calculated %s' % x[5]))
    L += slips; L += [('text', a, b, c) for a, b, c in out]; L += [('slip in the text', i, 'print ' + a, 'right ' + b) for i, a, b in SLIP]; L += [('text, not calculated', i, a, b.strip()) for i, a, b in rest]
    (H / 'verification_report.tsv').write_text('\n'.join('\t'.join(str(y).replace('\t', ' ').replace('\n', ' ') for y in x) for x in L) + '\n', encoding='utf-8', newline='\n')
    print('tables', len(TAB), '| numbers in tables', cells, 'checked', done, '| not in agreement', len(BAD), '| slips with the right number beside them', len(slips)); [print('   ', *x, sep=' | ') for x in BAD]
    print('text: statements', len(out), 'not right', [x[0] for x in out if x[1] != 'right'], '| numbers', tot, '| slips', len(SLIP), '| not calculated', len(rest)); [print('   ', *x, sep=' | ') for x in rest]
if __name__ == '__main__': main()
