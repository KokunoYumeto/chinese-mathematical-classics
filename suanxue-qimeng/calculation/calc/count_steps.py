import sys; sys.path[:0] = ['calc']; import steps as S, re
n = 0
for u in S.U:
    if 1 <= u['gate'] <= 20 and u['kind'] == 'm': n += sum(1 for m in S.PH.finditer(re.sub(r'\{[^}]*\}', '｜', u['zh'])) if S.values(m[1], m[2]))
print(n, 'numbers in the methods')
