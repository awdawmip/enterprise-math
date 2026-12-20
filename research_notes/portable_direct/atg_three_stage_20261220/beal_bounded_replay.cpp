#include <iostream>
#include <vector>
#include <set>
#include <unordered_set>
#include <numeric>
#include <cstdint>
#include <array>
#include <cassert>
using U=std::uint64_t;
constexpr U N=U{1}<<57;
struct Hash { size_t operator()(U x) const {
 x ^= x>>30; x *= 0xbf58476d1ce4e5b9ULL; x ^= x>>27;
 x *= 0x94d049bb133111ebULL; return x^(x>>31);
}};
int main() {
 std::set<U> gen={1};
 for(U b=2;b*b*b*b<N;++b) for(U x=b*b*b*b;;x*=b){
  gen.insert(x);if(x>(N-1)/b)break;
 }
 std::vector<U>s(gen.begin(),gen.end());
 std::unordered_set<U,Hash> t; t.reserve(1100000);
 t.insert(s.begin(),s.end());
 for(U b=1;b<(U{1}<<19);++b)t.insert(b*b*b);
 // Independent integer bit masks cheaply discard impossible lookups.
 std::vector<bool> mod1(65536),mod2(65537);
 for(U w:t){mod1[w&65535]=true;mod2[w%65537]=true;}
 auto has=[&](U w){return w>0&&w<N&&mod1[w&65535]&&mod2[w%65537]&&t.count(w);};
 U pairs=0;std::array<U,2>hits{},primitive{};
 for(size_t i=0;i<s.size();++i)for(size_t j=i;j<s.size();++j){
  ++pairs;
  bool a=has(s[j]+s[i]),b=has(s[j]-s[i]);
  if(a||b){const bool p=std::gcd(s[i],s[j])==1;
   if(a){++hits[0];primitive[0]+=p;} if(b){++hits[1];primitive[1]+=p;}
  }
 }
 std::cout<<s.size()<<" "<<t.size()<<" "<<pairs<<" "<<hits[0]<<" "<<primitive[0]<<" "<<hits[1]<<" "<<primitive[1]<<"\n";
 if(pairs!=s.size()*(s.size()+1)/2)return 1;
}
