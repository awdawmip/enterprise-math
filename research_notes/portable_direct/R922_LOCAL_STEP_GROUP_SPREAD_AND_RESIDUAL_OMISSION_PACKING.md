# R922 — Local-step group spread and residual omission packing

2026-12-01 Asia/Shanghai. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.

## Scope and provenance

Continue R921@2a0219d2fa1ac50cc989e8772b481a7eb7078393 and R920@2a7f36e3bbeba90f89a9fb27696bda1d1fc18fe4, with R918@4fbb9b34b91a78b578404f5ff9f40500c23d1fa3 certificates. R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14, input a72226e2430ffa4786321ac86e7f0c599d5f0389 retained. Static auxiliary graph; no native BRC/dynamics attribution or P000 modification. Global entry pair read back at 137a1776254d656a3220896f2558570596d878b4; global P000 V4 (blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc), ACTIVE worldview and current continuation, portable and research method rules consulted. Control read r922-20261201-running-read SUCCEEDED, Source 89378576ea884aea83a93fbb81a1fdc72b707400, as-of 2026-11-30T19:23:50.996590Z, RUNNING tasks=[], execution_authorized=false. Original recovery r3-20261130-r904-own-recovery returned CONTROL_REQUEST_NOT_FOUND. Historical EM-DIRECT-82A007 is not a current authenticated execution identity. Independent informed continuation, no Task/CLAIM/Result mutation. Activity association pending.

## Theorem 1: at least five dirty groups in every pair-limited 32-coloring

For every viable t (1..60 except 24), let G_t, U_t and C_t be the R918 projected graph, universal differences and family of certified infeasible group subsets. For each color c define O_c as the groups containing no U_t pair of that color. R918 implies |O_c|>=6 and O_c intersects each C in C_t, even for arbitrary cell sizes. Write H_t for the 6-element hitting sets. For a set J of four groups define
R_t(J) = union of (O minus J) over O in H_t containing J.
Exact verified fact: |R_t(J)|<=20 for every t,J.

Suppose all nonuniversal same-group same-color pairs occur in at most four groups; pad that set to a four-set J. Outside J, every cell is universally admissible. Assume each cell size <=2. Each outside group has 61 vertices, so >=29 of its 32 colors have a universal pair; at most three colors omit the group. Thus the 32 residual sets P_c=O_c minus J have size >=2, and sum |P_c|<=3*22=66. Let p count residuals of size exactly two. The sum is >=2p+3(32-p)=96-p, hence p>=30. Every such two-set extends J to a six-element hitting set, so is contained in R_t(J). With at most three occurrences per group, 2p<=3|R_t(J)|<=60. Equality forces p=30, |R_t(J)|=20, every group of R_t(J) exhausted by the 30 pairs. The two remaining residual sets must each have at least three vertices, all outside J union R_t(J), which has only two groups. Contradiction.

Therefore >=5 distinct groups must have nonuniversal differences. This strictly strengthens R921's >=4; its >=20 dirty colors and >=114 dirty pair cells remain separate necessary conditions.

## Theorem 2: unrestricted shapes, local excess versus defect spread

For arbitrary cell sizes let H_j=sum_c max(0,s(j,c)-2). If all nonuniversal differences occur in J of size four, then for j outside J, 61<=32+u_j+H_j with u_j the number of colors having a universal pair in j; hence omissions per group <=3+H_j. Set H=sum_{j notin J} H_j, r=|R_t(J)|. Same proof gives p>=30-H and 2p<=3r+sum_{j in R_t(J)}H_j<=3r+H. Thus H>=20-r. The case r=20,H=0 is impossible by Theorem 1. Consequently
H >= max(1,20-r).
Directional maximum r=16,17,18,19,20 occurs in respectively 2,5,22,20,10 directions; the first two classes require at least 4 and 3 units respectively of higher-shape excess outside the defect groups. This constrains unrestricted coloring without assuming every cell is at most two. In particular any unrestricted 32-coloring must have at least five dirty groups OR have higher-shape excess outside every four-set containing its dirty groups.

## Theorem 3: exact residual sieve for five dirty groups, pair-limited

Let J be any five-set containing all dirty groups. There are 21 outside groups, each omitted by <=3 colors. Residuals P_c are nonempty, hit every C_t member disjoint from J, and total size <=63. Define S(J) as the set of singleton residual hitting sets (their sole vertices), and Q(J) as the union of all two-element residual hitting sets disjoint from S(J). If S is empty, each residual has size>=2, impossible since 64>63. Otherwise, whenever a residual intersects S, replace it by one singleton from the intersection; this preserves hitting and can only decrease occupancy. Let x,y,z count resulting residuals of size 1,2,>=3. Then x+y+z=32, x<=3|S|, 2y<=3|Q|, and x+2y+3z<=63 implies x-z>=1 and y>=33-2x>=33-6|S|. Necessary condition:
floor(3|Q|/2) >= 33-6|S|.
Exact enumeration: of 59*C(26,5)=3,881,020 five-sets, 335,264 have S nonempty and only 66,606 pass this necessary condition (1.716% of all candidates). None of the 59 directions is completely eliminated at five groups. The sieve is a necessary condition, not a construction or an exact packing feasibility decision.

## Exact evidence

Archive R918_reproducible_evidence.zip from previous turn; cap20.txt SHA256 cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606; patterns.txt 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f. R918 supplies the original generator and exact verifier. Re-executed verify_cap.cpp: directions 59 certs 11104 covered 3881020 nodes 36152388 sizes 5:4 6:292 7:3617 8:6092 9:1089 10:10. Enumerated all six- and seven-element hitting sets by bitmask traversal; projected each six-set to its 15 four-subsets and 6 five-subsets, and seven-sets to their 21 five-subsets. Independently enumerated six-sets via Python itertools and NumPy, filtered by certificate intersections, and recomputed four-set unions; exact agreement for all 59 directions, 126156 six-sets, 882050 four-sets, 287203 extendible four-sets, 13 four-sets with union size 20, none above 20. For five-sets, a second direct residual certificate algorithm agreed byte for byte with the projected enumeration. Finally the combined direct verifier below reproduced both tables byte for byte, SHA256 dd30e2a8b4dfb52936d4f1db047d49a9b12feb19a5f1f0f0c0ef6574ced86a1e. No floating point used for the three theorems.

Exploratory alternative: optimize nonnegative weights v so all hitting sets of size 6 or 7 have weight>=1 and the eight smallest weights sum>=1. LP separation and exact rounded integer checks gave floor(3 sum(v)/min_hit_weight)=12 in all 59 directions, no improvement in pair-limited clean-color count over R921. This was not used in the new proof.

Reproduction: recover cap20.txt and patterns.txt from the pinned R918 evidence (or regenerate following R918), confirm their hashes and rerun R918 verify_cap.cpp. Compile this standalone verifier with g++ -O3 -std=c++17 direct.cpp -o direct; ./direct > direct.txt. Its output rows are t, number of extendible four-sets, maximum union size, number of four-sets with union size >=20, five-sets with nonempty S, five-sets passing the sieve. The direct algorithm works because a pair {p,q} hits all residual edges iff q lies in the intersection of those edges not containing p; singleton possibilities are the intersection of all residual edges. All masks use only 26 bits.

~~~cpp
#include <bits/stdc++.h>
using namespace std;
using U=uint32_t; const U ALL=(1u<<26)-1;
int pc(U x){return __builtin_popcount(x);}
U pair_union(const vector<U>&R,U avail){
 U Q=0;
 for(U x=avail;x;x&=x-1){
  U p=x&-x,Y=avail&~p;
  for(U m:R)if(!(m&p)){Y&=m;if(!Y)break;}
  if(Y)Q|=p|Y;
 }
 return Q;
}
int main(){
 ifstream f("cap20.txt");int t,k,h,r,l;
 while(f>>t>>k>>h>>r>>l){
  assert(!l);vector<U>C;
  for(int i=0;i<h;i++){
   int n,j;f>>n;U m=0;
   while(n--){f>>j;assert(j>=0&&j<26&&!(m&(1u<<j)));m|=1u<<j;}
   C.push_back(m);
  }
  int e4=0,max4=0,n20=0,e5=0,pass5=0;
  for(int s:{4,5})for(U J=(1u<<s)-1;J<=ALL;){
   U S=ALL^J;vector<U> R;
   for(U m:C)if(!(m&J)){S&=m;R.push_back(m);if(s==5&&!S)break;}
   assert(!R.empty());
   if(s==4){assert(!S);int q=pc(pair_union(R,ALL^J));if(q)e4++;max4=max(max4,q);if(q>=20)n20++;}
   else if(S){e5++;int q=pc(pair_union(R,(ALL^J)&~S));if(3*q/2>=33-6*pc(S))pass5++;}
   U a=J&-J,b=J+a;J=b|(((b^J)>>2)/a);
  }
  cout<<t<<' '<<e4<<' '<<max4<<' '<<n20<<' '<<e5<<' '<<pass5<<'\n';
 }
}
~~~

Exact executed output:
~~~
1 5007 19 0 5755 951
2 4474 17 0 5024 804
3 3823 17 0 4250 678
4 4457 18 0 5059 804
5 4210 18 0 4356 615
6 4858 18 0 5785 1153
7 4275 17 0 4936 971
8 5148 18 0 6016 1133
9 5346 19 0 6260 1141
10 4467 18 0 5148 1004
11 5960 19 0 7073 1741
12 5090 19 0 6020 1403
13 4486 18 0 5442 1161
14 4433 18 0 4956 765
15 5344 20 1 7186 1872
16 5187 19 0 5869 999
17 4835 18 0 5204 783
18 4809 19 0 6084 1593
19 5600 19 0 7014 1502
20 3919 18 0 4002 596
21 5245 20 2 7467 2146
22 4201 19 0 4258 663
23 4462 18 0 5254 1135
25 4581 20 1 5148 764
26 3520 17 0 3437 434
27 4870 19 0 5997 1426
28 4709 18 0 5131 802
29 4703 18 0 5520 1130
30 4534 18 0 4911 909
31 5151 19 0 5715 925
32 4571 19 0 4942 879
33 5029 18 0 5587 957
34 5088 19 0 6204 1289
35 4728 19 0 5352 1073
36 5832 19 0 7320 1947
37 5099 19 0 5534 1015
38 5350 19 0 6508 1504
39 5105 20 1 6181 1197
40 5557 19 0 6990 1795
41 4659 17 0 5962 1465
42 5232 18 0 6274 1245
43 5712 20 1 7115 1772
44 5409 18 0 6552 1331
45 4818 18 0 5170 831
46 4719 18 0 5749 1170
47 3770 16 0 3763 379
48 4952 20 2 6084 1337
49 5195 19 0 6063 1228
50 5788 20 1 6745 1428
51 5110 19 0 5928 1179
52 5374 20 2 6170 1197
53 5651 20 1 6693 1369
54 4464 18 0 4908 813
55 5255 18 0 6364 1357
56 4381 18 0 5018 791
57 3507 16 0 3540 473
58 4509 18 0 5280 1037
59 5326 20 1 6165 1008
60 5309 19 0 6826 1537
~~~

## Next
For 66,606 surviving five-sets, replace pair-union capacity by exact fractional or integer capacitated matching on the residual pair graph, then include residual triples; use the actual certificate hypergraph, not uniform marginal capacities. Keep the unrestricted higher-shape tradeoff. General fixed-map 17..18 bit bound unchanged. No repeat of closed universal-shape family. Independent mathematical review pending.
