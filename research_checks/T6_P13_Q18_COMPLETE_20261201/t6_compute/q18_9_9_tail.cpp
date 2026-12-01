// T6 p13, valuation 1, Q18 split (9,9): exact triangular side-signature join.
// Auxiliary integer model. This file is reconstructed from the published
// high_q.cpp / rank_core_1800.hpp / q18_10_8_packed_right_1800.cpp;
// it is not asserted byte-identical to the unavailable historical q9 kernel.
// Rank order: sorted b>=4 multisets; emit a q==0 node before its children.
#include <algorithm>
#include <array>
#include <atomic>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <mutex>
#include <string>
#include <thread>
#include <vector>
using namespace std;
using Sig = array<int,6>;
constexpr int P=13, C=2331, Q=9, R=C-169*Q, L=28561, K=4826809;
constexpr uint64_t EXPECTED=701567521, MASK30=(1ull<<30)-1;
constexpr Sig mod={13,169,2197,28561,371293,4826809};
constexpr array<int,3> fw={12,25,38};
struct Atom { int b,q,w; Sig s; };
vector<Atom> atoms;
array<Sig,3> f;
int inverse_matrix[3][3];
vector<uint64_t> counts;
uint64_t lo,hi;
mutex print_mutex;
int red(int64_t a,int m) { a%=m; return int(a<0?a+m:a); }
int inv(int a,int m) {
    int64_t t=0,u=1,r=m,s=a;
    while(s) { auto q=r/s; auto v=t-q*u; t=u; u=v; v=r-q*s; r=s; s=v; }
    assert(r==1); return red(t,m);
}
Sig signature(int b) {
    Sig a{};
    for(int k=0;k<6;++k) {
        int v=inv(b,mod[k]); int64_t t=1;
        for(int j=0;j<=k;++j) t=t*v%mod[k];
        a[k]=int(t);
    }
    return a;
}
Sig add(Sig a,const Sig& b) {
    for(int k=0;k<6;++k) { a[k]+=b[k]; if(a[k]>=mod[k]) a[k]-=mod[k]; }
    return a;
}
array<int,3> solve(const Sig& s) {
    array<int,3> x{};
    for(int i=0;i<3;++i) {
        int64_t v=0;
        for(int j=0;j<3;++j) v+=int64_t(inverse_matrix[i][j])*s[j+3];
        x[i]=red(v,L);
    }
    return x;
}
Sig normalize_atom(Sig s) {
    auto x=solve(s);
    for(int k=0;k<3;++k) {
        int64_t v=s[k];
        for(int j=0;j<3;++j) v-=int64_t(x[j])*f[j][k];
        s[k]=red(v,mod[k]);
    }
    return s;
}
int hkey(const Sig& s) { return s[0]+13*s[1]+2197*s[2]; }
struct Co { array<int,3> x; int z5,z6; };
Co coords(const Sig& s) {
    auto x=solve(s); array<int,2> z{};
    for(int k=4;k<6;++k) {
        int64_t v=s[k];
        for(int j=0;j<3;++j) v-=int64_t(x[j])*f[j][k];
        int residue=red(v,mod[k]); assert(residue%L==0);
        z[k-4]=residue/L;
    }
    return {x,z[0],z[1]};
}
uint64_t joinedkey(int h,int z5,int z6) {
    return uint64_t(h)*2197+z5+13*z6;
}
uint64_t& D(int i,int q,int r) {
    return counts[(size_t(i)*(Q+1)+q)*(R+1)+r];
}
void initialize() {
    for(int b=1;b<=3;++b) f[b-1]=signature(b);
    int m[3][6]{};
    for(int i=0;i<3;++i) for(int j=0;j<3;++j) {
        m[i][j]=f[j][i+3]%L; m[i][j+3]=(i==j);
    }
    for(int i=0;i<3;++i) {
        int j=i; while(j<3&&m[j][i]%P==0) ++j; assert(j<3);
        for(int k=0;k<6;++k) swap(m[i][k],m[j][k]);
        int v=inv(m[i][i],L);
        for(int k=0;k<6;++k) m[i][k]=red(int64_t(m[i][k])*v,L);
        for(int j2=0;j2<3;++j2) if(j2!=i) {
            int v2=m[j2][i];
            for(int k=0;k<6;++k) m[j2][k]=red(m[j2][k]-int64_t(v2)*m[i][k],L);
        }
    }
    for(int i=0;i<3;++i) for(int j=0;j<3;++j) inverse_matrix[i][j]=m[i][j+3];
    for(int b=4;b<=179;++b) if(b%P) atoms.push_back({b,b/P,P*(b%P)-1,normalize_atom(signature(b))});
    int n=int(atoms.size());
    counts.resize(size_t(n+1)*(Q+1)*(R+1));
    for(int r=0;r<=R;++r) D(n,0,r)=1;
    for(int i=n-1;i>=0;--i) {
        const auto& a=atoms[i];
        for(int q=0;q<=Q;++q) for(int r=0;r<=R;++r) {
            D(i,q,r)=D(i+1,q,r);
            if(q>=a.q&&r>=a.w) D(i,q,r)+=D(i,q-a.q,r-a.w);
        }
    }
    assert(D(0,Q,R)==EXPECTED);
}
struct Packed { uint64_t kr,p; };
static_assert(sizeof(Packed)==16);
static_assert((__uint128_t(K)*2197<<30) <= (__uint128_t(1)<<64));
vector<Packed> rows;
vector<uint32_t> offsets(K+1);
array<uint64_t,C+1> right_hist{};
uint64_t right_base=0;
void insert_right(const Sig& s,int rem,uint64_t rank) {
    auto c=coords(s); int h=hkey(s), options[3][3], n[3];
    for(int j=0;j<3;++j) {
        n[j]=1; options[j][0]=0;
        // delta=x_R-x_L-L*epsilon; positive delta is paid on the left.
        if(c.x[j]<R/fw[j]) options[j][n[j]++]=-1;
        if(c.x[j]+rem/fw[j]>=L) options[j][n[j]++]=1;
    }
    uint64_t base=uint64_t(c.x[0])|(uint64_t(c.x[1])<<15)|(uint64_t(c.x[2])<<30)|(uint64_t(rem)<<45);
    for(int a=0;a<n[0];++a) for(int b=0;b<n[1];++b) for(int d=0;d<n[2];++d) {
        int eps[3]={options[0][a],options[1][b],options[2][d]};
        int64_t z5=c.z5,z6=c.z6; uint64_t packed=base;
        for(int j=0;j<3;++j) {
            z5+=int64_t(eps[j])*f[j][4]; z6+=int64_t(eps[j])*f[j][5];
            packed|=uint64_t(eps[j]+1)<<(55+2*j);
        }
        uint64_t key=joinedkey(h,red(z5,13),red(z6,169));
        rows.push_back({(key<<30)|rank,packed});
    }
}
void right_walk(int start,int q,int rem,Sig s,uint64_t rank) {
    uint64_t n=D(start,q,rem);
    if(rank>=hi||rank+n<=lo) return;
    if(q==0) {
        if(rank>=lo) { insert_right(s,rem,rank); ++right_base; ++right_hist[C-rem]; }
        ++rank;
    }
    for(int i=start;i<int(atoms.size())&&rank<hi;++i) {
        const auto& a=atoms[i]; if(a.q>q) break;
        if(a.w>rem||(q>a.q&&rem-a.w<12)) continue;
        uint64_t d=D(i,q-a.q,rem-a.w);
        if(d&&rank+d>lo) right_walk(i,q-a.q,rem-a.w,add(s,a.s),rank);
        rank+=d;
    }
}
struct Stat {
    uint64_t base=0,visits=0,h_hits=0,key_hits=0,valid=0;
    array<uint64_t,C+1> hist{};
};
void emit_left(int rem,const Sig& s,uint64_t rank,Stat& z) {
    ++z.base; ++z.hist[C-rem];
    int h=hkey(s); uint32_t a=offsets[h],b=offsets[h+1];
    if(a==b) return;
    ++z.h_hits; auto c=coords(s); uint64_t key=joinedkey(h,c.z5,c.z6);
    uint64_t threshold=(key<<30)|(rank+1);
    auto it=lower_bound(rows.begin()+a,rows.begin()+b,threshold,[](const Packed& r,uint64_t x){return r.kr<x;});
    for(;it!=rows.begin()+b&&(it->kr>>30)==key;++it) {
        ++z.key_hits; uint64_t packed=it->p; int pay_left=0,pay_right=0;
        array<int,3> delta{};
        for(int j=0;j<3;++j) {
            int x_right=(packed>>(15*j))&32767;
            int eps=int((packed>>(55+2*j))&3)-1; assert(eps>=-1&&eps<=1);
            delta[j]=x_right-c.x[j]-L*eps;
            if(delta[j]>0) pay_left+=fw[j]*delta[j]; else pay_right-=fw[j]*delta[j];
        }
        int rem_right=(packed>>45)&1023;
        if(pay_left>rem||pay_right>rem_right) continue;
        ++z.valid;
        lock_guard<mutex> guard(print_mutex);
        cout<<"MATCH left_rank "<<rank<<" right_rank "<<(it->kr&MASK30)
            <<" left_rem "<<rem<<" right_rem "<<rem_right<<" delta";
        for(auto d:delta) cout<<" "<<d;
        cout<<"\n"<<flush;
    }
}
struct Job { int start,q,rem; Sig s; uint64_t rank; };
vector<Job> jobs;
void left_walk(int start,int q,int rem,Sig s,uint64_t rank,Stat& z,int depth=-1) {
    if(rank>=hi-1||D(start,q,rem)==0) return;
    if(depth==0) { jobs.push_back({start,q,rem,s,rank}); return; }
    ++z.visits;
    if(q==0) { emit_left(rem,s,rank,z); ++rank; }
    for(int i=start;i<int(atoms.size())&&rank<hi-1;++i) {
        const auto& a=atoms[i]; if(a.q>q) break;
        if(a.w>rem||(q>a.q&&rem-a.w<12)) continue;
        uint64_t d=D(i,q-a.q,rem-a.w);
        if(d) left_walk(i,q-a.q,rem-a.w,add(s,a.s),rank,z,depth<0?-1:depth-1);
        rank+=d;
    }
}
void print_sample(uint64_t rank) {
    assert(rank<EXPECTED); uint64_t residual=rank;
    int start=0,q=Q,rem=R; Sig s{},raw{}; vector<int> path;
    for(;;) {
        if(q==0) { if(residual==0) break; --residual; }
        bool chosen=false;
        for(int i=start;i<int(atoms.size());++i) {
            const auto& a=atoms[i]; if(a.q>q) break;
            if(a.w>rem||(q>a.q&&rem-a.w<12)) continue;
            uint64_t n=D(i,q-a.q,rem-a.w);
            if(residual>=n) { residual-=n; continue; }
            start=i; q-=a.q; rem-=a.w; s=add(s,a.s); raw=add(raw,signature(a.b));
            path.push_back(a.b); chosen=true; break;
        }
        assert(chosen);
    }
    auto c=coords(s);
    cout<<"SAMPLE "<<rank<<" REM "<<rem<<" B";
    for(int b:path) cout<<" "<<b;
    cout<<" RAW"; for(int x:raw) cout<<" "<<x;
    cout<<" NORMAL"; for(int x:s) cout<<" "<<x;
    cout<<" COORD"; for(int x:c.x) cout<<" "<<x;
    cout<<" "<<c.z5<<" "<<c.z6<<" J "<<joinedkey(hkey(s),c.z5,c.z6)<<"\n";
}
int main(int argc,char** argv) {
    initialize();
    cout<<"PARAM P "<<P<<" C "<<C<<" Q "<<Q<<" R "<<R<<" TOTAL "<<EXPECTED<<"\n";
    if(argc>=2&&string(argv[1])=="--sample") {
        for(int i=2;i<argc;++i) print_sample(stoull(argv[i])); return 0;
    }
    if(argc<3) { cerr<<"usage: q18_9_9_tail lo hi [threads]\n"; return 2; }
    lo=stoull(argv[1]); hi=stoull(argv[2]);
    int workers=argc>=4?stoi(argv[3]):8;
    if(!(lo<hi&&hi<=EXPECTED&&workers>0&&workers<=32)) return 2;
    auto begun=chrono::steady_clock::now();
    rows.reserve((hi-lo)+(hi-lo)/20+1000);
    right_walk(0,Q,R,{},0); assert(right_base==hi-lo);
    cout<<"GENERATED "<<right_base<<" INDEX "<<rows.size()<<"\n"<<flush;
    sort(rows.begin(),rows.end(),[](const Packed& a,const Packed& b){return a.kr<b.kr||(a.kr==b.kr&&a.p<b.p);});
    assert(rows.size()<UINT32_MAX);
    size_t cur=0; int occupied=0;
    for(int h=0;h<K;++h) {
        offsets[h]=uint32_t(cur);
        while(cur<rows.size()&&(rows[cur].kr>>30)/2197==uint64_t(h)) ++cur;
        if(cur>offsets[h]) ++occupied;
    }
    offsets[K]=uint32_t(cur); assert(cur==rows.size());
    cout<<"RANK "<<lo<<" "<<hi<<" TOTAL "<<EXPECTED<<"\nRIGHT "<<right_base
        <<" INDEX "<<rows.size()<<" H "<<occupied<<"\nRIGHT_HIST";
    for(int i=0;i<=C;++i) if(right_hist[i]) cout<<" "<<i<<":"<<right_hist[i];
    cout<<"\n"<<flush;
    Stat z; left_walk(0,Q,R,{},0,z,3);
    atomic<size_t> next{0}; vector<Stat> stats(workers); vector<thread> threads;
    for(int t=0;t<workers;++t) threads.emplace_back([&,t](){
        for(;;) {
            size_t i=next.fetch_add(1); if(i>=jobs.size()) break;
            const auto& j=jobs[i]; left_walk(j.start,j.q,j.rem,j.s,j.rank,stats[t]);
        }
    });
    for(auto& t:threads) t.join();
    for(const auto& s:stats) {
        z.base+=s.base; z.visits+=s.visits; z.h_hits+=s.h_hits; z.key_hits+=s.key_hits; z.valid+=s.valid;
        for(int i=0;i<=C;++i) z.hist[i]+=s.hist[i];
    }
    assert(z.base==hi-1);
    uint64_t covered=(hi-lo)*(lo+hi-1)/2;
    cout<<"LEFT "<<z.base<<" VISITS "<<z.visits<<" H_HITS "<<z.h_hits
        <<" NONDIAGONAL_KEY_HITS "<<z.key_hits<<" VALID "<<z.valid<<"\nLEFT_HIST";
    for(int i=0;i<=C;++i) if(z.hist[i]) cout<<" "<<i<<":"<<z.hist[i];
    cout<<"\nCOVERED_UNORDERED_PAIRS "<<covered<<"\nTHREADS "<<workers
        <<"\nWALL_SECONDS "<<chrono::duration<double>(chrono::steady_clock::now()-begun).count()
        <<"\nCOMPLETE\n";
    return 0;
}
