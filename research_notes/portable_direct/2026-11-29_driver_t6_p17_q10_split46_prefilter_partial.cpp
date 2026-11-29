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
U powmod(U a,U n,U m){U b=1;for(;n;n>>=1,a=a*a%m)if(n&1)b=b*a%m;return b;}
U key(const S&a){U t=0;for(int k=4;k>=0;k--)t=t*mod[k]+a[k];return t;}
void vert(vector<R>&v,int q,int a,int w,S s){if(!q){v.push_back({w,s});return;}for(int j=a;j<=137;j++){if(j%17==0)continue;int h=j/17,c=17*j-1;if(h>q)break;if(w+c+289*(q-h)>B)continue;vert(v,q-h,j,w+c,add(s,sg[j]));}}
void low(vector<R>&v,int a,int w,int cap,S s){v.push_back({w,s});for(int j=a;j<17;j++){int c=17*j-1;if(w+c>cap)break;low(v,j,w+c,cap,add(s,sg[j]));}}
U mix(U x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
struct Hash{vector<U> a;size_t mask;Hash():a(1ULL<<26),mask(a.size()-1){};void put(U k){U z=k+1;size_t i=mix(k)&mask;while(a[i]&&a[i]!=z)i=(i+1)&mask;a[i]=z;}bool get(U k)const{U z=k+1;size_t i=mix(k)&mask;while(a[i]&&a[i]!=z)i=(i+1)&mask;return a[i]==z;}};
constexpr U P=410338673ULL; // 17^7
uint32_t pref(const S&a){return ((a[3]%17*4913+a[2])*289+a[1])*17+a[0];}
int main(int argc,char**argv){uint32_t m=1;for(int k=0;k<5;k++){m*=17;mod[k]=m;for(int a=1;a<=137;a++)if(a%17)sg[a][k]=powmod(powmod(a,m-m/17-1,m),k+1,m);}vector<R> v,w,l4,l6;vert(v,4,18,0,{});vert(w,6,18,0,{});int m4=B,m6=B;for(auto&r:v)m4=min(m4,r.w);for(auto&r:w)m6=min(m6,r.w);low(l4,1,0,B-m4,{});low(l6,1,0,B-m6,{});auto by=[](const R&a,const R&b){return a.w<b.w;};sort(l4.begin(),l4.end(),by);sort(l6.begin(),l6.end(),by);cerr<<"rosters4="<<v.size()<<" rosters6="<<w.size()<<" lows4="<<l4.size()<<" lows6="<<l6.size()<<endl;
vector<vector<U>> dp(9,vector<U>(B+1));dp[0][0]=1;for(int a=1;a<=137;a++){if(a%17==0)continue;int q=a/17,c=17*a-1;for(int j=q;j<=8;j++)for(int b=c;b<=B;b++)dp[j][b]+=dp[j-q][b-c];}U n4=0,n6=0;for(U x:dp[4])n4+=x;for(U x:dp[6])n6+=x;Hash h;vector<U> bits((P+63)/64);U build=0;for(auto&r:w)for(auto&l:l6){if(r.w+l.w>B)break;S s=add(r.s,l.s);auto p=pref(s);assert(p<P);bits[p/64]|=1ULL<<(p%64);h.put(key(s));++build;}assert(build==n6);cerr<<"built="<<build<<" dp4="<<n4<<endl;
struct L{uint32_t a,b,c,d;}; vector<L> lp;lp.reserve(l4.size());for(auto&r:l4)lp.push_back({r.s[0],r.s[1],r.s[2],r.s[3]%17});
size_t from=argc>1?stoull(argv[1]):0,to=argc>2?stoull(argv[2]):v.size();assert(from<=to&&to<=v.size());constexpr int T=4;atomic<size_t> cur{from};array<thread,T> th;array<U,T> checks{},surv{},hits{};for(int t=0;t<T;t++)th[t]=thread([&,t]{for(;;){size_t i=cur.fetch_add(1);if(i>=to)break;auto&r=v[i];size_t n=upper_bound(l4.begin(),l4.end(),B-r.w,[](int w,const R&l){return w<l.w;})-l4.begin();checks[t]+=n;uint32_t d0=r.s[3]%17;for(size_t j=0;j<n;j++){auto l=lp[j];auto a=l.a+r.s[0];if(a>=17)a-=17;auto b=l.b+r.s[1];if(b>=289)b-=289;auto c=l.c+r.s[2];if(c>=4913)c-=4913;auto d=l.d+d0;if(d>=17)d-=17;uint32_t p=((d*4913+c)*289+b)*17+a;if(!(bits[p/64]>>(p%64)&1))continue;++surv[t];if(h.get(key(add(r.s,l4[j].s)))){++hits[t];if(hits[t]<10)cerr<<"hit roster="<<i<<" low="<<j<<endl;}}if(i%500==0)cerr<<"roster="<<i<<endl;}});for(auto&t:th)t.join();U nc=0,ns=0,nh=0;for(int t=0;t<T;t++){nc+=checks[t];ns+=surv[t];nh+=hits[t];}U expected=0;for(size_t i=from;i<to;i++)expected+=upper_bound(l4.begin(),l4.end(),B-v[i].w,[](int w,const R&l){return w<l.w;})-l4.begin();assert(nc==expected);if(from==0&&to==v.size())assert(nc==n4);cout<<"q4_q6 from="<<from<<" to="<<to<<" checks="<<nc<<" survivors="<<ns<<" exact_hits="<<nh<<" dp4="<<n4<<" dp6="<<n6<<endl;return nh?2:0;}
