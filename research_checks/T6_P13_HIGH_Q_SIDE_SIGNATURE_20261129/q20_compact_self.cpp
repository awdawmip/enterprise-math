#define main high_q_previous_main
#include "high_q.cpp"
#undef main
#include <atomic>
#include <thread>
#include <mutex>
constexpr int L=28561,K=4826809,Q=10,RC=C-169*Q,W=RC/12;
int I[3][3],fw[3]={12,25,38};Sig f[3];
int red(int64_t a,int m){a%=m;return a<0?a+m:a;}
array<int,3> solve(Sig d){array<int,3>x{};for(int i=0;i<3;i++){int64_t v=0;for(int j=0;j<3;j++)v+=int64_t(I[i][j])*d[j+3];x[i]=red(v,L);}return x;}
Sig normalize(Sig s){auto x=solve(s);for(int k=0;k<3;k++){int64_t v=s[k];for(int j=0;j<3;j++)v-=int64_t(x[j])*f[j][k];s[k]=red(v,mod[k]);}return s;}
uint32_t key(Sig s){return s[0]+13*s[1]+2197*s[2];}
struct Row{uint64_t a,b;};static_assert(sizeof(Row)==16);
vector<Row> rows;vector<uint32_t> off;uint64_t base=0,vis=0;array<uint64_t,2332> hist20{};
uint32_t getkey(Row r){return r.a>>25;}int x1(Row r){return (r.a>>10)&32767;}int rem(Row r){return r.a&1023;}
Sig upper(Row r){Sig s{};s[3]=r.b&32767;s[4]=(r.b>>15)&524287;s[5]=(r.b>>34)&8388607;return s;}
void walk(int start,int q,int r,Sig s){++vis;if(q==0){++base;++hist20[C-r];auto x=solve(s);assert(r>=0&&r<1024&&x[0]>=0&&x[0]<32768);rows.push_back({(uint64_t(key(s))<<25)|(uint64_t(x[0])<<10)|uint64_t(r),uint64_t(s[3])|(uint64_t(s[4])<<15)|(uint64_t(s[5])<<34)});}for(int i=start;i<(int)atoms.size();i++){const auto&a=atoms[i];if(a.q>q)break;if(a.w>r)continue;if(q>a.q&&r-a.w<12)continue;walk(i,q-a.q,r-a.w,add(s,a.s));}}
struct Stats{uint64_t pairs=0,window=0,budget=0,match=0;};mutex mu;
void check(Row r,Row s,Stats&z){++z.window;auto a=upper(r),b=upper(s);Sig d{};for(int k=3;k<6;k++)d[k]=red(b[k]-a[k],mod[k]);auto x=solve(d);int aa=0,bb=0;for(int j=0;j<3;j++){if(x[j]>L/2)x[j]-=L;if(x[j]>0)aa+=x[j]*fw[j];else bb-=x[j]*fw[j];}if(aa>rem(r)||bb>rem(s))return;++z.budget;for(int k=3;k<6;k++){int64_t v=-d[k];for(int j=0;j<3;j++)v+=int64_t(x[j])*f[j][k];if(red(v,mod[k]))return;}++z.match;lock_guard<mutex>g(mu);cout<<"MATCH packed "<<r.a<<" "<<r.b<<" "<<s.a<<" "<<s.b<<" delta";for(int t:x)cout<<" "<<t;cout<<"\n";}
int main(){for(int t=1;t<=179;t++)if(t%P){Atom x{t,t/P,P*(t%P)-1,{}};for(int k=0;k<6;k++){int v=inv(t,mod[k]);int64_t u=1;for(int j=0;j<=k;j++)u=u*v%mod[k];x.s[k]=u;}if(t<=3)f[t-1]=x.s;else atoms.push_back(x);}int m[3][6]{};for(int i=0;i<3;i++)for(int j=0;j<3;j++){m[i][j]=f[j][i+3]%L;m[i][j+3]=(i==j);}for(int i=0;i<3;i++){int j=i;while(j<3&&m[j][i]%13==0)j++;assert(j<3);for(int k=0;k<6;k++)swap(m[i][k],m[j][k]);int v=inv(m[i][i],L);for(int k=0;k<6;k++)m[i][k]=red(int64_t(m[i][k])*v,L);for(int j2=0;j2<3;j2++)if(j2!=i){int v2=m[j2][i];for(int k=0;k<6;k++)m[j2][k]=red(m[j2][k]-int64_t(v2)*m[i][k],L);}}for(int i=0;i<3;i++)for(int j=0;j<3;j++)I[i][j]=m[i][j+3];for(int i=0;i<3;i++){auto t=solve(f[i]);for(int j=0;j<3;j++)assert(t[j]==(i==j));}for(auto &x:atoms)x.s=normalize(x.s);
rows.reserve(186722182);walk(0,Q,RC,{});assert(base==186722182&&rows.size()==base);cout<<"BUILD Q "<<Q<<" base "<<base<<" visits "<<vis<<" bytes_per_row "<<sizeof(Row)<<" W "<<W<<"\nBUILD_HIST";for(int i=0;i<=C;i++)if(hist20[i])cout<<" "<<i<<":"<<hist20[i];cout<<"\n"<<flush;
sort(rows.begin(),rows.end(),[](Row a,Row b){return a.a<b.a||(a.a==b.a&&a.b<b.b);});off.resize(K+1);uint32_t j=0;for(int k=0;k<K;k++){off[k]=j;while(j<rows.size()&&getkey(rows[j])==uint32_t(k))j++;}off[K]=j;assert(j==rows.size());
atomic<uint32_t> next{0};vector<Stats> ss(4);vector<thread> ts;for(int t=0;t<4;t++)ts.emplace_back([&,t](){auto&z=ss[t];while(true){uint32_t k0=next.fetch_add(128);if(k0>=K)break;for(uint32_t k=k0;k<min(k0+128,uint32_t(K));k++){uint32_t lo=off[k],hi=off[k+1];uint64_t n=hi-lo;z.pairs+=n*(n-1)/2;for(uint32_t i=lo;i<hi;i++){int x=x1(rows[i]);for(uint32_t j=i+1;j<hi&&x1(rows[j])-x<=W;j++)check(rows[i],rows[j],z);if(x<=W){uint64_t a=(uint64_t(k)<<25)|(uint64_t(L+x-W)<<10);auto it=lower_bound(rows.begin()+i+1,rows.begin()+hi,a,[](Row r,uint64_t v){return r.a<v;});for(;it!=rows.begin()+hi;it++)check(rows[i],*it,z);}}}}});for(auto&t:ts)t.join();Stats z;for(auto&s:ss){z.pairs+=s.pairs;z.window+=s.window;z.budget+=s.budget;z.match+=s.match;}cout<<"SELF Q "<<Q<<" distinct_base_pairs "<<z.pairs<<" cyclic_window_pairs "<<z.window<<" budget_hits "<<z.budget<<" full_matches "<<z.match<<"\n";
}
