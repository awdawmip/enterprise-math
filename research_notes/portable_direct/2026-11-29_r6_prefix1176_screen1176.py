"""Exact batch support screen, using inherited fixed pivot basis, no LP."""
import threshold1176 as t
from fractions import Fraction as F
from math import lcm
import json
piv=[5,0,14,3,16,17,1,19,20,2,22,23,24,4,26]
N=t.inv([t.U[i] for i in piv]);R=t.R[1];L=R['L'];lines=R['records'];rem=json.load(open('threshold1176.json'))['remaining_indices'];counts=[];coeff=[]
for n in N:
 pair=[]
 for sign in (1,-1):
  w=[sign*x for x in n];A=t.dot(w,t.A);B=t.dot(w,t.B);Z=A*t.r+B*t.u+t.dot(w,t.m)+sum(abs(t.dot(w,c)) for c in t.U)+t.K*max(0,-A)/L**2+t.H*max(0,B)/L
  den=lcm(A.denominator,B.denominator,Z.denominator);pair.append([int(den*x) for x in (A,B,Z)])
 coeff.append(pair)
 new=[]
 for i in rem:
  q,p,h=lines[i]
  if not any(A*p+B*h>Z*q for A,B,Z in pair):new.append(i)
 counts.append(len(rem)-len(new));rem=new
print('pivot additional exclusions',counts,'remaining',len(rem))
# Prior all q <= 10^102 exclusion at L>=1.05200639*10^156 also covers this larger scale.
assert F(L,t.L)>=t.hi
rem2=[i for i in rem if lines[i][0]>10**102]
assert all(x[0]<=y[0] for x,y in zip(lines,lines[1:]))
print('after inherited small q exclusion',len(rem2),'first',lines[rem2[0]][0] if rem2 else None)
json.dump(dict(pivot=piv,counts=counts,remaining_indices=rem,remaining_after_small_q=rem2,integer_coefficients=[[[str(x) for x in row] for row in pair] for pair in coeff]),open('screen1176.json','w'))
