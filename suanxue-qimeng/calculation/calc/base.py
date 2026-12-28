# -*- coding: utf-8 -*-
"""Every problem of the Suanxue qimeng calculated from the numbers of its question, exactly; c(number, calculated, answer of the book).   Claude Opus 5.6 at effort max, 28 December 2026"""
from fractions import Fraction as F
OUT = []
def f(x): return F(str(x)) if not isinstance(x, F) else x
def c(n, got, book, note=''):
    g, b = (tuple(map(f, got)), tuple(map(f, book))) if isinstance(got, (tuple, list)) else (f(got), f(book)); OUT.append((n, g == b, g, b, note))
def jin(j, l=0, z=0): return F(j) + F(str(l)) / 16 + F(str(z)) / 384          # jin, liang, zhu -> jin
def pi(p, z, c, pl): return F(p) * pl + F(str(z)) * 10 + F(str(c))             # bolts, zhang, chi -> chi
def report():
    bad = [o for o in OUT if not o[1]]; print(len(OUT), 'calculated,', len(OUT) - len(bad), 'agree')
    for o in bad: print('  ', o[0], 'calculated', o[2], '| book', o[3], o[4])
