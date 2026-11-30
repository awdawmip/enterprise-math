# R923 — Certificate transversal and capacity obstruction

2026-12-01 Asia/Shanghai. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.

## Scope and provenance

Independent informed continuation of R922@defeef1e68b9ba84fb42f1f2057aeafda8c02dda, R921@2a0219d2fa1ac50cc989e8772b481a7eb7078393, R920@2a7f36e3bbeba90f89a9fb27696bda1d1fc18fe4 and R918@4fbb9b34b91a78b578404f5ff9f40500c23d1fa3. Fixed R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14, scientific input a72226e2430ffa4786321ac86e7f0c599d5f0389, 26 groups x 61 phases, T={1,...,60} minus {24}. No changes to input, P000 or native attribution. Static auxiliary graph, not a native BRC arithmetic/geometry operation.

Global entry pair verified at immutable main@6f56b22f4d4a09188acf8e898b7b48285ddd4405 (blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613). Global P000 V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; frozen Source P000 V5 blob dc84bdae6595b5e237a2ad50d8b21916adb2e447, frozen joint observer preservation blob 3923890d77a02d84b772f789e6912dd14f220d14; ACTIVE worldview, role entry, current continuation, portable and method rules consulted. Owner query r923-20261201-active-read SUCCEEDED, Source c9dac53c14acc1ea1bd59b642d9326d3d701a673, as-of 2026-11-30T20:22:09.529544Z, RUNNING-filter tasks=[], execution_authorized=false. Original recovery r3-20261130-r904-own-recovery still returns CONTROL_REQUEST_NOT_FOUND; historical EM-DIRECT-82A007 is not a verified live identity. No Task/CLAIM/Result mutation; Activity association pending.

## Theorem 1 — A much stronger direct transversal obstruction

Let C_t be the R918 family of certified incompatible group sets. For each color c, its omission set O_c consists of groups lacking a U_t-pair of that color. Each O_c hits every C in C_t. This remains true for unrestricted class sizes. R918's verified certificate family has |C|<=10, and every five-set J is disjoint from at least one C in C_t.

For a proper coloring with at most 32 labels (pad by unused labels), write s(j,c) for the cell cardinality. For a group j put:
- u_j = number of colors containing at least one U_t-pair;
- q_j = number of colors of size >=2 containing NO U_t-pair (these necessarily have nonuniversal differences);
- H_j = sum_c max(0,s(j,c)-2);
- e_j = number of empty labels;
- b_j = 32-u_j, the number of colors omitting j.
The exact identity 61=(32-e_j)+u_j+q_j+H_j gives
b_j=3+q_j+H_j-e_j.
Since each of the 32 O_c intersects C, sum_{j in C} b_j >=32. Consequently for EVERY certificate,
sum_{j in C} (q_j+H_j-e_j) >=32-3|C| >=2.             (1)

In particular the exceptional group support E={j:q_j+H_j>0} is a transversal of C_t, and hence |E|>=6. This is unconditional for arbitrary local shapes, subject only to proper 32-coloring of the fixed projection. For pair-limited coloring H_j=0 and q_j is exactly the number of nonuniversal pair cells, so at least SIX dirty groups are necessary, strengthening R922's five. Every five-group candidate is impossible, not merely the 98.28% removed by its sieve. For arbitrary shapes, the union of dirty groups and groups with H_j>0 must have at least six groups. E is a subset of that union, so the statement remains true even if a dirty cell also contains universal pairs.

When all dirty groups are contained in J, each certificate C disjoint from J has q_j=0 on C. Thus sum_{j in C} H_j >=32-3|C| (indeed plus sum e_j). For any disjoint family of such certificates, the lower bounds add. In particular define
B_t(J)=max { 32-3|C|, 64-3|C union C'| : C,C' in C_t, C,C' disjoint from J, and C intersect C'=empty in the second term }.
Then sum_{j notin J} H_j >= B_t(J).
The max is well-defined for |J|<=5. For fixed |J|=4 or 5, the exact enumeration below computes B, not the optimum of arbitrary certificate packings; using more than two edges can only strengthen the bound.

## Theorem 2 — Exact finite consequences

Re-executed the archived independent R918 verify_cap.cpp with exact input cap20.txt SHA256 cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606 and patterns.txt SHA256 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f. Actual output:
directions 59 certs 11104 covered 3881020 nodes 36152388 sizes 5:4 6:292 7:3617 8:6092 9:1089 10:10

For all 59 directions and all 882050 four-sets, B>=5. Directional minima: 5 in 9 directions, 8 in 46, 11 in 4. This strictly improves R922's universal minimum of one and its directional minima up to four.

For all 3881020 five-sets, B>=2; directional minima: 2 in 4 directions, 5 in 49, 8 in 6. The complete distribution (bound:count) is:
4-set: 5:37 8:37656 10:288 11:151881 13:10235 14:47713 16:79739 17:1245 19:226991 22:190446 25:111586 28:20963 31:3270.
5-set: 2:19 5:5085 8:393040 10:670 11:1276374 13:27246 14:428763 16:227754 17:13829 19:629923 22:523614 25:292428 28:54520 31:7755.

If a pair-limited proper 32-coloring has exactly six dirty groups J, J must be one of the 126156 six-element hitting sets of C_t, out of 13583570 total (59*C(26,6)); only 0.9287396465% survive this exact necessary condition. This is not a sufficiency or an existence result. The same candidate restriction holds if unrestricted E has exactly six groups. Each such six-set is inclusion-minimal, because no five-set hits all certificates; for every j in J there is a C with C intersect J={j}. In the pair-limited case (1) then gives q_j >= max_{C:C intersect J={j}}(32-3|C|), with stronger empty-label corrections available. Computed sums of these singleton-witness bounds never exceeded 90, so the total >=114 from R921 remains stronger. The per-group bounds can nevertheless constrain subsequent exact searches.

An attempted R922 matching/triple-support sieve independently computed 66606 -> 60738 (maximum clone-graph matching) -> 55821 (triple support capacity) surviving five-sets. These weaker results are dominated by (1), not used as proof. Do not repeat that five-group search.

## Reproduction (two independent traversals)

Use the pinned R918 archive/input above, rerun verify_cap.cpp, then compile each C++17 program using g++ -O3. First program traverses all J and finds the best disjoint certificate or certificate pair; second reverses the traversal and marks all J in each certificate complement. Both compute exact integer counts. Actual 59-direction histograms and six-set counts agreed. The main output SHA256 beb474b23d0b78a95b51513f0f6e17ac6f7da1337246e30f28ca25959949335d; independently projected output SHA256 ea0dbbe8c446053ef7da26ccda6fb366530efa3a84a2fc9c6e215e3a6800f6dc.

~~~cpp
#include <bits/stdc++.h>
using namespace std;using U=uint32_t;const U ALL=(1u<<26)-1;int pc(U x){return __builtin_popcount(x);}template<class F>void comb(int n,F fn){for(U J=(1u<<n)-1;J<=ALL;){fn(J);U a=J&-J,b=J+a;J=b|(((b^J)>>2)/a);}}
int main(){ifstream f("cap20.txt");int t,k,h,r,l;while(f>>t>>k>>h>>r>>l){assert(!l);vector<U>C;for(int i=0;i<h;i++){int n,j;f>>n;U m=0;while(n--){f>>j;assert(j>=0&&j<26&&!(m&(1u<<j)));m|=1u<<j;}assert(pc(m)<=10);C.push_back(m);}sort(C.begin(),C.end(),[](U a,U b){return pc(a)<pc(b);});int hits=0,minsum=100,maxsum=0,above114=0,min4=100,min5=100;map<int,long long> hist4,hist5;vector<pair<U,int>> duos;for(int i=0;i<h;i++)for(int j=i+1;j<h;j++)if(!(C[i]&C[j]))duos.emplace_back(C[i]|C[j],64-3*(pc(C[i])+pc(C[j])));sort(duos.begin(),duos.end(),[](auto a,auto b){return a.second>b.second;});for(int s:{4,5})comb(s,[&](U J){int b=0;for(U c:C)if(!(c&J)){b=32-3*pc(c);break;}assert(b>=2);for(auto [u,w]:duos){if(w<=b)break;if(!(u&J)){b=w;break;}}(s==4?hist4:hist5)[b]++;(s==4?min4:min5)=min(s==4?min4:min5,b);});comb(6,[&](U J){array<int,26>b{};for(U c:C){U x=c&J;if(!x)return;if(!(x&(x-1)))b[__builtin_ctz(x)]=max(b[__builtin_ctz(x)],32-3*pc(c));}hits++;int sum=accumulate(b.begin(),b.end(),0);for(U x=J;x;x&=x-1)assert(b[__builtin_ctz(x)]>=2);minsum=min(minsum,sum);maxsum=max(maxsum,sum);above114+=sum>114;});cout<<t<<' '<<hits<<' '<<min4<<' '<<min5<<' '<<minsum<<' '<<maxsum<<' '<<above114<<" |";for(auto [b,n]:hist4)cout<<' '<<b<<':'<<n;cout<<" |";for(auto [b,n]:hist5)cout<<' '<<b<<':'<<n;cout<<endl;}}
~~~

~~~cpp
#include <bits/stdc++.h>
using namespace std;using U=uint32_t;const U ALL=(1u<<26)-1;int pc(U x){return __builtin_popcount(x);}
// Enumerate fixed-size subsets of an arbitrary mask, independently of Gosper traversal.
template<class F> void sub(U a,int k,U m,F &f){if(!k){f(m);return;}while(pc(a)>=k){U p=a&-a;a^=p;sub(a,k-1,m|p,f);}}
int main(){ifstream f("cap20.txt");int t,k,h,r,l;vector<unsigned char> b(1u<<26);while(f>>t>>k>>h>>r>>l){vector<U>C;for(int i=0;i<h;i++){int n,j;f>>n;U m=0;while(n--){f>>j;m|=1u<<j;}C.push_back(m);}int hits=0;map<int,int> H[2];for(int s:{4,5,6}){fill(b.begin(),b.end(),0);for(int i=0;i<h;i++){U c=C[i];int w=32-3*pc(c);auto mark=[&](U J){b[J]=max(int(b[J]),w);};sub(ALL^c,s,0,mark);if(s<6)for(int j=i+1;j<h;j++)if(!(c&C[j])){w=64-3*pc(c|C[j]);sub(ALL^(c|C[j]),s,0,mark);}}auto collect=[&](U J){if(s==6)hits+=!b[J];else H[s-4][b[J]]++;};sub(ALL,s,0,collect);}cout<<t<<' '<<hits<<" |";for(auto [v,n]:H[0])cout<<' '<<v<<':'<<n;cout<<" |";for(auto [v,n]:H[1])cout<<' '<<v<<':'<<n;cout<<endl;}}
~~~

The first algorithm enumerates C(26,4)+C(26,5)+C(26,6) J per direction; sorted single/pair candidates guarantee the largest applicable bound. The second uses all complements with an independent recursive subset iterator. Compare the first two columns and both histograms per direction. No floating-point evidence is used. Independent mathematical review pending.

## Next

Close all <=5 dirty-group pair-limited searches. For the 126156 six-set transversals, target actual phase-compatibility rather than the same hitting-set relaxation: each of the twenty clean groups has at least 29 universal-pair colors, so >=580 universal supports there. If every color has at most 18 clean-group supports then <=576, impossible. Thus at least one color supports a 19-set of clean groups; if no 20-set is feasible, at least four colors must attain 19. More generally 2*n20+n19>=4, where n19 and n20 count exact support sizes. Test actual R918 pair CSP on those subsets or use the exact group-wise inequalities (1) with new mixed local-step compatibility certificates. The existing transversal family alone cannot exclude six-set J: choosing every omission set to contain J satisfies its hitting constraints. General fixed-map 17..18 bit bound unchanged; unrestricted local-shape encoding remains open.
