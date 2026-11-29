#!/usr/bin/env python3
from fractions import Fraction as F
from pathlib import Path
import argparse,json

def main():
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path(__file__).with_name('transfer_weights_certificate.json'));a=p.parse_args()
 grids=0;weights=0;uniform=0
 for X in [2,3,4,8,16,31,64]:
  candidates=[[X,2*X],list(range(X,2*X+1)),sorted(set([X,X+1,X+X//3,X+X//2,2*X-1,2*X]))]
  for r in range(1,X+1):
   if X%r==0:candidates.append(list(range(X,2*X+1,r)))
  for nodes in candidates:
   mu=[F(0)]*len(nodes);extra=F(0)
   for i,(l,u) in enumerate(zip(nodes,nodes[1:])):
    h=u-l
    for n in range(l,u):
     mu[i]+=F(u-n,h*n*n);mu[i+1]+=F(n-l,h*n*n)
     extra+=F((n-l)*(u-n),n*n)
   mu[-1]+=F(1,nodes[-1]**2)
   assert sum(mu[i]*x*x for i,x in enumerate(nodes))==X+1+extra
   assert sum(mu[i]*x for i,x in enumerate(nodes))==sum((F(1,n) for n in range(X,2*X+1)),F(0))
   assert sum(mu)==sum((F(1,n*n) for n in range(X,2*X+1)),F(0))
   gaps=[u-l for l,u in zip(nodes,nodes[1:])]
   if len(set(gaps))==1:
    r=gaps[0];assert extra<=F(r*r-1,6*X);uniform+=1
   weights+=len(mu);grids+=1
 out={'status':'PASS','arithmetic':'exact fractions','grids':grids,'node_weights':weights,'uniform_bounds':uniform,'identity':'closed-window second anchor moment and first moment; all endpoints counted once'}
 a.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
