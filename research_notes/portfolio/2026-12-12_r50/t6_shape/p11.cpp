// Exact box intersection on the 10-dimensional modular coordinates.
// Compile after generating parameters.hpp with parameters.py.
#ifdef NDEBUG
#error "This verifier needs assertions"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#include "parameters.hpp"

namespace {
using i64=std::int64_t;
using u64=std::uint64_t;
using u32=std::uint32_t;
using byte=std::uint8_t;
using Vec=std::array<int,10>;
using Word=std::array<byte,19>;  // cofactors b of positive vertical order
constexpr int p=11, cap=2331, M=1771561, period=2*M;
constexpr int modulus[6]={11,121,1331,14641,161051,M};
#ifdef ALTERNATE
constexpr int radix=8, dim=7, cells=2097152; // 8^7
constexpr int spaces[3]={215,615,cap};
constexpr int axes[dim]={9,2,0,4,7,5,8};
#else
constexpr int radix=6, dim=8, cells=1679616; // 6^8
constexpr int spaces[3]={230,680,cap};
constexpr int axes[dim]={0,1,2,3,4,5,6,7};
#endif
constexpr int width(int j) { return lower[j]+upper[j]; }
int rem(i64 x,int m) { return int((x%m+m)%m); }
int plus(int x,int y) { return x+y>=M ? x+y-M : x+y; }

int inv(int u,int m) {
    int x=1;
    // Invert modulo 11 and Newton lift to at least precision 6.
    while(u*x%11!=1) ++x;
    for(int i=0;i<3;++i) x=rem(i64(x)*(2-i64(u)*x),m);
    assert(i64(u)*x%m==1);
    return x;
}
int moment(int b,int k) {
    int m=modulus[k];
    int v=inv(b,m);
    i64 z=1;
    for(int j=0;j<=k;++j) z=z*v%m;
    return int(z);
}
Vec projection(int b) {
    Vec t{};
    for(int k=0;k<6;++k) {
        int v=moment(b,k);
        for(int j=0;j<10;++j) t[j]=int((t[j]+i64(coeff[k][j])*v)%M);
    }
    return t;
}
void check_matrix() {
    for(int j=0;j<10;++j) {
        auto t=projection(j+1);
        assert(width(j)*2*cap<M);
        for(int i=0;i<10;++i) {
            assert(t[i]==rem(T[j][i],M));
            int w=p*(j+1)-1;
            assert(-w*lower[i]<=T[j][i] && T[j][i]<=w*upper[i]);
            i64 z=0;
            for(int s=0;s<10;++s) z+=i64(T[j][s])*U[s][i];
            assert(z==M*(i==j));
        }
    }
    for(int k=0;k<6;++k) for(int i=0;i<10;++i)
        assert(coeff[k][i]%(M/modulus[k])==0);
    int n=1;
    for(int i=0;i<dim;++i) n*=radix;
    assert(n==cells);
}
bool smooth(int b) {
    assert(b>0);
    for(int r:{2,3,5,7}) while(b%r==0) b/=r;
    return b==1;
}
int slab(int e) { return e<=spaces[0] ? 0 : e<=spaces[1] ? 1 : 2; }
Vec center(const Vec& v,int e) {
    Vec z{};
    for(int j=0;j<10;++j)
        z[j]=rem(2*v[j]+(upper[j]-lower[j])*e,period);
    return z;
}
struct Profile {
    u64 support;
    Vec z;
    int id;
    int slack;
    int q;
    Word word;
};
struct Label { int b; Vec t; };

struct Roster {
    std::vector<Label> labels;
    std::vector<Profile> list;
    std::array<std::array<u64,cap+1>,20> counts{};
    std::array<u64,20> order{};
    Word chosen{};
    void visit(int k,int left,int depth,int q,const Vec& v,u64 mask) {
        Vec z=center(v,left);
        int id=slab(left);
        for(int j=0;j<dim;++j) id=radix*id+z[axes[j]]*radix/period;
        list.push_back({mask,z,id,left,q,chosen});
        ++counts[q][cap-left];
        ++order[q];
        for(int i=k;i<int(labels.size());++i) {
            const auto& a=labels[i];
            int w=11*a.b-1;
            if(w>left) break;
            assert(depth<19);
            chosen[depth]=byte(a.b);
            Vec next{};
            for(int j=0;j<10;++j) next[j]=plus(v[j],a.t[j]);
            visit(i,left-w,depth+1,q+a.b/11,next,mask|(u64(1)<<i));
            chosen[depth]=0;
        }
    }
    Roster() {
        for(int b=12;11*b<=cap+1;++b) if(smooth(b))
            labels.push_back({b,projection(b)});
        assert(labels.size()==58 && labels.size()<64);
        std::array<std::array<u64,cap+1>,20> dp{};
        dp[0][0]=1;
        for(const auto& a:labels) {
            int q=a.b/11, w=11*a.b-1;
            for(int t=q;t<=19;++t)
                for(int h=w;h<=cap;++h) dp[t][h]+=dp[t-q][h-w];
        }
        u64 n=0;
        for(const auto& row:dp) n=std::accumulate(row.begin(),row.end(),n);
        assert(n==5484501);
        list.reserve(n);
        visit(0,cap,0,0,{},0);
        assert(counts==dp && list.size()==n);
        std::sort(list.begin(),list.end(),[](const auto& a,const auto& b){
            return a.id<b.id;
        });
    }
};

bool overlap(const Profile& x,const Profile& y) {
    int e=x.slack+y.slack;
    // Test every projection regardless of the choice of index axes.
    for(int t=0;t<10;++t) {
        int j=(t+8)%10;
        int d=std::abs(x.z[j]-y.z[j]);
        if(std::min(d,period-d)>width(j)*e) return false;
    }
    return true;
}

Vec decode(const Profile& x,const Profile& y) {
    Vec d{},h{};
    for(int j=0;j<10;++j) {
        int a=rem(x.z[j]-(upper[j]-lower[j])*x.slack,period);
        int b=rem(y.z[j]-(upper[j]-lower[j])*y.slack,period);
        assert((a|b)%2==0);
        int lo=-lower[j]*x.slack-upper[j]*y.slack;
        int hi=upper[j]*x.slack+lower[j]*y.slack;
        d[j]=lo+rem((b-a)/2-lo,M);
        assert(lo<=d[j] && d[j]<=hi && hi-lo<M);
    }
    for(int j=0;j<10;++j) {
        i64 z=0;
        for(int i=0;i<10;++i) z+=i64(d[i])*U[i][j];
        assert(z%M==0);
        h[j]=int(z/M);
    }
    return h;
}

bool validate(const Profile& x,const Profile& y,const Vec& h) {
    int a=0,b=0;
    for(int r:x.word) if(r) a+=11*r-1;
    for(int r:y.word) if(r) b+=11*r-1;
    assert(a+x.slack==cap && b+y.slack==cap);
    for(int j=0;j<10;++j) {
        int w=11*(j+1)-1;
        if(h[j]>=0) a+=h[j]*w; else b-=h[j]*w;
    }
    for(int k=0;k<6;++k) {
        i64 z=0;
        for(int r:x.word) if(r) z+=moment(r,k);
        for(int r:y.word) if(r) z-=moment(r,k);
        for(int j=0;j<10;++j) z+=i64(h[j])*moment(j+1,k);
        assert(z%modulus[k]==0);
    }
    return std::max(a,b)<=cap;
}

void control() {
    // Synthetic known horizontal shift. Place three base labels on the
    // first side and recover the required matching labels on the second.
    Profile x{},y{};
    Vec t{};
    x.word[0]=1; x.word[1]=2; x.word[2]=5;
    x.slack=y.slack=cap;
    for(int r:x.word) if(r) {
        x.slack-=11*r-1;
        Vec v=projection(r);
        for(int j=0;j<10;++j) t[j]=plus(t[j],v[j]);
    }
    x.z=center(t,x.slack);
    y.z=center({},y.slack);
    assert(overlap(x,y));
    Vec h=decode(x,y);
    const Vec expected{-1,-1,0,0,-1,0,0,0,0,0};
    assert(h==expected && validate(x,y,h));
    assert(decode(x,x)==Vec{});
    auto reverse=decode(y,x);
    for(int j=0;j<10;++j) assert(reverse[j]==-h[j]);
}


struct Interval {
    int start,count;
};
// Integer bins numbered 0..radix-1 on the cyclic domain of length 2*M.
// An arc may wrap across zero and may meet the initial bin twice.
Interval window(int z,int radius) {
    assert(0<=z && z<period && 0<=radius && radius<M);
    int lo=(z-radius+period)*radix/period;
    int hi=(z+radius+period)*radix/period;
    return {lo%radix,std::min(radix,hi-lo+1)};
}

struct Sweep {
    const std::vector<Profile>& list;
    std::vector<u32> offsets=std::vector<u32>(3*cells+1);
    std::array<Interval,dim> windows{};
    std::array<u64,36> intersections{};
    u64 cells_tested=0, loaded=0, disjoint=0, close=0, valid=0;
    explicit Sweep(const Roster& r):list(r.list) {
        for(const auto& x:list) ++offsets[x.id+1];
        std::partial_sum(offsets.begin(),offsets.end(),offsets.begin());
        assert(offsets.back()==list.size());
        for(u32 i=0;i<list.size();++i)
            assert(offsets[list[i].id]<=i && i<offsets[list[i].id+1]);
    }
    void hit(const Profile& x,const Profile& y) {
        ++close;
        ++intersections[x.q+y.q];
        Vec h=decode(x,y);
        if(!validate(x,y,h)) return;
        ++valid;
        std::cerr<<"local candidate P_A";
        for(int r:x.word) if(r) std::cerr<<" "<<r;
        std::cerr<<"\nP_B";
        for(int r:y.word) if(r) std::cerr<<" "<<r;
        std::cerr<<"\nh";
        for(int v:h) std::cerr<<" "<<v;
        std::cerr<<"\n";
    }
    void scan(const Profile& x,int first,int last) {
        assert(first<last && 0<=first && last<=3*cells);
        cells_tested+=last-first;
        u32 stop=offsets[last];
        loaded+=stop-offsets[first];
        for(u32 i=offsets[first];i<stop;++i) {
            const auto& y=list[i];
            if(x.slack<y.slack || (x.slack==y.slack && x.word<=y.word)) continue;
            if((x.support&y.support) || x.q+y.q>=36) continue;
            ++disjoint;
            if(overlap(x,y)) hit(x,y);
        }
    }
    template<int depth>
    void descend(const Profile& x,int prefix) {
        auto w=windows[depth];
        if constexpr(depth==dim-1) {
            int finish=w.start+w.count;
            scan(x,prefix*radix+w.start,prefix*radix+std::min(radix,finish));
            if(finish>radix) scan(x,prefix*radix,prefix*radix+finish-radix);
        } else {
            for(int t=w.start;t<w.start+w.count;++t)
                descend<depth+1>(x,prefix*radix+(t>=radix?t-radix:t));
        }
    }
    void run() {
        for(const auto& x:list)
            for(int k=0;k<=slab(x.slack);++k) {
                const int limit=x.slack+std::min(x.slack,spaces[k]);
                for(int i=0;i<dim;++i) windows[i]=window(x.z[axes[i]],limit*width(axes[i]));
                descend<0>(x,k);
            }
    }
};
template<class A> void display(const A& a) {
    std::cout<<"[";
    bool first=true;
    for(auto n:a) {
        if(!first) std::cout<<",";
        std::cout<<n; first=false;
    }
    std::cout<<"]";
}
}

int main() {
    check_matrix();
    control();
    Roster r;
    Sweep sweep(r);
    sweep.run();
    std::cout<<"{\"p\":11,\"positive_labels\":"<<r.labels.size()
             <<",\"profiles\":"<<r.list.size()<<",\"by_order\":";
    display(r.order);
    std::cout<<",\"cells\":"<<sweep.cells_tested
             <<",\"records\":"<<sweep.loaded
             <<",\"disjoint_in_windows\":"<<sweep.disjoint
             <<",\"overlaps\":"<<sweep.close
             <<",\"overlaps_by_order\":";
    display(sweep.intersections);
    std::cout<<",\"valid\":"<<sweep.valid<<"}"<<std::endl;
    return 0;
}
