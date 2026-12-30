# -*- coding: utf-8 -*-
"""The 29 figures of Minggatu's book, calculated from the constructions in the text and drawn as TikZ.
figs() -> {key of the page: dict(en=TikZ with Latin letters, zh=TikZ with the letters of the print, h=height in mm, cap=caption)}
Letters: the ten stems and twelve branches are A to V, the trigrams alpha to theta, the lunar mansions a to q (LET).
Claude Opus 5.6 at effort max, 30 December 2026"""
from math import cos, sin, tan, radians as rd, degrees as dg, sqrt, hypot, atan2, acos, asin
LET = {}
for k, c in enumerate('甲乙丙丁戊己庚辛壬癸子丑寅卯辰巳午未申酉戌亥'): LET[c] = 'ABCDEFGHIJKLMNOPQRSTUV'[k]
for k, c in enumerate('乾兌離震巽坎艮坤'): LET[c] = 'αβγδεζηθ'[k]
for k, c in enumerate('角亢氐房心尾箕斗牛女虛危室壁奎婁胃'): LET[c] = 'abcdefghijklmnopq'[k]
GR = dict(zip('αβγδεζηθ', ('alpha', 'beta', 'gamma', 'delta', 'varepsilon', 'zeta', 'eta', 'theta')))
f2 = lambda v: '0' if abs(v) < .005 else ('%.2f' % v).rstrip('0').rstrip('.')
class P(complex):
    pass
def pol(r, a, o=0j): return o + complex(r * cos(rd(a)), r * sin(rd(a)))
def foot(p, a, b): d = b - a; t = ((p - a) * d.conjugate()).real / abs(d) ** 2; return a + t * d
def meet(a, b, c, d):      # the point where the lines ab and cd meet
    u = b - a; v = d - c; w = c - a; k = (u.conjugate() * v).imag; return a + u * ((w.conjugate() * v).imag / k)
def refl(p, a, b): return 2 * foot(p, a, b) - p
def cut(o, r, a, b, far=False):      # the point of the line ab at the distance r from o: the one in the direction from a to b
    f = foot(o, a, b); h = sqrt(max(r * r - abs(o - f) ** 2, 0)); e = (b - a) / abs(b - a); return f + (h if far else -h) * e
class Fig:
    def __init__(s, scale=1.0): s.L = []; s.pt = {}; s.lab = []; s.k = scale; s.box = []
    def __setitem__(s, n, p): s.pt[n] = complex(p)
    def __getitem__(s, n): return s.pt[n] if isinstance(n, str) else n
    def see(s, *z): s.box += [z_ * s.k for z_ in z]
    def seg(s, *n, dot=False, w=.45):
        z = [s[x] for x in n]; s.see(*z); s.L.append('\\draw[line width=%spt%s] %s;' % (f2(w), ',dash pattern=on .7pt off 1.5pt' if dot else '', ' -- '.join('(%s,%s)' % (f2(q.real * s.k), f2(q.imag * s.k)) for q in z))); return s
    def segs(s, t, dot=False, w=.45):      # several lines, '甲乙 甲丙丁'
        for x in t.split(): s.seg(*list(x), dot=dot, w=w)
        return s
    def arc(s, o, r, a, b, dot=False, w=.45):
        o = s[o]; n = max(6, int(abs(b - a) / 6)); s.see(*(pol(r, a + (b - a) * i / n, o) for i in range(n + 1))); p = pol(r, a, o)
        s.L.append('\\draw[line width=%spt%s] (%s,%s) arc[start angle=%s,end angle=%s,radius=%s];' % (f2(w), ',dash pattern=on .7pt off 1.5pt' if dot else '', f2(p.real * s.k), f2(p.imag * s.k), f2(a), f2(b), f2(r * s.k))); return s
    def curve(s, f, a, b, dot=False, w=.45, n=36):      # f(t) for t from a to b
        z = [f(a + (b - a) * i / n) for i in range(n + 1)]; s.see(*z)
        s.L.append('\\draw[line width=%spt%s] plot[smooth] coordinates {%s};' % (f2(w), ',dash pattern=on .7pt off 1.5pt' if dot else '', ' '.join('(%s,%s)' % (f2(q.real * s.k), f2(q.imag * s.k)) for q in z))); return s
    def label(s, t, d=2.9):      # '甲:270 乙:45:3.4' letter : direction in degrees : distance in mm
        for x in t.split():
            q = x.split(':'); z = s.pt[q[0]] * s.k + pol(float(q[2]) if len(q) > 2 else d, float(q[1])); s.lab.append((q[0], z)); s.box += [z + complex(1.6, 1.6), z - complex(1.6, 1.6)]
        return s
    def out(s, zh=False):
        g = lambda c: '\\FZ{%s}' % c if zh else '\\FE{%s}' % ('$\\%s$' % GR[LET[c]] if LET[c] in GR else LET[c])
        return '\\begin{tikzpicture}[x=1mm,y=1mm,line cap=round,line join=round]\n' + '\n'.join(s.L) + '\n' + '\n'.join('\\node[inner sep=0pt] at (%s,%s) {%s};' % (f2(z.real), f2(z.imag), g(c)) for c, z in s.lab) + '\n\\end{tikzpicture}'
    def size(s): x = [z.real for z in s.box]; y = [z.imag for z in s.box]; return max(x) - min(x), max(y) - min(y)
def sector(R, n, phi, names, F):      # center 甲 below, n parts of phi degrees, the first name at the right
    F['甲'] = 0j; h = n * phi / 2
    for k, c in enumerate(names):
        if c != '.': F[c] = pol(R, 90 - h + k * phi)
    return h
def quarter(R, n, phi, names, F):      # center 甲 at the right, the last name at the left on the level of 甲; names from the top
    F['甲'] = 0j
    for k, c in enumerate(names):
        if c != '.': F[c] = pol(R, 180 - (n - k) * phi)
EPS, LAM, BET = 23 + 29 / 60, 40 + 55 / 60, 6 + 44 / 60      # obliquity; Venus after the summer solstice; its latitude
def venus():
    b, l, e = rd(BET), rd(LAM), rd(EPS); S, G, D = cos(b) * cos(l), cos(b) * sin(l), sin(b)      # along 戊 (solstice), 庚 (equinox), 丁 (pole of the ecliptic)
    A = D * cos(e) + S * sin(e); B = S * cos(e) - D * sin(e); de = asin(A); al = atan2(G, B); return D, S, G, A, B, dg(de), dg(al)
def figs():
    O = {}
    def put(key, F, cap, note='', remark=''): w, h = F.size(); O[key] = dict(en=F.out(), zh=F.out(True), w=w, h=h, cap=cap, remark=remark)
    # 1. the plane triangle: C 44, B 62, A 74 degrees
    F = Fig(3.0); F['丙'] = 0; F['乙'] = 25.9184; F['甲'] = 17.1252 + 16.5376j; F['辛'] = 17.1252; r = 5.6
    F['己'] = pol(r, 44); F['庚'] = F['己'].real; F['丁'] = F['乙'] + pol(r, 118); F['戊'] = F['丁'].real
    F.segs('甲乙 甲丙 乙丙').segs('甲辛 己庚 丁戊', dot=True).arc('丙', r, 0, 44, dot=True).arc('乙', r, 118, 180, dot=True).label('甲:90 乙:315 丙:225 丁:35 戊:270 己:140 庚:270 辛:270'); put('M054', F, 'The plane triangle, with the sines of the angles *B* and *C*', remark='The print repeats this figure beside the second problem.')
    # 2. an eighth of the sphere, seen obliquely: the equinox A, the solstice E of the equator, the pole at the left
    F = Fig(1.0); a, b, h = 36, 40, 60; F['己'] = 0; F['甲'] = a; F['戊'] = 1j * h; N = complex(-b, 0); e, l = rd(EPS), rd(40); F['丁'] = cos(e) * F['戊'] + sin(e) * N
    al = atan2(sin(l) * cos(e), cos(l)); de = asin(sin(l) * sin(e)); F['乙'] = cos(l) * F['甲'] + sin(l) * F['丁']; F['丙'] = cos(al) * F['甲'] + sin(al) * F['戊']; F['辛'] = cos(l) * a; F['癸'] = cos(al) * a; F['壬'] = cos(de) * F['丙']; F['庚'] = cos(e) * F['戊']
    c = lambda p, q: (lambda t: cos(rd(t)) * p + sin(rd(t)) * q)
    F.curve(c(F['甲'], F['戊']), 0, 90).curve(c(F['戊'], N), 0, 90).curve(c(F['甲'], F['丁']), 0, 90).curve(c(F['丙'], N), 0, 90).seg(N, '甲').segs('丁庚 丁己 戊己 乙己 丙己 乙辛 丙癸').segs('乙壬 壬辛', dot=True)
    F.label('甲:300 己:270 戊:90 丁:135 庚:0 乙:105 丙:20 辛:235 癸:300 壬:318:3.6'); put('M059', F, 'An eighth of the sphere. *A* is the spring equinox, *B* the Sun on the ecliptic *AD*, *C* the point of the equator *AE* below it')
    # 3. Venus, seen from the side of the autumn equinox G
    D, S, G, A, B, de, al = venus(); R = 47; tA = 143; ex = lambda t: pol(1, t); eA, eB, eD, eE = ex(tA), ex(tA - 90), ex(tA + EPS), ex(tA + EPS - 90)
    def globe(F):
        F['庚'] = 0; F['甲'] = R * eA; F['乙'] = R * eB; F['丙'] = -R * eB; F['丁'] = R * eD; F['戊'] = R * eE; F['己'] = -R * eE; F['辛'] = R * (D * eD + S * eE); F['壬'] = R * cos(rd(LAM)) * eE; F['癸'] = R * cos(rd(al)) * eB
        F.arc('庚', R, 0, 360).segs('乙丙 戊己').curve(lambda t: R * (sin(rd(t)) * eD + cos(rd(t)) * cos(rd(LAM)) * eE), 90, 0).curve(lambda t: R * (sin(rd(t)) * eA + cos(rd(t)) * cos(rd(al)) * eB), 90, 0)
    F = Fig(); globe(F); F['子'] = R * F['辛'] / abs(F['辛']); F.seg('庚', '子', dot=True); F.label('庚:320 甲:143 乙:53 丙:233 丁:166 戊:76 己:256 辛:200:3.2 壬:20:2.8 癸:0:3 子:100'); put('M065', F, 'The sphere, seen from the side of the autumn equinox *G*. *A* is the pole of the equator *BC*, *D* the pole of the ecliptic *EF*, *H* is Venus')
    # 4. and 5. the two right-angled triangles on eighths of the sphere
    def eighth(F, X, Y, G3, R=62):      # X at the upper left, Y at the upper right, the equinox at the lower right
        vX, vY, vG = pol(.78, 137), pol(1.02, 47), pol(.74, -43); return lambda x, y, g: R * (x * vX + y * vY + g * vG)
    F = Fig(); q = eighth(F, '丁', '戊', '庚'); s_, c_ = lambda t: sin(rd(t)), lambda t: cos(rd(t)); F['卯'] = 0; F['丁'] = q(1, 0, 0); F['戊'] = q(0, 1, 0); g = q(0, 0, 1); F['壬'] = q(0, c_(LAM), s_(LAM)); F['辛'] = q(D, S, G); u = atan2(S, D); F['子'] = q(cos(u), sin(u), 0); F['丑'] = q(D, 0, 0); F['寅'] = q(0, c_(LAM), 0); F['辰'] = q(D, S, 0); F['巳'] = q(cos(u), 0, 0)
    F.seg('丁', g).curve(lambda t: q(c_(t), s_(t), 0), 0, 90).curve(lambda t: q(0, c_(t), s_(t)), 0, 90).curve(lambda t: q(c_(t), s_(t) * c_(LAM), s_(t) * s_(LAM)), 0, 90).curve(lambda t: q(c_(t) * cos(u), c_(t) * sin(u), s_(t)), 0, 90, dot=True)
    F.segs('子卯 戊卯 壬卯 壬寅 辛丑 辛辰 子巳').segs('丑辰', dot=True).label('卯:225 丁:150 戊:60 壬:10 辛:75:4.4 子:105 丑:265:3 寅:15:2.7 辰:150:3 巳:190:3'); put('M066', F, 'The first right-angled triangle, *DHK*, on the eighth of the sphere with the corners *D*, *E*, and the equinox. *N* is the center of the sphere')
    F = Fig(); F['卯'] = 0; F['甲'] = q(1, 0, 0); F['乙'] = q(0, 1, 0); F['庚'] = q(0, 0, 1); F['癸'] = q(0, c_(al), s_(al)); F['辛'] = q(A, B, G); u2 = atan2(B, A); F['子'] = q(cos(u2), sin(u2), 0); F['午'] = q(cos(u2), 0, 0); F['未'] = q(A, 0, 0); F['辰'] = q(A, B, 0); F['申'] = q(0, c_(al), 0)
    F.seg('甲', '庚').curve(lambda t: q(c_(t), s_(t), 0), 0, 90).curve(lambda t: q(0, c_(t), s_(t)), 0, 90).curve(lambda t: q(c_(t), s_(t) * c_(al), s_(t) * s_(al)), 0, 90).curve(lambda t: q(c_(t) * cos(u2), c_(t) * sin(u2), s_(t)), 0, 90, dot=True)
    F.segs('子卯 乙卯 癸卯 癸申 辛未 辛辰 子午').segs('辰未', dot=True).label('卯:225 甲:150 乙:60 庚:320 癸:10 辛:0:3 子:95 午:225 未:225 辰:160:2.8 申:330:2.8'); put('M068', F, 'The second right-angled triangle, *AHK*, on the eighth of the sphere with the corners *A*, *B*, and *G*')
    # 6. the three sides: sum arc AK and difference arc AL
    F = Fig(); globe(F); dv = 90 - BET; L_ = lambda t: pol(R, tA - t); F['丑'] = L_(dv - EPS); F['子'] = pol(R, tA + dv + EPS); hA = lambda z: (z * eA.conjugate()).real; hB = lambda z: (z * eB.conjugate()).real; at = lambda a_, b_: a_ * eA + b_ * eB
    hl, hk = hA(F['丑']), hA(F['子']); F['辰'] = at(hl, hB(F['子'])); F['巳'] = at((hl + hk) / 2, hB(F['子'])); F['未'] = (F['丑'] + F['子']) / 2; F['午'] = at(hl, hB(F['未'])); F['寅'] = at(0, hB(F['子'])); F['卯'] = at(0, hB(F['丑'])); F['申'] = at(0, hB(F['辛'])); F['戌'] = at(hl, hB(F['辛'])); F['酉'] = at(hA(F['辛']), hB(F['丑']))
    F.segs('丑子 甲庚 丁庚').segs('丑辰 辰子 巳未 午未 丑卯 辛申 辛戌 辛酉 子寅', dot=True)
    F.label('庚:340:3.4 甲:143 乙:53 丙:210 丁:170 戊:68 己:262 辛:215:2.7 壬:350:2.8 癸:10:2.7 子:240 丑:105 寅:80:2.4 卯:350:2.7 辰:180 巳:140:2.7 午:120:2.5 未:260:2.7 申:300:2.7 酉:190:2.6 戌:135:2.4'); put('M073', F, 'The same view for the second problem on Venus. *AK* is the sum of the arcs *DH* and *AD*, *AL* their difference')
    # 7. two parts, first way
    def two(F, R=62, phi=50):      # the whole chord in two parts
        sector(R, 2, phi, '乙丙丁', F); F.arc('甲', R, 90 - phi, 90 + phi).segs('甲乙 甲丁 甲丙 乙丙 丙丁 乙丁'); c = abs(F['乙'] - F['丙']); d = F['丁'] - F['乙']; e = d / abs(d); F['庚'] = F['乙'] + c * e; F['辛'] = F['丁'] - c * e; F['壬'] = 2 * foot(F['乙'], F['丙'], F['甲']) - F['丙']; return c
    F = Fig(); two(F); R_ = 62; F['戊'] = pol(R_, 90 - 25); z = abs(F['乙'] - F['戊']); F['己'] = 2 * foot(F['乙'], F['戊'], F['甲']) - F['戊']; F['癸'] = 2 * foot(F['戊'], F['己'], F['乙']) - F['己']; F['子'] = 2 * foot(F['己'], F['癸'], F['戊']) - F['癸']; F['丑'] = 2 * F['戊'] - F['乙']; F['寅'] = 2 * F['己'] - F['乙']; F['卯'] = refl(F['丑'], F['乙'], F['寅'])
    y = lambda p: 1j * p; p_ = F['丙']; w_ = F['壬']; m1 = abs(p_ - F['寅']); F['辰'] = p_ - 1j * m1; F['巳'] = 2 * foot(F['寅'], F['丙'], F['壬']) - F['辰']; F['午'] = w_ + 1j * abs(w_ - F['卯']); F['未'] = 2 * foot(F['卯'], F['丙'], F['壬']) - F['午']
    F.segs('甲戊 乙丑 丑丙 乙寅 戊癸 己子 丙寅 寅卯 卯壬 乙壬 乙卯 寅辰 寅巳 卯午 卯未 丙庚 丙辛 丙戊', dot=True)
    F.label('甲:270 乙:0 丙:135 丁:180 戊:40 己:215:2.8 庚:205:3 辛:300:2.9 壬:225 癸:285:2.8 子:55:2.5 丑:80 寅:150 卯:200 辰:320:2.6 巳:25:2.5 午:30:2.6 未:335:2.6'); put('N006', F, 'The chord *BD* of two parts, first way')
    # 8. second way, with the small part enlarged
    F = Fig(); c = two(F, 42); F['酉'] = foot(F['丙'], F['乙'], F['壬']); F['申'] = 2 * F['酉'] - F['壬']; F['戌'] = foot(F['丙'], F['乙'], F['丁']); F['亥'] = meet(F['戌'], F['戌'] + F['乙'] - F['壬'], F['丙'], F['酉']); F['乾'] = foot(F['辛'], F['丙'], F['酉']); F['坎'] = foot(F['辛'], F['戌'], F['亥']); F['艮'] = F['戌'] + abs(F['戌'] - F['辛']) * (F['亥'] - F['戌']) / abs(F['亥'] - F['戌'])
    F.segs('乙壬 丙申 丙酉 丙庚 丙辛 戌亥 辛乾 辛坎', w=.35); F.label('甲:270 乙:0 丙:90 丁:180 壬:200 申:300 酉:290 庚:235 戌:225:2.9')
    # the enlargement: around U and H, five times, placed at the right
    small = {n: F[n] for n in '丙戌辛亥乾坎艮'}; k5 = 6.0; o = F['戌']; T = complex(44, 14); m = lambda z: (z - o) * k5 + T; I = {n: m(small[n]) for n in '戌辛亥乾坎艮'}; up = lambda p, q, t: p + (q - p) * t
    for n in '辛亥乾坎艮': F[n + '’'] = I[n]
    F['戌’'] = I['戌']; J = lambda n: F[n + '’']
    def far(p, q, s_): d = (q - p) / abs(q - p); return p + d * s_
    pc = m(small['丙']); F.L.append('\\draw[line width=.3pt,black!45] (%s,%s) circle[radius=%s];' % (f2(F['辛'].real - .6), f2(F['辛'].imag + .4), '4.6'))
    F.seg(J('戌'), J('辛'), w=.45).seg(J('辛'), far(J('辛'), J('辛') + 1, 7), w=.45).seg(J('戌'), far(J('戌'), J('戌') - 1, 5), w=.45).seg(J('戌'), J('亥')).seg(J('辛'), J('乾')).seg(J('辛'), J('坎')).seg(J('乾'), far(J('乾'), pc, 17)).seg(J('乾'), far(J('乾'), 2 * J('乾') - pc, 6)).seg(J('辛'), far(J('辛'), pc, 29)).seg(J('戌'), far(J('戌'), pc, 28)).seg(J('戌'), far(J('戌'), 2 * J('戌') - pc, 6))
    for n, a, d in (('戌', 225, 3), ('辛', 300, 3), ('亥', 60, 2.8), ('乾', 340, 3), ('坎', 118, 2.8), ('艮', 80, 2.8)):
        z = J(n) + pol(d, a); F.lab.append((n, z)); F.box += [z + complex(2, 2), z - complex(2, 2)]
    put('N027', F, 'The chord of two parts, second way. The small part in the gray circle is drawn once more at the right, six times as large', remark='The enlargement is ours.')
    # 9. third way
    F = Fig(); R_ = 50; sector(R_, 2, 56, '乙丙丁', F); F.arc('甲', R_, 34, 146).segs('甲乙 甲丁 甲丙 乙丙 丙丁 乙丁'); F['壬'] = 2 * foot(F['乙'], F['丙'], F['甲']) - F['丙']; F['震'] = 2 * F['丙'] - F['乙']; d = F['丁'] - F['乙']; F['巽'] = F['乙'] + d / abs(d) * abs(F['震'] - F['乙'])
    F.segs('乙壬').segs('丙震 丁震 丁巽 震巽', dot=True).label('甲:270 乙:0 丙:60 丁:290 壬:180 震:90 巽:180'); put('N037', F, 'The chord of two parts, third way')
    # 10. the square on the hypotenuse
    F = Fig(); s0 = 74; x = {'心': .29, '斗': .37, '室': .43, '亢': .49}; F['震'] = 1j * s0; F['乙'] = s0 + 1j * s0; F['離'] = 0; F['坤'] = s0
    for n, t in x.items(): F[n] = t * s0 + (0 if n == '亢' else 1j * s0)
    F['尾'], F['牛'], F['奎'] = (x[n] * s0 for n in '心斗室'); F['房'], F['虛'], F['胃'] = (1j * s0 * (1 - x[n]) for n in '心斗室'); F['氐'], F['女'], F['壁'], F['兌'] = (s0 + 1j * s0 * (1 - x[n]) for n in '心斗室亢'); F['箕'], F['危'], F['婁'], F['角'] = (s0 * complex(x[n], 1 - x[n]) for n in '心斗室亢')
    F.segs('乙震離坤乙').segs('氐房 心尾 女虛 斗牛 壁胃 室奎 兌角亢', w=.4).label('乙:45 震:135 離:225 坤:315 心:90 斗:90 室:90 房:180 虛:180 胃:180 氐:0 女:0 壁:0 兌:0 尾:270 牛:270 奎:270 亢:270 箕:135:2.3 危:135:2.3 婁:135:2.3 角:315:2.6'); put('N038', F, 'The square on the hypotenuse *B*δ. The square on the long leg stands in its corner, with the side β*a*')
    # 11. three parts
    F = Fig(); R_ = 80; phi = 28; sector(R_, 3, phi, '乙丙丁戊', F); h = 1.5 * phi; F.arc('甲', R_, 90 - h, 90 + h).segs('甲乙 甲丙 甲丁 甲戊 乙丙 丙丁 丁戊 乙戊 乙丁 丙戊'); lay = lambda a, b, c: F[a] + (F[b] - F[a]) / abs(F[b] - F[a]) * abs(F[c] - F[a]); F['庚'] = lay('乙', '丁', '丙'); F['己'] = lay('丁', '乙', '丙'); F['壬'] = lay('丙', '戊', '丁'); F['辛'] = lay('戊', '丙', '丁'); F['癸'] = lay('乙', '戊', '丁'); F['子'] = lay('戊', '乙', '丙'); mir = lambda a, b, p: 2 * foot(F[p], F[a], F[b]) - F[a]; F['丑'] = mir('癸', '乙', '丁'); F['寅'] = mir('子', '戊', '丙')
    F.segs('丁癸 丁丑 丙子 丙寅 丙庚 丙己 丁壬 丁辛', dot=True).label('甲:270 乙:0 丙:70 丁:110 戊:180 己:20:3.5 庚:215:2.8 辛:325:2.8 壬:160:3.5 癸:250 丑:240:3.2 寅:300:3.2 子:290'); put('N048', F, 'The chord *BE* of three parts, by the general way')
    # 12. three parts, the easy way
    F = Fig(); R_ = 58; phi = 29; sector(R_, 3, phi, '乙丙丁戊', F); h = 1.5 * phi; F.arc('甲', R_, 90 - h, 90 + h).segs('甲乙 甲丙 甲丁 甲戊 乙丙 丙丁 丁戊 乙戊'); F['壬'] = lay('乙', '戊', '丙'); F['辛'] = lay('戊', '乙', '丁'); F['庚'] = mir('壬', '乙', '丙'); F['己'] = mir('辛', '戊', '丁')
    F.segs('丁己 丙庚', dot=True).label('甲:270 乙:0 丙:70 丁:110 戊:180 己:265 辛:228:3.1 壬:312:3.1 庚:275'); put('N053', F, 'The chord *BE* of three parts, by the easy way')
    # 13. four parts
    F = Fig(); R_ = 60; phi = 24.5; sector(R_, 4, phi, '乙丙丁戊己', F); h = 2 * phi; F.arc('甲', R_, 90 - h, 90 + h).segs('甲乙 甲丙 甲丁 甲己 乙丙 丙丁 丁戊 戊己 乙己 乙丁 丁己'); F['庚'] = 2 * foot(F['乙'], F['丙'], F['甲']) - F['丙']; F['辛'] = lay('乙', '己', '丁'); F['壬'] = lay('己', '乙', '丁')
    F.segs('乙庚 丁辛 丁壬', dot=True).label('甲:270 乙:0 丙:50 丁:90 戊:130 己:180 庚:190 辛:255 壬:285'); put('N055', F, 'The chord *BF* of four parts')
    # 14. five parts
    F = Fig(); R_ = 62; phi = 20; sector(R_, 5, phi, '乙丙丁戊己庚', F); h = 2.5 * phi; F.arc('甲', R_, 90 - h, 90 + h).segs('甲乙 甲丁 甲戊 甲庚 乙丙 丙丁 丁戊 戊己 己庚 乙庚 乙戊 丁庚'); F['辛'] = lay('乙', '庚', '戊'); F['壬'] = lay('庚', '乙', '丁'); F['癸'] = meet(F['甲'], F['戊'], F['乙'], F['庚']); F['子'] = meet(F['甲'], F['丁'], F['乙'], F['庚']); F['丑'] = meet(F['丁'], F['庚'], F['甲'], F['戊']); F['寅'] = meet(F['戊'], F['乙'], F['甲'], F['丁'])
    F.segs('戊辛 丁壬', dot=True).label('甲:270 乙:0 丙:50 丁:75 戊:105 己:130 庚:180 辛:255 癸:238:3.2 子:302:3.2 壬:285 丑:330:3 寅:210:3'); put('N058', F, 'The chord *BG* of five parts')
    # 15. ten parts as five times two
    F = Fig(); R_ = 52; phi = 12.7; h = 5 * phi; F['甲'] = 0; q_ = lambda k: pol(R_, 90 - h + k * phi); F['乙'], F['丙'], F['戊'], F['丁'] = q_(0), q_(1), q_(2), q_(10); F.arc('甲', R_, 90 - h, 90 + h).seg(*[q_(k) for k in range(11)], w=.35).seg(*[q_(k) for k in range(0, 11, 2)]).segs('甲乙 甲丁 乙丁').label('甲:270 乙:345 丙:40 戊:52 丁:195'); put('N062', F, 'Ten parts, taken as five times two')
    # 16. a hundred parts
    F = Fig(); R_ = 48; h = 78; phi = 2 * h / 100; F['甲'] = 0; F['乙'], F['丙'], F['戊'], F['丁'] = q_(0), q_(1), q_(10), q_(100); F.arc('甲', R_, 90 - h, 90 + h).seg(*[q_(k) for k in range(0, 101, 10)]).segs('甲乙 甲丁 乙丁')
    for k in range(1, 10): z = q_(k); F.seg(z * (1 - .8 / R_), z * (1 + .8 / R_), w=.3)
    F.label('甲:270 乙:330 丙:20:4 戊:28 丁:200'); put('N068', F, 'A hundred parts. *BC* is one of them, *BE* are ten')
    # 17. from the chord to the sine
    F = Fig(); R_ = 62; F['甲'] = 0; F['丙'] = -R_; F['乙'] = pol(R_, 123); F['丁'] = pol(R_, 151); F['戊'] = F['乙'].real; F['己'] = F['乙'] / 2; ra = R_ / 2; F.arc('甲', R_, 123, 180).segs('甲乙 甲丙 乙戊').segs('己戊', dot=True); a1 = 123; a2 = dg(atan2((F['戊'] - F['己']).imag, (F['戊'] - F['己']).real)) % 360; F.arc('己', ra, a1, a2, dot=True); F['庚'] = pol(ra, (a1 + a2) / 2, F['己']); F.label('甲:300 乙:90 丙:240 丁:150 戊:270 己:30 庚:200'); put('N144', F, 'The sine *BE* of the arc *BDC* is the full chord of the arc *BGE* in the smaller circle, whose center is *F*')
    # 18. the versed sine of two parts
    def base(F, R_, n, phi, names): quarter(R_, n, phi, names, F); F.arc('甲', R_, 180 - n * phi, 180); return R_
    F = Fig(); base(F, 76, 2, 29, '乙丙丁'); F['戊'] = foot(F['乙'], F['甲'], F['丙']); F['己'] = foot(F['乙'], F['甲'], F['丁']); F['庚'] = 2 * F['戊'] - F['丙']; hz = lambda n: F[n] + 1; F['辛'] = meet(F['丙'], hz('丙'), F['乙'], F['己']); F['壬'] = meet(F['庚'], hz('庚'), F['乙'], F['己']); F['癸'] = F['庚'].real; F['子'] = meet(F['丙'], hz('丙'), F['庚'], F['癸']); F['丑'] = meet(F['丙'], hz('丙'), F['乙'], F['庚']); F['寅'] = F['丙'].real
    F.segs('甲乙 甲丙 甲丁 乙己 乙丁 乙丙').segs('乙庚 丙辛 庚壬 子癸 丙寅', dot=True).label('甲:310 乙:90 丙:150 丁:225 戊:235:2.7 己:270 庚:215:2.8 辛:0 壬:0 癸:270 子:120:2.5 丑:50:2.4 寅:270'); put('Q003', F, 'The versed sine *DF* of two parts')
    # 19. three parts, unfolded over the line BH
    F = Fig(); base(F, 88, 3, 18.7, '乙丙丁戊'); A_ = '甲'; F['己'] = foot(F['乙'], F['甲'], F['丙']); F['庚'] = foot(F['丁'], F['甲'], F['戊']); F['辛'] = foot(F['乙'], F['甲'], F['丁']); F['壬'] = foot(F['乙'], F['甲'], F['戊']); rf = lambda n: refl(F[n], F['乙'], F['辛']); F['癸'], F['子'], F['寅'] = rf('丙'), rf('丁'), rf('己'); F['丑'] = meet(F['甲'], F['丙'], F['乙'], F['辛']); F['卯'] = F['丁'] + abs(F['子'] - F['丁']); F['午'] = meet(F['丁'], F['卯'], F['乙'], F['壬']); t = abs(F['癸'] - F['寅']); F['辰'] = F['午'] - t; F['巳'] = complex(F['辰'].real, 0)
    F.segs('甲乙 甲丙 甲丁 甲戊 乙己 乙辛 乙壬 乙丁').segs('乙丙 丙丁 丁戊 丁卯 丁庚 卯子 乙癸 癸子 癸寅 辰巳', dot=True); F.curve(lambda t_: refl(pol(88, 180 - 56.1 + t_), F['乙'], F['辛']), 0, 37.4, dot=True)
    F.label('甲:310 乙:90 丙:150 丁:165 戊:230 己:320:2.6 庚:275 辛:250 壬:285 癸:0 子:330:2.8 丑:215:2.8 寅:225:2.5 卯:0 辰:125:2.5 巳:255 午:55:2.4'); put('Q008', F, 'The versed sine *EI* of three parts. The part *BCDH* is unfolded to the right over the line *BH*')
    # 20. four parts
    F = Fig(); base(F, 96, 4, 16.2, '乙丙丁戊己'); fo = lambda p, q: foot(F[p], F['甲'], F[q]); F['庚'] = fo('戊', '丁'); F['辛'] = fo('戊', '己'); F['壬'] = fo('乙', '丁'); F['癸'] = fo('乙', '戊'); F['子'] = fo('乙', '己'); rf = lambda n: refl(F[n], F['乙'], F['癸']); F['丑'], F['寅'], F['辰'], F['巳'] = rf('丁'), rf('戊'), rf('壬'), rf('庚'); F['卯'] = meet(F['甲'], F['丁'], F['乙'], F['癸']); F['午'] = F['戊'] + abs(F['寅'] - F['戊']); F['酉'] = foot(F['寅'], F['戊'], F['午']); F['戌'] = meet(F['戊'], F['午'], F['乙'], F['子']); t = abs(F['丑'] - F['巳']); F['未'] = F['戌'] - t; F['申'] = complex(F['未'].real, 0)
    F.segs('甲乙 甲丙 甲丁 甲戊 甲己 乙壬 乙癸 乙子 未申 乙丁').segs('丁戊 戊己 戊庚 戊辛 戊午 卯丑 巳寅 丑寅 乙丑 午寅', dot=True); F.curve(lambda t_: refl(pol(96, 180 - 64.8 + 32.4 + t_), F['乙'], F['癸']), 0, 16.2, dot=True)
    F.label('甲:310 乙:90 丙:140 丁:155 戊:170 己:225 庚:305:2.7 辛:270 壬:220:2.7 癸:255 子:290 丑:20 寅:290 卯:235:2.6 辰:125:2.4 巳:60:2.4 午:15 未:215:2.6 申:255 酉:320:2.6 戌:35:2.4'); put('Q013', F, 'The versed sine *FK* of four parts. The part *BDEJ* is unfolded over the line *BJ*')
    # 21. five parts
    F = Fig(); base(F, 100, 5, 14.1, '乙己.丙丁戊'); F['庚'] = fo('丁', '丙'); F['辛'] = fo('丁', '戊'); F['壬'] = fo('乙', '丙'); F['癸'] = fo('乙', '丁'); F['子'] = fo('乙', '戊'); rf = lambda n: refl(F[n], F['乙'], F['癸']); F['丑'], F['寅'], F['辰'] = rf('丙'), rf('丁'), rf('庚'); hl_ = lambda n: F[n] + 1; F['卯'] = meet(F['丁'], hl_('丁'), F['丑'], F['寅']); F['巳'] = meet(F['丁'], hl_('丁'), F['辰'], F['寅']); F['申'] = meet(F['丑'], F['辰'], F['乙'], F['子']); t = abs(F['丑'] - F['辰']); F['午'] = complex(F['子'].real - t, F['丁'].imag); F['未'] = complex(F['午'].real, 0); F['亥'] = meet(F['甲'], F['丙'], F['乙'], F['癸'])
    F.segs('甲乙 甲丙 甲丁 甲戊 乙壬 乙癸 乙子 辰寅 午未').segs('乙丙 丙丁 丁戊 丁庚 丁辛 丁卯 乙丑 丑寅', dot=True).seg('亥', '丑', dot=True); F.curve(lambda t_: refl(pol(100, 180 - 70.5 + t_), F['乙'], F['癸']), 0, 42.3, dot=True)
    F.label('甲:330 乙:90 己:130 丙:155 丁:170 戊:225 庚:320:2.8 辛:270 壬:240:2.8 癸:250 子:285 丑:15 寅:262:4.8 卯:350:2.8 辰:60:2.4 巳:325:2.6 午:215:2.6 未:255 申:130:2.4'); put('Q017', F, 'The versed sine *EK* of five parts. The part *BCDJ* is unfolded over the line *BJ*')
    # 22. ten parts, 23. a hundred parts
    F = Fig(); R_ = 70; T_ = 71; phi = 7.1; F['甲'] = 0; q2 = lambda k: pol(R_, 180 - T_ + k * phi); F['乙'], F['丙'], F['戊'], F['丁'] = q2(0), q2(1), q2(5), q2(10); F.arc('甲', R_, 180 - T_, 180); F['己'] = fo('乙', '丙'); F['庚'] = fo('乙', '戊'); F['辛'] = fo('乙', '丁')
    F.segs('甲乙 甲丙 甲戊 甲丁 乙己 乙庚 乙辛').label('甲:310 乙:75 丙:115 戊:145 丁:225 己:215:2.8 庚:240 辛:270'); put('Q020', F, 'The versed sine *DH* of ten parts, taken as twice five')
    F = Fig(); T_ = 80; phi = .8; F['甲'] = 0; F['乙'], F['丙'], F['戊'], F['丁'] = q2(0), q2(1), q2(10), q2(100); F.arc('甲', R_, 180 - T_, 180); F['己'] = fo('乙', '戊'); F['庚'] = fo('乙', '丁')
    for k in range(1, 10): z = q2(k); F.seg(z * (1 - .8 / R_), z * (1 + .8 / R_), w=.3)
    F.segs('甲乙 甲戊 甲丁 乙己 乙庚').label('甲:310 乙:45 丙:100:3.6 戊:115 丁:225 己:240:2.8 庚:270'); put('Q023', F, 'The versed sine *DG* of a hundred parts. *BC* is one of them, *BE* are ten')
    # 24. the sagitta, 25. the complementary arc
    F = Fig(); base(F, 60, 2, 31.5, '乙丙丁'); F['戊'] = foot(F['乙'], F['甲'], F['丙']); F.segs('甲乙 甲丙 甲丁 乙丁').label('甲:310 乙:90 丙:150 丁:230 戊:280'); put('Q076', F, 'The sagitta *CE* of the arc *BCD*')
    F = Fig(); R_ = 56; F['甲'] = 0; F['乙'] = 1j * R_; F['丁'] = -R_; F['丙'] = pol(R_, 117); F['戊'] = F['丙'].real; F['己'] = 1j * F['丙'].imag; F.arc('甲', R_, 90, 180).segs('甲乙 甲丁 甲丙 丙戊 丙己').label('甲:310 乙:60 丙:125 丁:230 戊:270 己:0'); put('Q078', F, 'The arc *CD* and its complement *BC*')
    # 26. borrowing 45 degrees
    F = Fig(); R_ = 88; d_ = 17; F['甲'] = 0; F['乙'] = 1j * R_; F['丙'] = -R_; F['丁'], F['庚'], F['辛'] = pol(R_, 135), pol(R_, 135 - d_), pol(R_, 135 + d_)
    for p, a, b in (('丁', '戊', '己'), ('庚', '壬', '癸'), ('辛', '丑', '寅')): F[a] = F[p].real; F[b] = 1j * F[p].imag
    F['子'] = (F['庚'] + F['辛']) / 2; X = lambda a, b, c, e: meet(F[a], F[b], F[c], F[e]); F['卯'] = X('丁', '己', '庚', '壬'); F['辰'] = X('丁', '戊', '辛', '寅'); F['巳'] = X('庚', '壬', '辛', '寅'); F['午'] = X('庚', '辛', '丁', '己'); F['未'] = X('庚', '辛', '丁', '戊'); F['申'] = complex(F['午'].real, F['辛'].imag); F['酉'] = complex(F['庚'].real, F['未'].imag); F['戌'] = complex(F['午'].real, F['未'].imag)
    F.arc('甲', R_, 90, 180).segs('甲乙 甲丙 甲丁 庚辛 庚壬 庚癸 丁戊 丁己 辛丑 辛寅').segs('午申 未酉', w=.35).label('甲:310 乙:60 丙:230 丁:135 庚:110 辛:160 戊:270 己:0 壬:270 癸:0 丑:270 寅:0 子:0:1.9 卯:30:2.6 辰:235:2.6 巳:325:2.6 午:70:2.5 未:195:2.6 申:285 酉:0:2.6 戌:315:2.5'); put('Q080', F, 'Two arcs at the same distance *d* above and below 45 degrees: *CG* and *CH*, with the borrowed arc *CD*')
    # 27. 28. borrowed sine and cosine
    def last(tc, td, key, cap):
        F = Fig(); R_ = 58; F['甲'] = 0; F['乙'] = 1j * R_; F['戊'] = -R_; F['丙'], F['丁'] = pol(R_, 180 - tc), pol(R_, 180 - td); F['辛'] = F['丙'].real; F['壬'] = 1j * F['丙'].imag; F['己'] = F['丁'].real; F['庚'] = 1j * F['丁'].imag; F.arc('甲', R_, 90, 180).segs('甲乙 甲戊 甲丙 甲丁 丙丁 丙辛 丙壬 丁己 丁庚'); return F
    F = last(62, 43, 'Q083', ''); F['癸'] = meet(F['丙'], F['辛'], F['丁'], F['庚']); F['子'] = pol(58, 180 - 52.5); F.label('甲:310 乙:60 戊:230 丙:110 丁:145 己:270 辛:270 庚:0 壬:0 癸:320 子:128'); put('Q083', F, 'The arc *DE* is found from the borrowed arc *CE*, which is larger')
    F = last(26, 44, 'Q084', ''); F.label('甲:310 乙:60 戊:230 丙:155 丁:135 己:270 辛:270 庚:0 壬:0'); put('Q084', F, 'The borrowed arc *CE* is smaller than the arc *DE*')
    return O
if __name__ == '__main__':
    O = figs(); print(len(O)); [print(k, round(v['w']), round(v['h']), v['cap']) for k, v in O.items()]
