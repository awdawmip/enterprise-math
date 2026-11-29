// New cross-join: Q13 vs Q11, exact signature filter and full comparison.
#define main high_q_previous_main
#include "high_q.cpp"
#undef main
#include <unordered_map>
struct Entry {Sig s;vector<int> b;int mass;};
vector<vector<Entry>> buckets;
vector<uint8_t> active;
uint64_t roster_count=0,visit_count=0,filter_hits=0,full_matches=0;
void stream(int start,int q,int rem,Sig sig,bool build){
 ++visit_count;
 if(q==0){++roster_count;++hist[C-rem];
  if(build){buckets[sig[5]].push_back({sig,path,C-rem});active[sig[5]]=1;}
  else if(active[sig[5]]){++filter_hits;for(const auto &e:buckets[sig[5]])if(e.s==sig){++full_matches;cout<<"MATCH mass "<<e.mass<<" "<<C-rem<<" :";for(int b:e.b)cout<<" "<<b;cout<<" /";for(int b:path)cout<<" "<<b;cout<<"\n";}}
 }
 for(int i=start;i<(int)atoms.size();i++){
  const auto&a=atoms[i];if(a.q>q)break;if(a.w>rem)continue;if(q>a.q&&rem-a.w<12)continue;
  path.push_back(a.b);stream(i,q-a.q,rem-a.w,add(sig,a.s),build);path.pop_back();
 }
}
int main(){
 for(int b=1;b<=179;b++)if(b%P){Atom a{b,b/P,P*(b%P)-1,{}};for(int k=0;k<6;k++){int v=inv(b,mod[k]);int64_t t=1;for(int j=0;j<=k;j++)t=t*v%mod[k];a.s[k]=t;}atoms.push_back(a);}
 buckets.resize(mod[5]);active.resize(mod[5]);
 stream(0,13,C-169*13,{},true);assert(roster_count==27866);
 cout<<"Q13 states "<<roster_count<<" visits "<<visit_count<<" buckets "<<std::count(active.begin(),active.end(),1)<<"\n";
 roster_count=visit_count=0;hist.fill(0);stream(0,11,C-169*11,{},false);
 assert(roster_count==568687514);cout<<"Q11 states "<<roster_count<<" visits "<<visit_count<<" filter_hits "<<filter_hits<<" full_matches "<<full_matches<<"\n";
 cout<<"HIST";for(int i=0;i<=C;i++)if(hist[i])cout<<" "<<i<<":"<<hist[i];cout<<"\n";
}
