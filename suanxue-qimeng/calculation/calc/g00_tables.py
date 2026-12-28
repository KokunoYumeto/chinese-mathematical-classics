from base import *
import sys, re; from pathlib import Path
sys.path[:0] = ['tools']; import units as U, front
N = {c: i for i, c in enumerate('〇一二三四五六七八九')}
def z(s):
    r = d = 0
    for ch in s:
        if ch in N: d = N[ch]
        elif ch == '十': r += (d or 1) * 10; d = 0
        elif ch == '單': pass
    return r + d
A, B = front.front(U.load()); G = {x['at']: x['zh'] for x in A if x['part'] == 'G'}
t = [w for w in G['A016.3'].split('　') if w]; assert len(t) == 45
for w in t: m = re.fullmatch('([一二三四五六七八九])([一二三四五六七八九])如?(.+)', w); c('table ' + w, z(m[1]) * z(m[2]), z(m[3]))
t = [w for w in G['A019.2'].split('　') if w]; assert len(t) == 15
for w in t:
    m = re.fullmatch('(.+?)(?:退|留)(.+)', w); d = ''.join(str(N[ch]) for ch in m[2] if ch in N); d = ('0' + d) if '退' in w else d; c('jin ' + w, F(z(m[1]), 16), F(int(d), 10 ** len(d)))
# the division rhymes: a in the ten's place divided by n: quotient q and what stays, r, behind it
for w in [w for w in G['A017.9'].split('　') if w]:
    m = re.fullmatch('([二三四六七八])([一二三四五六七])(?:(添作五)|([一二三四五六七八九])十([一二三四五六七八九])|(下加)([二三四六]))', w)
    if not m: continue
    n, a = N[m[1]], N[m[2]]; q, r = (5, 0) if m[3] else (N[m[4]], N[m[5]]) if m[4] else (a, N[m[7]]); c('rhyme ' + w, (10 * a // n, 10 * a % n), (q, r))
