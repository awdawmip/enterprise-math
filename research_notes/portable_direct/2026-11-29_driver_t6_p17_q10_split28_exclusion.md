# T6 unrestricted p17 Q10 split (2,8) excluded

2026-11-29. Progress event dvr-20261129-1500-p17-q28. Informed continuation of the same historical Driver's work, author-side, not independent decisive review or assertion of current claim.

Use the exact hypotheses, observer bridge and squared-17 cancellation from the Q<=10 theorem just saved at e5fb44e5f43150608189d4d9d3aca3376d840a94:research_notes/portable_direct/2026-11-29_driver_t6_p17_unrestricted_q11_exclusion.md. In particular separate exponent mass <=2331, H1..H5 equality, common denominators cancelled, no H0/maximal-prime requirement. The q8 side is exactly singleton a=137. For each positive-order roster V of q2, index its target sigma({137})-sigma(V), including its actual mass. Complete q0 DFS under cap 2331-minimum roster mass covers every feasible completion; test exact first-three mixed-radix projection then full five-component target, and individual combined mass. The first three components are only a necessary prefilter, no lossy acceptance. The exact full five-component key is injective over its residue domain. All targets sharing the key are checked. Zero raw five-component hits, hence (2,8) impossible in either orientation. Separate integer knapsack DP and factored count agree. Q<=10 remains unchanged; Q=10 still has (3,7),(4,6),(5,5).

## Actual computation
g++ -O3 -std=c++17 -pthread q28.cpp -o q28; /usr/bin/time -f 'elapsed=%e maxrss=%M' ./q28
```
q2 rosters 152 cap 1737 q0 states 771004156 prefilter_pass 4866 raw5 0 hits5 0 hits6 0 dp2 30964104903 dp8 1 factored 30964104903
elapsed=17.05 maxrss=25216
```
maxrss KiB. Factored coverage, not 30,964,104,903 explicit full comparisons. No floating point.

## Exact source construction
Take code block of immutable q56 note 9ce88e0c24a4d4c6e7daae049d9906df611639c3:research_notes/portable_direct/2026-11-29_driver_t6_p17_q11_split56_prefilter_join.md up to but excluding `struct Counts`. Append the following (same source used locally):
```cpp
struct Target{int w;S s;};vector<Target> targets;vector<uint8_t> pre(P3);U nodes=0,pass=0,raw5=0,h5=0,h6=0;int cap;
S sub(S a,const S&b){for(int k=0;k<6;k++)a[k]=(a[k]+mods[k]-b[k])%mods[k];return a;}
void stream(int a,int w,S s){++nodes;if(pre[key(s,3)]){++pass;U k=key(s,5);auto it=lower_bound(targets.begin(),targets.end(),k,[](const Target&t,U x){return key(t.s,5)<x;});for(;it!=targets.end()&&key(it->s,5)==k;++it){++raw5;if(w+it->w<=B){++h5;if(s[5]==it->s[5])++h6;}}}for(int j=a;j<17;j++){int c=17*j-1;if(w+c>cap)break;stream(j,w+c,add(s,sg[j]));}}
int main(){uint32_t m=1;for(int k=0;k<6;k++){m*=17;mods[k]=m;for(int a=1;a<=137;a++)if(a%17)sg[a][k]=powmod(powmod(a,m-m/17-1,m),k+1,m);}vector<R> v,q8;vert(v,2,18,0,{});vert(q8,8,18,0,{});assert(q8.size()==1&&q8[0].w==2328);int minw=B;for(auto&r:v){minw=min(minw,r.w);S s=sub(q8[0].s,r.s);targets.push_back({r.w,s});pre[key(s,3)]=1;}sort(targets.begin(),targets.end(),[](auto&a,auto&b){return key(a.s,5)<key(b.s,5);});cap=B-minw;stream(1,0,{});
vector<vector<U>> dp(9,vector<U>(B+1));dp[0][0]=1;for(int a=1;a<=137;a++){if(a%17==0)continue;int j0=a/17,c=17*a-1;for(int j=j0;j<=8;j++)for(int b=c;b<=B;b++)dp[j][b]+=dp[j-j0][b-c];}vector<U> l(B+1);l[0]=1;for(int a=1;a<17;a++)for(int b=17*a-1;b<=B;b++)l[b]+=l[b-(17*a-1)];for(int b=1;b<=B;b++)l[b]+=l[b-1];U n=0,fac=0,n8=0;for(U a:dp[2])n+=a;for(U a:dp[8])n8+=a;for(auto&r:v)fac+=l[B-r.w];assert(n==fac&&nodes==l[cap]&&n8==1);cout<<"q2 rosters "<<v.size()<<" cap "<<cap<<" q0 states "<<nodes<<" prefilter_pass "<<pass<<" raw5 "<<raw5<<" hits5 "<<h5<<" hits6 "<<h6<<" dp2 "<<n<<" dp8 "<<n8<<" factored "<<fac<<endl;}
```

## Provenance / next
Preserve all previous authors and exact scopes; new author-side direct evidence, no promotion. No new Task or claim. Next Q10 split (3,7), then (4,6),(5,5) with scalable joins and representative retention if collisions occur.