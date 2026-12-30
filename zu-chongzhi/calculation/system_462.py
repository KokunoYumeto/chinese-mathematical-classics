# -*- coding: utf-8 -*-
"""Zu Chongzhi's astronomical system of 462 (Book of Song, juan 13), programmed rule by rule and run against the sky.

    python -I -X utf8 calculation/system_462.py        needs numpy and erfa (both come with astropy); writes system_462_report.md beside this file

1. every number of the rules is derived again from the constants of passage 6;
2. the tables (Moon's motion, Moon's latitude, 24 solar terms) and the planets are recalculated cell by cell and compared with
   tables.json (the figures of the two manuscripts);
3. the system is run for 461 to 463 and for the four lunar eclipses of passage 23, and compared with modern positions.

Modern positions: Moon from erfa.moon98 (Meeus after Chapront), Sun after Meeus, Astronomical Algorithms, ch. 25, planets from erfa.plan94
(Simon and others 1994). The slowing of the Earth's turning after Espenak and Meeus 2006 (1 h 41 min in 462). Local time of Jiankang,
today's Nanjing, 118.8 degrees east. Days begin at midnight, as in the system; 1 ke = 1/100 day = 14.4 minutes.
Claude Opus 5.6 at effort extra high, 30 December 2026."""
import json, pathlib, re, warnings
from fractions import Fraction as F
import numpy as np, erfa
warnings.filterwarnings('ignore')
HERE = pathlib.Path(__file__).resolve().parent
OUT = []
def say(*a): OUT.append(' '.join(str(x) for x in a))
def table(head, rows): say('\n| ' + ' | '.join(head) + ' |\n|' + '---|' * len(head)); [say('| ' + ' | '.join(str(c) for c in r) + ' |') for r in rows]; say('')

# ---------------------------------------------------------------- constants of passage 6
JF, ZS, ZY, RUN, YF, RF, YS, SY, MF, MB = 39491, 391, 4836, 12, 116321, 3939, 207044, 9589, 3605951, 51761   # 紀法 章歲 章月 閏法 月法 日法 餘數 歲餘 沒分 沒法
ZT, XF, XX, XB, TZ, HZ, TF, CL = 14424664, 10449, 23, 1717, 726810, 717777, 26377, 39                         # 周天 虛分 行分法 (printed 22) 小分法 通周 會周 通法 差率
YD = 365 * JF + SY                                                                                         # 14,423,804: days in 39,491 years
YEAR, MONTH, CIRCLE, ANOM, DRAC = F(YD, JF), F(YF, RF), F(ZT, JF), F(TZ, TF), F(HZ, TF)
GZ = [a + b for a, b in zip('甲乙丙丁戊己庚辛壬癸' * 6, '子丑寅卯辰巳午未申酉戌亥' * 5)]
PY = [a + b for a, b in zip('jia yi bing ding wu ji geng xin ren gui'.split() * 6, 'zi chou yin mao chen si wu wei shen you xu hai'.split() * 5)]
LODGES = [('虛', 'Xu', 10), ('危', 'Wei (Rooftop)', 17), ('室', 'Shi', 16), ('壁', 'Bi (Wall)', 9), ('奎', 'Kui', 16), ('婁', 'Lou', 12), ('胃', 'Wei (Stomach)', 14), ('昴', 'Mao', 11), ('畢', 'Bi (Net)', 16), ('觜', 'Zui', 2), ('參', 'Shen', 9), ('井', 'Jing', 33), ('鬼', 'Gui', 4), ('柳', 'Liu', 15),
          ('星', 'Xing', 7), ('張', 'Zhang', 18), ('翼', 'Yi', 18), ('軫', 'Zhen', 17), ('角', 'Jiao', 12), ('亢', 'Kang', 9), ('氐', 'Di', 15), ('房', 'Fang', 5), ('心', 'Xin', 5), ('尾', 'Wei (Tail)', 18), ('箕', 'Ji', 11), ('斗', 'Dou', 26), ('牛', 'Niu', 8), ('女', 'Nü', 12)]   # the usual widths; the rules here do not list them

# ---------------------------------------------------------------- 1. the numbers of the rules
CHECK = []
def eq(what, printed, value): CHECK.append((what, printed, value, printed == value)); return printed == value
def constants():
    dm = lambda x, d: (int(x), (x - int(x)) * d)
    eq('leap month in the year from an Intercalary Remainder of', 247, ZS - (ZY - RUN * ZS)); eq('long month from a Lesser Remainder of', 1849, RF - (YF - 29 * RF))
    eq('next month: Greater and Lesser Remainder', (29, 2090), dm(MONTH, RF)); eq('quarter Moon: days, parts, quarters', (7, 1507, 1), (7, int(MONTH / 4 % 1 * RF), MONTH / 4 % 1 * RF % 1 * 4))
    eq('next solar term: days, parts, sixths', (15, 8626, 5), (15, int(YEAR / 24 % 1 * JF), YEAR / 24 % 1 * JF % 1 * 6))
    a = (YEAR / 8 - YEAR / 20); eq('Earth governs the end of winter: 45.655 - 18.262 days after the solstice (one third of a part dropped)', (27, 15528), (int(a), int(a % 1 * JF))); eq('next period of Earth: a quarter of the year', (91, 12270), dm(YEAR / 4, JF))
    eq('90 x 39,491 + 51,761 = Extinction-Day Dividend', MF, 90 * JF + MB); eq('next extinction day', (69, 34442), dm(F(MF, MB), MB)); eq('Lodge Xu fraction in motion and sub-fractions', (6, 147), divmod(XF, XB)); eq('23 x 1,717 = Era Divisor', JF, XX * XB)
    eq("Moon behind the Sun: Celestial Circumference = 124 x Month Dividend + 860", ZT, 124 * YF + 860)
    for n, D, p in (('long', 30, (35, 31834, 77967)), ('short', 29, (22, 17261, 63736))):
        x = D * (1 + CIRCLE / MONTH) - CIRCLE; d = int(x); y = (x - d) * JF; eq("Moon's advance in a %s month: du, parts, minute parts" % n, p, (d, int(y), (y - int(y)) * YF))
    eq('anomaly, long month: days, parts', (2, 11746), dm(30 - ANOM, TF)); eq('anomaly, end of the cycle', (27, 14631), dm(ANOM, TF)); eq('half Nodal Circuit', F(717777, 2), F(HZ, 2))
    eq('node, long month', (2, 20779), dm(30 - DRAC, TF)); eq('node, end of a half cycle', (13, F(31975, 2)), dm(DRAC / 2, TF)); eq('2,029/303 = Common Lunar Divisor / Day Divisor', F(2029, 303), F(TF, RF))
    h = MONTH / 2 % 1 * TF; eq('full moon: days, parts, 606ths', (14, 20186, 125), (14, int(h), h % 1 * 606))
    L = (MONTH - DRAC) / 2; y = L % 1 * TF; eq('eclipse limit (Month - nodal month)/2: days, parts, 606ths', (1, 4198, 428), (1, int(y), y % 1 * 606)); L = DRAC / 2 - L; y = L % 1 * TF; eq('eclipse limit before the other node', (12, 11788, 481), (12, int(y), y % 1 * 606))

# ---------------------------------------------------------------- 2. tables
NUM = {c: i for i, c in enumerate('初一二三四五六七八九')}
def zh(s):      # Chinese number to integer
    s = re.sub('[^初一二三四五六七八九十百千萬]', '', s); t = sec = d = 0
    for c in s:
        if c in NUM: d = NUM[c]
        elif c == '萬': t += (sec + d) * 10000; sec = d = 0
        else: sec += (d or 1) * {'十': 10, '百': 100, '千': 1000}[c]; d = 0
    return t + sec + d
MOTION = [(14, 13), (14, 11), (14, 8), (14, 4), (13, 22), (13, 17), (13, 11), (13, 5), (12, 22), (12, 16), (12, 11), (12, 8), (12, 6), (12, 4), (12, 5), (12, 7), (12, 10), (12, 14), (12, 19), (13, 1), (13, 7), (13, 13), (13, 19), (14, 1), (14, 6), (14, 10), (14, 12), (14, 14)]
rnd = lambda x: (2 * x.numerator + x.denominator) // (2 * x.denominator)
V = [391 * d + 17 * f for d, f in MOTION]                                 # the Moon's motion in a day, in 391sts of a du
MEAN = F(ZT, YF) * RF * ZS / JF + ZS                                      # its average, 5,227.288
ACC = [rnd((sum(V[:k]) - k * MEAN) * RF) for k in range(28)]              # 盈縮積分: how far the Moon is ahead (+) or behind (-), in 1/(39 x 39,491) du
RATE = [rnd((v - MEAN) * RF / TF) for v in V]; RATE[27] = rnd(F(-ACC[27], 14631))      # 損益率; in the last, incomplete day so that the sum comes back to zero
CHA = [v - ZS for v in V]                                                 # 差法: Moon less Sun
DAY = [450, 456, 467, 484, 505, 529, 555, 581, 604, 624, 639, 648, 650, 648, 639, 624, 604, 581, 555, 529, 505, 484, 467, 456]      # 晝漏刻, tenths of a ke
SHADOW = [1300, 1243, 1120, 980, 817, 667, 537, 425, 326, 253, 199, 169, 150, 169, 199, 253, 326, 425, 537, 667, 817, 980, 1120, 1243]
def star(day):  # dusk and dawn stars from the length of the day: distance from the Sun at midnight, rounded to the nearest 23rd of a du
    d = F(day, 10); a = (CIRCLE * d - (100 - d)) / 200; return divmod(rnd((a + 1) * 23), 23), divmod(rnd((CIRCLE - a) * 23), 23)
LRATE, LSUM = [16, 15, 14, 12, 9, 5, 1, -2, -6, -10, -13, -15, -16, -16], [0, 16, 31, 45, 57, 66, 71, 72, 70, 64, 54, 41, 26, 10]
def tables():
    tab_ = HERE.parent / 'tr' / 'system_tables.json'; T = json.load(open(tab_ if tab_.exists() else HERE.parent / 'tables.json', encoding='utf-8')); bad = []; n = 0
    two = lambda s: (zh(s.split('（')[0]), zh(s.split('（')[1].replace('行分', '')) if '（' in s else 0)
    def cmp(t, row, col, got, right):
        nonlocal n; n += 1
        if got != right: bad.append((t, row, col, got, right))
    for i, r in enumerate(T['moon']['rows_zh']):
        cmp('moon', r[0], '月行度', two(r[1]), MOTION[i]); cmp('moon', r[0], '損益率', zh(r[2]) * (1 if '益' in r[2] else -1) * (1 if i < 14 else -1), RATE[i]); cmp('moon', r[0], '盈縮積分', zh(r[3]) * (1 if '盈' in r[3] else -1), ACC[i]); cmp('moon', r[0], '差法', zh(r[4]) if r[4] else None, CHA[i])
    for i, r in enumerate(T['latitude']['rows_zh']): cmp('latitude', r[0], '損益率', zh(r[1]) * (1 if '益' in r[1] else -1), LRATE[i]); cmp('latitude', r[0], '兼數', zh(r[2]), LSUM[i]); assert LSUM[i] == sum(LRATE[:i])
    ch = lambda s: sum(zh((re.findall('([一二三四五六七八九]+)' + u, s) or ['初'])[0]) * b for u, b in zip('丈尺寸分', (1000, 100, 10, 1)))
    for i, r in enumerate(T['solar_terms']['rows_zh']):
        a, b = star(DAY[i]); t = lambda s: two(s)[0] * 10 + two(s)[1]
        for c, g, w in (('日中影', ch(r[1]), SHADOW[i]), ('晝漏刻', t(r[2]), DAY[i]), ('夜漏刻', t(r[3]), 1000 - DAY[i]), ('昏中星度', two(r[4]), a), ('明中星度', two(r[5]), b)): cmp('solar_terms', r[0], c, g, w)
    return n, bad

# ---------------------------------------------------------------- planets
RATEP = dict(Jupiter=15753082, Mars=30804196, Saturn=14930354, Venus=23060014, Mercury=4576204)
#            invisible: (days, parts, du, parts); then the stages (name, 23rds of a du a day, days, printed arc as du and 23rds) up to the next invisibility
STAGES = dict(Jupiter=((16, 17832, 2, 37504), [('direct', 4, 112, (19, 11)), ('stationary', 0, 28, None), ('retrograde', -3, 86, (11, 5)), ('stationary', 0, 28, None), ('direct', 4, 112, None)]),
              Mars=((72, 608, 55, 28865), [('fast', 17, 92, (68, 0)), ('slower', 14, 92, (56, 0)), ('slowest', 9, 92, (36, 0)), ('stationary', 0, 10, None), ('retrograde', -6, 64, (16, 16)), ('stationary', 0, 10, None), ('slow', 9, 92, None), ('faster', 14, 92, None), ('fastest', 17, 92, None)]),
              Saturn=((17, 1378, 1, 19333), [('direct', 2, 84, (7, 7)), ('stationary', 0, 33, None), ('retrograde', -1, 110, (4, 18)), ('stationary', 0, 33, None), ('direct', 2, 84, None)]),
              Venus=((39, 38126, 49, 38126), [('fast', 28, 92, (112, 0)), ('slower', 27, 92, (108, 0)), ('slowest', 17, 45, (33, 6)), ('stationary', 0, 9, None), ('retrograde', -16, 9, (6, 6)), ('invisible, retrograde', -23, 5, (5, 0)), ('invisible, retrograde', -23, 5, (5, 0)), ('retrograde', -16, 9, None), ('stationary', 0, 9, None), ('slow', 17, 45, None), ('faster', 27, 92, None), ('fastest', 28, 92, None)]),
              Mercury=((14, 37115, 30, 37115), [('fast', 29, 23, (29, 0)), ('slow', 20, 8, (6, 22)), ('stationary', 0, 2, None), ('retrograde', -11, 2, (0, 22)), ('invisible, retrograde', -23, 8, (8, 0)), ('invisible, retrograde', -23, 8, (8, 0)), ('retrograde', -11, 2, None), ('stationary', 0, 2, None), ('slow', 20, 8, None), ('fast', 29, 23, None)]))
CYCLE = dict(Jupiter=(398, 35664, 33, 25215), Mars=(780, 1216, 414, 30258), Saturn=(378, 2756, 12, 31798), Venus=(583, 36761, 583, 36761), Mercury=(115, 34739, 115, 34739))
def planets():
    for p, (inv, st) in STAGES.items():
        P = F(RATEP[p], JF); d, q, a, b = CYCLE[p]; eq(p + ': period', (d, q), (int(P), P % 1 * JF))
        days = 2 * (inv[0] + F(inv[1], JF)) + sum(s[2] for s in st); arc = 2 * (inv[2] + F(inv[3], JF)) + sum(F(s[1] * s[2], 23) for s in st)
        eq(p + ': all stages together, days', P, days); eq(p + ': all stages together, du', a + F(b, JF), arc); eq(p + ': arc = days of the period' + (' less the circle' if p in ('Jupiter', 'Saturn', 'Mars') else ''), a + F(b, JF), P - (CIRCLE if p in ('Jupiter', 'Saturn') else 0) - (CIRCLE if p == 'Mars' else 0))
        for s in st:
            if s[3]: eq('%s: %s, %d days' % (p, s[0], s[2]), s[3], divmod(abs(s[1]) * s[2], 23))
    eq('Mars: less one circle', (49, 19809), (int(F(RATEP['Mars'], JF) - 2 * CIRCLE), (F(RATEP['Mars'], JF) - 2 * CIRCLE) % 1 * JF)); eq('Venus: less one circle', (218, 26312), (int(F(RATEP['Venus'], JF) - CIRCLE), (F(RATEP['Venus'], JF) - CIRCLE) % 1 * JF))
    eq('Venus: one conjunction', (291, 38126), (int(F(RATEP['Venus'], 2 * JF)), F(RATEP['Venus'], 2 * JF) % 1 * JF)); eq('Mercury: one conjunction', (57, 37115), (int(F(RATEP['Mercury'], 2 * JF)), F(RATEP['Mercury'], 2 * JF) % 1 * JF))

# ---------------------------------------------------------------- 3. the rules
def solstice(N): x = N * YEAR; return int(x), int(x % 1 * JF)                       # days from the epoch, Lesser Remainder
def first_month(N): m, r = divmod(N * ZY, ZS); return m, r                        # accumulated months, Intercalary Remainder
def new_moon(m): return divmod(m * YF, RF)                                       # accumulated days, Lesser Remainder
def full_moon(m): x = m * MONTH + MONTH / 2; return int(x), x % 1 * RF            # Lesser Remainder with its quarters
def anomaly(d, r): x = (F(d) + F(r) / RF) % ANOM; return int(x), x % 1                 # days gone in the table of the Moon's motion, at the moment of the syzygy
def ahead(k, f): return ACC[k] + f * TF * RATE[k] * (1 if k < 14 else 1)           # 盈縮積分 at that moment
def true_time(d, r): k, f = anomaly(d, r); y = F(r) - ahead(k, f) / CHA[k]; return d + y / RF       # 定小餘: true new or full moon, days from the epoch
def node(d, r): x = (F(d) + F(r) / RF) % DRAC; return ('yang' if x < DRAC / 2 else 'yin'), x % (DRAC / 2)
def eclipse(d, r): L = (MONTH - DRAC) / 2; s, x = node(d, r); return x <= L or x >= DRAC / 2 - L
def latitude(d, r): s, x = node(d, r); k = int(x); return (F(LSUM[k]) + (x - k) * LRATE[k]) / 12 * (-1 if s == 'yang' else 1)      # du, north +
def lodge(x):   # position from 1 du of Xu
    x = F(x) % CIRCLE
    for z, e, w in LODGES:
        if x < w or z == '女': return z, e, x
        x -= w
def next_conjunction(p, N): d = new_moon(first_month(N)[0])[0]; return d + F(RATEP[p] - (d * JF) % RATEP[p], JF)       # days from the epoch
def terms(N): return [N * YEAR + YEAR * k / 24 for k in range(25)]
def month_names(N):     # months from the Astronomical First Month to the next, the month without a medial qi is the intercalary one
    m0 = first_month(N)[0]; m1 = first_month(N + 1)[0]; T = terms(N); mid = [int(T[2 * k]) for k in range(13)]; L = []; num = 10; leap = m1 - m0 == 13; used = False
    for m in range(m0, m1):
        a, b = new_moon(m)[0], new_moon(m + 1)[0]; has = any(a <= x < b for x in mid)
        if not has and leap and not used: L.append((m, -(num % 12 or 12))); used = True
        else: num += 1; L.append((m, num if num <= 12 else num - 12))
    return L

# ---------------------------------------------------------------- the sky
LON = 118.8 / 360; D = np.pi / 180
def delta_t(jd): u = (2000 + (jd - 2451545) / 365.25) / 100; return (10583.6 - 1014.41 * u + 33.78311 * u**2 - 5.952053 * u**3 - .1798452 * u**4 + .022174192 * u**5 + .0090316521 * u**6) / 86400
def sun(t):
    T = (t - 2451545) / 36525; M = (357.52911 + 35999.05029 * T - .0001537 * T * T) * D
    return (280.46646 + 36000.76983 * T + .0003032 * T * T + (1.914602 - .004817 * T - .000014 * T * T) * np.sin(M) + (.019993 - .000101 * T) * np.sin(2 * M) + .000289 * np.sin(3 * M) - .00569) % 360
def moon(t):
    p = erfa.moon98(t, 0.)['p']; g, ph, ps, ep = erfa.pfw06(t, 0.); q = erfa.rz(-ps, erfa.rx(ph, erfa.rz(g, erfa.ir()))) @ p; r = np.sqrt(q @ q); return (np.arctan2(q[1], q[0]) / D) % 360, np.arcsin(q[2] / r) / D, r * 149597870.7
wrap = lambda x: (x + 180) % 360 - 180
def root(f, t, rate, w=.05):
    for _ in range(12): t -= f(t) / rate
    a, b = t - w, t + w; s = f(a) < 0
    for _ in range(50): c = (a + b) / 2; a, b = (c, b) if (f(c) < 0) == s else (a, c)
    return (a + b) / 2
EPOCH = None    # Julian day number of the first midnight-to-midnight day of the High Epoch
def local(t): return t - delta_t(t) + LON + .5 - EPOCH           # terrestrial time as a Julian day -> days from the epoch, local time of Jiankang
def tt(x): jd = float(x) + EPOCH - .5 - LON; return jd + delta_t(jd)
def syzygy(x, ph): return local(root(lambda t: wrap(moon(t)[0] - sun(t) - ph), tt(x), 12.19))
def crossing(x, L): return local(root(lambda t: wrap(sun(t) - L), tt(x), .9856))
def lunar_eclipse(x):  # full moon near day x: time of greatest eclipse (local days), umbral magnitude, latitude of the Moon
    x = syzygy(x, 180); T = np.arange(-.25, .25, 1 / 1440); best = None
    for s in T:
        t = tt(x) + s; l, b, R = moon(t); L = sun(t); q = np.arccos(np.clip(np.cos(b * D) * np.cos((l - L - 180) * D), -1, 1)) / D
        if best is None or q < best[0]: best = (q, t, R, b)
    q, t, R, b = best; par = np.arcsin(6378.14 / R) / D; sm = np.arcsin(1737.4 / R) / D; um = 1.02 * (.998340 * par + .00244 - .2666); return local(t), (um + sm - q) / (2 * sm), b
def helio(np_, t): return erfa.plan94(t, 0., np_)['p']
NP = dict(Mercury=1, Venus=2, Mars=4, Jupiter=5, Saturn=6)
def elong(p, t):
    e = helio(3, t); v = helio(NP[p], t) - e; s = -e; eps = 23.4392911 * D; L = lambda u: np.arctan2(u[1] * np.cos(eps) + u[2] * np.sin(eps), u[0]) / D; return wrap(L(v) - L(s)), np.linalg.norm(v), np.linalg.norm(s)
def true_conjunction(p, x):  # nearest conjunction to day x (superior for Venus and Mercury)
    best = None; T = np.arange(-60, 60, .5); prev = None
    for s in T:
        t = tt(x) + s; e, r, R = elong(p, t)
        if prev is not None and prev[1] * e < 0 and abs(prev[1] - e) < 20 and (r > R):
            z = s - .5 * e / (e - prev[1])
            if best is None or abs(z) < abs(best): best = z
        prev = (s, e)
    return None if best is None else float(x) + best
def jd_date(j):
    b = j + 1524; c = int((b - 122.1) / 365.25); d = int(365.25 * c); e = int((b - d) / 30.6001); dd = b - d - int(30.6001 * e); m = e - 1 if e < 14 else e - 13; y = c - 4716 if m > 2 else c - 4715
    return '%d %s %d' % (dd, 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[m - 1], y)
def when(x): x = float(x); d = int(x); return '%s, %s, %05.2f ke' % (jd_date(EPOCH + d), PY[d % 60], (x - d) * 100)
def hm(h): h = float(h); s = '-' if h < 0 else '+'; m = round(abs(h) * 60); return '%s%d h %02d' % (s, m // 60, m % 60)

def MEASURED():     # the shadows of passage 29, beside the table
    global EPOCH; sv = EPOCH; EPOCH = -17080189; o = []
    d0 = new_moon(first_month(51938)[0] - 1)[0] + 9; d1 = new_moon(first_month(51938)[0])[0] + 24; z0 = 51938 * float(YEAR)
    for d, lab, m in ((d0, 'month 10, day 10', 10.775), (d1, 'month 11, day 25', 10.8175), (d1 + 1, 'month 11, day 26', 10.75)):
        t = tt(d + .5); dec = np.arcsin(np.sin(erfa.obl06(t, 0.)) * np.sin(sun(t) * D)) / D; k = abs(d + .5 - z0) / float(YEAR / 24); i = int(k); tab = (SHADOW[i] + (k - i) * (SHADOW[i + 1] - SHADOW[i])) / 100
        o.append('%s = %s: measured %.3f, calculated for Jiankang (32.06 degrees north) %.2f, for 34.5 degrees %.2f, the table between its terms %.2f' % (lab, jd_date(EPOCH + d), m, 8 * np.tan((32.06 - dec) * D), 8 * np.tan((34.5 - dec) * D), tab))
    EPOCH = sv; return '\nThe shadows of 461 in passage 29, in chi: ' + '; '.join(o) + '. Zu measured at the capital; the table of the system holds for a place farther north.'
def main():
    global EPOCH
    say('# The system of 462, calculated\n'); say('Written by `calculation/system_462.py`; the methods are described at its head. Differences are system less sky: plus means that the system is late.\n')
    constants(); planets(); bad = [c for c in CHECK if not c[3]]
    say('## 1. The numbers of the rules\n'); say('%d numbers of the rules and of the planets were derived from the constants; %d agree.' % (len(CHECK), len(CHECK) - len(bad)) + (' Not: %s' % bad if bad else ''))
    sh = lambda v: ' / '.join(str(x) for x in v) if isinstance(v, tuple) else str(v)
    table(['number', 'text', 'from the constants', ''], [(w, sh(p), sh(v), 'yes' if o else 'NO') for w, p, v, o in CHECK])
    say('## 2. The tables\n'); n, B = tables(); say('%d cells compared with the two manuscripts, %d differ from the calculation:' % (n, len(B)))
    table(['table', 'row', 'column', 'manuscripts', 'calculated'], [(a, b, c, g, w) for a, b, c, g, w in B])
    say('How the columns follow from one another. Moon: with \\(v_k\\) the motion of day k in 391sts of a du (17 to one 23rd) and the average \\(\\bar v = %.6f\\), the sum before day k+1 is \\(3939\\,(v_1+\\dots+v_k-k\\bar v)\\), rounded; all 28 sums come out to the last digit. The rate is the daily change divided by 26,377; in the last day it is 1,082,379/14,631 = 73.98, so that the sum returns to zero at the end of the period. Stars: with a day of d ke the dusk star stands \\((365.26459\\,d-(100-d))/200+1\\) du east of the place of the Sun at midnight, the dawn star 365.26459 less that number plus 1; rounded to 23rds, all 48 figures come out.' % float(MEAN))
    say('\nLargest sum %s = %.3f du = %.2f degrees ahead or behind; the true inequality at new and full moon is about 5.0 degrees. Largest latitude 72/12 = 6 du = %.2f degrees; true 5.0 to 5.3.' % ('{:,}'.format(max(ACC)), max(ACC) / 39 / JF, max(ACC) / 39 / JF * 360 / float(CIRCLE), 6 * 360 / float(CIRCLE)))
    # shadows
    say('\nShadows of a gnomon of 8 chi: 13 chi and 1.5 chi give %.2f and %.2f degrees from the zenith, so a latitude of %.2f degrees and an obliquity of %.2f. That is the region of Luoyang (34.6), not the capital Jiankang (32.1).' % (np.arctan(13 / 8) / D, np.arctan(1.5 / 8) / D, (np.arctan(13 / 8) + np.arctan(1.5 / 8)) / 2 / D, (np.arctan(13 / 8) - np.arctan(1.5 / 8)) / 2 / D))
    say(MEASURED())
    say('\nThe sum of the two star columns is 365.26459 + 1 = 366 du and 6.09 fractions. The modern edition (the text on Chinese Wikisource, note to Major Cold) takes 366 du 6 as a rule for every line and changes the fractions of six figures against, by its own account, all old editions: 280 du 6 to 5 (Major Cold, Lesser Snow), 273 du 7 to 6 (Rain Water, Descent of Frost), 255 du 4 to 3 (Grain Rain, End of Heat). The formula, rounded for each star by itself, gives the old figures: 280 du 5.56, 273 du 6.50, 255 du 3.51. The old fractions are right (our manuscripts have them too, except for a 10 instead of 7 at Rain Water). In the Moon’s table it leaves 6,901,495 on day 24, which must be 6,911,495, and prints 3,090,302 on day 13, where the manuscripts rightly have 3,090,303.')
    # epoch
    N = 463 + 51476; d = solstice(N)[0]; j = 1890157; EPOCH = next(e for e in range(j - d - 30, j - d + 30) if (e + 49) % 60 == 0)
    say('\n## 3. Winter solstice\n'); say('The epoch day is Julian day %d (jiazi).' % EPOCH); rows = []
    for y in (461, 462, 463):
        N = y + 1 + 51476; x = N * YEAR; s = crossing(x, 270); rows.append((y, N, when(x), when(s), hm((float(x) - s) * 24)))
    table(['December', 'elapsed years', 'system', 'sky (Sun at 270 degrees)', 'difference'], rows)
    x = 51938 * YEAR; say('Place of the Sun at the solstice of 461 by the rule: %s %.2f du. ' % (lodge(x)[1], float(lodge(x)[2])) + 'Remainders for the solstice of December 462: Greater %d, Lesser %s.' % (solstice(51939)[0] % 60, '{:,}'.format(solstice(51939)[1])))
    e = []
    for y in range(400, 526, 5): N = y + 1 + 51476; e.append((float(N * YEAR) - crossing(N * YEAR, 270)) * 24)
    say('\nOver the years 400 to 525 the difference goes from %s to %s.' % (hm(e[0]), hm(e[-1])))
    # months
    say('\n## 4. New moons of 462 and 463\n'); rows = []
    for N in (51938, 51939, 51940):
        for m, k in month_names(N):
            d, r = new_moon(m); y = N - 51476
            civ = y - 1 if (k in (11, 12, -11, -12) and m - first_month(N)[0] < 4) else y
            t = true_time(d, r); s = syzygy(d + r / RF, 0); 
            if 462 <= civ <= 463 or civ == 461 and k == 11 or civ == 461 and k == 12: rows.append(('%d, month %s%d' % (civ, 'intercalary ' if k < 0 else '', abs(k)), 'long' if new_moon(m + 1)[0] - d == 30 else 'short', when(d + F(r, RF)), when(t), when(s), hm((d + r / RF - s) * 24), hm((float(t) - s) * 24)))
    say('Intercalary Remainders: ' + '; '.join('%d: %d%s' % (N - 51476, first_month(N)[1], (', the division puts the intercalary month after month %d, the medial qi put it after month %d' % (((ZS - first_month(N)[1]) // RUN + 9) % 12 + 1, next(((abs(k) for m, k in month_names(N) if k < 0)), 0))) if first_month(N)[1] >= 247 else '') for N in range(51936, 51945)) + '. Neither 462 nor 463 has an intercalary month.')
    table(['month', '', 'mean new moon', 'with the Moon’s table', 'sky', 'mean less sky', 'corrected less sky'], rows)
    m0 = first_month(51476 + 450)[0]; A = []; C = []; E = []; G = []
    for m in range(m0, m0 + 309):
        d, r = new_moon(m); s = syzygy(d + r / RF, 0); A.append((d + r / RF - s) * 24); t = float(true_time(d, r)); C.append((t - s) * 24); E.append(int(t) == int(s)); G.append(d == int(s))
    f = lambda q: 'average %s, spread %.2f h, largest %.1f h' % (hm(np.mean(q)), np.std(q), max(abs(np.array(q)))); say('All 309 new moons of 450 to 474. Mean new moon: %s. With the Moon’s table: %s; the civil day is right for %d of 309 (mean new moon: %d). What is left is mostly the uneven motion of the Sun, which the system does not know.' % (f(A), f(C), sum(E), sum(G)))
    # eclipses
    say('\n## 5. The four lunar eclipses of passage 23\n'); rows = []; R2 = []
    for lab, y, mon, obs, sunobs in (('Yuanjia 13, month 12, day 16', 437, 12, 'middle of the night, total', ('牛', 6)), ('Yuanjia 14, month 5, day 15', 437, 5, 'fourth watch, total', ('井', 30)), ('Yuanjia 28, month 8, day 15', 451, 8, 'fourth watch', ('角', 2)), ('Daming 3, month 9, day 15', 459, 9, 'second watch, total', ('氐', 12))):
        N = y + 51476; m = next(m for m, k in month_names(N) if k == mon); d, r = full_moon(m); x = d + r / RF; t = true_time(d, r); g, mag, b = lunar_eclipse(x); s, nd = node(d, r); lo = lodge(t)
        L = (MONTH - DRAC) / 2; dist = min(nd, DRAC / 2 - nd); first = new_moon(m)[0]
        rows.append((lab, obs, when(g), '%.2f' % mag, when(t), hm((float(t) - g) * 24), 'yes' if eclipse(d, r) else 'no', '%.2f d of %.2f' % (float(dist), float(L)), '%d' % (int(t) - first + 1)))
        z, e2, q = lodge(int(t)); q2 = lodge(t); R2.append((lab, '%s, du %d' % (dict((a, b) for a, b, _ in LODGES)[sunobs[0]], sunobs[1]), '%s %.2f' % (q2[1], float(q2[2])), '%d' % (int(q2[2]) + 1)))
    table(['date in the text', 'observed', 'greatest eclipse, today’s calculation', 'magnitude', 'full moon of the system (corrected)', 'difference', 'eclipse predicted', 'distance from the node', 'day of the system’s month'], rows)
    say('Zu calls the first, second, and fourth total (盡) and the third only an eclipse; the calculated magnitudes agree. The first was at about twenty to eight in the evening, in the first watch (甲夜); the manuscripts have “middle of the night” (中夜), and the modern edition corrects this to 甲夜 on the same ground.\n')
    say('The place of the Sun at these moments by the rules, beside the place that Zu derives from the observed Moon:'); table(['date', 'Zu, from the Moon', 'by the rules (du completed)', 'that is du number'], R2)
    hit = miss = false = 0; total = 0
    for m in range(first_month(51476 + 430)[0], first_month(51476 + 480)[0]):
        d, r = full_moon(m); p = eclipse(d, r); x = float(d + r / RF); tru = syzygy(x, 180); l, b, R_ = moon(tt(tru)); mag = lunar_eclipse(x)[1] if abs(b) < 1.8 else -9; total += 1
        hit += p and mag > 0; miss += (not p) and mag > 0; false += p and mag <= 0
    say('Test over 50 years (430 to 479, %d full moons), counting every eclipse of the Moon wherever on Earth it was visible: there were %d eclipses in the full shadow. The rule announces %d of them, misses %d, and announces %d more where the Moon only touched the half-shadow or passed beside it. The limit, %.2f days or about %.1f degrees from the node, is a little wide.' % (total, hit + miss, hit, miss, false, float((MONTH - DRAC) / 2), float((MONTH - DRAC) / 2 / DRAC * 360)))
    # planets
    say('\n## 6. The planets\n'); ty = dict(Mercury=5381016286.88982, Venus=2106641364.33548, Earth=1295977422.83429, Mars=689050774.93988, Jupiter=109256603.77991, Saturn=43996098.55732); rows = []
    for p in ('Jupiter', 'Mars', 'Saturn', 'Venus', 'Mercury'):
        P = float(F(RATEP[p], JF)); M = 1296000 / abs(ty[p] - ty['Earth']) * 365250; dif = P - M; rows.append((p, '{:,}'.format(RATEP[p]), '%.5f' % P, '%.5f' % M, '%+.5f d = %s' % (dif, hm(dif * 24)), '%.1f d' % (dif * 365.2422 * 100 / P)))
    table(['planet', 'rate', 'synodic period of the system, days', 'today, days', 'difference', 'error after 100 years'], rows); rows = []
    for p in ('Jupiter', 'Mars', 'Saturn', 'Venus', 'Mercury'):
        x = next_conjunction(p, 51939); c = true_conjunction(p, x); inv = STAGES[p][0]; rows.append((p, jd_date(EPOCH + int(x)), '%s %d' % (lodge(x)[1], int(lodge(x)[2]) + 1), jd_date(EPOCH + int(c)) if c else '-', '%+.1f d' % (float(x) - c) if c else '-'))
    say('First conjunction with the Sun after the first new moon of the astronomical year 463 (for Venus and Mercury the one behind the Sun):'); table(['planet', 'system', 'lodge', 'sky', 'system less sky'], rows); rows = []
    for p in ('Jupiter', 'Mars', 'Saturn', 'Venus', 'Mercury'):
        P = F(RATEP[p], JF); q = []; x = next_conjunction(p, 51476 + 400); n = 0
        while x < float(51476 + 525) * float(YEAR):
            c = true_conjunction(p, x)
            if c is not None: q.append((float(x) - c, (float(x) - 51476 * float(YEAR)) / float(YEAR)))
            x += P
        a = np.array(q); near = a[(a[:, 1] > 440) & (a[:, 1] < 485)]; rows.append((p, len(a), '%+.1f d' % near[:, 0].mean(), '%.1f d' % near[:, 0].std(), '%+.1f to %+.1f d' % (near[:, 0].min(), near[:, 0].max()), '%+.1f d' % a[a[:, 1] < 420][:, 0].mean(), '%+.1f d' % a[a[:, 1] > 505][:, 0].mean()))
    say('All conjunctions from 400 to 525. The spread comes from the elliptical orbits, which the system leaves out; the average shows how well the starting points are set.'); table(['planet', 'number', 'average 440-485', 'spread', 'range', 'average 400-420', 'average 505-525'], rows)
    sid = dict(Jupiter=(CIRCLE, 33 + F(25215, JF)), Saturn=(CIRCLE, 12 + F(31798, JF)), Mars=(CIRCLE, 414 + F(30258, JF))); mod = dict(Jupiter=4332.589, Saturn=10759.23, Mars=686.980)
    table(['planet', 'time for one circle through the stars by the system, days', 'years', 'today, days'], [(p, '%.2f' % float(F(RATEP[p], JF) * CIRCLE / a), '%.4f' % float(F(RATEP[p], JF) * CIRCLE / a / YEAR), '%.2f' % (1296000 / ty[p] * 365250)) for p, (c, a) in sid.items()])
    say('Jupiter passes through one station of twelve in %.5f years, so it gains a whole station in %.2f years, that is in %.2f circles: the “seven circles” of passage 36.' % ((lambda T: (T / 12, 1 / (12 / T - 1), 1 / (12 / T - 1) / T))(float(F(RATEP['Jupiter'], JF) * CIRCLE / sid['Jupiter'][1] / YEAR))))
    (HERE / 'system_462_report.md').write_bytes(('\n'.join(OUT) + '\n').encode('utf-8')); print('\n'.join(OUT))
if __name__ == '__main__': main()
