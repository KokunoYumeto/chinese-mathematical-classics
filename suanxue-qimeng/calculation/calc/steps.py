# -*- coding: utf-8 -*-
"""Every number that a method names: does it come out of numbers named before it in the same problem (product, quotient, sum, difference, a change of unit)?  Prints the numbers that do not; these are looked at by eye.
  python -B -X utf8 calc/steps.py [gate ...]      Claude Opus 5.6 at effort max, 28 December 2026"""
import json, re, sys; from fractions import Fraction as F; from pathlib import Path
R = Path(__file__).resolve().parent.parent; U = json.load(open(R / 'work/units_raw.json', encoding='utf-8'))
D = {c: i for i, c in enumerate('〇一二三四五六七八九')}; N = '〇一二三四五六七八九十百千萬万億單'
def num(s):
    t = s.replace('單', '').replace('万', '萬')
    def small(s):
        r = d = 0
        for c in s:
            if c in D: d = D[c]
            else: r += (d or 1) * {'十': 10, '百': 100, '千': 1000}[c]; d = 0
        return r + d
    r = 0
    if '億' in t:
        a, t = t.split('億', 1); r += (num(a) if a else 1) * 10 ** 8
    if '萬' in t:
        a, t = t.split('萬', 1); r += (small(a) if a else 1) * 10 ** 4
    return r + small(t)
# units with their size in the smallest unit of their kind
K = [dict(貫=F(1000), 文=F(1), 分=F(1, 10), 厘=F(1, 100)), dict(碩=F(10), 斛=F(10), 㪷=F(1), 斗=F(1), 升=F(1, 10), 合=F(1, 100), 勺=F(1, 1000), 抄=F(1, 10 ** 4), 撮=F(1, 10 ** 5)), dict(丈=F(10), 尺=F(1), 寸=F(1, 10), 分=F(1, 100), 厘=F(1, 1000), 毫=F(1, 10 ** 4)),
     dict(石=F(120), 鈞=F(30), 秤=F(15), 斤=F(1), 兩=F(1, 16), 銖=F(1, 384)), dict(兩=F(1), 錢=F(1, 10), 分=F(1, 100), 厘=F(1, 1000), 毫=F(1, 10 ** 4)), dict(步=F(1), 分=F(1, 10), 厘=F(1, 100), 毫=F(1, 1000)), dict(頃=F(100), 畒=F(1), 畆=F(1), 分=F(1, 10), 厘=F(1, 100), 毫=F(1, 1000)), dict(分=F(1, 10), 厘=F(1, 100), 毫=F(1, 1000)),
     dict(里=F(360), 步=F(1)), dict(里=F(300), 步=F(1)), dict(箇月=F(30), 日=F(1))]
UN = '箇月|貫|文|分|厘|毫|碩|斛|㪷|斗|升|合|勺|抄|撮|丈|尺|寸|石|鈞|秤|斤|兩|銖|錢|步|頃|畒|畆|里|日|匹|人|戶|隻|里'
PH = re.compile('((?:[%s]+(?:%s)?(?:單)?)+)(半)?' % (N, UN))
def values(s, half):
    P = re.findall('([%s]+)(%s)?' % (N, UN), s); V = set()
    for k in K:
        if all(u in k for n, u in P if u) and any(u for n, u in P):
            t = F(0); last = None
            for n, u in P: t += num(n) * (k[u] if u else F(1, 10) * (last or F(10))); last = k[u] if u else last
            V.add(t); 
            if half and last: V.add(t + last / 2)
    if len(P) == 1: V.add(F(num(P[0][0]))); V.add(F(num(P[0][0])) + F(1, 2)) if half else None
    return {v for v in V if v}
def mant(v):
    v = F(v); 
    while v >= 10: v /= 10
    while v < 1: v *= 10
    return v
CONST = [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 16, 18, 24, 36, 240, 300, 360, 384, 1800, 32, 38, 26, F(5, 2), 25, 100, 1000, 50, 48, 14, 11, 42, 21]
def check(q):
    T = [(u['kind'], re.sub(r'\{[^}]*\}', '｜', u['zh'])) for u in U if (u['gate'], u['no']) == q]; bad = []; seen = [{F(1)}]; names = []
    for kind, t in T:
        for m in PH.finditer(t):
            if t[m.end():m.end() + 1] == '之' and kind != 'a' and False: continue
            v = values(m[1], m[2])
            if not v: continue
            if kind == 'm':
                A = set().union(*seen) | {F(c) for c in CONST}; M = {mant(a) for a in A}; ok = any(mant(x) in M for x in v)
                if not ok:
                    for x in v:
                        if any(mant(x / a) in M or mant(x * a) in M for a in A): ok = True; break
                        if any((x - a) in A or (a - x) in A or (x - a) / 10 in A for a in A): ok = True; break
                        if any(mant(a * a) == mant(x) or mant(a * a * a) == mant(x) for a in A): ok = True; break
                        S = list(A)[:120]
                        if any(mant(abs(a - b)) == mant(x) or mant(a + b) == mant(x) for a in S for b in S if a != b): ok = True; break
                if not ok: bad.append((m[0], t[max(0, m.start() - 12):m.end() + 6]))
            seen.append(v)
    return bad
if __name__ == '__main__':
    G = set(map(int, sys.argv[1:])) or set(range(1, 21)); n = 0
    for q in sorted({(u['gate'], u['no']) for u in U if u['gate'] in G and u['no']}):
        for w, c in check(q): n += 1; print('%d.%d' % q, w, '|', c)
    print(n, 'numbers to look at')
