#define main previous_main
#include "high_q.cpp"
#undef main
#include <unordered_map>
#include <atomic>
#include <thread>
#include <mutex>
constexpr int L=28561,K=4826809; int I[3][3],fw[3]={12,25,38}; Sig f[3];
int red(int64_t a,int m){a%=m;return a<0?a+m:a;}
array<int,3> solve(const Sig&s){array<int,3>x{};for(int i=0;i<3;i++){int64_t v=0;for(int j=0;j<3;j++)v+=int64_t(I[i][j])*s[j+3];x[i]=red(v,L);}return x;}
Sig normalize(Sig s){auto x=solve(s);for(int k=0;k<3;k++){int64_t v=s[k];for(int j=0;j<3;j++)v-=int64_t(x[j])*f[j][k];s[k]=red(v,mod[k]);}return s;}
int hkey(const Sig&s){return s[0]+13*s[1]+2197*s[2];}
struct Co{array<int,3>x;int z5,z6;};
Co coords(const Sig&s){auto x=solve(s);int z[2]{};for(int k=4;k<=5;k++){int64_t v=s[k];for(int j=0;j<3;j++)v-=int64_t(x[j])*f[j][k];int r=red(v,mod[k]);assert(r%L==0);z[k-4]=r/L;}return {x,z[0],z[1]};}
uint64_t key(int h,int a,int b){return uint64_t(h)+uint64_t(K)*(a+13*b);}
struct CarryRec{Sig s;Co c;int rem;uint64_t rank;};
vector<CarryRec> rightrows;unordered_multimap<uint64_t,uint32_t> indexR;vector<uint8_t> hseen(K);
struct Stat{uint64_t base=0,visits=0,hits=0,keyhits=0,valid=0;array<uint64_t,2332>hist{};};
mutex mx;
bool direct(const Sig&s,int rem,const CarryRec&r){if(hkey(s)!=hkey(r.s))return false;Sig d{};for(int k=3;k<6;k++)d[k]=red(r.s[k]-s[k],mod[k]);auto x=solve(d);int p=0,n=0;for(int j=0;j<3;j++){if(x[j]>L/2)x[j]-=L;if(x[j]>0)p+=fw[j]*x[j];else n-=fw[j]*x[j];}if(p>rem||n>r.rem)return false;for(int k=3;k<6;k++){int64_t v=-d[k];for(int j=0;j<3;j++)v+=int64_t(x[j])*f[j][k];if(red(v,mod[k]))return false;}return true;}
void insertR(const CarryRec&r,uint32_t id){int h=hkey(r.s);hseen[h]=1;vector<int> e[3];for(int j=0;j<3;j++){e[j].push_back(0);if(r.c.x[j]<(C-169*10)/fw[j])e[j].push_back(-1);if(r.c.x[j]+r.rem/fw[j]>=L)e[j].push_back(1);}for(int a:e[0])for(int b:e[1])for(int c:e[2]){int z5=red(r.c.z5+int64_t(a)*f[0][4]+int64_t(b)*f[1][4]+int64_t(c)*f[2][4],13);int z6=red(r.c.z6+int64_t(a)*f[0][5]+int64_t(b)*f[1][5]+int64_t(c)*f[2][5],169);indexR.emplace(key(h,z5,z6),id);}}
uint64_t lo=10100000,hi=20100000,want;
constexpr int Q=8,R=C-169*Q;
vector<uint64_t> counts;
uint64_t& D(int i,int q,int r){return counts[(size_t(i)*(Q+1)+q)*(R+1)+r];}
void init_counts(){int N=atoms.size();counts.resize(size_t(N+1)*(Q+1)*(R+1));for(int r=0;r<=R;r++)D(N,0,r)=1;for(int i=N-1;i>=0;i--){auto&a=atoms[i];for(int q=0;q<=Q;q++)for(int r=0;r<=R;r++){D(i,q,r)=D(i+1,q,r);if(q>=a.q&&r>=a.w)D(i,q,r)+=D(i,q-a.q,r-a.w);}}}
void rightwalk(int start,int q,int rem,Sig s,uint64_t rank){uint64_t n=D(start,q,rem);if(rank>=hi||rank+n<=lo)return;if(q==0){if(rank>=lo)rightrows.push_back({s,coords(s),rem,rank});++rank;}for(int i=start;i<(int)atoms.size()&&rank<hi;i++){auto&a=atoms[i];if(a.q>q)break;if(a.w>rem||(q>a.q&&rem-a.w<12))continue;uint64_t d=D(i,q-a.q,rem-a.w);if(d&&rank+d>lo)rightwalk(i,q-a.q,rem-a.w,add(s,a.s),rank);rank+=d;}}
void emitL(int rem,Sig s,Stat&z){++z.base;++z.hist[C-rem];int h=hkey(s);if(!hseen[h])return;++z.hits;auto c=coords(s);auto rr=indexR.equal_range(key(h,c.z5,c.z6));for(auto it=rr.first;it!=rr.second;++it){++z.keyhits;auto&r=rightrows[it->second];if(direct(s,rem,r)){++z.valid;lock_guard<mutex> g(mx);cout<<"MATCH right_rank "<<r.rank<<" left_rem "<<rem<<" right_rem "<<r.rem<<"\n";}}}
struct Job{int i,q,rem;Sig s;};vector<Job> jobs;
void leftwalk(int start,int q,int rem,Sig s,Stat&z,int depth=-1){if(depth==0){jobs.push_back({start,q,rem,s});return;}++z.visits;if(q==0)emitL(rem,s,z);for(int i=start;i<(int)atoms.size();i++){auto&a=atoms[i];if(a.q>q)break;if(a.w>rem||(q>a.q&&rem-a.w<12))continue;leftwalk(i,q-a.q,rem-a.w,add(s,a.s),z,depth<0?-1:depth-1);}}
