# -*- coding: utf-8 -*-
"""The last round on the text of Minggatu: one wording for one thing, Latin letters for the points of the figures, paragraphs, headings, and the calls of the figures.
Reads before_edit/ (the state of the helper: translation.tsv, notes.tsv, readings.tsv, glossary.tsv, sections.tsv, tables.json); writes pieces.tsv, notes.tsv, readings.tsv, glossary.tsv, sections.tsv, tables.json in this folder.
  python -B -X utf8 edit.py          Claude Opus 5.6 at effort max, 30 December 2026"""
import csv, json, re, sys; from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8'); W = Path(__file__).resolve().parent; Q = W / 'before_edit'; sys.path.insert(0, str(W)); sys.dont_write_bytecode = True
import figs
rd = lambda p: [r for r in csv.reader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r]
def wr(p, R): Path(p).write_text('\n'.join('\t'.join(str(x).replace('\n', '\\n') for x in r) for r in R) + '\n', encoding='utf-8', newline='\n')
MISS = []
# ---- words put right by hand, piece by piece (before the general rules)
FIX = {
 'P001': [('what Master Du Demei of the Far West composed', 'what Jartoux, Master Du Demei of the Far West, composed')],
 'P004': [('that Master Du Demei had swift methods', 'that Jartoux had swift methods'), ('took Master Du\'s three methods', 'took Jartoux\'s three methods'), ('dismissed Du\'s rules', 'dismissed Jartoux\'s rules'), ('adding detailed diagrams and explanations', 'adding detailed figures and explanations'), ('three methods—finding', 'three methods (finding'), ('versed sine from the arc—extended', 'versed sine from the arc), extended')],
 'P002': [('their kindred arts—is that not', 'their kindred arts. Is that not'), ('in flourishing numbers—that is my hope', 'in flourishing numbers: that is my hope')],
 'P005': [('clear all at once—truly a method', 'clear all at once: truly a method')],
 'P122': [('holding metropolitan-graduate rank—namely Master', 'holding metropolitan-graduate rank, namely Master'), ('with a third-rank stipend—were joined', 'with a third-rank stipend, were joined')],
 'P124': [('that Westerners cannot attain—in truth', 'that Westerners cannot attain, in truth'), ('the celestial element unity—differing', 'the celestial element unity, differing'), ('to find logarithms—replacing multiplication and division with addition and subtraction—is', 'to find logarithms, which replaces multiplication and division with addition and subtraction, is'), ('continued proportions—chords taking the even-numbered terms and sagittas taking the odd-numbered terms—while', 'continued proportions, chords taking the even-numbered terms and sagittas taking the odd-numbered terms, while')],
 'P017': [('the radius—the first term of that continued proportion—and', 'the radius, the first term of that continued proportion, and')], 'P019': [('the radius—the first term of that continued proportion—and', 'the radius, the first term of that continued proportion, and')],
 'P032': [('As in the diagram (taking one-eighth of the sphere)', 'In the figure (which takes one-eighth of the sphere)')],
 'P042': [('When the Master first heard of the methods of Du of the Far West', 'When the Master first heard of the methods of Jartoux of the Far West'), ('as the explanation thereof — is this not indeed obtaining', 'as the explanation thereof; is this not indeed obtaining'), ('without exhausting its utility — truly what is meant by saying', 'without exhausting its utility. That is truly what is meant by saying'), ('Illustrated Explanations, Part 1. Illustrated Explanations for Finding Arc, Versed Sine, and Chord from One Another. Among', 'Illustrated Explanations, Part 1. Illustrated explanations for finding arc, versed sine, and chord from one another. Among')],
 'P054': [('As in the further diagram (Jiankong notes: This diagram is', 'As in the further figure (Jiankong notes: This figure is')],
 'P068': [('found earlier in the third entry — 10 times', 'found earlier in the third entry, namely 10 times'), ('of the 16th term — and skip each up', 'of the 16th term, and skip each up'), ("take the 10-part arc full-chord term-expression's 4th-term aggregate fractional coefficient, 165,", 'take the 4th-term aggregate fractional coefficient, 165, of the full-chord term-expression of the 10-part arc,'), ('of the 4th term — minus 198,000', 'of the 4th term, that is, minus 198,000'), ('of the 16th term — which yields this exact quantity', 'of the 16th term; this yields the exact quantity')],
 'P069': [('of the 6th term — minus 33,000,000', 'of the 6th term, that is, minus 33,000,000'), ('of the 16th term — directly yields the additive', 'of the 16th term, directly yields the additive'), ('of the 8th term — minus 4,620', 'of the 8th term, that is, minus 4,620'), ('of the 16th term — directly yields the subtractive', 'of the 16th term, directly yields the subtractive')],
 'P074': [('to establish a method — and in that sense, it is not that they cannot be unified after all!', 'to establish a method, and in that sense it is not so that they cannot be unified.'), ('of the whole 4th term — save only', 'of the whole 4th term, save only'), ('of the whole 4th term — yet', 'of the whole 4th term, yet'), ('alone could fathom!', 'alone could fathom.')],
 'P075': [('leaving the exact integer 24 parts!', 'leaving the exact integer 24 parts.'), ('by which they can be unified!', 'by which they can be unified.')],
 'P079': [('denominators — which from the 6th term onward accumulate one upon another — the', 'denominators, which from the 6th term onward accumulate one upon another, the'), ('is effortless indeed!', 'is effortless indeed.')],
 'P080': [('division by 15 — advancing', 'division by 15, advancing'), ('ease of memorization!', 'ease of memorization.')],
 'P081': [('term-expressions — a marvel of cyclical', 'term-expressions: a marvel of cyclical'), ('of the 2-part arc!', 'of the 2-part arc.')],
 'P083': [('second column — starting from the second column because the first column is always 1 and has no denominator — while', 'second column, starting from the second because the first column is always 1 and has no denominator, while'), ('multiply and divide — or solely multiply without dividing — by', 'multiply and divide, or multiply only, by')],
 'P085': [('above every term — which', 'above every term, which')], 'P086': [('above every term — which', 'above every term, which')],
 'P070': [('Both its geometric diagram explanation and its step-by-step algorithm are the same as before', 'Both the explanation by a figure and the calculation step by step are the same as before')],
 'P099': [('even this geometric diagram is omitted', 'even the figure is omitted')],
 'P071': [('each term of the third-entry 10-part arc full-chord term-expression was', 'each term of the third entry, the full-chord term-expression of the 10-part arc, was'), ('from the eighth entry of the previously found 100-part arc full-chord term-expression', 'from the eighth entry of the full-chord term-expression of the 100-part arc, found before,')],
 'P072': [('from the eighth entry of the previously found 1,000-part arc full-chord term-expression', 'from the eighth entry of the full-chord term-expression of the 1,000-part arc, found before,')],
 'P003': [("'The three areas of the ring field'", '"The three areas of the ring field"'), ('to circumference 3.125—all of these', 'to circumference 3.125: all of these')],
 'P040': [('Part 1 of the Thorough Investigation of Calendrical Phenomena', 'Part 1 of the *Thorough Investigation of Calendrical Phenomena*')],
 'P043': [('Essential Principles of Mathematical Pattern', '*Essential Principles of Mathematical Pattern*')],
 'P045': [('Jade Mirror of the Four Elements', '*Jade Mirror of the Four Elements*')],
 'P089a': [('40-9 is 7 squared', '49 is 7 squared'), ('is 13 squared — their square roots all increase successively by 2!', 'is 13 squared: their square roots all increase successively by 2.')],
 'P089b': [('as explained by the diagram on the left. In the diagram,', 'as the figure on the left explains. In the figure,'), ('chord of the arc 乙庚戊!', 'chord of the arc 乙庚戊.')],
 'P090': [('as the first term of proportion!', 'as the first term of proportion.'), ('in succession — which means', 'in succession, which means'), ('proportional step!', 'proportional step.')],
 'P091': [('adding 丙子 — which equals 癸寅 — yields', 'adding 丙子, which equals 癸寅, yields')],
 'P092': [('the 1-part sub-arc versed sine — 1/2 of the 3rd term — as a 3rd term, and the first entry — 2/2 of the 3rd term — also', 'the versed sine of the 1-part arc (1/2 of the 3rd term) as a 3rd term, and the first entry (2/2 of the 3rd term) also')],
 'P094': [('(卯午) — or equivalently, shift', '(卯午); or, equivalently, shift'), ('4-part whole arc) — as the quantity to be subtracted; subtracting this from', '4-part whole arc). This is the quantity to be subtracted; subtracting it from'), ('once 丁午 — which equals 庚壬 — is found', 'once 丁午, which equals 庚壬, is found')],
 'P095': [('and the 2-part and 3-part arc versed sines (丁壬 and 戊癸)', 'and the versed sines of the 2-part arc and the 3-part arc (丁壬 and 戊癸)'), ('subtract the preceding 2-part arc versed-sine (丑辰, namely 丁壬, which equals 未酉) term-expression — 4/2', 'subtract the preceding term-expression for the versed sine of the 2-part arc (丑辰, namely 丁壬, which equals 未酉), 4/2'), ('minus 2/2² of the 5th term — obtaining 14/2', 'minus 2/2² of the 5th term, obtaining 14/2')],
 'P096': [('and the 3-part and 4-part arc versed sines (丙壬 and 丁癸)', 'and the versed sines of the 3-part arc and the 4-part arc (丙壬 and 丁癸)'), ('subtract the 3-part arc versed-sine (丙壬, which equals both 丑申 and 巳午) term-expression — 9 parts', 'subtract the term-expression for the versed sine of the 3-part arc (丙壬, which equals both 丑申 and 巳午), 9 parts'), ('plus 4 parts of the 7th term — obtaining 23', 'plus 4 parts of the 7th term, obtaining 23')],
 'P097': [('the 5-part arc — which is 1/2 of the whole arc — 丙己', 'the 5-part arc, which is 1/2 of the whole arc, 丙己')], 'P098': [('the 10-part arc — which is 1/10 of the whole arc — the', 'the 10-part arc, which is 1/10 of the whole arc, the')],
 'P102': [('(both found in the preceding problems), Question: What is', '(both found in the preceding problems), what is')],
 'P110': [('divides by 16 — advancing', 'divides by 16, advancing')],
 'P111': [('one stops — which is the 3rd term', 'one stops; this is the 3rd term'), ('the arc length itself!', 'the arc length itself.')],
 'P114': [('whole 3rd term — namely the 3rd term whose 2nd term is the arc length — while', 'whole 3rd term, namely the 3rd term whose 2nd term is the arc length, while')],
 'P116b': [('as explained in the diagram below. As in the diagram, let', 'as the figure below explains. In the figure, let')],
 'P123': [("Master Du's original rules", "Jartoux's original rules"), ('in three books—upper, middle, and lower—interpreting', 'in three books, upper, middle, and lower, interpreting'), ('in an instant—truly ever', 'in an instant: truly ever')], 'P125': [('in the tables of the eight lines!', 'in the tables of the eight lines.')],
}
ORD = dict(zip(range(1, 21), 'first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth'.split()))
NUM = {'1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine', '10': 'ten', '100': 'hundred', '1,000': 'thousand', '10,000': 'ten-thousand'}
def words(s, table=False):      # one wording for one thing
    s = s.replace(' — each being a 1-part sub-arc — ', ' (each is a 1-part arc); ')
    s = re.sub(r'(plus|minus), of the (\w+) term, ([\d,]+) parts', r'\1 \3 parts of the \2 term', s); s = s.replace('plus, of the 12th term, 402 and 3/5', 'plus 402 and 3/5 of the 12th term'); s = re.sub(r'and, of the (\w+) term, ([\d,]+) parts', r'and \2 parts of the \1 term', s)
    s = re.sub(r'\b((?:1|one)-part) sub-arc', r'\1 arc', s)
    A = r'((?:the |a |an )?)((?:third-entry )?[\w,]+-part (?:whole )?arc)'
    s = re.sub(r'\b' + A + r' (full-chord|versed-sine) term-expression( [\u3400-\u9fff]+)?', lambda m: 'the term-expression for the %s%s of the %s' % (m[3].replace('-', ' '), m[4] or '', m[2]), s)
    s = re.sub(r'\b(full-chord|versed-sine) term-expression(s?) of (the|a)\b', lambda m: 'term-expression%s for the %s of %s' % (m[2], m[1].replace('-', ' '), m[3]), s)
    s = re.sub(r'\b' + A + r' (versed sine|full chord)(?!-)( [\u3400-\u9fff]+)?', lambda m: 'the %s%s of the %s' % (m[3], m[4] or '', m[2]), s)
    s = re.sub(r'\b(10,000|1,000|100|\d{1,2})-part\b', lambda m: NUM.get(m[1], m[1]) + '-part', s)
    if not table: s = re.sub(r'\b(\d{1,2})(?:st|nd|rd|th)([ -])(term|entry)\b', lambda m: ORD[int(m[1])] + m[2] + m[3], s); s = re.sub(r'\b(\d{1,2})(?:st|nd|rd|th)\b', lambda m: ORD.get(int(m[1]), m[0]), s)
    s = re.sub(r'\bAs in the diagram,', 'In the figure,', s); s = s.replace('In the diagram,', 'In the figure,').replace('diagram', 'figure').replace('Diagram', 'Figure')
    s = s.replace('the the ', 'the ').replace('a the ', 'the '); return s
SUP = dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789'))
def frac(s):      # 2/16² and 5/(4·16³) become fractions whose whole denominator stands below the line
    den = lambda x: re.sub('([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: '^{%s}' % ''.join(SUP[c] for c in m[1]), x).replace('·', '\\cdot ').replace(',', '{,}')
    out = []
    for k, q in enumerate(re.split(r'(\\\(.+?\\\))', s)):
        if k % 2 == 0:
            q = re.sub(r'(?<![\d/,.\w)])(\d[\d,]*)/\((\d[\d·,⁰¹²³⁴⁵⁶⁷⁸⁹]*)\)', lambda m: '\\(\\tfrac{%s}{%s}\\)' % (m[1].replace(',', '{,}'), den(m[2])), q)
            q = re.sub(r'(?<![\d/,.\w)])(\d[\d,]*)/(\d+[⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: '\\(\\tfrac{%s}{%s}\\)' % (m[1].replace(',', '{,}'), den(m[2])), q)
        out.append(q)
    return ''.join(out)
def head(s):      # the head of a column: the fraction in one line, the name of the term below it
    m = re.fullmatch(r'\\\((\d+)/(.+?)\\\) (.+)', s)
    if not m: return s
    b = m[2][1:-1] if m[2].startswith('(') and m[2].endswith(')') else m[2]; q = [x.strip() for x in b.split('\\cdot')]
    if len(q) > 3: b = '\\mbox{\\shortstack{' + '\\\\[1pt]'.join('$' + ('\\cdot ' if i else '') + '\\cdot '.join(q[i:i + 3]) + '$' for i in range(0, len(q), 3)) + '\\rule[-2.4pt]{0pt}{2pt}}}'      # a long product stands in several lines
    return '\\(\\HFr{%s}{%s}\\)¶%s' % (m[1], b, m[3])
def cell(s): return re.sub(r'^(\[?)Entry (\d)', '\\1Entry\u00a0\\2', s)      # “Entry 3” is not parted
PT = re.compile('[%s]+' % ''.join(figs.LET))
def letters(s): return PT.sub(lambda m: '*' + ''.join(figs.LET[c] for c in m[0]) + '*', s)
# ---- headings that the print sets in columns of their own
HEAD = [r'\*Swift Methods for Circle-Division and Precise Rates\*, Book \d: [^.]+\.(?: Illustrated explanations for finding arc, versed sine, and chord from one another\.)?', r'Finding the Eight Trigonometric Lines from an Angular Measure\.', r'Finding Sides and Angles of (?:Plane Rectilinear|Spherical) Triangles from One Another\.', r'Finding the Term-expressions of the Full Chord of a Whole Arc from the Term-expressions of the Full Chord of a Sub-Arc\.', r'Finding the Versed-Sine Term-expression of a Whole Arc from the Versed-Sine Term-expression of a Sub-Arc\.',
 r'Explanation of the [Mm]ethods? for [Ff]inding [^.:]+[.:]', r'Explanation of the mutual use of [^:]+:', r'Method for finding the (?:circumference from|sine from|versed sine from|full chord from|sagitta from|arc length from)[^:]+:', r'Finding the sine and versed sine from the complementary arc:', r'Finding the given arc from the coversed sine and cosine:', r'Finding the sine and cosine by borrowing an arc(?= \()', r'Finding the arc length by borrowing a sine and cosine:', r'Table of Contents of \*Swift Methods[^*]+\*\.', r'Preface to \*Swift Methods[^*]+\*\.']
LOW = lambda x: x[0].lower() + x[1:] if '-' not in x else x.lower()
SMALL = {'Eight', 'Trigonometric', 'Lines', 'Angular', 'Measure', 'Sides', 'Angles', 'Plane', 'Rectilinear', 'Spherical', 'Triangles', 'One', 'Another', 'Term-expressions', 'Term-expression', 'Full', 'Chord', 'Whole', 'Arc', 'Sub-Arc', 'Versed-Sine', 'Versed', 'Sine', 'Method', 'Methods', 'Finding', 'Length', 'Full-Chord', 'Computational', 'Procedures', 'Practical', 'Applications'}
def headline(h):
    if h.startswith('*Swift') or h.startswith('Table') or h.startswith('Preface'): return '**' + h.replace('*', '') + '**'
    w = h.split(' '); return '**' + ' '.join([w[0]] + [LOW(x) if re.sub(r'[.:,]', '', x) in SMALL else x for x in w[1:]]) + '**'
# ---- figures: key, words before which the figure stands (English after the general rules, Chinese), piece
FIG = [('M054', 'P029b', 'In the figure, the triangle', '如圖甲乙丙形'), ('M059', 'P032', 'In the figure (which takes', '如圖【'), ('M065', 'P035', 'In the figure, 甲 is', '如圖甲爲赤極'), ('M066', 'P035', 'First use triangle', '先用丁辛子'), ('M068', 'P037', '', ''), ('M073', 'P039', 'In the figure, adding', '如圖以星距'), ('N006', 'P043', 'In the figure, 甲 is', '如圖甲爲圜心'), ('N027', 'P050b', '', ''), ('N037', 'P053b', '', ''), ('N038', 'P054', '', ''), ('N048', 'P057b', 'In the figure, 甲 is', '如圖甲爲圜心'), ('N053', 'P058', 'In the figure, 甲 is', '如圖甲爲圜心'), ('N055', 'P059', 'In the figure, 甲 is', '如圖甲爲圜心'), ('N058', 'P060', 'In the figure, 甲 is', '如圖甲爲圜心'),
 ('N062', 'P061b', 'In the figure, 甲 is', '如圖甲爲圜心'), ('N068', 'P064', 'In the figure, 甲 is', '如圖甲爲圜心'), ('N144', 'P089b', 'In the figure, 甲 is', '如圖甲爲圜心'), ('Q003', 'P091', 'In the figure, 甲 is', '如圖甲爲圜心'), ('Q008', 'P093', 'In the figure, 甲 is', '如圖甲爲圜心'), ('Q013', 'P094', 'In the figure, 甲 is', '如圖甲爲圜心'), ('Q017', 'P095', 'In the figure, 甲 is', '如圖甲爲圜心'), ('Q020', 'P097', 'In the figure, 甲 is', '如圖甲爲圜心'), ('Q023', 'P098', 'In the figure, 甲 is', '如圖甲爲圜心'), ('Q076', 'P116b', 'In the figure, let', '如圖甲爲圜心'), ('Q078', 'P117', 'In the figure, let', '如圖甲爲圜心'), ('Q080', 'P118b', 2, 2), ('Q083', 'P120', 'In the figure, let', '如圖甲爲圜心'), ('Q084', 'P121', '', '')]
ALWAYS = ('Suppose ', 'Method: ', 'In the figure', 'Another rule: ', 'To find the fractional', 'Accordingly, we establish', 'Having obtained', 'End of Book', 'We therefore formulate', 'As in the further figure', 'First use triangle', 'Given the ', 'Given a ', '**')
OFTEN = ('Next, ', 'Again, ', 'Now ', 'Furthermore, ', 'Thus ', 'Note: ', 'Likewise ', 'Therefore', '(Jiankong notes:', 'Because ', 'Setting out ', 'Doubling ', 'Consequently', 'Moreover, ', 'From ', 'When ', 'Thinking ', 'Yet ', 'Here ', 'Before ', 'Formerly', 'Likewise,', 'Prolong ', 'Separately ', 'Taking ', 'For ', 'If ', 'Reflecting ', 'At ', 'Some ', 'In ', 'Extending ', 'Laying ', 'By ')
def paragraphs(t, inside=False):      # breaks before the words above, outside brackets, when enough has been said
    out = []
    for block in t.split('\n'):
        if block.strip().startswith('@') or len(block) < 420: out.append(block); continue
        start = 0; depth = 0; i = 0; L = []
        while i < len(block):
            c = block[i]
            if c == '(':
                depth += 1
            elif c == ')': depth -= 1
            if c == ' ' and i and re.search(r'[.?!:;]["”*)]*$', block[max(0, i - 4):i]) and depth <= (1 if inside else 0):
                rest = block[i + 1:]; n = i - start; end = block[i - 1]
                if (end in '.?!)*”"' and (any(rest.startswith(a) for a in ALWAYS) and n > 110 or any(rest.startswith(a) for a in OFTEN) and n > 620)) and len(rest) > 90: L.append(block[start:i]); start = i + 1
            i += 1
        out += L + [block[start:]]
    fin = []
    for q in out:      # what is still very long is parted at the sentence nearest to its middle
        S = [q]
        while any(len(x) > 1350 and not x.startswith('@') for x in S):
            k = next(i for i, x in enumerate(S) if len(x) > 1350 and not x.startswith('@')); x = S[k]; best = None; depth = 0
            for i, c in enumerate(x):
                if c == '(': depth += 1
                elif c == ')': depth -= 1
                if c == ' ' and 300 < i < len(x) - 300 and re.search(r'[.?!]["”*)]*$', x[max(0, i - 3):i]) and depth <= 1:
                    s_ = abs(i - len(x) / 2) + 420 * depth + (0 if any(x[i + 1:].startswith(a) for a in ALWAYS + OFTEN) else 260)
                    if best is None or s_ < best[0]: best = (s_, i)
            if best is None: MISS.append(('LONG', x[:60], len(x))); break
            S[k:k + 1] = [x[:best[1]], x[best[1] + 1:]]
        fin += S
    return '\n'.join(fin)
def main():
    R = rd(Q / 'translation.tsv'); H = R[0]; R = R[1:]; out = [['piece', 'part', 'where', 'Chinese', 'English']]; EN = {}
    for r in R:
        k, zh, en = r[0], r[4].replace('\\n', '\n'), r[-1].replace('\\n', '\n')
        for a, b in FIX.get(k, []):
            if a not in en: MISS.append(('FIX', k, a[:60])); continue
            en = en.replace(a, b)
        en = words(en); late = []
        for h in HEAD * (k not in ('P006', 'P007', 'P008')): en = re.sub(r'(^|(?<=[.!?):*] )|(?<=\n))(' + h + ')', lambda m: m[1] + headline(m[2]), en)
        for f, p, a, z in FIG:
            if p != k: continue
            for lang, w_ in (('en', a), ('zh', z)):
                t = en if lang == 'en' else zh
                if not w_ or w_ == 2: late.append((lang, f, w_ or 1)); continue
                elif w_ not in t: MISS.append(('FIG ' + lang, k, w_)); continue
                else: i = t.index(w_); t = t[:i].rstrip(' ') + '\n@figure:%s\n' % f + t[i:]
                if lang == 'en': en = t
                else: zh = t
        en = paragraphs(en, en.lstrip().startswith('('));
        for lang, f, nth in late:
            t = (en if lang == 'en' else zh).split('\n'); i = ([j for j, x in enumerate(t) if not x.startswith('@')] * 2)[nth - 1 if len([x for x in t if not x.startswith('@')]) >= nth else 0]; t.insert(i + 1, '@figure:%s' % f)
            if lang == 'en': en = '\n'.join(t)
            else: zh = '\n'.join(t)
        en = frac(letters(en)); en = re.sub(r'\n+', '\n', en).strip('\n'); zh = re.sub(r'\n+', '\n', zh).strip('\n')
        EN[k] = en; out.append([k, r[1], r[3], zh, en])
    wr(W / 'pieces.tsv', out)
    N = []
    for r in rd(Q / 'notes.tsv'):
        k, hook, note = (r + ['', ''])[:3]
        if k == 'P029b' and hook.startswith('side'): note = 'In the Chinese text the points of the figures carry the signs of an old series that is used for counting: 甲, 乙, 丙, 丁, and so on. Here they are *A*, *B*, *C*, *D*. Lengths go by tens: 1 *zhang* is 10 *chi*, and then follow *cun*, *fen*, *li*, and *hao*. The side is 18.73 *chi*.'; h2 = letters(words(hook))
        else:
            h2 = hook
            for a, b in FIX.get(k, []):
                if a in h2: h2 = h2.replace(a, b)
            h2 = letters(re.sub(r'\b(\d{1,2})(?:st|nd|rd|th)$', lambda m: ORD[int(m[1])], words(h2))); h2 = frac(h2); note = frac(letters(words(note)))
        N.append([k, h2, note])
    for a, b in NOTE_FIX:
        n = 0
        for x in N:
            if x[0] == a[0] and x[1].startswith(a[1]):
                n += 1
                if isinstance(b, tuple): x[1], x[2] = b
                else: x[2] = b
        if n != 1: MISS.append(('NOTE_FIX', a, n))
    flat = {k: re.sub(r'\s+', ' ', re.sub(r'\n?@(?:table|figure):\S+\n?', ' ', v)) for k, v in EN.items()}
    for x in N:
        if x[1] and x[1] not in EN[x[0]]: MISS.append(('HOOK', x[0], x[1]))
    N += [list(x) for x in NOTE_NEW]; wr(W / 'notes.tsv', N)
    wr(W / 'readings.tsv', [[r[0], r[1], words(r[2], True), letters(words(r[3])) if len(r) > 3 else ''] for r in rd(Q / 'readings.tsv')])
    G = []
    for r in rd(Q / 'glossary.tsv'):
        r = (r + [''] * 5)[:5]; r[4] = r[4].replace('In the figures the point 甲', 'In the figures the point *A*, in Chinese 甲'); r[4] = re.sub(r'\bP0*(\d+)([ab]?)\b', r'\1\2', words(r[4])); G.append(r)
    wr(W / 'glossary.tsv', G); S = []; KEEP = 'Chen Jixin’s Ruan Yuan’s Cen Jiankong’s Luo Shilin’s Sun Venus'.split()
    for r in rd(Q / 'sections.tsv'):
        w = re.sub(r'^Book \d\. ', '', r[2]).split(' '); r[2] = ' '.join([w[0]] + [x if x.strip(',') in KEEP or not x[0].isupper() else x[0].lower() + x[1:] for x in w[1:]]); r[3] = re.sub(r'^卷[一二三四]　(?:步法|用法|圖解上|圖解下)　', '', r[3]); r[4] = words(r[4]); S.append(r)
    wr(W / 'sections.tsv', S)
    D = json.loads((Q / 'tables.json').read_text(encoding='utf-8')); f = lambda s: letters(words(str(s), True))
    for d in D.values():
        for k in ('title_en', 'note_en'):
            if d.get(k): d[k] = f(d[k])
        if d.get('head_en'): d['head_en'] = [head(f(x)) for x in d['head_en']]
        d['rows_en'] = [q if q == '---' else {'span': f(q['span'])} if isinstance(q, dict) else [head(f(x)) if str(x).count('\\cdot') > 2 else cell(f(x)) for x in q] for q in d['rows_en']]
    for q in [D['4-32a']['head_en']] + D['4-32a']['rows_en']:      # a table of nine narrow columns: the number stands under the name of its term
        if isinstance(q, list): q[:] = [re.sub(r'((?:^|\s|¶)\d+(?:st|nd|rd|th) term:) ', '\\1¶', str(x)) for x in q]
    (W / 'tables.json').write_text(json.dumps(D, ensure_ascii=False), encoding='utf-8', newline='\n')
    print('pieces', len(out) - 1, 'notes', len(N), 'tables', len(D), 'figures', len(FIG)); print('to mend', len(MISS)); [print('  ', *m) for m in MISS]
NOTE_FIX = [(('P005', 'with a further remainder of 71519'), 'Of the forty places the first twenty-four decimals are right: 3.141592653589793238462643. The circumference goes on with 38327950…, where Zhu Xiaoliang has 186367472…. His value is smaller than the true one by about \\(2\\cdot10^{-25}\\). One wrong figure in one term of the rule of passage 9 does not explain this; we tried every term.'),
 (('P040', 'Part 1 of the'), ('see Part 1 of the', 'The *Thorough Investigation of Calendrical Phenomena* is an astronomical handbook of the court, printed in 1723.'))]
NOTE_NEW = []
if __name__ == '__main__': main()
