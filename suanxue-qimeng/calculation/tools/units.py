# -*- coding: utf-8 -*-
"""The typed columns as a stream of paragraphs, and the paragraphs as numbered passages.   Claude Opus 5.6 at effort max, 28 December 2026
  python -B -X utf8 tools/units.py [FOLDER]        reads text/ (or read/FOLDER, for a look before the text is final), prints the count of problems in every gate and writes work/units_raw.json
A passage: {id, gate, no, kind (q question, a answer, m method, h heading, t text), zh, at: "A060.1"}; small notes stand in 〔〕, rods in {}."""
import sys, re, json; from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(R / 'tools')]; import compare
GATES = '縱橫因法 身外加法 留頭乘法 身外減法 九歸除法 異乘同除 庫務解稅 折變互差 田畝形段 倉[屯囤]積粟 雙據互換 求差分和 差分均配 商功修築 貴賤反率 之分齊同 堆積還源 盈不足術 方程正負 開方釋鎖'.split()
COUNT = [8, 11, 20, 11, 29, 8, 11, 15, 16, 9, 6, 9, 10, 13, 8, 9, 14, 9, 9, 34]
NUM = '〇一二三四五六七八九十'


def load(folder=None):
    if folder: return {p: v[0] for p, v in compare.load(folder).items()}
    return {f.stem: f.read_text('utf-8').split('\n')[:10] for f in sorted((R / 'text').glob('*.txt'))}


def small(s):
    """(right/left) -> 〔rightleft〕; two notes that touch each other are one"""
    s = re.sub(r'\(([^()]*)\)', lambda m: '〔' + m[1].replace('/', '') + '〕', s); return s


def stream(P):
    """[(page, column, text)] in reading order; a block of rods or notes that stands across two or three columns (also over the fold) is put together"""
    C = [(p, k + 1, x if x != '-' else '') for p in sorted(P) for k, x in enumerate(P[p])]; L = []; k = 0
    while k < len(C):
        p, c, x = C[k]; g = [x]                              # a board across two or three columns: 術曰依|圖布筭, 依圖|布筭, 術曰|依圖|布筭
        while k + len(g) < len(C) and '{' in x and re.match(r'(圖布筭|依圖|布筭)\{', C[k + len(g)][2]): g.append(C[k + len(g)][2])
        if len(g) > 1:
            q = [re.match(r'([^{]*)\{([^}]*)\}(.*)$', z) for z in g]; L.append((p, c, ''.join(m[1] for m in q) + '{' + '|'.join(m[2] for m in q) + '}' + ''.join(m[3] for m in q))); k += len(g); continue
        y = C[k + 1][2] if k + 1 < len(C) else ''
        if '{<}' in y and '{' in x:                          # a wide number stands across two columns: what stands above it in both columns, the number, what stands below it
            X, Y = re.split(r'(\{[^}]*\})', x), re.split(r'(\{[^}]*\})', y)
            high = lambda z: sum(len(t[1:-1].split(';')) if t.startswith('{') and t != '{<}' else 1 if t == '{<}' else len(re.sub(r'\([^)]*\)', lambda m: 'x' * max(map(len, m[0][1:-1].split('/'))), t)) for t in z)      # cells above
            B = {}; free = [a for a in range(1, len(X), 2)]
            for b in range(1, len(Y), 2):
                if Y[b] == '{<}': a = min(free, key=lambda a: abs(high(X[:a]) - high(Y[:b]))); B[b] = a; free = [f for f in free if f > a]
            o, a0, b0 = '', 0, 0
            for b, a in sorted(B.items()): o += ''.join(X[a0:a]) + ''.join(Y[b0:b]) + X[a]; a0, b0 = a + 1, b + 1
            L.append((p, c, o + ''.join(X[a0:]) + ''.join(Y[b0:]))); k += 2; continue
        L.append((p, c, x)); k += 1
    return L


START = re.compile(r'(今有|今要|今欲|又有|答曰|荅曰|術曰|又術曰|又術列|古法曰|徽術曰|宻率曰|宻術曰|新編)')
GOES_ON = {('B028', 10)}                                  # 今有 at the head of a column inside a sentence


def units(P):
    U, gate, no = [], 0, 0; cur = None
    for p, c, x in stream(P):
        if not x: continue
        x = small(x); g = next((i for i, n in enumerate(GATES, 1) if re.match(n.replace('畝', '[畝畒畮]').replace('稅', '[稅税]').replace('筑', '築') + r'門', x)), None) if (p >= 'A058') else None
        if g: gate, no = g, 0; cur = dict(gate=gate, no=0, kind='h', zh=x, at='%s.%d' % (p, c)); U.append(cur); continue
        if x.startswith('望海島術') or gate == 20 and '望海島術' in x: gate, no = 21, 0; cur = dict(gate=21, no=0, kind='h', zh=x, at='%s.%d' % (p, c)); U.append(cur); continue      # Yang Hui's two problems at the end
        m = START.match(x) if gate else None
        if m and m[1] in ('今有', '今要', '今欲', '又有') and (p, c) not in GOES_ON: no += 1; cur = dict(gate=gate, no=no, kind='q', zh=x, at='%s.%d' % (p, c)); U.append(cur); continue
        if m and m[1] in ('答曰', '荅曰'): cur = dict(gate=gate, no=no, kind='a', zh=x, at='%s.%d' % (p, c)); U.append(cur); continue
        if m and m[1] in ('術曰', '又術曰', '又術列', '古法曰', '徽術曰', '宻率曰', '宻術曰'): cur = dict(gate=gate, no=no, kind='m', zh=x, at='%s.%d' % (p, c)); U.append(cur); continue
        if m and m[1] == '新編': cur = dict(gate=gate, no=no, kind='t', zh=x, at='%s.%d' % (p, c)); U.append(cur); continue
        if cur is None or not gate: cur = dict(gate=0, no=0, kind='t', zh=x, at='%s.%d' % (p, c)); U.append(cur); cur = None; continue
        cur['zh'] = (cur['zh'] + ('\n' if cur['kind'] == 'a' else '') + x)
    for u in U: u['zh'] = u['zh'].replace('〕〔', '')
    return U


if __name__ == '__main__':
    P = load(sys.argv[1] if len(sys.argv) > 1 else None); U = units(P); (R / 'work').mkdir(exist_ok=True); json.dump(U, open(R / 'work/units_raw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    for g, (n, c) in enumerate(zip(GATES, COUNT), 1):
        q = [u for u in U if u['gate'] == g]; k = max([u['no'] for u in q] or [0])
        if q: print(g, n, 'problems', k, 'of', c, '' if k == c else '<<<', '| without answer', [u for u in range(1, k + 1) if not any(x['no'] == u and x['kind'] == 'a' for x in q)], '| without method', [u for u in range(1, k + 1) if not any(x['no'] == u and x['kind'] == 'm' for x in q)][:30])
    print(len(P), 'pages', sum(len(re.findall(r'[\u3400-\u9fff]', u['zh'])) for u in U), 'characters', len(U), 'passages')
