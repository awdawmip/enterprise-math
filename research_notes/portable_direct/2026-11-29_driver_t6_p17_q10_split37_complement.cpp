#include <array>
#include <vector>
#include <algorithm>
#include <iostream>
#include <cstdint>
#include <cassert>
#include <thread>
#include <atomic>
using namespace std; using U=uint64_t; using S=array<uint32_t,5>; constexpr int B=2331;
S mod,sg[138]; struct R{int w;S s;};
S add(S a,const S&b){for(int k=0;k<5;k++){a[k]+=b[k];if(a[k]>=mod[k])a[k]-=mod[k];}return a;}
S sub(S a,const S&b){for(int k=0;k<5;k++){a[k]+=mod[k]-b[k];if(a[k]>=mod[k])a[k]-=mod[k];}return a;}
U powmod(U a,U n,U m){U b=1;for(;n;n>>=1,a=a*a%m)if(n&1)b=b*a%m;return b;}
U key(const S&a){U t=0;for(int k=4;k>=0;k--)t=t*mod[k]+a[k];return t;}
void vert(vector<R>&v,int q,int a,int w,S s){if(!q){v.push_back({w,s});return;}for(int j=a;j<=137;j++){if(j%17==0)continue;int h=j/17,c=17*j-1;if(h>q)break;if(w+c+289*(q-h)>B)continue;vert(v,q-h,j,w+c,add(s,sg[j]));}}
U mix(U x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
struct Hash{vector<U> a;size_t mask;U distinct=0;Hash():a(1ULL<<28),mask(a.size()-1){};void put(U k){U z=k+1;size_t i=mix(k)&mask;while(a[i]&&a[i]!=z)i=(i+1)&mask;if(!a[i]){a[i]=z;distinct++;}}bool get(U k)const{U z=k+1;size_t i=mix(k)&mask;while(a[i]&&a[i]!=z)i=(i+1)&mask;return a[i]==z;}};
U nodes=0;void lows(Hash&h,int a,int w,int cap,S s){h.put(key(s));++nodes;for(int j=a;j<17;j++){int c=17*j-1;if(w+c>cap)break;lows(h,j,w+c,cap,add(s,sg[j]));}}
void lowvec(vector<R>&v,int a,int w,int cap,S s){v.push_back({w,s});for(int j=a;j<17;j++){int c=17*j-1;if(w+c>cap)break;lowvec(v,j,w+c,cap,add(s,sg[j]));}}
int main(){uint32_t m=1;for(int k=0;k<5;k++){m*=17;mod[k]=m;for(int a=1;a<=137;a++)if(a%17)sg[a][k]=powmod(powmod(a,m-m/17-1,m),k+1,m);}vector<R> v,w,lo7,full7;vert(v,3,18,0,{});vert(w,7,18,0,{});int m3=B,m7=B;for(auto&r:v)m3=min(m3,r.w);for(auto&r:w)m7=min(m7,r.w);lowvec(lo7,1,0,B-m7,{});for(auto&r:w)for(auto&l:lo7)if(r.w+l.w<=B)full7.push_back({r.w+l.w,add(r.s,l.s)});cerr<<"q3_rosters="<<v.size()<<" q7_rosters="<<w.size()<<" q7_full="<<full7.size()<<" q0_cap="<<B-m3<<endl;
vector<vector<U>> dp(9,vector<U>(B+1));dp[0][0]=1;for(int a=1;a<=137;a++){if(a%17==0)continue;int q=a/17,c=17*a-1;for(int j=q;j<=8;j++)for(int b=c;b<=B;b++)dp[j][b]+=dp[j-q][b-c];}vector<U> l(B+1);l[0]=1;for(int a=1;a<17;a++)for(int b=17*a-1;b<=B;b++)l[b]+=l[b-(17*a-1)];for(int b=1;b<=B;b++)l[b]+=l[b-1];U n3=0,n7=0,fac=0;for(U x:dp[3])n3+=x;for(U x:dp[7])n7+=x;for(auto&r:v)fac+=l[B-r.w];assert(n3==fac&&n7==full7.size());
Hash h;lows(h,1,0,B-m3,{});assert(nodes==l[B-m3]);cerr<<"low_nodes="<<nodes<<" distinct="<<h.distinct<<" dp3="<<n3<<" dp7="<<n7<<endl;
constexpr int T=4;atomic<size_t> cur{0};array<thread,T> th;array<U,T> checks{},hits{};for(int t=0;t<T;t++)th[t]=thread([&,t]{for(;;){size_t i=cur.fetch_add(1);if(i>=v.size())break;auto&r=v[i];for(auto&b:full7){++checks[t];U k=key(sub(b.s,r.s));if(h.get(k)){++hits[t]; if(hits[t]<=20)cerr<<"hit roster="<<i<<" target_key="<<k<<" roster_mass="<<r.w<<"\n";}}}});for(auto&t:th)t.join();U nc=0,nh=0;for(int t=0;t<T;t++){nc+=checks[t];nh+=hits[t];}assert(nc==U(v.size())*full7.size());cout<<"q3_q7 complement checks="<<nc<<" raw5_hits="<<nh<<" q0_nodes="<<nodes<<" distinct="<<h.distinct<<" dp3="<<n3<<" dp7="<<n7<<" factored="<<fac<<endl;return nh?2:0;}
