# R924 — Nineteen-support obstruction for six dirty groups and global eighteen-support theorem

2026-12-01. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED. Independent informed continuation of R923@ed4ae384c181f816b566f164c97df9b839f50a3b and R918@4fbb9b34b91a78b578404f5ff9f40500c23d1fa3. Fixed R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14, frozen scientific input a72226e2430ffa4786321ac86e7f0c599d5f0389; 26 groups x 61 phases; T=1..60 excluding 24. Static auxiliary graph, no native BRC operation claimed. P000 V4 global blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc and frozen Source V5 dc84bdae6595b5e237a2ad50d8b21916adb2e447; ACTIVE worldview unchanged. Global main entry pair verified at 1f5397ce7f4efb3456c716d6dfc4f04724de120a. Owner inventory r924-20261201-active-read SUCCEEDED, Source ecea7c5272af54d4d5d2ebb4787d40d4a95e3d00, as-of 2026-11-30T21:24:50.372422Z, RUNNING-filter tasks=[], execution_authorized=false. Historical identity recovery r3-20261130-r904-own-recovery returned CONTROL_REQUEST_NOT_FOUND; live identity not confirmed, no task/claim/result mutation; Activity association pending.

## Theorems
Let C_t be the R918 certified incompatible group sets; U_t the universal unsigned pair-step set (both signs). A group supports a color iff its class contains a U_t pair. R923 proves that any exactly six dirty groups J in a proper 32-coloring with class sizes at most 2 must hit every C_t. The 20 clean groups each have at least 29 pair colors, all universal, because 61 vertices fit in at most 32 classes of size at most 2. Thus there are >=580 clean supports.

For t in {3,4,5,7,14,20,25,26,45,47,54,56,57}, every six-element transversal J of C_t has the following property: every 19-subset of its complement contains a certified incompatible set (old or new). Therefore each color has at most 18 clean supports, giving 580<=32*18=576, contradiction. Combined with R923 this proves at least SEVEN dirty groups for all 13 directions in pair-limited 32-colorings. All 20,832 six-transversals in these directions excluded; 105,324 of the 126,156 original six-transversals remain unclassified in the other 46 directions.

For t in {3,4,5,7,14,20,25,26,45,47,54}, the enlarged family hits the complement of EVERY seven-element omission set: more precisely for every seven-set O there exists a certificate disjoint from O. Hence no independent set can support 19 groups even without specifying J or restricting its other vertices. The global universal-pair support bound improves from 20 to 18 for these 11 directions.

Consequences in these 11 directions: any proper 32-coloring with cell sizes at most 2 has at least 26*29-32*18=178 nonuniversal pair cells (rather than 114); at least ceil((1586-32*44)/(52-44))=23 colors have a nonuniversal pair, since a clean color covers at most 26+18=44 vertices and any color at most 52. A fully universal pair-limited palette needs >=ceil(1586/44)=37 colors. For unrestricted class sizes R923 identity b_j=3+q_j+H_j-e_j gives sum_j(q_j+H_j-e_j)>=26*29-32*18=178. More generally in ANY 20 clean groups the 11-direction bound gives sum H_j>=4+sum e_j; the same holds in complements of six transversals for the 13 directions. These are conditional necessary inequalities, not an exclusion of arbitrary local shapes. No improvement of general fixed-map 17..18 bit bound claimed.

## Exact computation
Pinned R918 patterns.txt SHA256 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f and cap20.txt SHA256 cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606. Re-executed R918 independent verifier: directions 59 certs 11104 covered 3881020 nodes 36152388 sizes 5:4 6:292 7:3617 8:6092 9:1089 10:10.

Enumerate every six-transversal and every one-element extension of it. If no existing certificate disjoint from the extension, solve exact pair CSP of its 19-group complement; on complete infeasibility greedily delete groups while retaining complete infeasibility. Cutoffs are never certificates. For 11 directions additionally enumerate all seven omissions; solve the still-uncovered complements. The second independent implementation constructs compatibility directly using four differences, last anchor and reversed phase/step order from R918 verifier, verifies every new certificate, then marks all seven-omissions disjoint from any certificate via recursive complement enumeration. It asserts all extensions of all original six-transversals are marked. Final independent output columns: direction, six-transversals, new certificates, recursive nodes, unmarked seven-omissions:
```
3 1553 1550 6382308 0
4 1809 1627 6316285 0
5 1486 1697 8562058 0
7 1907 1430 5759904 0
14 1773 1504 5731963 0
20 1379 1260 5046568 0
25 1851 1464 6300256 0
26 1136 1176 6082960 0
45 1767 1469 6696972 0
47 1247 1108 1437255 0
54 1801 1081 4424071 0
56 1901 1277 1856402 81
57 1222 837 1194654 50
```
The remaining 81+50 unmarked seven-omissions in t=56,57 are not feasible witnesses, only unclassified. Their six-transversal extensions are all covered. The all-seven scan in t=56,57 was not completed in the additional run; retained complete six-transversal results and no other partial search claims. No independent mathematical reviewer yet.

Final generated certificate file SHA256 f3754bce78a9b2fe93629f11e7bbc1021731e85d6b2fa3e249eb36808be580fe; verifier output SHA256 00254551c0960474c2e3b227c89b533ffce93cd309fd11139c290904223531b6. Original first-stage cert file SHA256 8fb0544354ef8eb6ebb47fe4d76d2cd052f49f8ec9f849d2e7c6325e60b61a2d (16,794 certs, 139,705,216 generation nodes, 63,552,667 second DFS nodes). Reproduction source below combines the executed two generator variants via an optional fourth CLI argument; branch bodies are the same. Use R918 note's exact shape.cpp, verify_cap.cpp and pinned inputs; run g++ -O3 -std=c++17 r924.cpp -o r924; for t in 3 4 5 7 14 20 25 26 45 47 54; do ./r924 $t $t 2000000 full; done > r924_final_certs.txt; ./r924 56 57 2000000 >> r924_final_certs.txt. For the independent verifier replace main() of R918 verify_cap.cpp with the second block (retain definitions and dfs). Compile and execute, compare hashes/output. The source inputs and complete cert bytes can be regenerated from these fixed procedures.

## Generator
~~~cpp
#define main oldmain
#include "shape.cpp"
#undef main
using M=uint32_t; const M ALL=(1u<<26)-1;
int main(int argc,char**argv){int start=atoi(argv[1]),end=atoi(argv[2]);lim=atoll(argv[3]);ifstream f("patterns.txt"),g("cap20.txt");vector<array<int,4>>P;array<int,4>x;while(f>>x[0]>>x[1]>>x[2]>>x[3])P.push_back(x);assert(P.size()==12670);int t,k,h,l;long long reported;while(g>>t>>k>>h>>reported>>l){assert(!l);vector<M>C;for(int i=0;i<h;i++){int z,j;g>>z;M m=0;while(z--){g>>j;m|=1u<<j;}C.push_back(m);}if(t<start||t>end)continue;U D[n][n]={};for(auto [i,j,a,b]:P)D[i][j]|=1ULL<<mod(a+t*b);A.clear();for(int d=1;d<=30;d++){bool ok=true;for(int j=0;j<n;j++)if((D[j][j]>>d&1)||(D[j][j]>>(61-d)&1))ok=false;if(ok)A.push_back(d);}assert(A.size()==k);for(int i=0;i<n;i++)for(int j=0;j<n;j++){score[i][j]=0;for(int a=0;a<k;a++)for(int b=0;b<k;b++){U m=D[i][j];E[i][j][a][b]=F^(m|rot(m,-A[b])|rot(m,A[a])|rot(m,A[a]-A[b]));score[i][j]+=pop(E[i][j][a][b]);}}
vector<M>J;for(M m=63;m<=ALL;){if(all_of(C.begin(),C.end(),[&](M c){return c&m;}))J.push_back(m);M a=m&-m,b=m+a;m=b|(((b^m)>>2)/a);}
vector<M>newC;unordered_map<M,int>cache;long long tests=0,nd=0,good=0,unknown=0,excluded=0;int cutoff=0;for(M j:J){bool survives=false;for(M bits=ALL^j;bits;bits&=bits-1){M m=j|(bits&-bits);if(any_of(C.begin(),C.end(),[&](M c){return !(c&m);})||any_of(newC.begin(),newC.end(),[&](M c){return !(c&m);}))continue;auto it=cache.find(m);int r;if(it!=cache.end())r=it->second;else{vector<int>v;for(int i=0;i<n;i++)if(!(m>>i&1))v.push_back(i);assert(v.size()==19);r=feasible(v);nd+=nodes;tests++;if(r==0){
for(size_t i=0;i<v.size();){auto w=v;w.erase(w.begin()+i);int a=feasible(w);nd+=nodes;if(a==0)v=w;else i++;}M c=0;for(int i:v)c|=1u<<i;assert(!(c&m));newC.push_back(c);}else{cache[m]=r;if(r==1)good++;else unknown++;}}
if(r!=0){survives=true;break;}}
if(!survives)excluded++;if(nd>150000000){cutoff=1;break;}}
if(argc>4){
long long extraTests=0,extraNodes=0; int feasible19=0,unknown19=0;for(M m=127;m<=ALL;){if(!any_of(C.begin(),C.end(),[&](M c){return !(c&m);})&&!any_of(newC.begin(),newC.end(),[&](M c){return !(c&m);})){vector<int>v;for(int i=0;i<n;i++)if(!(m>>i&1))v.push_back(i);int r=feasible(v);extraTests++;extraNodes+=nodes;if(r==0){for(size_t i=0;i<v.size();){auto w=v;w.erase(w.begin()+i);int a=feasible(w);extraNodes+=nodes;if(a==0)v=w;else i++;}M c=0;for(int i:v)c|=1u<<i;newC.push_back(c);}else if(r==1)feasible19++;else unknown19++;}M a=m&-m,b=m+a;m=b|(((b^m)>>2)/a);}cerr<<t<<' '<<extraTests<<' '<<extraNodes<<' '<<feasible19<<' '<<unknown19<<endl;tests+=extraTests;nd+=extraNodes;good+=feasible19;unknown+=unknown19;
}
cout<<t<<' '<<J.size()<<' '<<excluded<<' '<<tests<<' '<<good<<' '<<unknown<<' '<<nd<<' '<<cutoff<<' '<<newC.size();for(M c:newC)cout<<' '<<c;cout<<endl;
}}
~~~

## Independent verifier replacement main
~~~cpp
int main(){ifstream f("patterns.txt"),g("cap20.txt"),r("r924_final_certs.txt");vector<array<int,4>>P;array<int,4>x;while(f>>x[0]>>x[1]>>x[2]>>x[3])P.push_back(x);map<int,vector<uint32_t>> extra;map<int,int> expected;int t,jc,ex,tests,good,unknown,cut,nn;long long nd;while(r>>t>>jc>>ex>>tests>>good>>unknown>>nd>>cut>>nn){assert(ex==jc&&!good&&!unknown&&!cut&&tests==nn);expected[t]=jc;while(nn--){uint32_t m;r>>m;assert(m&&m<(1u<<26));extra[t].push_back(m);}}int h,acheck,left;long long reported;const uint32_t all=(1u<<26)-1;while(g>>t>>acheck>>h>>reported>>left){vector<uint32_t>C;for(int c=0;c<h;c++){int z,j;g>>z;uint32_t m=0;while(z--){g>>j;m|=1u<<j;}C.push_back(m);}if(!extra.count(t))continue;memset(D,0,sizeof(D));for(auto [i,j,a,b]:P)D[i][j][mod(a+t*b)]=true;A.clear();for(int d=1;d<=30;d++){bool good=true;for(int i=0;i<n;i++){assert(!D[i][i][0]);if(D[i][i][d]||D[i][i][61-d])good=false;}if(good)A.push_back(d);}k=A.size();assert(k==acheck&&k<=H);for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int a=0;a<k;a++){V base{};for(int b=0;b<k;b++)for(int r=0;r<p;r++){bool ok=true;for(int u:{0,A[a]})for(int v:{0,A[b]})if(D[i][j][mod(r+v-u)])ok=false;if(ok)base[b]|=1ULL<<r;}for(int s=0;s<p;s++)for(int b=0;b<k;b++){U z=base[b];compat[i][j][a][s][b]=s?((z<<s)|(z>>(61-s)))&F:z;}}
nodes=0;for(uint32_t m:extra[t]){int anchor=31-__builtin_clz(m);uint32_t rem=m^(1u<<anchor);for(int a=0;a<k;a++){Dom dom{};for(int i=0;i<n;i++)if(rem>>i&1)dom[i]=compat[anchor][i][a][0];assert(!dfs(rem,dom));}}
vector<unsigned char> hit(1u<<26,0);
function<void(uint32_t,int,uint32_t)> mark=[&](uint32_t v,int k,uint32_t m){if(!k){hit[m]=1;return;}while(__builtin_popcount(v)>=k){uint32_t b=v&-v;v^=b;mark(v,k-1,m|b);}};for(uint32_t c:C)mark(all^c,7,0);for(uint32_t c:extra[t])mark(all^c,7,0);
int cnt=0,bad=0;for(uint32_t j=63;j<=all;){if(all_of(C.begin(),C.end(),[&](auto c){return c&j;})){cnt++;for(uint32_t b=all^j;b;b&=b-1)assert(hit[j|(b&-b)]);}uint32_t a=j&-j,b=j+a;j=b|(((b^j)>>2)/a);}assert(cnt==expected[t]);for(uint32_t j=127;j<=all;){bad+=!hit[j];uint32_t a=j&-j,b=j+a;j=b|(((b^j)>>2)/a);}cout<<t<<' '<<cnt<<' '<<extra[t].size()<<' '<<nodes<<' '<<bad<<endl;}}
~~~

## Next
First finish the 131 unclassified seven-omissions in 56 and 57 via direct exact CSP on complements, retaining validated certificates. Extend six-transversal exclusion to 46 remaining directions, prefer certificate-complement bitset marking to repeated linear scans. Test actual witnesses separately from cutoff. Do not repeat the 13 completed six-transversal direction searches or 11 completed global scans.