# -*- coding: utf-8 -*-
# same_numbers.py: did the last round (edit.py) change a number of the text, a cell of a table, or a character of the Chinese? It should not, except where FIX says so.
import json,csv,re,collections,sys; sys.stdout.reconfigure(encoding='utf-8')
A=json.load(open('before_edit/tables.json',encoding='utf-8')); B=json.load(open('tables.json',encoding='utf-8'))
num=lambda s:re.findall(r'[+−-]?\d[\d,]*(?:\.\d+)?|\.\d+',re.sub(r'\\\\\[1pt\]|\\rule\[[^\]]*\]\{0pt\}\{2pt\}','',re.sub(r'\\cdot',' · ',str(s))))
def cells(d,side):
    yield d.get('title_'+side) or ''
    yield from d.get('head_'+side) or []
    for r in d['rows_'+side]:
        if isinstance(r,dict): yield r['span']
        elif isinstance(r,list): yield from r
    if side=='en': yield d.get('note_en') or ''
n=bad=orb=0
for k in A:
    a,b=list(cells(A[k],'en')),list(cells(B[k],'en')); assert len(a)==len(b),k
    for x,y in zip(a,b): n+=1; bad+=num(x)!=num(y)
    orb+=list(cells(A[k],'or'))!=list(cells(B[k],'or'))
print('cells',n,'with other numbers',bad,'| tables with a changed Chinese side',orb)
rd=lambda p:[r for r in csv.reader(open(p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE) if r]
T={r[0]:r for r in rd('before_edit/translation.tsv')[1:]}; P={r[0]:r for r in rd('pieces.tsv')[1:]}
W='first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth'.split(); U=dict(zip('one two three four five six seven eight nine ten hundred thousand ten-thousand'.split(),['1','2','3','4','5','6','7','8','9','10','100','1,000','10,000'])); SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹','0123456789')
def nums(t):
    t=re.sub(r'@(table|figure):\S+','',t.replace('\\n',' ')); t=re.sub(r'\\tfrac\{([^{}]*)\}\{((?:[^{}]|\{[^{}]*\})*)\}',lambda m:m[1]+'/'+m[2],t.replace('{,}',','))
    t=re.sub(r'\b(%s)-part'%'|'.join(sorted(U,key=len,reverse=True)),lambda m:U[m[1].lower()]+'-part',t,flags=re.I); t=re.sub(r'\b(%s)\b'%'|'.join(W),lambda m:str(W.index(m[1].lower())+1)+'th',t,flags=re.I)
    t=re.sub(r'\^\{(\d+)\}',r' \1 ',t); t=re.sub('([⁰¹²³⁴⁵⁶⁷⁸⁹]+)',lambda m:' '+m[1].translate(SUP)+' ',t); return collections.Counter(re.findall(r'\d[\d,]*\d|\d',t))
d=0
for k in T:
    a,b=nums(T[k][-1]),nums(P[k][4])
    if a!=b: d+=1; print(k,'only before',dict(a-b),'only now',dict(b-a))
print('pieces with other numbers',d); f=lambda s:re.sub(r'\s|@figure:[A-Z]\d+','',s.replace('\\n','')); print('pieces with a changed Chinese text',[k for k in T if f(T[k][4])!=f(P[k][3])])
