# R921 — Local-step defect spread and integral omission-separation certificate

2026-12-01 Asia/Shanghai. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.

## Scope and provenance
Continue R920@2a7f36e3bbeba90f89a9fb27696bda1d1fc18fe4, R919@fa67408e81946e8cf0b629c6dd85593d24ab1911, R918@4fbb9b34b91a78b578404f5ff9f40500c23d1fa3, retaining their R904@737a186195725cb0a0a896121f13cafd6504ca9e/R902/R895 W, M=14 and scientific input a72226e2430ffa4786321ac86e7f0c599d5f0389. Static auxiliary graph; no native dynamics or BRC attribution. No change to P000. Global entry readback matched both blobs at 583855e599f295a28fda0d1413bf9dc42b96a635, P000 canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, current method/portable/continuation rules and ACTIVE worldview read. Control source 7037ea9b638cb47c0eadd978b93529d58132ec4c. RUNNING inventory research3-20261201-0221-running-read SUCCEEDED as of 2026-11-30T18:22:59.148079Z, tasks=[], execution_authorized=false. Original recovery r3-20261130-r904-own-recovery still CONTROL_REQUEST_NOT_FOUND. Historical author identity is not live authority. Independent informed continuation; no Task/CLAIM/Result mutation; Activity association pending.

## Theorem: in every pair-limited 32-coloring at least 20 colors are defective
Let G_t be R920's graph on 26 groups of 61 phases, U_t the universal allowed differences, and let s(j,c) be the size of a group/color cell in a proper coloring with 32 colors. Call a color clean if every same-group pair has universal difference, otherwise dirty. Assume s(j,c)<=2 for all j,c. For every one of the 59 viable directions:
* At least 114 nonuniversal pair cells are necessary, at least 20 distinct colors are dirty, and at least four groups contain a dirty cell.
* For directions 4,10,18,19,21,32,39,41,42,48,49,55,56 at least 117 nonuniversal pair cells are necessary.

Proof: write e_j for the number of empty cells in group j. Since group size is 61 and there are 32 colors, the pair count is p_j=29+e_j, single count 3-2e_j, with e_j in {0,1}. Thus total pair cells P=754+E where E=sum e_j. For each color, universal pair support is at most 20 by R918. Hence the dirty pair count is at least 114+E. A group has at most 30 pairs; at least four groups are dirty. A clean color covers at most 26+20=46 vertices and a dirty one at most 52. If d is the number of dirty colors, 1586<=46(32-d)+52d, hence d>=19. Equality d=19 forces every dirty color to cover 52 and every clean color 46: all colors present in every group, all dirty colors doubled in every group, and every clean color doubled in exactly 20 groups. The 13 clean colors' 6-element omission sets O_c (groups in which the clean color is not doubled) must each meet every R918 infeasible support certificate, and exactly three omissions must occur at each group. Let H_t be the family of all six-element subsets meeting every certificate. The integral certificates below give a weight vector w_t and integer b_t with w_t(O)<=b_t for all O in H_t, but 3 sum_j w_t(j)>13 b_t. Summing the 13 omission weights contradicts the required three occurrences per group. Hence d>=20. This conclusion allows arbitrary group-local pair differences and label permutations.

For the listed 13 directions there is a group j omitted by no H_t member (respectively 12,16,12,16,13 or 16,16,13,12,12,12,13,13,16). Consequently any color having 20 universal pair groups has a universal pair in j, even if that color also has nonuniversal pairs elsewhere. At least 32-p_j=3-e_j colors lack a universal pair in j and have at most 19 universal pair groups. The total universal pair count is <=640-(3-e_j). Thus dirty pair count >=117+E-e_j>=117.

## Extension beyond pair-limited shapes
For an arbitrary proper 32-coloring define H_j=sum_c max(0,s(j,c)-2), and k=number of clean colors. For each group, the number of omissions of clean universal pair support is at most 3+H_j: the 32-k dirty colors contribute at most 2 each before paying higher excess, and the clean ones at most 1 each plus 1 for a pair-support occurrence, before paying higher excess. Every clean omission set meets all R918 certificates and has size>=6. Thus 6k<=78+sum H_j. Further, for any of the exact signed separators below put M=max_j w_j, L=6M-b>0, v_j=L+M-w_j>=L. For a hitting set of size 6, v(O)>=6L+6M-b=7L; for size>=7, v(O)>=7L. Therefore 7L k<=3 sum v_j+sum v_j H_j. For k=13 the right-hand higher-excess term must be >=3 sum w_j-13b>0. This is a certified joint constraint on higher shape excess and defective colors, not a proof of unrestricted 32-color impossibility. The general 17..18 bit bound remains.

## Exact executed verification
Input archive R918_reproducible_evidence.zip SHA256 9e227887fd0783ee81d54882e86a6a782c34d871524ab61d465b1933a3168006; patterns.txt 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f; cap20.txt cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606. Executed original verify_cap.cpp again: 59 directions, 11104 certificates, 3881020 coverage tests, 36152388 recursion nodes. No changed input. Enumerated all C(26,6)=230230 omission subsets per direction with bitmask Gosper traversal; 379920309 certificate intersection checks; 126156 surviving subsets total, range 1136..3328. LP used only to discover separators (maximize 3 sum w -13 b with -1<=w<=1 and b>=w(O)), rounded to integral weights and rechecked exactly. Independent implementation using Python itertools.combinations and array filtering verified every integer separator and forced-inclusion claim. Gap range 1..18, largest coefficient magnitude 17. Original uncompressed separators.txt SHA256 b4e1be2297bd4e48bfb49e82891e5fd5f7b1b0e86db5303462732ab0e129346d. No floating-point assumption in theorem.

The following exact certificate table encodes each row as t,b,g,26 characters, where each character's base36 digit value minus 17 equals w_j in group order 0..25. g=3 sum w-13 b. Decode and verify with the code below.

~~~
1 2 1 iiiihhhgihghiiihihihhihhgi
2 -1 10 jijjgfffigfjjjigjgiffigffi
3 -2 11 jhjigfffjgfgijhijggfgigigf
4 0 6 ihiihghgihghiihhihiggighgh
5 -1 4 ihhigghgighhiiigiggggihhgg
6 2 1 jijjggffjigijjjgjhjfgjgggh
7 -1 4 ihhihhggigghiihghhiggihggg
8 -1 16 jiijhgffjgfhjhigjhjffjigfg
9 -1 7 ihjhifgfhggghiiiihjghhghfh
10 0 9 iiiihggfiggjiiihjhhfhiigfh
11 -2 2 kkoime00kccgsqmgycocciaa8o
12 -9 6 hegifefehefjgkgfkefefeefef
13 -1 1 ihhiggggihgiighgigiggihggh
14 -2 8 jijigfgfhffiijifihifghfhfh
15 -1 10 ihiihgggigggiihgihiggihhgh
16 6 3 ljlkiggclefillmgmjmdfjjgcl
17 -1 1 ihjhffhfiggfjigijfjgghfigi
18 -1 4 hhhhhghghhgiiiigihhgghgggi
19 -6 6 ggggggggggggggggiggggggggg
20 0 12 igjjhgffjhgijjjgihjggiigff
21 -6 12 gggggggggggggiggiggggggggg
22 0 18 jhjjfggfjhfijiihjgjgfigigi
23 -1 4 igijhggfigghjiigjhgfhigfgh
25 1 11 jiijigffhhfjjiihjhjfhihgfj
26 -2 2 igihghgghggihihgighgghgggh
27 -1 10 jhiihggfiggfiiihjgifhihhfh
28 -1 7 hhihhggghghhihhhigighhhhgi
29 1 5 iijiiggfigfhjjjhjhjfhiggfi
30 -2 8 iigiggggiggigiigigiggggggi
31 0 12 jijjghgfjhgjijhgighfgihifg
32 -1 4 iijihgffifghhjigjhifhgghfh
33 6 3 kkjiihfdihglllkglijghiigfl
34 -4 10 iggiggggigggigggiggggigggg
35 0 12 jijjihgfigfjijifjhjfgjhfff
36 -6 3 jfikgfebkfdikigbignbdkfcci
37 4 17 jijjihhfjhgjjjjhjijghjihgj
38 1 8 khjkigfdjhdilkjfihkffjhfej
39 -1 7 jijjhgffjffgijigihiffighfh
40 5 4 kjkkjggekfeikkkgkikeikiiei
41 -3 6 ighhgggghgghihhghhhgghhggg
42 -6 6 ggggggggggggiggggggggggggg
43 -1 1 jhjjhfgfiffjjjhfhgjffihgfg
44 2 1 jijjiggfjfffjjjhjiifgjhhfj
45 2 4 ihiiihgghhhhiiihiiihhhhihi
46 -2 14 ihjihfgfihgjhihgjgifghgffi
47 1 5 jhjihhffjhfjjjghhhighjhgfi
48 2 7 khkkihgejgeikikekikfekigeh
49 -6 6 gggggggggggggigggggggggggg
50 -5 2 hgkiecgcifdcmihemejedidjjg
51 1 8 iijihhffihfiijihjgjhgihhfi
52 -4 1 ghkgieccgecimkjfkiieeefifi
53 -4 1 jhkiheecfecfmkjgigifehghdh
54 2 7 ihjjhhffiifiijjgjiiggjhifj
55 -6 6 gggggggggggggigggggggggggg
56 -2 2 ighhhggghgghihhhigigghhggg
57 -1 10 ihihgghghhghiihhhgihghgigi
58 -2 11 jhhjhfffjgihjjigjgffgigffg
59 -4 1 hhihggddgfglhkhfhhhfhhgfdh
60 -4 1 hggigfgfifghigggjfjffihffg
~~~

Save table as sep36.txt, run Python verifier (equivalent to the executed second verifier, adding a decode checksum).
~~~python
import numpy as np
from itertools import combinations
from hashlib import sha256
C={}
assert sha256(open('cap20.txt','rb').read()).hexdigest()=='cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606'
for line in open('cap20.txt'):
 q=list(map(int,line.split()));t,k,h,reported,left=q[:5];assert left==0 and t not in C
 off=5;cs=[]
 for _ in range(h):
  n=q[off];js=q[off+1:off+1+n];off+=n+1;assert len(set(js))==n
  cs.append(sum(1<<j for j in js))
 assert off==len(q);C[t]=cs
assert len(C)==59 and sum(map(len,C.values()))==11104
m=np.array([sum(1<<j for j in js) for js in combinations(range(26),6)],dtype=np.int64);assert len(m)==230230
S={};raw=''
for line in open('sep36.txt'):
 t,b,g,word=line.split();t,b,g=map(int,(t,b,g));w=[int(c,36)-17 for c in word];assert len(w)==26 and t not in S
 raw+=' '.join(map(str,[t,b,g,*w]))+'\n';S[t]=(b,g,np.array(w,dtype=np.int64))
assert sha256(raw.encode()).hexdigest()=='b4e1be2297bd4e48bfb49e82891e5fd5f7b1b0e86db5303462732ab0e129346d'
assert set(S)==set(C)
forced=[];counts=[];gaps=[]
for t,cs in C.items():
 a=m.copy()
 for c in cs:a=a[(a&c)!=0]
 assert len(a)>0
 bits=(a[:,None]>>np.arange(26))&1
 b,g,w=S[t];assert max(bits@w)==b and 3*sum(w)-13*b==g>0
 counts.append(len(a));gaps.append(g)
 z=np.where(bits.sum(0)==0)[0].tolist()
 if z:forced.append((t,z))
print(len(C),sum(counts),min(counts),max(counts),min(gaps),max(gaps),forced)
~~~

## Next
Optimize omission-hypergraph weighted packing using all hitting sets, not just six-element ones, and certify bounds on clean colors with higher-shape excess. Then use the derived constraints for genuine arbitrary local-step coloring. No repeat of closed universal-shape family. Independent mathematical review remains open.
