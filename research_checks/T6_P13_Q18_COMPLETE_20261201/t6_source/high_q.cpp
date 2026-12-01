// Exact side-signature join for p=13, valuation 1, q-side 13 vs 13/12.
// Standalone auxiliary arithmetic; no native execution claim.
#include <array>
#include <vector>
#include <map>
#include <algorithm>
#include <cstdint>
#include <cassert>
#include <iostream>
using namespace std;
using Sig=array<int,6>;
constexpr int P=13,C=2331;
const Sig mod={13,169,2197,28561,371293,4826809};
struct Atom{int b,q,w;Sig s;};
vector<Atom> atoms;
int inv(int a,int m){int64_t t=0,u=1,r=m,s=a;while(s){auto q=r/s;auto v=t-q*u;t=u;u=v;v=r-q*s;r=s;s=v;}assert(r==1);return (t%m+m)%m;}
Sig add(Sig a,Sig b){for(int k=0;k<6;k++){a[k]+=b[k];if(a[k]>=mod[k])a[k]-=mod[k];}return a;}
struct Rec{vector<int> b;int mass;};
map<Sig,vector<Rec>> table13;
vector<int> path;
uint64_t visits=0,states=0,distinct=0,equal_count=0,unequal=0, pairs=0;
uint64_t digest=14695981039346656037ull;
array<uint64_t,2332> hist{};
void mix(uint64_t x){for(int i=0;i<8;i++){digest^=(x>>(8*i))&255;digest*=1099511628211ull;}}
void emit(int mass,Sig sig,int mode){states++;hist[mass]++;mix(mass);mix(path.size());for(auto b:path)mix(b);for(auto a:sig)mix(a);
 if(mode==0){auto &v=table13[sig]; for(const auto &r:v){pairs++;if(r.b==path)equal_count++;else {unequal++;cerr<<"NONTRIVIAL13 "<<r.mass<<" "<<mass<<"\n";}}v.push_back({path,mass});}
 else {auto it=table13.find(sig);if(it!=table13.end())for(const auto&r:it->second){pairs++;if(r.b==path)equal_count++;else{unequal++;cout<<"MATCH "<<r.mass<<" "<<mass<<" :";for(int b:r.b)cout<<" "<<b;cout<<" /";for(int b:path)cout<<" "<<b;cout<<"\n";}}}
}
// q is remaining vertical order, r is remaining *reduced* mass. Every atom has
// reduced mass w=13*(b mod 13)-1; actual mass=169*initial_q+sum(w).
// Sorted nondecreasing b gives exactly one representation for each multiset.
void dfs(int start,int q,int r,Sig sig,int mode,int initial_q){visits++;if(q==0)emit(C-r,sig,mode); // C-r includes initial 169*q0
 for(int i=start;i<(int)atoms.size();i++){const auto&a=atoms[i];if(a.q>q||a.w>r)continue;
  // If choosing this atom leaves q>0, at least one future atom costs >=12.
  if(q>a.q&&r-a.w<12)continue;
  // Larger b cannot have smaller q. If positive q is already too large no future atoms can fit.
  path.push_back(a.b);dfs(i,q-a.q,r-a.w,add(sig,a.s),mode,initial_q);path.pop_back();
 }
}
int main(){for(int b=1;b<=179;b++)if(b%P){Atom a{b,b/P,P*(b%P)-1,{}};for(int k=0;k<6;k++){int v=inv(b,mod[k]);int64_t t=1;for(int j=0;j<=k;j++)t=t*v%mod[k];a.s[k]=t;}atoms.push_back(a);}
 for(int q:{13,12}){visits=states=equal_count=unequal=pairs=0;digest=14695981039346656037ull;hist.fill(0);dfs(0,q,C-169*q,{},q==13?0:1,q);cout<<"Q "<<q<<" states "<<states<<" visits "<<visits<<" pairs "<<pairs<<" equal_count "<<equal_count<<" unequal "<<unequal<<" fnv64 "<<digest<<" keys13 "<<table13.size()<<"\n";cout<<"HIST";for(int i=0;i<=C;i++)if(hist[i])cout<<" "<<i<<":"<<hist[i];cout<<"\n";}
}
