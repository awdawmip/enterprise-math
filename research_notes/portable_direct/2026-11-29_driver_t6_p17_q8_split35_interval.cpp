#include <array>
#include <vector>
#include <iostream>
#include <cassert>
#include <cstdint>
#include <algorithm>
using namespace std;
using U=uint64_t; using S=array<int,5>; using P=array<int,3>;
constexpr int B=2331, M=83521, N=24137569;
S mod,sg[138]; P pr[138]; int c4,c5,di;
int powmod(U a,U n,int m){U r=1;for(;n;n>>=1,a=a*a%m)if(n&1)r=r*a%m;return r;}
int norm(int64_t x,int m){x%=m;return x<0?x+m:x;}
int inv(int a,int m){return powmod(a,m-m/17-1,m);}
int center(int a){return a>M/2?a-M:a;}
S add(S a,const S& b){for(int i=0;i<5;i++){a[i]+=b[i];if(a[i]>=mod[i])a[i]-=mod[i];}return a;}
P add(P a,const P& b){for(int i=0;i<3;i++){a[i]+=b[i];if(a[i]>=mod[i])a[i]-=mod[i];}return a;}
P project(const S& s){int y=norm(int64_t(s[4]-s[3])*di,M),x=norm(s[3]-int64_t(c4)*y,M);P p;for(int i=0;i<3;i++)p[i]=norm(s[i]-x-int64_t(sg[2][i])*y,mod[i]);return p;}
int key(const P& p){return (p[2]*289+p[1])*17+p[0];}
struct R{S s;int w,next;};vector<int> head(N,-1);vector<R> idx; U checks=0,joined=0,small=0,budget=0,hits=0,rosters[9]{},expected=0,selected=0; int start=0,stop=0,query_side=-1; vector<U> lowprefix(B+1);
template<class F>void low(int a,int w,const S& s,const P& p,F& f){f(w,s,p);for(int j=a;j<=16;j++){int c=17*j-1;if(w+c>B)break;low(j,w+c,add(s,sg[j]),add(p,pr[j]),f);}}
template<class F>void vert(int q,int a,int w,const S& s,const P& p,int origin,F& f){if(q==0){U rank=rosters[origin]++; if(origin==query_side){if(rank<U(start)||rank>=U(stop))return;++selected;expected+=lowprefix[B-w];}low(3,w,s,p,f);return;}for(int j=a;j<=137;j++){if(j%17==0)continue;int h=j/17,c=17*j-1;if(h>q)break;if(w+c+289*(q-h)>B)continue;vert(q-h,j,w+c,add(s,sg[j]),add(p,pr[j]),origin,f);}}
int main(int argc,char** argv){assert(argc==5);int qa=stoi(argv[1]),qb=stoi(argv[2]);start=stoi(argv[3]);stop=stoi(argv[4]);assert(qa>=1&&qa<qb&&qb<=8&&start>=0&&stop>start); lowprefix[0]=1;for(int a=3;a<=16;a++)for(int b=17*a-1;b<=B;b++)lowprefix[b]+=lowprefix[b-(17*a-1)];for(int b=1;b<=B;b++)lowprefix[b]+=lowprefix[b-1];int m=1;for(int k=0;k<5;k++){m*=17;mod[k]=m;for(int a=1;a<=137;a++)if(a%17)sg[a][k]=powmod(inv(a,m),k+1,m);}c4=sg[2][3];c5=sg[2][4]%M;di=inv(norm(c5-c4,M),M);assert(norm(int64_t(c5-c4)*di,M)==1);for(int a=1;a<=137;a++)if(a%17)pr[a]=project(sg[a]);assert(pr[1]==P{}&&pr[2]==P{});
vector<vector<U>> dp(9,vector<U>(B+1)),full(9,vector<U>(B+1));dp[0][0]=full[0][0]=1;for(int a=1;a<=137;a++){if(a%17==0)continue;int q=a/17,c=17*a-1;for(int j=q;j<=8;j++)for(int b=c;b<=B;b++){full[j][b]+=full[j-q][b-c];if(a>=3)dp[j][b]+=dp[j-q][b-c];}}
auto total=[](const vector<U>&d){U n=0;for(U x:d)n+=x;return n;};
idx.reserve(total(dp[qb]));
auto build=[&](int w,const S& s,const P& p){int k=key(p);assert(k>=0&&k<N);idx.push_back({s,w,head[k]});head[k]=int(idx.size()-1);};vert(qb,18,0,{},{},qb,build);assert(idx.size()==total(dp[qb]));
auto query=[&](int w,const S& s,const P& p){++checks;for(int i=head[key(p)];i>=0;i=idx[i].next){++joined;auto& r=idx[i];int d4=r.s[3]-s[3],d5=r.s[4]-s[4];int y=center(norm(int64_t(d5-d4)*di,M));int x=center(norm(d4-int64_t(c4)*y,M));if(abs(x)>B/16||abs(y)>B/33)continue;++small;int wa=w+16*max(x,0)+33*max(y,0),wb=r.w+16*max(-x,0)+33*max(-y,0);if(wa>B||wb>B)continue;++budget;bool ok=true;for(int k=0;k<5;k++)if(norm(int64_t(s[k])-r.s[k]+x+int64_t(sg[2][k])*y,mod[k])){ok=false;break;}if(ok){++hits;cout<<"hit x="<<x<<" y="<<y<<" wa="<<wa<<" wb="<<wb<<'\n';}}};query_side=qa;vert(qa,18,0,{},{},qa,query);assert(U(stop)<=rosters[qa]&&selected==U(stop-start)&&checks==expected);cout<<"qa="<<qa<<" qb="<<qb<<" rostersA="<<rosters[qa]<<" rostersB="<<rosters[qb]<<" interval=["<<start<<","<<stop<<") selected="<<selected<<" expected="<<expected<<" reducedA="<<checks<<" reducedB="<<idx.size()<<" projection_pairs="<<joined<<" signed_bounds="<<small<<" budget_pass="<<budget<<" exact_hits="<<hits<<" fullA="<<total(full[qa])<<" fullB="<<total(full[qb])<<endl;return hits?2:0;}
