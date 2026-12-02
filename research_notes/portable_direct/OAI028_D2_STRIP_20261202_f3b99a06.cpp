#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
struct Run { int lo,hi,id; };
struct DSU { vector<int> p; explicit DSU(int n):p(n){} void reset(int n){iota(p.begin(),p.begin()+n+1,0);} int root(int x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;} void join(int x,int y){x=root(x);y=root(y);if(x!=y){if(x>y)swap(x,y);p[y]=x;}} };
int main(int argc,char**argv){
  vector<int> ps={3,5,13,17,29,37}; const int Q=3556995;
  const int W=argc>1?atoi(argv[1]):200,H=2*W+1,K=(H+31)/32;
  const int X=argc>2?atoi(argv[2]):(Q-1)/2;
  if(W<0||X<0||X>(Q-1)/2)return 2;
  vector<vector<vector<uint32_t>>> mask;
  for(int p:ps){mask.emplace_back(p,vector<uint32_t>(K));for(int x=0;x<p;++x)for(int j=0;j<H;++j)if((1LL*x*x+1LL*(j-W)*(j-W))%p==0)mask.back()[x][j/32]|=uint32_t(1)<<(j%32);}
  vector<uint32_t> bits(K);vector<int> pos(ps.size()),map(2*H+4);vector<Run> prev,cur;prev.reserve(H);cur.reserve(H);DSU ds(2*H+4);int prevN=1,peak=0;uint64_t sum=0;int active=0;
  for(int x=0;x<=X;++x){
    fill(bits.begin(),bits.end(),0);for(size_t k=0;k<ps.size();++k){for(int w=0;w<K;++w)bits[w]|=mask[k][pos[k]][w];if(++pos[k]==ps[k])pos[k]=0;}
    cur.clear();int start=0;uint32_t carry=0;
    for(int w=0;w<K;++w){uint32_t z=bits[w],t=z^((z<<1)|carry);carry=z>>31;while(t){int bit=__builtin_ctz(t),j=32*w+bit;if(j>=H)break;if((z>>bit)&1u)start=j;else cur.push_back({start,j-1,0});t&=t-1;}}
    if((bits[(H-1)/32]>>((H-1)%32))&1u)cur.push_back({start,H-1,0});
    int n=prevN+int(cur.size());ds.reset(n);size_t k=0;
    for(size_t j=0;j<cur.size();++j){int id=prevN+int(j)+1;if(x==0)ds.join(1,id);while(k<prev.size()&&prev[k].hi<cur[j].lo)++k;for(size_t h=k;h<prev.size()&&prev[h].lo<=cur[j].hi;++h)ds.join(id,prev[h].id);}
    fill(map.begin(),map.begin()+n+1,0);map[1]=1;int n2=1;active=0;
    for(size_t j=0;j<cur.size();++j){int r=ds.root(prevN+int(j)+1);if(!map[r])map[r]=++n2;cur[j].id=map[r];if(cur[j].id==1)active+=cur[j].hi-cur[j].lo+1;}
    prevN=n2;prev.swap(cur);peak=max(peak,active);sum+=active;
    if(x==100000 || x%250000==0 || !active || x==X){cout<<"x="<<x<<" active="<<active<<" peak="<<peak<<" sum="<<sum<<" runs="<<prev.size()<<"\n";}
    if(!active){cout<<"DEAD\n";return 1;}
  }
  cout<<"REACHED Q="<<Q<<" W="<<W<<" X="<<X<<" active="<<active<<" peak="<<peak<<" sum="<<sum<<"\n";
  for(const auto&r:prev)if(r.id==1)cout<<"["<<r.lo-W<<","<<r.hi-W<<"] ";cout<<"\n";
}
