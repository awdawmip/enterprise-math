# R925 — Five additional global nineteen-support closures

2026-12-01. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED. Informed direct continuation of R924@00cca8ff60583bc6e120e7c501b2f01c409e9a65, R923@ed4ae384c181f816b566f164c97df9b839f50a3b and R918@4fbb9b34b91a78b578404f5ff9f40500c23d1fa3. Fixed R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14, scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389. Static auxiliary graph, no native BRC operation claimed. P000 global V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; current Source V5 blob bcc2590d3168a28f72e8b9f0f9b1f76faadcd488 (not a science repin); historical Source V5 locator dc84bdae6595b5e237a2ad50d8b21916adb2e447 was not a resolvable commit when tried as such. ACTIVE worldview unchanged. Global main entry pair matched immutable commit 59b3247ae271a619356f2d2f1d80664ea23b1771. Owner inventory r925-20261201-active-read SUCCEEDED, as-of 2026-11-30T22:21:41.818304Z, Source 040b3df0f7fe69621261cf3b5cca7a92b6ae4dc9, RUNNING-filter tasks=[], execution_authorized=false. Gateway identity authenticated but researcher binding unconfirmed; own recovery returned OWN_SESSION_REGISTRATION_NOT_FOUND. No shared task mutation; Activity pending.

## Statement and proof

Use the same 26 groups x 61 phases and direction set 1..60 except 24 as R924. For each t, U_t consists of unsigned nonzero steps allowed in every individual group. A supported group for independent set I contains a pair in I with difference in +/-U_t. Every 19-subset of groups contains a certified incompatible set for t in {1,2,6,56,57}, proved by the finite check below. In particular N_2(I)<=18 without restrictions on other vertices of I. Any independent set supporting >=19 groups would give one allowed pair in each of 19 groups; those pairs cannot coexist in the certified incompatible subset. For each 19-set its complement is a 7-set O; a certificate disjoint from O suffices. No replacement of the underlying graph or scientific input occurs.

For the new directions 1,2,6, the result also eliminates every six-element transversal candidate for dirty groups in a pair-limited proper 32-coloring: the 20 clean groups contribute >=20*(61-32)=580 universal pairs, but 32*18=576. Thus the dirty-group lower bound is seven for these three additional directions, and R924's already-closed 56,57 cases now gain the unrestricted global support theorem. Cumulative global N2<=18 directions: {1,2,3,4,5,6,7,14,20,25,26,45,47,54,56,57} (16). The six-dirty-group exclusion is now true for exactly these same 16 directions as established so far; 6026 additional R923 six-transversals excluded, cumulative 26858 of 126156, remaining 99298 in 43 directions. For each of the 16, pair-limited 32-colorings require >=754-576=178 nonuniversal pair cells and >=ceil((1586-32*44)/(52-44))=23 dirty colors, and any universal pair-limited palette needs >=ceil(1586/44)=37 colors. R923 identity also gives sum_j(q_j+H_j-e_j)>=178 without the pair-limited assumption. General fixed mapping remains 17..18 bits. No general impossibility asserted.

## Computation and evidence

Pinned input hashes SHA256:
patterns.txt 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f
cap20.txt cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606
r924_final_certs.txt f3754bce78a9b2fe93629f11e7bbc1021731e85d6b2fa3e249eb36808be580fe
These three hashes were checked against R924's verified source. Prior certificates reused at that exact scope rather than regenerated.

Mark every 7-set disjoint from a previously certified obstruction, using recursive complement subset enumeration. Only unmarked 7-sets need a fresh exact CSP on their 19-group complement. On a complete infeasibility result shrink the incompatible set by deletion (never accept a cutoff). Mark the new certificate immediately. In t=56,57 this starts with the exact 81 and 50 unclassified omissions left by R924; the other three directions start with R918 certificates. Full enumeration of C(26,7) is performed for each direction. Pair CSP fixes a common translation anchor, enumerates all allowed pair steps and remaining phases with exact four-difference compatibility. No cutoffs or feasible cases occurred. Second implementation uses R924 verifier's independently constructed four-difference table, reversed variable/step/phase order and last anchor; it verifies every new certificate and independently recomputes coverage. It reuses already-verified old certificates. Author cross-check, not an independent mathematical review.

Columns: t, initially unmarked, finally unmarked, original six-transversals, remaining six-transversals, new tests, feasible, unresolved, generator nodes, new certificates.
```
1 34395 0 2060 0 2154 0 0 70154932 2154
2 28656 0 1746 0 1995 0 0 41407985 1995
6 33158 0 2220 0 2270 0 0 77328606 2270
56 81 0 1901 0 71 0 0 167313 71
57 50 0 1222 0 37 0 0 82651 37
```
Independent verifier output (t, six-transversals, new certificates, nodes, unmarked seven-omissions):
```
1 2060 2154 46061670 0
2 1746 1995 22315407 0
6 2220 2270 47127012 0
56 1901 71 55123 0
57 1222 37 31585 0
```
6527 new certificates, 189141487 generator nodes, 115590797 verifier nodes. Complete new output r925_all.txt SHA256 bbe54ea2c11f725a7dc0b0c11408275e777c6a6911327f2123d931a01055120c; verifier output SHA256 f35a3c615c20e3bcbc0198fcd85a286926289ce2e9c19e283504d480e9ecd3ff. Reproduce using R918 shape.cpp, patterns.txt, cap20.txt and R924 r924_final_certs.txt (their generation procedures in those notes); compile the generator and verifier below. Commands in the evidence bundle:
```
g++ -O3 -std=c++17 r925.cpp -o r925
./r925 1 2 2000000 > r925_1_2.txt
./r925 6 6 2000000 > r925_6.txt
./r925 56 57 2000000 > r925_56_57.txt
cat r925_1_2.txt r925_6.txt r925_56_57.txt > r925_all.txt
g++ -O3 -std=c++17 r925_verify.cpp -o r925_verify
./r925_verify > r925_verify.out
```

## Generator (r925.cpp)
~~~cpp
#define main oldmain
#include "shape.cpp"
#undef main
using M=uint32_t; const M ALL=(1u<<26)-1;
void mark(vector<unsigned char>& hit,M v,int k,M m=0){if(!k){hit[m]=1;return;}while(__builtin_popcount(v)>=k){M b=v&-v;v^=b;mark(hit,v,k-1,m|b);}}
int main(int argc,char**argv){int start=atoi(argv[1]),end=atoi(argv[2]);lim=atoll(argv[3]);ifstream f("patterns.txt"),g("cap20.txt");vector<array<int,4>>P;array<int,4>x;while(f>>x[0]>>x[1]>>x[2]>>x[3])P.push_back(x);assert(P.size()==12670);map<int,vector<M>> old;ifstream rr("r924_final_certs.txt");int t,jc,ex,tests,good,unknown,cutoff,nn;long long nd;while(rr>>t>>jc>>ex>>tests>>good>>unknown>>nd>>cutoff>>nn){assert(ex==jc&&!good&&!unknown&&!cutoff&&tests==nn);while(nn--){M m;rr>>m;old[t].push_back(m);}}int k,h,l;long long reported;while(g>>t>>k>>h>>reported>>l){assert(!l);vector<M>C;for(int i=0;i<h;i++){int z,j;g>>z;M m=0;while(z--){g>>j;m|=1u<<j;}C.push_back(m);}if(t<start||t>end||(old.count(t)&&t!=56&&t!=57))continue;U D[n][n]={};for(auto [i,j,a,b]:P)D[i][j]|=1ULL<<mod(a+t*b);A.clear();for(int d=1;d<=30;d++){bool ok=true;for(int j=0;j<n;j++)if((D[j][j]>>d&1)||(D[j][j]>>(61-d)&1))ok=false;if(ok)A.push_back(d);}assert(A.size()==k);for(int i=0;i<n;i++)for(int j=0;j<n;j++){score[i][j]=0;for(int a=0;a<k;a++)for(int b=0;b<k;b++){U m=D[i][j];E[i][j][a][b]=F^(m|rot(m,-A[b])|rot(m,A[a])|rot(m,A[a]-A[b]));score[i][j]+=pop(E[i][j][a][b]);}}
vector<unsigned char>hit(1u<<26);for(M c:C)mark(hit,ALL^c,7);for(M c:old[t])mark(hit,ALL^c,7);vector<M>newC;nd=0;tests=good=unknown=0;int before=0;for(M m=127;m<=ALL;){before+=!hit[m];M a=m&-m,b=m+a;m=b|(((b^m)>>2)/a);}for(M m=127;m<=ALL;){if(!hit[m]){vector<int>v;for(int i=0;i<n;i++)if(!(m>>i&1))v.push_back(i);int q=feasible(v);nd+=nodes;tests++;if(q==0){for(size_t i=0;i<v.size();){auto w=v;w.erase(w.begin()+i);int a=feasible(w);nd+=nodes;if(a==0)v=w;else i++;}M c=0;for(int i:v)c|=1u<<i;assert(!(c&m));newC.push_back(c);mark(hit,ALL^c,7);}else if(q==1)good++;else unknown++;}M a=m&-m,b=m+a;m=b|(((b^m)>>2)/a);}int after=0,six=0,sixbad=0;for(M m=127;m<=ALL;){after+=!hit[m];M a=m&-m,b=m+a;m=b|(((b^m)>>2)/a);}for(M m=63;m<=ALL;){if(all_of(C.begin(),C.end(),[&](M c){return c&m;})){six++;bool bad=false;for(M b=ALL^m;b;b&=b-1)if(!hit[m|(b&-b)])bad=true;sixbad+=bad;}M a=m&-m,b=m+a;m=b|(((b^m)>>2)/a);}cout<<t<<' '<<before<<' '<<after<<' '<<six<<' '<<sixbad<<' '<<tests<<' '<<good<<' '<<unknown<<' '<<nd<<' '<<newC.size();for(M c:newC)cout<<' '<<c;cout<<endl;cerr<<t<<" before="<<before<<" after="<<after<<" six="<<six<<" sixbad="<<sixbad<<" tests="<<tests<<" good="<<good<<" unknown="<<unknown<<" nodes="<<nd<<" cert="<<newC.size()<<endl;
}}
~~~

## Second verifier (r925_verify.cpp)
~~~cpp
#include <bits/stdc++.h>
using namespace std;using U=uint64_t;const int n=26,p=61,H=7;const U F=(1ULL<<61)-1;bool D[n][n][61];int k;vector<int>A;int mod(int z){return (z%61+61)%61;}using V=array<U,H>;using Dom=array<V,n>;V compat[n][n][H][61];long long nodes=0;bool dfs(uint32_t rem,const Dom& dom){++nodes;if(!rem)return true;int j=-1,cmin=10000;for(int i=n-1;i>=0;i--)if(rem>>i&1){int c=0;for(int a=0;a<k;a++)c+=__builtin_popcountll(dom[i][a]);if(c<cmin){j=i;cmin=c;}}if(cmin==0)return false;rem^=1u<<j;for(int a=k-1;a>=0;a--){U q=dom[j][a];while(q){int s=63-__builtin_clzll(q);q^=1ULL<<s;Dom d=dom;for(int i=0;i<n;i++)if(rem>>i&1)for(int b=0;b<k;b++)d[i][b]&=compat[j][i][a][s][b];if(dfs(rem,d))return true;}}return false;}
int main(){ifstream f("patterns.txt"),g("cap20.txt"),r("r924_final_certs.txt");vector<array<int,4>>P;array<int,4>x;while(f>>x[0]>>x[1]>>x[2]>>x[3])P.push_back(x);map<int,vector<uint32_t>> extra; map<int,vector<uint32_t>> newer; map<int,int> expectedbad;map<int,int> expected;int t,jc,ex,tests,good,unknown,cut,nn;long long nd;while(r>>t>>jc>>ex>>tests>>good>>unknown>>nd>>cut>>nn){assert(ex==jc&&!good&&!unknown&&!cut&&tests==nn);expected[t]=jc;while(nn--){uint32_t m;r>>m;assert(m&&m<(1u<<26));extra[t].push_back(m);}}ifstream rr("r925_all.txt");int before,after,six,sixbad;while(rr>>t>>before>>after>>six>>sixbad>>tests>>good>>unknown>>nd>>nn){assert(t>=1&&t<=60);expected[t]=six;expectedbad[t]=after;while(nn--){uint32_t m;rr>>m;assert(m&&m<(1u<<26));newer[t].push_back(m);}}int h,acheck,left;long long reported;const uint32_t all=(1u<<26)-1;while(g>>t>>acheck>>h>>reported>>left){vector<uint32_t>C;for(int c=0;c<h;c++){int z,j;g>>z;uint32_t m=0;while(z--){g>>j;m|=1u<<j;}C.push_back(m);}if(!newer.count(t))continue;memset(D,0,sizeof(D));for(auto [i,j,a,b]:P)D[i][j][mod(a+t*b)]=true;A.clear();for(int d=1;d<=30;d++){bool good=true;for(int i=0;i<n;i++){assert(!D[i][i][0]);if(D[i][i][d]||D[i][i][61-d])good=false;}if(good)A.push_back(d);}k=A.size();assert(k==acheck&&k<=H);for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int a=0;a<k;a++){V base{};for(int b=0;b<k;b++)for(int r=0;r<p;r++){bool ok=true;for(int u:{0,A[a]})for(int v:{0,A[b]})if(D[i][j][mod(r+v-u)])ok=false;if(ok)base[b]|=1ULL<<r;}for(int s=0;s<p;s++)for(int b=0;b<k;b++){U z=base[b];compat[i][j][a][s][b]=s?((z<<s)|(z>>(61-s)))&F:z;}}
nodes=0;for(uint32_t m:newer[t]){int anchor=31-__builtin_clz(m);uint32_t rem=m^(1u<<anchor);for(int a=0;a<k;a++){Dom dom{};for(int i=0;i<n;i++)if(rem>>i&1)dom[i]=compat[anchor][i][a][0];assert(!dfs(rem,dom));}}
vector<unsigned char> hit(1u<<26,0); // mark 7-omissions disjoint from a certificate, via independent subset recursion
function<void(uint32_t,int,uint32_t)> mark=[&](uint32_t v,int k,uint32_t m){if(!k){hit[m]=1;return;}while(__builtin_popcount(v)>=k){uint32_t b=v&-v;v^=b;mark(v,k-1,m|b);}};for(uint32_t c:C)mark(all^c,7,0);for(uint32_t c:extra[t])mark(all^c,7,0);for(uint32_t c:newer[t])mark(all^c,7,0);
int cnt=0,bad=0;for(uint32_t j=63;j<=all;){if(all_of(C.begin(),C.end(),[&](auto c){return c&j;})){cnt++;for(uint32_t b=all^j;b;b&=b-1)assert(hit[j|(b&-b)]);}uint32_t a=j&-j,b=j+a;j=b|(((b^j)>>2)/a);}assert(cnt==expected[t]);for(uint32_t j=127;j<=all;){bad+=!hit[j];uint32_t a=j&-j,b=j+a;j=b|(((b^j)>>2)/a);}assert(bad==expectedbad[t]);cout<<t<<' '<<cnt<<' '<<newer[t].size()<<' '<<nodes<<' '<<bad<<endl;}}
~~~

## Next
Reuse the exact global coverage route on remaining 43 directions; do not repeat the 16 completed global directions. The current verifier assumes all six-transversal extensions covered, and must be adapted to count unresolved cases rather than asserting if future directions give nonzero omissions. Seek a stronger support bound of 17 only after checking actual 18-group witnesses. A cutoff is unresolved. General local-shape coding remains open.
