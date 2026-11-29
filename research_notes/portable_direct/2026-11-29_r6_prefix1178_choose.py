# Exact verification of proposed subset; floating search only for ordering.
from quotient1178 import *
import numpy as np
ids=[x[0] for x in results]
weight=[[F(abs(x)*y,sum(abs(v)*w for v,w in zip(n,e))) for x,y in zip(n,e)] for n in full]
V=[]
for i in ids:
 q,p,h=records[i];X,Y=F(p,q),F(h,q)
 V.append([max(x*X+y*Y-z-s1,-(x*X+y*Y-z)-s2) for x,y,z,s1,s2 in forms])
W=np.array(weight,dtype=float);T=np.array(V,dtype=float)
J=[]; remain=set(range(15));out=[]
for _ in range(15):
 def score(j):
  v=np.max(T-1+W[:,J+[j]].sum(axis=1),axis=1);return (int((v>0).sum()),float(v.min()),float(v.mean()))
 j=max(remain,key=score);J.append(j);remain.remove(j)
 # exact maximum margin, measured in original independent support units
 M=[max(v-1+sum(w[j] for j in J) for v,w in zip(row,weight)) for row in V]
 count=sum(x>0 for x in M); worst=min(M)
 print('rows',J,'excluded',count,'min margin',float(worst));out.append([J[:],count,str(worst)])
 if count==len(ids):break
# verify universal 16% support budget, and the minimum candidate separately
assert all(t[4]>F(4,25) for t in results)
assert results[0][0]==19 and results[0][4]>F(3,5)
json.dump(out,open('choose1178.json','w'))
weights=[sum(w[j] for j in J) for w in weight]
limits=[max((v-1+w)/w for v,w in zip(row,weights) if w) for row in V]
print('six-row universal paid fraction threshold',float(min(limits)), 'first candidate', float(limits[0]),'limiting candidate',ids[limits.index(min(limits))]);print('guaranteed 1/8',all(x>F(1,8) for x in limits));print('guaranteed 1/7',all(x>F(1,7) for x in limits));print('min full threshold candidate',min(results,key=lambda r:r[4])[0])
for j in range(15):
 lim=max((v-1+w[j])/w[j] for v,w in zip(V[0],weight) if w[j]);print('first single row',j,float(lim))
assert sha256(Path('zero1177.json').read_bytes()).hexdigest()=='adec275219661073d0f8cf46065943ef3b7eded42aafc915ea8aadc29017adc1'
assert J==[7,11,12,4,10,8] and len(ids)==388
assert min(limits)>F(1187,10000) and limits[0]>F(599,1000)
assert min(M)>F(1136,10000)
print('Exact six-row paid budget 1187/10000; first candidate 599/1000; PASS')
