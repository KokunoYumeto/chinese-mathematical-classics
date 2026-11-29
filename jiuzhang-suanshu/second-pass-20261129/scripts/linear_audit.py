"""Exact rational solution certificates for the rectangular-array problems."""
from audit import F,event,COMPUTE

def certificate(A,b,answer):
 n=len(A); m=[list(map(F,r))+[F(v)] for r,v in zip(A,b)]
 assert len(b)==n and all(len(r)==n for r in A)
 for k in range(n):
  pivot=next(j for j in range(k,n) if m[j][k])
  m[k],m[pivot]=m[pivot],m[k]
  d=m[k][k];m[k]=[v/d for v in m[k]]
  for j in range(n):
   if j!=k:
    d=m[j][k];m[j]=[v-d*w for v,w in zip(m[j],m[k])]
 got=[r[-1] for r in m];expect=list(map(F,answer));assert got==expect,(got,expect)
 checks=[]
 for j,(r,v) in enumerate(zip(A,b),1):
  actual=sum(F(a)*x for a,x in zip(r,got));assert actual==F(v)
  checks.append(event(COMPUTE,f'Equation {j}: coefficients {r} × answer {[str(x) for x in got]} give {actual}, agreeing with {v}.'))
 checks.append(event(COMPUTE,'Independent exact rational elimination returns '+', '.join(map(str,got))+' in the stated variable order; all pivots nonzero after permitted equation swaps.'))
 return checks
