// Signed residue lifts indexed by exact graded signature. C++17.
// The input roster corresponds to p=13, vertical orders 14..16 combined.
// Never compile with NDEBUG. No probabilistic equality test is used.
#ifdef NDEBUG
#error "This verifier needs assertions"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

namespace {
using i64 = std::int64_t;
using u64 = std::uint64_t;
using u32 = std::uint32_t;
using u16 = std::uint16_t;
using byte = std::uint8_t;
using Delta = std::array<std::int16_t,12>;
using Dig = std::array<int,5>;
using Atoms = std::array<byte,13>;     // b=13q+r, 0 unused
constexpr int cap = 2331;
constexpr int mod[5] = {13,169,2197,28561,371293};
constexpr int maxQ=13, qMin=14;
constexpr int cheap=cap-169*7, expensive=cap-169, combined=2*cap-169*qMin;
constexpr u64 keys=51185893014090757ULL; // 13^15
int weight(int i) { return 13*(i+1)-1; }
int budget(int q) { return cap-169*q; }
int residue(i64 x,int m) { return int((x%m+m)%m); }
int plus(int a,int b,int m) { return a+b>=m ? a+b-m : a+b; }
int minus(int a,int b,int m) { return a>=b ? a-b : a-b+m; }

int inverse(int b,int m) {
    i64 a=b,x=1,c=m,y=0;
    while(c) {
        i64 q=a/c;
        a-=q*c; x-=q*y;
        std::swap(a,c); std::swap(x,y);
    }
    assert(a==1);
    int z=residue(x,m);
    assert(i64(z)*b%m==1);
    return z;
}
int invpow(int b,int j,int m) {
    int a=inverse(b,m);
    i64 v=1;
    while(j--) v=v*a%m;
    return int(v);
}
bool smooth(int b) {
    assert(b>0 && b%13);
    for(int p:{2,3,5,7,11}) while(b%p==0) b/=p;
    return b==1;
}
u64 pack(const Dig& d) {
    u64 k=0;
    for(int i=4;i>=0;--i) {
        assert(d[i]>=0 && d[i]<mod[i]);
        k=k*mod[i]+d[i];
    }
    assert(k<keys);
    return k;
}
struct Shift {
    u64 key;
    int costA,costB;
    Delta d;
};
struct Census {
    u64 codes=0, light=0;
    std::vector<Shift> shifts;
    std::array<Dig,12> coefficients{};
    std::array<int,13> lower{};
    Delta d{};
    void emit(int a,int b) {
        // A is the larger-order side. Some Q>=14 split must still fit.
        if((cap-a)/169+(cap-b)/169<qMin) return;
        Dig v{};
        for(int j=0;j<5;++j) {
            i64 sum=0;
            for(int i=0;i<12;++i) sum+=i64(d[i])*coefficients[i][j];
            int z=residue(sum,13*mod[j]);
            assert(z%13==0);
            v[j]=z/13;
        }
        shifts.push_back({pack(v),a,b,d});
    }
    void lift(const Delta& u,int i,int a,int b) {
        if(a+b+lower[i]>combined) return;
        if(i==0) { emit(a,b); return; }
        --i;
        int w=weight(i);
        for(int z=u[i];a+w*z<=cheap;z+=13) {
            d[i]=std::int16_t(z);
            lift(u,i,a+w*z,b);
        }
        for(int z=13-u[i];b+w*z<=expensive;z+=13) {
            d[i]=std::int16_t(-z);
            lift(u,i,a,b+w*z);
        }
    }
    Census() {
        for(int i=0;i<12;++i)
            for(int j=0;j<5;++j)
                coefficients[i][j]=invpow(i+1,j+2,13*mod[j]);
        // Evaluate P(x)=P0(x)+x^3 P1(x) at x=(i+1)^(-1).
        std::array<Delta,2197> lo{},hi{};
        for(int k=0;k<2197;++k)
            for(int i=0;i<12;++i) {
                int x=inverse(i+1,13);
                int v=(k%13 + x*((k/13)%13+x*(k/169)))%13;
                lo[k][i]=std::int16_t(v);
                hi[k][i]=std::int16_t(v*x*x*x%13);
            }
        for(const auto& l:lo) for(const auto& h:hi) {
            ++codes;
            Delta u{};
            for(int i=0;i<12;++i) {
                int v=plus(l[i],h[i],13);
                u[i]=std::int16_t(v);
                lower[i+1]=lower[i]+weight(i)*std::min(v,13-v);
            }
            if(lower[12]<=combined) {
                ++light;
                lift(u,12,0,0);
            }
        }
        assert(codes==4826809);
        std::sort(shifts.begin(),shifts.end(),[](const Shift& a,const Shift& b){
            return a.key<b.key;
        });
    }
};

struct Profile {
    u64 mask2to6;
    u32 mask7to8;
    u32 sequence;
    int d6,d5,small;
};
struct Side {
    struct Label { int q,i; Dig contribution; };
    const int qsum;
    const int allowance;
    std::vector<Label> labels;
    std::vector<Atoms> words;
    std::array<std::vector<Profile>,4096> groups;
    std::vector<int> nonempty;
    std::array<u64,cap+1> histogram{};
    Atoms chosen{};
    void visit(int begin,int left,int cost,int depth,Dig sig,
               int mask1,u64 mask2to6,u32 mask7to8) {
        if(left==0) {
            int small=(sig[2]*mod[1]+sig[1])*mod[0]+sig[0];
            assert(words.size()<u64(UINT32_MAX));
            groups[mask1].push_back({mask2to6,mask7to8,u32(words.size()),sig[4],sig[3],small});
            words.push_back(chosen);
            ++histogram[cost];
            return;
        }
        for(int k=begin;k<int(labels.size());++k) {
            const auto& a=labels[k];
            int i=a.i, q=a.q;
            if(q>left) break;
            int next=cost+weight(i);
            if(next>allowance) continue;
            Dig v{};
            for(int j=0;j<5;++j) v[j]=plus(sig[j],a.contribution[j],mod[j]);
            int m1=mask1;
            u64 m2=mask2to6;
            u32 m3=mask7to8;
            if(q==1) m1|=1<<i;
            else if(q<=6) m2|=u64(1)<<(12*(q-2)+i);
            else if(q<=8) m3|=u32(1)<<(12*(q-7)+i);
            // q>=9 cannot occur on both sides when the order sum is <=16.
            chosen[depth]=byte(13*q+i+1);
            visit(k,left-q,next,depth+1,v,m1,m2,m3);
            chosen[depth]=0;
        }
    }
    Side(int q,bool restricted):qsum(q),allowance(budget(q)) {
        for(int t=1;t<=q;++t) for(int i=0;i<12;++i) {
            int b=13*t+i+1;
            if(restricted && !smooth(b)) continue;
            Dig c{};
            for(int j=0;j<5;++j) {
                int m=13*mod[j];
                int z=minus(invpow(b,j+2,m),invpow(i+1,j+2,m),m);
                assert(z%13==0);
                c[j]=z/13;
            }
            labels.push_back({t,i,c});
        }
        visit(0,q,0,0,{},0,0,0);
        for(int mask=0;mask<4096;++mask)
            if(!groups[mask].empty()) nonempty.push_back(mask);
    }
};

using DP=std::array<std::array<i64,cap+1>,14>;
struct Check {
    DP profiles{}, mobius{};
    Check(bool restricted) {
        profiles[0][0]=mobius[0][0]=1;
        for(int q=1;q<=13;++q) for(int i=0;i<12;++i) {
            if(restricted && !smooth(13*q+i+1)) continue;
            int w=weight(i);
            for(int t=q;t<=13;++t)
                for(int z=w;z<=cap;++z)
                    profiles[t][z]+=profiles[t-q][z-w];
            for(int t=13;t>=q;--t)
                for(int z=cap;z>=w;--z)
                    mobius[t][z]-=mobius[t-q][z-w];
        }
        for(auto& row:profiles)
            std::partial_sum(row.begin(),row.end(),row.begin());
    }
    void side(const Side& a) const {
        i64 running=0;
        for(int w=0;w<=a.allowance;++w) {
            running+=i64(a.histogram[w]);
            assert(running==profiles[a.qsum][w]);
        }
        assert(running==i64(a.words.size()));
    }
    i64 disjoint(const Side& a,const Side& b) const {
        i64 count=0;
        for(int q=0;q<=b.qsum;++q)
            for(int w=0;w<=a.allowance;++w)
                count+=mobius[q][w]*profiles[a.qsum-q][a.allowance-w]*profiles[b.qsum-q][b.allowance-w];
        return count;
    }
};


struct Finder {
    // Sort order of Census is inherited. For a bucket with a matching
    // bit, verify all five exact coordinates by the mixed-radix key.
    static constexpr u32 bits=1u<<24;
    std::vector<u64> bitmap=std::vector<u64>(bits/64);
    std::vector<u64> target;
    std::vector<u32> index;
    std::vector<u32> offsets=std::vector<u32>(mod[4]+1);
    static u32 hash(int v6,int v5) {
        return (u32(v6)*0x9e3779b1u+u32(v5))&(bits-1);
    }
    bool possible(int v6,int v5) const {
        u32 h=hash(v6,v5);
        return (bitmap[h>>6]>>(h&63))&1u;
    }
    u32 lookup(int v6,int v5,int small) const {
        u64 k=(u64(v6)*mod[3]+v5)*4826809+small;
        auto stop=target.begin()+offsets[v6+1];
        auto it=std::lower_bound(target.begin()+offsets[v6],stop,k);
        if(it==stop || *it!=k) return UINT32_MAX;
        return u32(it-target.begin());
    }
    Finder(int a,int b,const Census& census) {
        assert(census.shifts.size()<u64(UINT32_MAX));
        for(u32 j=0;j<census.shifts.size();++j) {
            const auto& r=census.shifts[j];
            if(r.costA>a || r.costB>b) continue;
            target.push_back(r.key);
            index.push_back(j);
            int v6=int(r.key/(u64(mod[3])*4826809));
            int v5=int(r.key/4826809%mod[3]);
            u32 h=hash(v6,v5);
            bitmap[h>>6]|=u64(1)<<(h&63);
            ++offsets[v6+1];
        }
        std::partial_sum(offsets.begin(),offsets.end(),offsets.begin());
        assert(offsets.back()==target.size());
        // Every shift in the exact table is a positive control. Check
        // even duplicate keys individually, starting at the first hit.
        for(u32 i=0;i<target.size();++i) {
            u64 k=target[i];
            int v6=int(k/(u64(mod[3])*4826809));
            int v5=int(k/4826809%mod[3]);
            assert(possible(v6,v5));
            u32 t=lookup(v6,v5,int(k%4826809));
            assert(t<=i && target[t]==k);
        }
    }
};
int subtract_small(int a,int b) {
    int v2=minus(a%13,b%13,mod[0]);
    int v3=minus(a/13%169,b/13%169,mod[1]);
    int v4=minus(a/2197,b/2197,mod[2]);
    return (v4*169+v3)*13+v2;
}

struct Query {
    const Side& A;
    const Side& B;
    const Census& census;
    const Finder finder;
    u64 disjoint=0, probes=0, exact=0, valid=0;
    // Reconstruct the signed horizontal counts and verify every
    // putative match by all six original modular equations.
    void inspect(u32 i,u32 j,u32 t) {
        const auto& aa=A.words[i];
        const auto& bb=B.words[j];
        ++exact;
        Delta h=census.shifts[finder.index[t]].d;
        int a=0,b=0;
        for(int u:aa) if(u) { --h[u%13-1]; a+=13*u-1; }
        for(int u:bb) if(u) { ++h[u%13-1]; b+=13*u-1; }
        for(int k=0;k<12;++k)
            if(h[k]>0) a+=h[k]*weight(k); else b-=h[k]*weight(k);
        int m=1;
        for(int z=1;z<=6;++z) {
            m*=13;
            i64 x=0;
            for(int u:aa) if(u) x+=invpow(u,z,m);
            for(int u:bb) if(u) x-=invpow(u,z,m);
            for(int k=0;k<12;++k) x+=i64(h[k])*invpow(k+1,z,m);
            assert(x%m==0);
        }
        if(a>cap || b>cap) return;
        ++valid;
        std::cerr<<"local candidate q="<<A.qsum<<","<<B.qsum<<" mass="<<a<<","<<b<<"\nA";
        for(int u:aa) if(u) std::cerr<<" "<<u;
        std::cerr<<"\nB";
        for(int u:bb) if(u) std::cerr<<" "<<u;
        std::cerr<<"\nh";
        for(int v:h) std::cerr<<" "<<v;
        std::cerr<<"\n";
    }
    void run() {
        // A and B are ordered throughout, also for equal qsum.
        for(int left:A.nonempty) for(int right:B.nonempty) {
            if(left&right) continue;
            const auto& bgroup=B.groups[right];
            for(const auto& x:A.groups[left]) {
                for(const auto& y:bgroup) {
                    if((x.mask2to6&y.mask2to6) | u64(x.mask7to8&y.mask7to8)) continue;
                    ++disjoint;
                    int v6=minus(y.d6,x.d6,mod[4]);
                    int v5=minus(y.d5,x.d5,mod[3]);
                    if(!finder.possible(v6,v5)) continue;
                    ++probes;
                    u32 t=finder.lookup(v6,v5,subtract_small(y.small,x.small));
                    if(t==UINT32_MAX) continue;
                    const u64 k=finder.target[t];
                    do {
                        inspect(x.sequence,y.sequence,t);
                        ++t;
                    } while(t<finder.target.size() && finder.target[t]==k);
                }
            }
        }
    }
    Query(const Side& a,const Side& b,const Census& c):
        A(a), B(b), census(c), finder(a.allowance,b.allowance,c) {}
};
}

int main(int argc,char** argv) {
    if(argc<2 || argc>4 || (std::string(argv[1])!="smooth" && std::string(argv[1])!="all")) {
        std::cerr<<"usage: join (smooth|all) [total_order [larger_order]]\n";
        return 2;
    }
    bool restricted=std::string(argv[1])=="smooth";
    int total=argc>=3 ? std::stoi(argv[2]) : 0;
    int given=argc>=4 ? std::stoi(argv[3]) : 0;
    if((argc>=3 && (total<14 || total>16)) ||
       (argc>=4 && (given>13 || 2*given<total))) return 2;
    Census c;
    Check check(restricted);
    for(int Q=16;Q>=14;--Q) {
        if(total && Q!=total) continue;
        for(int a=13;a*2>=Q;--a) {
            if(given && given!=a) continue;
            int b=Q-a;
            Side A(a,restricted), B(b,restricted);
            check.side(A); check.side(B);
            Query query(A,B,c);
            query.run();
            assert(query.disjoint==u64(check.disjoint(A,B)));
            std::cout<<"{\"mode\":\""<<argv[1]<<"\",\"q\":["<<a<<","<<b<<"]"
                     <<",\"profiles\":["<<A.words.size()<<","<<B.words.size()<<"]"
                     <<",\"codes\":"<<c.codes<<",\"light\":"<<c.light
                     <<",\"joint_lifts\":"<<c.shifts.size()
                     <<",\"lifts\":"<<query.finder.target.size()
                     <<",\"disjoint\":"<<query.disjoint<<",\"probes\":"<<query.probes
                     <<",\"exact\":"<<query.exact<<",\"valid\":"<<query.valid<<"}"<<std::endl;
            if(query.valid) return 1;
        }
    }
}
