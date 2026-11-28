from sympy import Matrix, diag
from sympy.matrices.normalforms import hermite_normal_form
import subprocess, tempfile, pathlib
C=2331
bad=(64,81,25,49,121,169,289,361,529,841,961,1369,1681,1849,2209)
def guard(d): return all(d%n for n in bad)
def v(j,m): return Matrix([2**((5-j)*k)*pow(m,-k,2**(j*k)) for k in range(1,7)])
L=diag(*[2**(5*k) for k in range(1,7)])
for j in (1,2):
 L=hermite_normal_form(L.row_join(Matrix.hstack(*[v(j,m) for m in range(1,(C+1)//2**j+1,2)])))
T=L
J=hermite_normal_form(T.row_join(Matrix.hstack(*[v(3,m) for m in range(1,(C+1)//8+1,2)])))
K=J.inv()*T
assert K.det()==2**21
U=Matrix([[427816,-205836,2018,1,0,0],[3371584,-1622176,15904,8,1,0],[13445632,-6469120,63424,32,4,1]])
mods=(16,128,1024)
assert all((U*K)[i,j]%mods[i]==0 for i in range(3) for j in range(6))
assert U[:,3:6].det()==1
def key(x):
 z=U*J.inv()*x
 assert all(t.q==1 for t in z)
 return tuple(int(t)%n for t,n in zip(z,mods))
def raw(x): return tuple(int(x[k-1]//2**(2*k))%2**k for k in range(1,7))
E={}; seen={}; witness=None
for m in range(1,(C+1)//8+1,2):
 if not guard(8*m): continue
 x=v(3,m); q=key(x); c=8*m-1
 E[q]=min(E.get(q,C+1),c)
 s=raw(x)
 if s in seen and seen[s][1]!=q and witness is None: witness=(seen[s],(m,q),s)
 seen.setdefault(s,(m,q))
print('T',T.tolist(),'J',J.tolist(),'K',K.tolist(),flush=True)
print('unique generators',len(E),'raw single-atom separation witness',witness,flush=True)
cpp=r'''
#include <bits/stdc++.h>
using namespace std;
const int C=2331,Q=1<<21;
int main(){vector<array<int,4>> E;int a,b,c,w;while(cin>>a>>b>>c>>w)E.push_back({a,b,c,w});
vector<int>D(Q,C+1);vector<vector<int>> B(C+1);D[0]=0;B[0].push_back(0);int reach=0;long long relax=0;
for(int d=0;d<=C;d++)for(int x:B[d]){if(D[x]!=d)continue;reach++;int a=x&15,b=(x>>4)&127,c=x>>11;for(auto e:E){int nd=d+e[3];if(nd>C)continue;int y=((a+e[0])&15)|(((b+e[1])&127)<<4)|(((c+e[2])&1023)<<11);relax++;if(nd<D[y]){D[y]=nd;B[nd].push_back(y);}}}
cout<<"reachable "<<reach<<" relax "<<relax<<" max "<<*max_element(D.begin(),D.end())<<"\n";for(int t:{100,200,400,600,800,1000,1200,1400,1600,1800,2000,2200,2331})cout<<t<<" "<<count_if(D.begin(),D.end(),[&](int d){return d<=t;})<<"\n";
}
'''
with tempfile.TemporaryDirectory() as td:
 p=pathlib.Path(td);(p/'x.cpp').write_text(cpp);subprocess.run(['g++','-O3','-std=c++17',str(p/'x.cpp'),'-o',str(p/'x')],check=True)
 subprocess.run([str(p/'x')],input=''.join(f'{a} {b} {c} {w}\n' for (a,b,c),w in E.items()),text=True,check=True)
