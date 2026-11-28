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
A raw(A a){for(int k=1;k<=6;k++)a[k-1]&=(1LL<<(3*k))-1;return a;}
bool guard(int d){for(int n:{64,81,25,49,121,169,289,361,529,841,961,1369,1681,1849,2209})if(d%n==0)return false;return true;}
struct Atom{int c;A t,r;};vector<Atom> top;struct R{I key,mask;int cost;A t,r;};vector<R> roster;
void walk(int i,int cost,A t,A r,I mask){roster.push_back({key(red(t,H),H),mask,cost,t,r});for(int j=i;j<(int)top.size();j++){auto a=top[j];if(cost+a.c>C)break;walk(j,cost+a.c,red(add(t,a.t),J),raw(add(r,a.r)),mask|(1LL<<j));}}
struct Pair{int a,b,t;A r;};
// Exact actual layer4 rosters; raw scaled layer4 signature mod 2^(2k).
struct L4 {int cost,key; uint64_t sig;}; vector<L4> L;vector<Atom> low4;
uint64_t pack42(A a){uint64_t x=0;for(int k=6;k>=1;k--)x=(x<<(2*k))|((a[k-1]>>k)&((1LL<<(2*k))-1));return x;}
A un42(uint64_t x){A a{};for(int k=1;k<=6;k++){a[k-1]=(x&((1LL<<(2*k))-1))<<k;x>>=2*k;}return a;}
void walk4(int i,int c,A t,A r,int bound){L.push_back({c,(int)key(t,K),pack42(r)});for(int j=i;j<(int)low4.size();j++){auto a=low4[j];if(c+a.c>bound)break;walk4(j,c+a.c,red(add(t,a.t),K),raw(add(r,a.r)),bound);}}
template<class Fn> void stream4(int i,int c,A t,A r,int bound,Fn& fn){fn(c,(int)key(t,K),r);for(int j=i;j<(int)low4.size();j++){auto a=low4[j];if(c+a.c>bound)break;stream4(j,c+a.c,red(add(t,a.t),K),raw(add(r,a.r)),bound,fn);}}
int p21(A a){int x=0;for(int k=6;k>=1;k--)x=(x<<k)|(a[k-1]&((1<<k)-1));return x;}
A u21(int x){A a{};for(int k=1;k<=6;k++){a[k-1]=x&((1<<k)-1);x>>=k;}return a;}
int main(){for(int i=0;i<6;i++)for(int j=0;j<6;j++)for(int k=0;k<6;k++)J[i][j]+=H[i][k]*K[k][j];for(int k=0;k<6;k++){A t{};t[k]=1LL<<(5*(k+1));assert(red(t,J)==A{});}for(int j=1;j<=4;j++)for(int m=1;(1<<j)*m-1<=C;m+=2){A t=vec(m,j);assert(red(t,H)==A{});if(j<4)assert(red(t,J)==A{});}
for(int m=1;32*m-1<=C;m+=2)if(guard(32*m))top.push_back({32*m-1,red(vec(m,5),J),raw(vec(m,5))});walk(0,0,{},{},0);sort(roster.begin(),roster.end(),[](auto&a,auto&b){return a.key<b.key;});
vector<Pair> pairs;long long all=0;for(size_t i=0,j;i<roster.size();i=j){for(j=i+1;j<roster.size()&&roster[j].key==roster[i].key;j++);for(size_t l=i;l<j;l++)for(size_t r=l+1;r<j;r++){all++;auto&a=roster[l];auto&b=roster[r];if(a.mask&b.mask)continue;int t=key(red(solve(sub(b.t,a.t)),K),K);pairs.push_back({C-a.cost,C-b.cost,t,raw(sub(a.r,b.r))});}}
map<int,int> pos;for(int m=1;16*m-1<=C;m+=2)if(guard(16*m)){int s=key(red(solve(vec(m,4)),K),K);if(!pos.count(s)||pos[s]>16*m-1)pos[s]=16*m-1;}
vector<pair<A,int>> E;for(auto[s,c]:pos)E.push_back({unpack(s),c});vector<int>D(Q,C+1);vector<vector<int>>bucket(C+1);D[0]=0;bucket[0].push_back(0);vector<int> order;
for(int c=0;c<=C;c++)for(int s:bucket[c]){if(D[s]!=c)continue;order.push_back(s);A x=unpack(s);for(auto&[e,d]:E){if(c+d>C)continue;int y=key(red(add(x,e),K),K);if(c+d<D[y]){D[y]=c+d;bucket[c+d].push_back(y);}}}
vector<Pair> remain;int maxb=0,maxsmall=0;long long scans=0,joins=0;for(auto p:pairs){auto[a,b,t,r]=p;A tar=unpack(t);bool ok=false;for(int s:order){if(D[s]>min(a,b))break;int y=key(red(a<=b?sub(unpack(s),tar):add(unpack(s),tar),K),K);scans++;if(D[y]<=max(a,b)){ok=true;joins++;}}if(ok){remain.push_back(p);maxb=max(maxb,max(a,b));maxsmall=max(maxsmall,min(a,b));}}
cout<<"rosters "<<roster.size()<<" all "<<all<<" disjoint "<<pairs.size()<<" reachable "<<order.size()<<" survivors "<<remain.size()<<" scans "<<scans<<" joins "<<joins<<" maxb "<<maxb<<" maxsmall "<<maxsmall<<endl;
for(int bound:{1000,1100,1200,1300,1400,1500,1600,1700,1800,1900,2000,2112})cout<<bound<<" "<<count_if(remain.begin(),remain.end(),[&](auto p){return max(p.a,p.b)<=bound;})<<endl;
// count all layer 4 rosters by DP, budget bound
vector<unsigned long long> dp(maxb+1);dp[0]=1;for(int m=1;16*m-1<=maxb;m+=2)if(guard(16*m))for(int c=16*m-1;c<=maxb;c++)dp[c]+=dp[c-(16*m-1)];cout<<"layer4 rosters up to max "<<accumulate(dp.begin(),dp.end(),0ULL)<<" small "<<accumulate(dp.begin(),dp.begin()+maxsmall+1,0ULL)<<endl;
// Necessary layer3 signature Pareto set, no assumption about lower repair.
vector<int> d3(Q,C+1); vector<pair<int,A>> V3;for(int m=1;8*m-1<=C;m+=2)if(guard(8*m)){A t=vec(m,3);for(int k=1;k<=6;k++)t[k-1]>>=2*k;V3.push_back({8*m-1,t});}
vector<vector<int>> b3(C+1);vector<int> reach3;d3[0]=0;b3[0].push_back(0);for(int c=0;c<=C;c++)for(int x:b3[c]){if(d3[x]!=c)continue;reach3.push_back(x);A t=u21(x);for(auto&[v,s]:V3){if(c+v>C)break;int y=p21(add(t,s));if(c+v<d3[y]){d3[y]=c+v;b3[c+v].push_back(y);}}}
vector<vector<pair<int,int>>> F(Q);for(int x:reach3)for(int y:reach3)F[p21(sub(u21(x),u21(y)))].push_back({d3[x],d3[y]});for(auto&f:F){if(f.empty())continue;sort(f.begin(),f.end());int best=C+1,n=0;for(auto [x,y]:f)if(y<best){best=y;f[n++]={x,y};}f.resize(n);}
int bound=1600;for(int m=1;16*m-1<=bound;m+=2)if(guard(16*m))low4.push_back({16*m-1,red(solve(vec(m,4)),K),raw(vec(m,4))});walk4(0,0,{},{},bound);assert(L.size()==accumulate(dp.begin(),dp.begin()+bound+1,0ULL));cout<<"L4 rosters "<<L.size()<<" L3 states "<<reach3.size()<<endl;
// minimum cost per exact raw signature, keeping all possible lower-layer residuals
sort(L.begin(),L.end(),[](auto a,auto b){return tie(a.key,a.sig,a.cost)<tie(b.key,b.sig,b.cost);});L.erase(unique(L.begin(),L.end(),[](auto a,auto b){return a.key==b.key&&a.sig==b.sig;}),L.end());sort(L.begin(),L.end(),[](auto a,auto b){return tie(a.key,a.cost,a.sig)<tie(b.key,b.cost,b.sig);});vector<int> start(Q+1);size_t j=0;for(int x=0;x<=Q;x++){while(j<L.size()&&L[j].key<x)j++;start[x]=j;}
vector<int> idx(L.size());iota(idx.begin(),idx.end(),0);sort(idx.begin(),idx.end(),[&](int a,int b){return L[a].cost<L[b].cost;});cout<<"L4 unique signatures "<<L.size()<<endl;
int tested=0,surv3=0,excluded=0;long long visits=0,matched=0;vector<array<int,4>> ledger;
for(auto p:remain){if(max(p.a,p.b)>bound)continue;tested++;if(p.a>p.b){swap(p.a,p.b);p.t=key(red(sub(A{},unpack(p.t)),K),K);p.r=raw(sub(A{},p.r));}A tar=unpack(p.t);bool ok=false;long long rowjoins=0;for(int i:idx){auto x=L[i];if(x.cost>p.a)break;visits++;int ykey=key(red(sub(unpack(x.key),tar),K),K);if(D[ykey]>p.b)continue;A base=raw(add(p.r,un42(x.sig)));for(int j=start[ykey];j<start[ykey+1];j++){auto y=L[j];if(y.cost>p.b)break;matched++;rowjoins++;A res=raw(sub(base,un42(y.sig)));for(int k=1;k<=6;k++){I b=1LL<<(2*k);assert(res[k-1]%b==0);res[k-1]=-(res[k-1]/b);}int t3=p21(res);for(auto [a,b]:F[t3])if(a<=p.a-x.cost&&b<=p.b-y.cost){ok=true;break;}if(ok)break;}if(ok)break;}surv3+=ok;excluded+=!ok;ledger.push_back({p.a,p.b,p.t,ok});}
cout<<"bound "<<bound<<" tested "<<tested<<" eliminated "<<excluded<<" surviving "<<surv3<<" smaller visits "<<visits<<" matched actual raw signatures "<<matched<<endl;
vector<Pair> tail;for(auto p:remain){if(max(p.a,p.b)<=bound)continue;if(p.a>p.b){swap(p.a,p.b);p.t=key(red(sub(A{},unpack(p.t)),K),K);p.r=raw(sub(A{},p.r));}tail.push_back(p);}struct Query{int id,c;A base;};unordered_map<int,vector<Query>> queries;long long nq=0;for(int i=0;i<(int)tail.size();i++){auto p=tail[i];for(int j:idx){auto x=L[j];if(x.cost>p.a)break;int ykey=key(red(sub(unpack(x.key),unpack(p.t)),K),K);if(D[ykey]>p.b)continue;queries[ykey].push_back({i,x.cost,raw(add(p.r,un42(x.sig)))});nq++;}}
low4.clear();for(int m=1;16*m-1<=maxb;m+=2)if(guard(16*m))low4.push_back({16*m-1,red(solve(vec(m,4)),K),raw(vec(m,4))});vector<int> ok(tail.size());long long stream=0,streammatches=0;auto f=[&](int c,int key,A r){stream++;auto it=queries.find(key);if(it==queries.end())return;for(auto q:it->second){auto p=tail[q.id];if(ok[q.id]||c>p.b)continue;streammatches++;A res=raw(sub(q.base,r));for(int k=1;k<=6;k++){I b=1LL<<(2*k);assert(res[k-1]%b==0);res[k-1]=-(res[k-1]/b);}for(auto [a,b]:F[p21(res)])if(a<=p.a-q.c&&b<=p.b-c){ok[q.id]=1;break;}}};stream4(0,0,{},{},maxb,f);assert(stream==accumulate(dp.begin(),dp.end(),0ULL));cout<<"tail "<<tail.size()<<" queries "<<nq<<" streamed "<<stream<<" matched "<<streammatches<<" survives "<<accumulate(ok.begin(),ok.end(),0)<<endl;for(int i=0;i<(int)tail.size();i++)cout<<"tail row "<<tail[i].a<<" "<<tail[i].b<<" "<<tail[i].t<<" "<<ok[i]<<endl;

}
