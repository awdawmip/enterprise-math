// New observer on the previously generated q=12 side rosters, not a replay of q25.
#define main high_q_previous_main
#include "high_q.cpp"
#undef main
#include <limits>
struct Packed {uint64_t low;uint32_t high,index;};
static_assert(sizeof(Packed)==16);
vector<Packed> rows;
vector<uint32_t> hit_indices;
uint64_t count12=0,visit12=0;
void enum12(int start,int q,int rem,Sig sig,bool recover){
 visit12++;
 if(q==0){
  assert(count12<UINT32_MAX);
  uint64_t low=0,mul=1;
  for(int k=0;k<5;k++){low+=mul*uint64_t(sig[k]);mul*=uint64_t(mod[k]);}
  assert(low<mul);
  if(!recover) rows.push_back({low,uint32_t(sig[5]),uint32_t(count12)});
  else if(binary_search(hit_indices.begin(),hit_indices.end(),uint32_t(count12))){
   cout<<"ROSTER "<<count12<<" mass "<<C-rem<<" signature";for(auto x:sig)cout<<" "<<x;
   cout<<" b";for(int b:path)cout<<" "<<b;cout<<"\n";
  }
  count12++;
 }
 for(int i=start;i<(int)atoms.size();i++){const auto&a=atoms[i];if(a.q>q||a.w>rem)continue;if(q>a.q&&rem-a.w<12)continue;
  path.push_back(a.b);enum12(i,q-a.q,rem-a.w,add(sig,a.s),recover);path.pop_back();
 }
}
int main(){
 for(int b=1;b<=179;b++)if(b%P){Atom a{b,b/P,P*(b%P)-1,{}};for(int k=0;k<6;k++){int v=inv(b,mod[k]);int64_t t=1;for(int j=0;j<=k;j++)t=t*v%mod[k];a.s[k]=t;}atoms.push_back(a);}
 rows.reserve(13584651);enum12(0,12,C-169*12,{},false);assert(count12==13584651&&rows.size()==count12);
 sort(rows.begin(),rows.end(),[](const Packed&a,const Packed&b){if(a.high!=b.high)return a.high<b.high;if(a.low!=b.low)return a.low<b.low;return a.index<b.index;});
 uint64_t groups=0,pairs24=0,keys=0;digest=14695981039346656037ull;
 for(size_t i=0;i<rows.size();){size_t j=i+1;while(j<rows.size()&&rows[j].high==rows[i].high&&rows[j].low==rows[i].low)j++;keys++;for(size_t k=i;k<j;k++){mix(rows[k].low);mix(rows[k].high);mix(rows[k].index);}if(j-i>1){groups++;pairs24+=uint64_t(j-i)*(j-i-1)/2;for(size_t k=i;k<j;k++)hit_indices.push_back(rows[k].index);}i=j;}
 cout<<"Q24 split 12 12 states "<<count12<<" visits "<<visit12<<" distinct "<<keys<<" collision_groups "<<groups<<" distinct_pairs "<<pairs24<<" sorted_fnv64 "<<digest<<"\n";
 if(!hit_indices.empty()){sort(hit_indices.begin(),hit_indices.end());count12=visit12=0;enum12(0,12,C-169*12,{},true);assert(count12==13584651);}
}
