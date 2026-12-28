# -*- coding: utf-8 -*-
"""The numbers in rods of a passage: {0;1} an expression in the unknown, rows from the constant down; {3 三兩;5 五兩|4 四盞;3 三甌} a board, columns from right to left.
kind(s), poly(s, gate, no, i) -> '92x-x^2' with the values that the calculation gives where the print does not mark the place of the units, board(s).   Claude Opus 5.6 at effort max, 28 December 2026"""
import re
# gate, problem, number of the expression in its method -> what a row stands for (calc/g20.py): the print has no point
DEC = {(20, 12, 2): {2: '0.75'}, (20, 12, 3): {2: '1.75'}, (20, 12, 4): {2: '1.75'}, (20, 19, 1): {1: '4.25'}, (20, 19, 2): {1: '-4.25'}, (20, 19, 4): {2: '0.25'}, (20, 19, 5): {2: '0.25'}, (20, 20, 1): {1: '-3.75'}, (20, 20, 2): {1: '3.75'}}
def kind(s): return 'board' if '|' in s or re.search(r'[㐀-鿿]', s) else 'poly'
def rows(s, key=None):
    r = s.split(';'); d = DEC.get(key, {}); return [d.get(k, v) for k, v in enumerate(r)]
def poly(s, key=None):
    o = ''
    for k, v in enumerate(rows(s, key)):
        if v == '0': continue
        neg = v.startswith('-'); v = v.lstrip('-'); x = '' if k == 0 else 'x' if k == 1 else 'x^%d' % k; t = x if v == '1' and k else v + x; o += ('-' if neg else '+' if o else '') + t
    return o or '0'
def board(s):
    """[[(number, label), ...] for every column, from right to left]"""
    return [[(m[1], m[2]) for m in (re.match(r'(-?[\d.]*)\s*(.*)$', c.strip()) for c in col.split(';'))] for col in s.split('|')]
def say(s):
    C = board(s); name = {2: ('right', 'left'), 3: ('right', 'middle', 'left')}[len(C)] if len(C) > 1 else ('column',); return '; '.join('%s column: %s' % (n, ', '.join(' '.join(t for t in c if t) for c in col)) for n, col in zip(name, C))
