# T6 binary layer 5: nested quotient and exact signed-cost relaxation

Driver EM-DVR-DEBB5E; 2026-11-29; own recovered session, shared informed context, Driver-authored continuation, not an independent decisive review. Preserve earlier authors and contribution history. Inputs: 937b6698e99ce559b6cb69ccd8d7dd1a81ee0f96:research_notes/driver/2026-11-29_t6_full_lower_layer_quotient_and_5square_elimination.md and 7682861a25d5e962d8dede54af16c2c16b3ab9ef:research_notes/driver/2026-11-29_t6_binary_layer5_quotient_pareto_preflight.md. Exact H1..H6 equality; each side mass <=2331; common atoms canceled; apply prior denominator guards.

Let H be the previous upper-triangular lattice basis for all lower layers at top a=5. Let J=HK with K displayed below. Direct integer reduction verifies that J contains every diagonal modulus column and every atom column at layers 1..3, including atoms not passing the guard; H contains those and layer 4. Therefore the top difference D must lie in H Z^6; modulo J, layer 4 must repair it. In H coordinates the target is -H^{-1}D mod K Z^6. The diagonal of K is (2,4,8,16,32,64), so this finite group has exactly 2^21 residues. Triangular reduction is unique. Signed layer-4 edges are +/-H^{-1}v_4(m) with cost 16m-1. A real repair gives a path, so the exact shortest path cost is a lower bound on total remaining two-side mass. Relaxing per-side mass and opposite support disjointness is safe for exclusion. Duplicate edge keys keep the cheapest edge. Bucket Dijkstra uses positive integral costs and processes up to 4662. Reject a top pair only when its remaining combined mass is less than the minimum path cost. This is a necessary condition, not a feasible-completion certificate.

Actual local C++17 execution: rosters 386378, all equal-H-key pairs 153672, disjoint 2572, signed edges 134, reached all 2097152 group states within the combined budget, total-budget survivors 475, minimum relaxed maximum-side mass lower bound 1355. This independently narrows 2572 to 475 (not asserted to be a subset of the 1284 prior separate-budget survivors unless intersected). At most 475 survive both tests. Binary a5 remains open. Next: exact positive-only distances in the same quotient and separate-budget joins for the surviving pairs, then lower-layer repair. No Result acceptance, Task or mother closure.

## Executed reproducer (g++ -O3 -std=c++17)
```cpp
#include <bits/stdc++.h>
using namespace std;using I=long long;using A=array<I,6>;constexpr int C=2331,Q=1<<21;
I H[6][6]={{8,0,4,4,4,2},{0,32,16,16,0,4},{0,0,64,0,16,8},{0,0,0,128,0,16},{0,0,0,0,64,32},{0,0,0,0,0,64}};
I K[6][6]={{2,0,-3,-7,-12,-3},{0,4,-2,-6,3,-3},{0,0,8,0,-6,-3},{0,0,0,16,0,-6},{0,0,0,0,32,-16},{0,0,0,0,0,64}};I J[6][6];
A red(A t,I M[6][6]){for(int i=5;i>=0;i--){I d=M[i][i],r=(t[i]%d+d)%d,q=(t[i]-r)/d;for(int j=0;j<=i;j++)t[j]-=q*M[j][i];}return t;}
A sub(A x,A y){for(int k=0;k<6;k++)x[k]-=y[k];return x;} A add(A x,A y){for(int k=0;k<6;k++)x[k]+=y[k];return x;}
A solve(A t){A r{};for(int i=5;i>=0;i--){assert(t[i]%H[i][i]==0);r[i]=t[i]/H[i][i];for(int j=0;j<=i;j++)t[j]-=r[i]*H[j][i];}assert(t==A{});return r;}
I key(A t,I M[6][6]){I x=0;for(int i=5;i>=0;i--)x=x*M[i][i]+t[i];return x;}
A unpack(int x){A t;for(int i=0;i<6;i++){t[i]=x&(K[i][i]-1);x>>=i+1;}return t;}
I powmod(I x,I n,I m){I r=1;for(;n;n>>=1,x=x*x%m)if(n&1)r=r*x%m;return r;}
A vec(int m,int j){A t;for(int k=1;k<=6;k++){I b=1LL<<(j*k);I inv=powmod(m%b,b/2-1,b);assert((m*inv)%b==1);t[k-1]=(1LL<<((5-j)*k))*powmod(inv,k,b);}return t;}
bool guard(int d){for(int n:{64,81,25,49,121,169,289,361,529,841,961,1369,1681,1849,2209})if(d%n==0)return false;return true;}
struct Atom{int c;A t;};vector<Atom> top;struct R{I key,mask;int cost;A t;};vector<R> roster;
void walk(int i,int cost,A t,I mask){roster.push_back({key(red(t,H),H),mask,cost,t});for(int j=i;j<(int)top.size();j++){auto a=top[j];if(cost+a.c>C)break;walk(j,cost+a.c,red(add(t,a.t),J),mask|(1LL<<j));}}
int main(){for(int i=0;i<6;i++)for(int j=0;j<6;j++)for(int k=0;k<6;k++)J[i][j]+=H[i][k]*K[k][j];for(int k=0;k<6;k++){A t{};t[k]=1LL<<(5*(k+1));assert(red(t,J)==A{});}for(int j=1;j<=4;j++)for(int m=1;(1<<j)*m-1<=C;m+=2){A t=vec(m,j);assert(red(t,H)==A{});if(j<4)assert(red(t,J)==A{});}
for(int m=1;32*m-1<=C;m+=2)if(guard(32*m))top.push_back({32*m-1,red(vec(m,5),J)});walk(0,0,{},0);sort(roster.begin(),roster.end(),[](auto&a,auto&b){return a.key<b.key;});
struct Pair{int a,b,t;};vector<Pair> pairs;long long all=0;for(size_t i=0,j;i<roster.size();i=j){for(j=i+1;j<roster.size()&&roster[j].key==roster[i].key;j++);for(size_t l=i;l<j;l++)for(size_t r=l+1;r<j;r++){all++;auto&a=roster[l];auto&b=roster[r];if(a.mask&b.mask)continue;int t=key(red(solve(sub(b.t,a.t)),K),K);pairs.push_back({C-a.cost,C-b.cost,t});}}
map<int,int> edge;for(int m=1;16*m-1<=C;m+=2)if(guard(16*m)){A t=solve(vec(m,4));for(int sign:{-1,1}){A x=t;for(auto&y:x)y*=sign;int s=key(red(x,K),K);if(!edge.count(s)||edge[s]>16*m-1)edge[s]=16*m-1;}}
vector<pair<A,int>> E;for(auto[s,c]:edge)E.push_back({unpack(s),c});vector<int>D(Q,2*C+1);vector<vector<int>>bucket(2*C+1);D[0]=0;bucket[0].push_back(0);int reach=0;for(int c=0;c<=2*C;c++)for(int s:bucket[c]){if(D[s]!=c)continue;reach++;A x=unpack(s);for(auto&[e,d]:E){if(c+d>2*C)continue;int y=key(red(add(x,e),K),K);if(c+d<D[y]){D[y]=c+d;bucket[c+d].push_back(y);}}}int surv=0,minmax=C+1;for(auto[a,b,t]:pairs){if(D[t]<=a+b){surv++;minmax=min(minmax,(2*C-a-b+D[t]+1)/2);}}cout<<"rosters "<<roster.size()<<" all "<<all<<" disjoint "<<pairs.size()<<" signed_edges "<<E.size()<<" reachable "<<reach<<" total_budget_survivors "<<surv<<" min_relaxed_max "<<minmax<<"\n";
}
```
