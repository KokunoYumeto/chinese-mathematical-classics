"""The forty figures of the circumference in passage 5 (Zhu Xiaoliang, printed 1839) go wrong from the 25th decimal on.
Does one slip explain them, made once in the rule of passage 9 (circumference = 3 times the diameter, times 1 + 1/(4·6) + 9/(4·6·8·10) + ...)?
A wrong figure changes a number by d·10^m, two figures in the wrong order by a number of two figures. So the difference to the right value,
brought back to the place of the slip, would be such a number. Every term from the 2nd to the 70th is tried, before and after each division,
with the slip carried on into the later terms or not. python forty_figures.py
Claude Opus 5.6 (effort max), 30 December 2026"""
from decimal import Decimal as D, getcontext
from itertools import combinations
getcontext().prec = 90
def arctan_of_inverse(x):
    x = D(x); s = t = 1/x; k = 1
    while abs(t) > D(10)**-85: t = -t/(x*x); k += 2; s += t/k
    return s
pi = 4*(4*arctan_of_inverse(5) - arctan_of_inverse(239))
given = D('3.14159265358979323846264318636747227951471519'); diff = pi - given
T = [D(3)]
for k in range(1, 140): T.append(T[-1]*(2*k-1)**2/(D(4)*2*k*(2*k+1)))
assert abs(sum(T) - pi) < D(10)**-75
def near(x, figures):                     # relative distance to the nearest number with so many figures
    x = abs(x); m = x.scaleb(-x.adjusted()); r = m.quantize(D(1).scaleb(1 - figures)); return abs(m - r)/r
def look(diff):
    hits = []; tried = 0
    for i in range(1, 70):
        k = i; div = {'4': 4, str(2*k) + 'a': 2*k, str(2*k+1): 2*k+1}
        for carried in (True, False):
            back = diff/(sum(T[i:])/T[i] if carried else 1)
            for n in range(4):
                for open_ in combinations(div, n):
                    f = 1
                    for o in open_: f *= div[o]
                    for figures in (1, 2):
                        tried += 1; d = near(back*f, figures)
                        if d < D(10)**-(figures + 4): hits.append((i + 1, 'carried on' if carried else 'not carried on', open_, back*f, figures, d))
    return tried, hits
print('right value  ', str(pi)[:48]); print('in the book  ', given); print('difference   ', '%.10e' % diff)
print('places tried, slips that explain the difference:', look(diff))
# the test finds a slip when there is one: a 3 written for a 7 in the 31st term, before the division by 60, carried on
i = 30; slip = D(4).scaleb(-31)/60; made = slip*sum(T[i:])/T[i]; print('a slip put in on purpose:', [(h[0], h[1], h[2]) for h in look(made)[1]])
