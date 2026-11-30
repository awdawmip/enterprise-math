# R919 — Mixed universal-shape weighted capacity in 32 further directions

2026-12-01 Asia/Shanghai. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.

## Scope and provenance
Continue R918 at 4fbb9b34b91a78b578404f5ff9f40500c23d1fa3, with R904@737a186195725cb0a0a896121f13cafd6504ca9e, R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02, R895 W, M=14, scientific input a72226e2430ffa4786321ac86e7f0c599d5f0389 unchanged. Reused the R918 attached evidence archive, extracted patterns.txt and verified SHA256 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f, cap20.txt cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606. No regeneration of frozen patterns. Static auxiliary endpoint graph, not native BRC/Port/time computation; no native residual attribution or change to P000. Global entry pair verified at main@7aa931c9d0f2980498a5d9466f2e0949196a72a0, global P000 projection matches canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview and Source P000 V5, residual/joint observer contracts, continuation/portable rules and project method read. Current control source b86f7c0afd6794067bb6e0acc9122e73a280f37f. Owner inventory research3-20261201-0022-running-read SUCCEEDED, as of 2026-11-30T16:23:27.690274Z, RUNNING filter empty, execution_authorized=false. Original recovery r3-20261130-r904-own-recovery returned CONTROL_REQUEST_NOT_FOUND. Historical identity EM-DIRECT-82A007 / RA-708BCC309CE076D8BB599B91 not asserted as live. Informed independent research; no Task/CLAIM/Result mutation. Activity association pending.

## Theorem and proof
Use R918's graph G_t on 26 groups x 61 phases, D_ij, U_t and universal within-group shapes. For an independent set I having only universally admissible within-group classes, let w(I)=sum_j max(0,|I_j|-1)=N2(I)+N3(I)+N4(I); maximal universal shape size is <=4 by R918 and checked again for searched directions. R918 proves N2(I)<=20. For the following 32 further directions, w(I)<=23:
1,6,7,9,11,13,14,15,17,18,19,20,21,23,25,27,28,31,32,34,35,37,39,41,42,44,46,48,49,52,55,58.
Thus |I|<=26+23=49 and a universally admissible coloring requires >=33 colors since 32*49=1568<1586. Together with the 20 directions already excluded by R918 (>=35 colors), this excludes all universal-shape <=32-color palettes, including arbitrary group-specific label permutations, per-class translation/reflection of a common palette, in 52 of 59 viable directions. No assertion about arbitrary local-only steps or independent unrestricted fixed maps. Remaining 7 directions: 12,30,36,38,40,43,50. General bound remains 17..18 bits.

Algorithm correctness. A shape is a translation class of a nonempty subset of F61 with pairwise differences in U_t. Enumerate all anchored size 2,3,4 shapes and canonicalize by lexicographic minimum of all translations containing 0; absence of size 5 follows by the anchored five-point check. For a selected shape a with start s in group i and shape b with start z in group j, exact compatibility is z-s in E_ij(a,b) iff no difference r+v-u belongs to D_ij for u in a,v in b. Domains are 61-bit sets of starts; each selected shape intersects each remaining domain with the appropriate shifted mask. R918 reversal ensures both directions. Singletons are ignored only for this necessary upper bound: no claim of full-state compression or extension to a full coloring.

A counterexample of weight >=24 must have at least one group with >=3 vertices, since R918 caps pair support at 20. Anchor the smallest such group at phase zero (translation symmetry). Enumerate all its shapes; enumerate every other higher group in increasing index order, including all compatible starts and shapes. At any recursion state h higher groups are chosen, weight w accumulated. Let q be the number of unchosen groups with a nonempty pair domain. Any additional group of size >=2 must be among those q (a higher shape contains a pair), and there are at most 20-h such groups by R918. For each later eligible higher group j, let e_j be the largest available shape size minus two, or zero if none. Then every descendant has weight <= w+min(20-h,q)+sum_{j>last} e_j. Pruning when this is below target is valid; earlier omitted higher groups remain available as pair groups. At each state, if w+min(20-h,q)>=24, test whether enough additional pairs exist by exact include/skip DFS with minimum-domain selection, including every surviving pair/start. Its only mathematical prune is fewer active groups than required. In any counterexample, the branch matching its complete higher-group set reaches that pair test and succeeds. Therefore exhaustive NO excludes every counterexample. Search limits give CUT, never NO. A witness of weighted shape selection would be sufficient to refute the claimed upper bound on this reduced problem (and itself an independent set), without extending it to 32 colors.

## Executed evidence
Actual source code below, g++ -O3 -std=c++17. Run commands:
    ./mixed 1 10 24 2000000
    ./mixed 1 60 24 20000000 > mixed24.txt
    ./mixed 29 60 24 3000000 > mixed24b.txt
The first small run reproduced the first four NO rows; the second command stopped at runtime timeout after completing rows through 28, and the third completed all higher-shape directions >=29. No interrupted direction is counted as NO. Combined completed output covers all 39 directions with higher shapes. NO 32; CUT 7; YES 0. NO rows: 46,482,157 high recursion nodes and 19,647 pair recursion nodes; all recorded rows: 84,482,164 high and 54,141 pair nodes. Source mixed.cpp SHA256 119e8563870ca81f9b6f150ab43d558a7b8bfb93561b2ea62cce312ff430c909; combined output SHA256 0d587da1c599b3089ad84d07d17b7b27654a7948ae63518e1306e55db94ec79c. These hashes identify the actual locally executed files; no claim of independent upper-bound rerun. Exact algorithm and proof reviewed by author; independent review pending.

Columns: direction, pair-shape count, all shape count, disposition, high nodes, pair nodes.
~~~
1 5 7 NO 186507 0
6 5 7 NO 229854 0
7 3 4 NO 140726 0
9 4 5 NO 197635 0
11 7 15 NO 10499492 7901
12 7 19 CUT 20000001 27704
13 4 5 NO 212496 0
14 3 5 NO 200635 0
15 6 10 NO 1606018 3
17 4 6 NO 744869 3
18 6 13 NO 5947129 5730
19 5 6 NO 134967 0
20 3 4 NO 164872 0
21 7 15 NO 9487971 14
23 5 11 NO 4188979 5977
25 3 4 NO 198889 0
27 6 11 NO 2565655 0
28 4 6 NO 174558 0
30 5 11 CUT 3000001 2060
31 4 7 NO 892021 0
32 4 6 NO 224734 0
34 6 10 NO 1981557 0
35 5 7 NO 704244 6
36 6 11 CUT 3000001 15
37 5 7 NO 238042 0
38 6 14 CUT 3000001 1929
39 4 5 NO 137239 5
40 7 15 CUT 3000001 0
41 4 6 NO 430117 0
42 4 5 NO 201285 0
43 6 13 CUT 3000001 2780
44 5 7 NO 859795 8
46 5 6 NO 170200 0
48 4 5 NO 204364 0
49 5 7 NO 284317 0
50 6 11 CUT 3000001 6
52 6 10 NO 2664800 0
55 4 6 NO 244317 0
58 4 6 NO 363873 0
~~~

## Reproduction source mixed.cpp
Reconstruct patterns.txt by R917/R918's immutable recipe or reuse the matching R918 evidence archive.
~~~cpp
#include <bits/stdc++.h>
using namespace std; using U=uint64_t; constexpr int n=26,p=61,H=24; const U F=(1ULL<<61)-1; int mod(int x){return (x%61+61)%61;} U rot(U x,int s){s=mod(s);return s?((x<<s)|(x>>(61-s)))&F:x;} int pop(U x){return __builtin_popcountll(x);} using Dom=array<array<U,H>,n>; U E[n][n][H][H]; vector<vector<int>> S; int k,lo,hi; long long hn,pn,limit=20000000; bool cut; vector<array<int,3>> path,ans; int paircap=20; int maxweight;
// optional groups, one pair per group; exact MRV branching including skip.
bool pairs(uint32_t rem,const Dom&d,int need){if(++pn>limit){cut=true;return false;}if(need<=0){ans=path;return true;}int q=0,i=-1,m=INT_MAX;for(int j=0;j<n;j++)if(rem>>j&1){int c=0;for(int b=0;b<lo;b++)c+=pop(d[j][b]);if(c){q++;if(c<m)m=c,i=j;}}if(q<need)return false;rem^=1u<<i;for(int a=0;a<lo;a++){U z=d[i][a];while(z){int s=__builtin_ctzll(z);z&=z-1;Dom x=d;for(int j=0;j<n;j++)if(rem>>j&1)for(int b=0;b<lo;b++)x[j][b]&=rot(E[i][j][a][b],s);path.push_back({i,a,s});if(pairs(rem,x,need-1))return true;path.pop_back();if(cut)return false;}}return pairs(rem,d,need);}
// enumerate exact set of higher groups in increasing group order; all others may carry pairs.
bool high(uint32_t rem,const Dom&d,int last,int h,int w,int target){if(++hn>limit){cut=true;return false;}int active=0,extra=0;for(int j=0;j<n;j++)if(rem>>j&1){bool pa=false;for(int a=0;a<lo;a++)pa|=d[j][a]!=0;active+=pa;if(j>last){int ex=0;for(int a=lo;a<k;a++)if(d[j][a])ex=max(ex,int(S[a].size())-2);extra+=ex;}}if(w+min(paircap-h,active)+extra<target)return false; // each further high contributes extra beyond a pair
if(w+min(paircap-h,active)>=target){if(pairs(rem,d,target-w))return true;if(cut)return false;}
for(int i=last+1;i<n;i++)if(rem>>i&1)for(int a=lo;a<k;a++){U z=d[i][a];while(z){int s=__builtin_ctzll(z);z&=z-1;Dom x=d;uint32_t r=rem^(1u<<i);for(int j=0;j<n;j++)if(r>>j&1)for(int b=0;b<k;b++)x[j][b]&=rot(E[i][j][a][b],s);path.push_back({i,a,s});if(high(r,x,i,h+1,w+int(S[a].size())-1,target))return true;path.pop_back();if(cut)return false;}}return false;}
vector<int> canon(vector<int>s){vector<int>b;for(int a:s){vector<int>r;for(int x:s)r.push_back(mod(x-a));sort(r.begin(),r.end());if(b.empty()||r<b)b=r;}return b;}
int main(int argc,char**argv){int start=atoi(argv[1]),end=atoi(argv[2]),target=atoi(argv[3]);if(argc>4)limit=atoll(argv[4]);ifstream f("patterns.txt");vector<array<int,4>>P;array<int,4>x;while(f>>x[0]>>x[1]>>x[2]>>x[3])P.push_back(x);assert(P.size()==12670);for(int t=start;t<=end;t++){if(t==24)continue;bool D[n][n][p]={};for(auto [i,j,a,b]:P)D[i][j][mod(a+t*b)]=true;bool A[p]={};for(int d=1;d<p;d++){A[d]=true;for(int j=0;j<n;j++)if(D[j][j][d])A[d]=false;}set<vector<int>> C;for(int a=1;a<p;a++)if(A[a])C.insert(canon({0,a}));S.assign(C.begin(),C.end());lo=S.size();C.clear();for(int a=1;a<p;a++)if(A[a])for(int b=a+1;b<p;b++)if(A[b]&&A[b-a]){C.insert(canon({0,a,b}));for(int c=b+1;c<p;c++)if(A[c]&&A[c-a]&&A[c-b]){C.insert(canon({0,a,b,c}));for(int d=c+1;d<p;d++)assert(!(A[d]&&A[d-a]&&A[d-b]&&A[d-c]));}}S.insert(S.end(),C.begin(),C.end());k=S.size();assert(k<=H);if(k==lo)continue;for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int a=0;a<k;a++)for(int b=0;b<k;b++){U z=0;for(int r=0;r<p;r++){bool ok=true;for(int u:S[a])for(int v:S[b])if(D[i][j][mod(r+v-u)])ok=false;if(ok)z|=1ULL<<r;}E[i][j][a][b]=z;}hn=pn=0;cut=false;bool ok=false;for(int i=0;i<n&&!ok&&!cut;i++)for(int a=lo;a<k&&!ok&&!cut;a++){Dom d{};uint32_t rem=((1u<<n)-1)^(1u<<i);for(int j=0;j<n;j++)if(j!=i)for(int b=0;b<k;b++)d[j][b]=E[i][j][a][b];path={{i,a,0}};ok=high(rem,d,i,1,int(S[a].size())-1,target);}cout<<t<<' '<<lo<<' '<<k<<' '<<(cut?"CUT":ok?"YES":"NO")<<' '<<hn<<' '<<pn;if(ok)for(auto [i,a,s]:ans)cout<<' '<<i<<':'<<a<<':'<<s;cout<<endl;}}
~~~

## Next
Do not redo the completed 32 mixed-direction searches or R918's 20 excluded directions. Complete only 12,30,36,38,40,43,50, using tighter pair-domain bounds or conditional higher-shape support. Check any positive witness explicitly; no cutoff is a negative certificate. Independent author reimplementation or mathematical reviewer remains useful. Then move to variable local step palettes, which are outside this theorem. Activity association remains separate debt.
