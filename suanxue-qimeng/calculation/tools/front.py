# -*- coding: utf-8 -*-
"""The pages before the first gate (A002 to A057) as passages: [{part, kind, zh, at}].   Claude Opus 5.6 at effort max, 28 December 2026     python -B -X utf8 tools/front.py  prints them
parts: K preface of Kim Sijin, R of Ruan Yuan, Z of Zhao Cheng, G general principles, E Luo Shilin's notes on mistakes, X his explanations, L his afterword, C contents"""
import re, sys; from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]; import units as U
G = '縱橫因法|身外加法|留頭乘法|身外減法|九歸除法|異乘同除|庫務解稅|折變互差|田畮形段|倉[屯囤]積粟|雙據互換|求差分和|差分均配|商功修築|貴賤反率|之分齊同|堆積還源|盈不足術|方程正負|開方釋鎖'
SUB = '釋九數法|九歸除法|斤下留法|明縱橫訣|大數之類|小數之類|求諸率類|斛㪷起率|斤秤起率|端匹起率|田畒起率|古法圓率|劉徽新術|冲之宻率|明異名訣|明正負術|明乘除段|明開方法'


def cols(P, a, b): return [(p, c + 1, U.small(x)) for p in sorted(P) if a[:4] <= p <= b[:4] for c, x in enumerate(P[p]) if x and x != '-' and (p, c + 1) >= (a[:4], int(a[5:])) and (p, c + 1) <= (b[:4], int(b[5:]))]


def front(P):
    O = []; add = lambda part, kind, zh, at: O.append(dict(part=part, kind=kind, zh=zh.replace('〕〔', ''), at='%s.%d' % at))
    def one(part, L): add(part, 't', ''.join(x for _, _, x in L), L[0][:2])
    def each(part, L, head, joinnext=False):
        cur = None
        for p, c, x in L:
            if re.match(head, x): add(part, 'h' if re.fullmatch(head, re.sub('〔.*', '', x)) else 't', x, (p, c)); cur = O[-1] if O[-1]['kind'] == 't' else None; continue
            if cur is None: add(part, 't', x, (p, c)); cur = O[-1]
            else: cur['zh'] = (cur['zh'] + x).replace('〕〔', '')
    L = cols(P, 'A002.1', 'A002.1'); add('K', 'h', L[0][2], L[0][:2]); one('K', cols(P, 'A002.2', 'A003.5')); one('K', cols(P, 'A003.6', 'A003.10'))
    one('R', cols(P, 'A004.1', 'A010.4')); L = cols(P, 'A012.1', 'A012.1'); add('Z', 'h', L[0][2], L[0][:2]); one('Z', cols(P, 'A012.2', 'A014.4'))
    for p, c, x in cols(P, 'A016.1', 'A027.10'):                              # tables: every column stands for itself, notes and running text are joined
        s = re.match(SUB, x); prev = O[-1] if O and O[-1]['part'] == 'G' and O[-1]['kind'] == 't' else None
        if s or x.startswith('新編'): add('G', 'h', x, (p, c)); continue
        if O[-1]['part'] == 'G' and O[-1]['kind'] == 'h' and x.startswith('〔'): O[-1]['zh'] = (O[-1]['zh'] + x).replace('〕〔', ''); continue
        if prev: prev['zh'] = (prev['zh'] + ('' if x.startswith('〔') or not re.search('　', x + prev['zh']) else '　') + x).replace('〕〔', '')
        else: add('G', 't', x, (p, c))
    each('E', cols(P, 'A028.1', 'A033.10'), r'(筭學啓蒙識誤|金序|趙序|九歸除法歌括|(?:%s)弟[一二三四五六七八九十]+問)(?=〔補|$)' % G)
    each('X', cols(P, 'A034.1', 'A041.1'), r'(坿釋|上卷|中卷|下卷)(?=〔|$)|(?:%s)弟[一二三四五六七八九十]+術' % G); one('X', cols(P, 'A041.2', 'A041.10'))
    one('L', cols(P, 'A042.1', 'A055.10'))
    for p, c, x in cols(P, 'A056.1', 'A057.10'): add('C', 'h' if x.startswith('新編') else 't', x, (p, c))
    return [x for part in 'RZKCG' for x in O if x['part'] == part], [x for part in 'EXL' for x in O if x['part'] == part]          # before and after the gates: the order of the Kyoto copy


if __name__ == '__main__':
    A, B = front(U.load()); F = A + B; print(len(A), len(B), len(F), sum(len(re.findall(r'[\u3400-\u9fff]', f['zh'])) for f in F))
    for f in F: print(f['part'], f['kind'], f['at'], len(f['zh']), f['zh'][:46])
