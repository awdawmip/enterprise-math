#include <array>
#include <vector>
#include <iostream>
#include <cassert>
#include <cstdint>
#include <algorithm>
using namespace std;
using U=uint64_t; using S=array<int,5>; using P=array<int,3>;
constexpr int B=2331,M=83521,N=24137569;
S mod,sg[138]; P pr[138]; int c4,di;
int powmod(U a,U n,int m){U r=1;for(;n;n>>=1,a=a*a%m)if(n&1)r=r*a%m;return r;}
int norm(int64_t x,int m){x%=m;return x<0?x+m:x;}
int inv(int a,int m){return powmod(a,m-m/17-1,m);}
int center(int a){return a>M/2?a-M:a;}
S add(S a,const S& b){for(int i=0;i<5;i++){a[i]+=b[i];if(a[i]>=mod[i])a[i]-=mod[i];}return a;}
P add(P a,const P& b){for(int i=0;i<3;i++){a[i]+=b[i];if(a[i]>=mod[i])a[i]-=mod[i];}return a;}
P project(const S& s){int y=norm(int64_t(s[4]-s[3])*di,M),x=norm(s[3]-int64_t(c4)*y,M);P p;for(int i=0;i<3;i++)p[i]=norm(s[i]-x-int64_t(sg[2][i])*y,mod[i]);return p;}
int key(const P& p){return (p[2]*289+p[1])*17+p[0];}
// Each positive atom uses one byte; at q<=6 at most six atoms. Low support uses bits 0..13.
bool disjoint(U a,U b){if((a&b&16383)!=0)return false; a>>=14;b>>=14;for(;a;a>>=8)for(U t=b;t;t>>=8)if((a&255)==(t&255))return false;return true;}
// Rows 4 and 5 fit 17 and 21 bits; mass fits 12. No lossy encoding.
U packed(int w,const S& s){return (U(w)<<38)|(U(s[4])<<17)|U(s[3]);}
struct Rec{U sig,support;};vector<Rec> index_records;vector<int> nxt;vector<int> head;
U visited=0,pairs=0,small=0,budget=0,exact=0,overlap=0,hits=0,rosters=0;int q0,bucket; U all_visited=0;
void visit(int w,const S& s,const P& p,U support){++all_visited;if(p[0]!=bucket)return;int k=key(p)/17;++visited;for(int i=head[k];i>=0;i=nxt[i]){++pairs;const auto& r=index_records[i];int t4=r.sig&131071,t5=(r.sig>>17)&2097151,ww=r.sig>>38;
 int d4=t4-s[3],d5=t5-s[4];int y=center(norm(int64_t(d5-d4)*di,M)),x=center(norm(d4-int64_t(c4)*y,M));if(abs(x)>B/16||abs(y)>B/33)continue;++small;
 if(w+16*max(x,0)+33*max(y,0)>B||ww+16*max(-x,0)+33*max(-y,0)>B)continue;
 ++budget;
 // Projection equality and row 4 reconstruction imply all first four congruences.
 // Check row 5 at its full original modulus.
 if(norm(int64_t(s[4])-t5+x+int64_t(sg[2][4])*y,mod[4]))continue;
 ++exact;
 assert(norm(int64_t(s[3])-t4+x+int64_t(sg[2][3])*y,M)==0);
 if(!disjoint(support,r.support)){++overlap;continue;}++hits;
 if(hits<=20)cout<<"disjoint_hit current_ordinal="<<visited-1<<" previous_ordinal="<<i<<" x="<<x<<" y="<<y<<" current_support="<<support<<" previous_support="<<r.support<<" current_weight="<<w<<" previous_weight="<<ww<<endl;
 }
 int i=int(index_records.size());index_records.push_back({packed(w,s),support});nxt.push_back(head[k]);head[k]=i;
}
void low(int a,int w,const S& s,const P& p,U support){visit(w,s,p,support);for(int j=a;j<=16;j++){int c=17*j-1;if(w+c>B)break;low(j,w+c,add(s,sg[j]),add(p,pr[j]),support|(U(1)<<(j-3)));}}
void vert(int q,int a,int w,const S& s,const P& p,U pos){if(q==0){++rosters;low(3,w,s,p,pos<<14);return;}for(int j=a;j<=137;j++){if(j%17==0)continue;int h=j/17,c=17*j-1;if(h>q)break;if(w+c+289*(q-h)>B)continue;vert(q-h,j,w+c,add(s,sg[j]),add(p,pr[j]),(pos<<8)|j);}}
int main(int argc,char** argv){assert(argc==3);q0=stoi(argv[1]);bucket=stoi(argv[2]);assert(q0>=1&&q0<=6&&bucket>=0&&bucket<17);head.assign(N/17,-1);assert(disjoint((U(18)<<14)|1,(U(19)<<14)|2));assert(!disjoint((U(18)<<14)|1,(U(19)<<14)|1));assert(!disjoint((U(18)<<14)|1,((U(19)<<8|18)<<14)|2));
 int m=1;for(int k=0;k<5;k++){m*=17;mod[k]=m;for(int a=1;a<=137;a++)if(a%17)sg[a][k]=powmod(inv(a,m),k+1,m);}c4=sg[2][3];di=inv(norm(sg[2][4]%M-c4,M),M);assert(norm(int64_t(sg[2][4]%M-c4)*di,M)==1);for(int a=1;a<=137;a++)if(a%17)pr[a]=project(sg[a]);assert(pr[1]==P{}&&pr[2]==P{});
 // Independent unbounded knapsack, tracking first projected coordinate.
 vector<vector<array<U,17>>> dp(q0+1,vector<array<U,17>>(B+1));dp[0][0][0]=1;
 for(int a=3;a<=137;a++){if(a%17==0)continue;int q=a/17,c=17*a-1,r=pr[a][0];for(int j=q;j<=q0;j++)for(int b=c;b<=B;b++)for(int t=0;t<17;t++)dp[j][b][(t+r)%17]+=dp[j-q][b-c][t];}
 U total=0,part=0;for(const auto& row:dp[q0]){part+=row[bucket];for(U x:row)total+=x;}assert(part<2147483647);index_records.reserve(part);nxt.reserve(part);
 vert(q0,18,0,{},{},0);assert(all_visited==total&&visited==part&&index_records.size()==part&&nxt.size()==part&&exact==overlap+hits);cout<<"q="<<q0<<" bucket="<<bucket<<" rosters="<<rosters<<" all_reduced="<<all_visited<<" bucket_reduced="<<visited<<" dp_bucket="<<part<<" projection_pairs="<<pairs<<" signed_bounds="<<small<<" budget_pass="<<budget<<" exact_nonself="<<exact<<" support_overlap="<<overlap<<" disjoint_hits="<<hits<<endl;return hits?2:0;
}
