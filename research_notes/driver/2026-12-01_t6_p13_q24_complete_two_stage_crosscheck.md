# T6 p13 Q24: complete independent two-stage exact signature crosscheck
2026-12-01; EM-DVR-DEBB5E; shared informed/nonblind context. Original EM-DIRECT-D03BC9 / RA-A468735D7C934B25C4B9614F, frozen science d84bd940cfb093cdc60e569f15cad58772a51dca; original RR author EM-T6SM-B134BD. Prior scope audit c1e3516f6c81db317ba5a7b098ae0643a4284268:research_notes/driver/2026-12-01_t6_p13_q24_scope_audit.md and pass27 RVP-68615541E37EFBB4EAB2@98b68bb120ea97f6ef00abd4d5edfcb5680c5b47. This upgrades the Q24 source-only join audit to an actually executed alternative enumeration, preserving author attribution and original model.
 
Under cap 2331 on EACH side and prior exclusion of valuation >=2, the six necessary local signatures are sum b^{-j} mod 13^j, j=1..6; b=(e+1)/13=13q+r, 1<=r<=12; e=169q+13r-1. See Q26 note adeb0b5fce4acb959d93374b5548caeef5a5ea53 for binomial inversion and valuation reduction, not requiring H0 equality or maximal-prime restriction. Q24 implies (12,12) or (13,11), up to reversal. Positive-q multisets and q=0 multiplicity vectors are enumerated separately, with nonnegative costs and fixed order; each full side has a unique split. Residual cap max 472. All b<=179 are covered, excluding multiples of 13. Sorted q permits early break on q>remaining; each horizontal roster sorted by cost permits early break on cost. Each complete histogram is compared exactly with generating-function coefficient DP. Signature key uses reversed mixed radix, bijective on the six residue ranges, total range 13^21<2^128. Modular products fit int64. For Q13-Q11 the sixth-coordinate boolean filter can only discard mismatched signatures; all retained candidates undergo full exact 128-bit binary search. Q12-Q12 sorts the complete exact keys and checks adjacency; no probabilistic hashes. Q13 reconstruction is a necessary join input, not a new Q26 result.
 
Actual execution: g++ -O3 -std=c++17, exit 0; wall 4.03 seconds, peak RSS 221912 KiB, assertions enabled. Output:
```
horizontal=87579
Q=13 vertical=7003 full=27866 hits=0 matches=0 histogram_equal=1
Q=12 vertical=410628 full=13584651 hits=0 matches=0 histogram_equal=1
Q12 collision=0
Q=11 vertical=2127910 full=568687514 hits=3556463 matches=0 histogram_equal=1
```
Both Q24 splits independently reproduced, including original author's candidate-filter count. Equal signatures in Q12 self-join force identical multisets, impossible for nonempty cancellation-normalized support; cross-split zero matches excludes other Q24 case. This is only a bounded necessary-model exclusion, not H0 completion, global T6=2332, Task completion or Result acceptance. Q14..23 remain open in the combined previously reviewed high/low Q evidence. Driver's own implementation is not a decisive independent review of own improvements. Existing nonterminal RETURN_TO_OWNER synthesis and child routing remain unchanged. No ownership or claim changes.
 
Exact executed source:
```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=__uint128_t; using S=array<int,6>;
constexpr int cap=2331,p=13,R=472;
S M{13,169,2197,28561,371293,4826809};
struct Atom{int q,w; S s;}; struct Horiz{int w;S s;};
vector<Atom> H,V,A; vector<Horiz> hs;
S add(S a,const S& b){for(int j=0;j<6;j++){a[j]+=b[j];if(a[j]>=M[j])a[j]-=M[j];}return a;}
int inv(int a,int m){int64_t x=0,y=1,b=m;while(a){int q=b/a;int t=b-q*a;b=a;a=t;int64_t z=x-q*y;x=y;y=z;}assert(b==1);return (x%m+m)%m;}
U key(const S& s){U k=s[5];for(int j=4;j>=0;j--)k=k*M[j]+s[j];return k;}
void horizontal(int i,int w,S s){if(i==(int)H.size()){hs.push_back({w,s});return;}auto a=H[i];for(;w<=R;w+=a.w,s=add(s,a.s))horizontal(i+1,w,s);}
vector<U> q13,q12;vector<uint8_t> filter(M[5]);uint64_t full,vert,hits,match;vector<uint64_t> hist;int Q,B;
void emit(int w,const S& s){vert++;for(auto& h:hs){int z=w+h.w;if(z>B)break;full++;hist[z]++;if(Q==11){int f=s[5]+h.s[5];if(f>=M[5])f-=M[5];if(!filter[f])continue;hits++;}U k=key(add(s,h.s));if(Q==13){q13.push_back(k);filter[(s[5]+h.s[5])%M[5]]=1;}else if(Q==12)q12.push_back(k);else if(binary_search(q13.begin(),q13.end(),k))match++;}}
void vertical(int i,int q,int w,S s){if(!q){emit(w,s);return;}for(int j=i;j<(int)V.size();j++){auto a=V[j];if(a.q>q)break;if(w+a.w>B)continue;vertical(j,q-a.q,w+a.w,add(s,a.s));}}
void run(int order){Q=order;B=cap-169*Q;full=vert=hits=match=0;hist.assign(B+1,0);vertical(0,Q,0,{});vector<vector<uint64_t>> dp(Q+1,vector<uint64_t>(B+1));dp[0][0]=1;for(auto a:A)for(int i=a.q;i<=Q;i++)for(int j=a.w;j<=B;j++)dp[i][j]+=dp[i-a.q][j-a.w];assert(hist==dp[Q]);cout<<"Q="<<Q<<" vertical="<<vert<<" full="<<full<<" hits="<<hits<<" matches="<<match<<" histogram_equal=1\n"<<flush;}
int main(){for(int b=1;b<=179;b++)if(b%p){Atom a{b/p,p*(b%p)-1,{}};for(int j=0;j<6;j++){int64_t t=1,v=inv(b,M[j]);for(int k=0;k<=j;k++)t=t*v%M[j];a.s[j]=t;}A.push_back(a);(a.q?V:H).push_back(a);}horizontal(0,0,{});sort(hs.begin(),hs.end(),[](auto a,auto b){return a.w<b.w;});cout<<"horizontal="<<hs.size()<<"\n";run(13);sort(q13.begin(),q13.end());assert(adjacent_find(q13.begin(),q13.end())==q13.end());q12.reserve(13584651);run(12);sort(q12.begin(),q12.end());auto d=adjacent_find(q12.begin(),q12.end());cout<<"Q12 collision="<<(d!=q12.end())<<"\n"<<flush;vector<U>().swap(q12);run(11);}
```
