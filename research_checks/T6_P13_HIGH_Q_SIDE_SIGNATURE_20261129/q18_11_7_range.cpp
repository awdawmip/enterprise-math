#define main high_q_previous_main
#include "high_q.cpp"
#undef main
#include <atomic>
#include <thread>
#include <mutex>
constexpr int L=28561,K=4826809;
int I[3][3], fw[3]={12,25,38}; Sig f[3];
int red(int64_t a,int m){a%=m;return a<0?a+m:a;}
array<int,3> solve(Sig d){array<int,3>x{};for(int i=0;i<3;i++){int64_t v=0;for(int j=0;j<3;j++)v+=int64_t(I[i][j])*d[j+3];x[i]=red(v,L);}return x;}
Sig normalize(Sig s){auto x=solve(s);for(int k=0;k<3;k++){int64_t v=s[k];for(int j=0;j<3;j++)v-=int64_t(x[j])*f[j][k];s[k]=red(v,mod[k]);}return s;}
uint32_t key(Sig s){return s[0]+13*s[1]+2197*s[2];}
struct Row{uint32_t k,i; int s4,s5,s6,rem,x1;}; vector<Row> rows;vector<uint32_t> off; vector<uint64_t> bucket_mask; array<uint64_t,L> window_mask{}; constexpr int BW=(L+63)/64;
struct Stats{uint64_t visits=0,base=0,pairs=0,window=0,budget=0,matches=0;array<uint64_t,2332> hist{};};
struct Job{int start,q,rem;Sig s;vector<int> path;};vector<Job> jobs;mutex mu;
int xfirst(Sig s){return red(int64_t(I[0][0])*s[3]+int64_t(I[0][1])*s[4]+int64_t(I[0][2])*s[5],L);}
void emit3(int rem,Sig s,vector<int>&p,Stats&z,bool build){++z.base;++z.hist[C-rem];auto k=key(s);if(build){rows.push_back({k,uint32_t(z.base-1),s[3],s[4],s[5],rem,xfirst(s)});return;}if(off[k]==off[k+1])return; int sx=xfirst(s);z.pairs+=off[k+1]-off[k];if(!(bucket_mask[k]&window_mask[sx]))return;auto lo=rows.begin()+off[k],hi=rows.begin()+off[k+1]; auto scan=[&](int left,int right){auto a=lower_bound(lo,hi,left,[](const Row&r,int x){return r.x1<x;});auto b=upper_bound(a,hi,right,[](int x,const Row&r){return x<r.x1;});for(auto it=a;it!=b;++it){const auto&r=*it;int dx=sx-r.x1;if(dx>L/2)dx-=L;if(dx< -L/2)dx+=L;if(dx*12>r.rem||-dx*12>rem)continue;++z.window;Sig d{};d[3]=red(s[3]-r.s4,L);d[4]=red(s[4]-r.s5,mod[4]);d[5]=red(s[5]-r.s6,mod[5]);auto x=solve(d);int a=0,b=0;for(int j=0;j<3;j++){if(x[j]>L/2)x[j]-=L;if(x[j]>0)a+=x[j]*fw[j];else b-=x[j]*fw[j];}if(a>r.rem||b>rem)continue;++z.budget;bool ok=true;for(int k2=3;k2<6;k2++){int64_t v=-d[k2];for(int j=0;j<3;j++)v+=int64_t(x[j])*f[j][k2];if(red(v,mod[k2]))ok=false;}if(ok){++z.matches;lock_guard<mutex> g(mu);cout<<"MATCH target_index "<<r.i<<" left_rem "<<r.rem<<" right_rem "<<rem<<" delta";for(int t:x)cout<<" "<<t;cout<<" right_base";for(int t:p)cout<<" "<<t;cout<<"\n";}}};int left=sx-(C-169*11)/12,right=sx+rem/12;if(left<0){scan(0,right);scan(left+L,L-1);}else if(right>=L){scan(left,L-1);scan(0,right-L);}else scan(left,right);}
void walk(int start,int q,int rem,Sig s,vector<int>&p,Stats&z,bool build,int split=-1){if(split==0){jobs.push_back({start,q,rem,s,p});return;}++z.visits;if(q==0)emit3(rem,s,p,z,build);for(int i=start;i<(int)atoms.size();i++){const auto&a=atoms[i];if(a.q>q)break;if(a.w>rem)continue;if(q>a.q&&rem-a.w<12)continue;p.push_back(a.b);walk(i,q-a.q,rem-a.w,add(s,a.s),p,z,build,split<0?-1:split-1);p.pop_back();}}
int main(int argc,char**argv){int a=argc>1?atoi(argv[1]):12,b=18-a;for(int t=1;t<=179;t++)if(t%P){Atom x{t,t/P,P*(t%P)-1,{}};for(int k=0;k<6;k++){int v=inv(t,mod[k]);int64_t u=1;for(int j=0;j<=k;j++)u=u*v%mod[k];x.s[k]=u;}if(t<=3)f[t-1]=x.s;else atoms.push_back(x);}int m[3][6]{};for(int i=0;i<3;i++)for(int j=0;j<3;j++){m[i][j]=f[j][i+3]%L;m[i][j+3]=(i==j);}for(int i=0;i<3;i++){int j=i;while(j<3&&m[j][i]%13==0)j++;assert(j<3);for(int k=0;k<6;k++)swap(m[i][k],m[j][k]);int v=inv(m[i][i],L);for(int k=0;k<6;k++)m[i][k]=red(int64_t(m[i][k])*v,L);for(int j2=0;j2<3;j2++)if(j2!=i){int v2=m[j2][i];for(int k=0;k<6;k++)m[j2][k]=red(m[j2][k]-int64_t(v2)*m[i][k],L);}}for(int i=0;i<3;i++)for(int j=0;j<3;j++)I[i][j]=m[i][j+3];for(int i=0;i<3;i++){auto t=solve(f[i]);for(int j=0;j<3;j++)assert(t[j]==(i==j));}for(auto &x:atoms)x.s=normalize(x.s);
Stats st;vector<int> p;rows.reserve(a==11?24739092:a==12?1179995:8053);walk(0,a,C-169*a,{},p,st,true);assert(st.base==(a==11?24739092ull:a==12?1179995ull:8053ull));sort(rows.begin(),rows.end(),[](auto x,auto y){return x.k<y.k||(x.k==y.k&&x.x1<y.x1);});off.resize(K+1);uint32_t j=0;for(int k=0;k<K;k++){off[k]=j;while(j<rows.size()&&rows[j].k==uint32_t(k))j++;}off[K]=j;assert(j==rows.size());
bucket_mask.assign(K,0);for(const auto& rr:rows)bucket_mask[rr.k]|=uint64_t(1)<<(rr.x1/BW);
for(int sx=0;sx<L;sx++){for(int dx=-(C-169*a)/12;dx<=(C-169*b)/12;dx++)window_mask[sx]|=uint64_t(1)<<(red(sx+dx,L)/BW);}
cout<<"BUILD Q "<<a<<" base "<<st.base<<" visits "<<st.visits<<"\n"<<flush;cout<<"BUILD_HIST";for(int i=0;i<=C;i++)if(st.hist[i])cout<<" "<<i<<":"<<st.hist[i];cout<<"\n"<<flush;
if(a==b){atomic<uint32_t> nextkey{0};vector<Stats> ss(4);vector<thread> ts;for(int t=0;t<4;t++)ts.emplace_back([&,t](){auto &z=ss[t];while(true){uint32_t k0=nextkey.fetch_add(256);if(k0>=K)break;for(uint32_t k=k0;k<min(k0+256,uint32_t(K));k++){for(uint32_t j=off[k];j<off[k+1];j++)for(uint32_t i=off[k];i<j;i++){++z.pairs;auto &r=rows[i],&s=rows[j];Sig d{};d[3]=red(s.s4-r.s4,L);d[4]=red(s.s5-r.s5,mod[4]);d[5]=red(s.s6-r.s6,mod[5]);auto x=solve(d);int aa=0,bb=0;for(int j=0;j<3;j++){if(x[j]>L/2)x[j]-=L;if(x[j]>0)aa+=x[j]*fw[j];else bb-=x[j]*fw[j];}if(aa>r.rem||bb>s.rem)continue;++z.budget;bool ok=true;for(int k2=3;k2<6;k2++){int64_t v=-d[k2];for(int j=0;j<3;j++)v+=int64_t(x[j])*f[j][k2];if(red(v,mod[k2]))ok=false;}if(ok){++z.matches;lock_guard<mutex> g(mu);cout<<"MATCH left_index "<<r.i<<" right_index "<<s.i<<" left_rem "<<r.rem<<" right_rem "<<s.rem<<" delta";for(int t:x)cout<<" "<<t;cout<<"\n";}}}}});for(auto&t:ts)t.join();Stats z;for(auto&t:ss){z.pairs+=t.pairs;z.budget+=t.budget;z.matches+=t.matches;}cout<<"SELF Q "<<a<<" distinct_base_pairs "<<z.pairs<<" budget_hits "<<z.budget<<" full_matches "<<z.matches<<"\n";return 0;}
Stats shallow;walk(0,b,C-169*b,{},p,shallow,false,3);
auto printstats=[](const char* name,size_t lo,size_t hi,const Stats& z){cout<<name<<" "<<lo<<" "<<hi<<" base "<<z.base<<" visits "<<z.visits<<" quotient_pairs "<<z.pairs<<" window_pairs "<<z.window<<" budget_hits "<<z.budget<<" full_matches "<<z.matches<<"\nHIST";for(int i=0;i<=C;i++)if(z.hist[i])cout<<" "<<i<<":"<<z.hist[i];cout<<"\n"<<flush;};
cout<<"JOBS "<<jobs.size()<<"\n";printstats("SHALLOW",0,0,shallow);
// Weighted refinement of outer depth-three jobs [0,1000). Exact suffix DP.
int R=C-169*b,N=atoms.size();
vector<uint64_t> dp(size_t(N+1)*(b+1)*(R+1));
auto D=[&](int i,int q,int r)->uint64_t& {return dp[(size_t(i)*(b+1)+q)*(R+1)+r];};
for(int r=0;r<=R;r++) D(N,0,r)=1;
for(int i=N-1;i>=0;i--){auto a0=atoms[i];for(int q=0;q<=b;q++)for(int r=0;r<=R;r++){D(i,q,r)=D(i+1,q,r);if(q>=a0.q&&r>=a0.w)D(i,q,r)+=D(i,q-a0.q,r-a0.w);}}
struct Work{Job j;uint64_t count;};vector<Work> work;Stats pre;
const uint64_t LIMIT=2000000;
auto refine=[&](auto&& self,int start,int q,int rem,Sig s,vector<int>& path)->void{
 uint64_t n=D(start,q,rem);if(n<=LIMIT){work.push_back({{start,q,rem,s,path},n});return;}
 ++pre.visits;if(q==0)emit3(rem,s,path,pre,false);
 for(int i=start;i<N;i++){auto a0=atoms[i];if(a0.q>q)break;if(a0.w>rem||(q>a0.q&&rem-a0.w<12))continue;path.push_back(a0.b);self(self,i,q-a0.q,rem-a0.w,add(s,a0.s),path);path.pop_back();}
};
assert(a==11&&b==7);uint64_t expected=0;
for(size_t i=0;i<jobs.size();i++){auto& j0=jobs[i];expected+=D(j0.start,j0.q,j0.rem);refine(refine,j0.start,j0.q,j0.rem,j0.s,j0.path);}
uint64_t sum=pre.base;for(auto&w:work)sum+=w.count;assert(sum==expected);
vector<pair<size_t,size_t>> chunks;size_t start=0;uint64_t weight=0;
for(size_t k=0;k<work.size();k++){if(k>start&&weight+work[k].count>50000000ull){chunks.push_back({start,k});start=k;weight=0;}weight+=work[k].count;}if(start<work.size())chunks.push_back({start,work.size()});
cout<<"WEIGHTED_PLAN outer 0 "<<jobs.size()<<" work "<<work.size()<<" chunks "<<chunks.size()<<" expected "<<expected<<" limit "<<LIMIT<<"\n";printstats("REFINE_PREFIX",0,jobs.size(),pre);
for(size_t k=0;k<chunks.size();k++){auto [x,y]=chunks[k];uint64_t v=0;for(size_t j=x;j<y;j++)v+=work[j].count;cout<<"PLAN "<<k<<" "<<x<<" "<<y<<" "<<v<<"\n";}cout<<flush;
size_t lo=argc>2?stoull(argv[2]):0,hi=argc>3?min(chunks.size(),size_t(stoull(argv[3]))):chunks.size();assert(lo<=hi);
for(size_t ci=lo;ci<hi;ci++){auto [start,end]=chunks[ci];atomic<size_t> next{start};vector<Stats> ss(4);vector<thread> ts;for(int i=0;i<4;i++)ts.emplace_back([&,i](){while(true){size_t k=next.fetch_add(1);if(k>=end)break;auto&z=work[k].j;walk(z.start,z.q,z.rem,z.s,z.path,ss[i],false);}});for(auto&t:ts)t.join();Stats total;for(auto&s:ss){total.base+=s.base;total.visits+=s.visits;total.pairs+=s.pairs;total.window+=s.window;total.budget+=s.budget;total.matches+=s.matches;for(int i=0;i<=C;i++)total.hist[i]+=s.hist[i];}uint64_t exact=0;for(size_t k=start;k<end;k++)exact+=work[k].count;assert(total.base==exact);printstats("WEIGHTED_CHUNK",ci,ci+1,total);}
cout<<"WEIGHTED_COMPLETE "<<lo<<" "<<hi<<"\n";}
