// Independent exact Q17 join for the six p=13 graded power-sum signatures.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

using Mask = unsigned;
using Key = std::uint64_t;
using Digit = std::array<int,5>;
using Counts = std::array<int,12>;
constexpr Digit mod{13,169,2197,28561,371293};
constexpr int prime = 13, cap = 2331;
int weight(int i) { return prime * (i+1) - 1; }
int norm(std::int64_t n, int m) { return int((n%m+m)%m); }

int powmod(std::int64_t v,int power,int m) {
    std::int64_t ans=1;
    while (power) {
        if (power&1) ans=ans*v%m;
        v=v*v%m; power/=2;
    }
    return int(ans);
}

int inverse_power(int r,int power,int m) {
    // Euler's theorem for m a positive power of 13. r is a unit.
    return powmod(powmod(r,m-m/13-1,m),power,m);
}

int add(int a,int b,int m) { int c=a+b; return c>=m ? c-m : c; }
Key pack(const Digit& a) {
    Key v=0;
    for (int j=4;j>=0;--j) v=v*mod[j]+a[j];
    return v;
}

struct Profile { Digit digits; Key counts; };
struct IndexRow { Key key,counts; };
struct Roster {
    std::array<std::vector<Profile>,4096> by_mask;
    std::vector<int> masks;
    std::size_t size=0;
};

Roster build(int qsum,int budget) {
    struct Atom { int q,r; Digit digits; };
    std::vector<Atom> atoms;
    // Order by residue, then positive q. Walk a multiset as a nondecreasing list.
    for(int r=0;r<12;r++) for(int q=1;q<=qsum;q++) {
        Digit delta{};
        for(int k=0;k<5;k++) {
            int m=13*mod[k];
            int difference=norm(inverse_power(13*q+r+1,k+2,m)-inverse_power(r+1,k+2,m),m);
            assert(difference%13==0); delta[k]=difference/13;
        }
        atoms.push_back({q,r,delta});
    }
    Roster out;
    std::vector<std::uint64_t> histogram(budget+1);
    auto enumerate=[&](auto&& self,int start,int qleft,int cost,Digit digits,Key counts,Mask mask)->void {
        if(!qleft) {
            out.by_mask[mask].push_back({digits,counts}); ++histogram[cost]; ++out.size; return;
        }
        for(int j=start;j<int(atoms.size());j++) {
            auto const& a=atoms[j]; int c=cost+weight(a.r);
            if(a.q>qleft || c>budget) continue;
            auto next=digits;
            for(int k=0;k<5;k++) next[k]=add(next[k],a.digits[k],mod[k]);
            self(self,j,qleft-a.q,c,next,counts+(Key(1)<<(4*a.r)),mask|(1u<<a.r));
        }
    };
    enumerate(enumerate,0,qsum,0,{},0,0);
    for(int mask=0;mask<4096;mask++) if(!out.by_mask[mask].empty()) out.masks.push_back(mask);
    std::vector<std::vector<Key>> dp(qsum+1,std::vector<Key>(budget+1));
    dp[0][0]=1;
    for(auto const& a:atoms) {
        int w=weight(a.r);
        for(int q=a.q;q<=qsum;q++) for(int c=w;c<=budget;c++) dp[q][c]+=dp[q-a.q][c-w];
    }
    if(histogram!=dp[qsum]) throw std::runtime_error("bivariate roster count disagrees");
    return out;
}

struct SignatureIndex {
    static constexpr unsigned bits=1u<<25;
    std::vector<IndexRow> rows;
    std::vector<unsigned> bloom=std::vector<unsigned>(bits/32);
    std::vector<int> offsets=std::vector<int>(mod[4]+1);
    static unsigned hash(int a,int b) { return (unsigned(a)*0x9e3779b1u+unsigned(b))&(bits-1); }
    explicit SignatureIndex(Roster&& a) {
        rows.reserve(a.size);
        for(int m:a.masks) for(auto const& p:a.by_mask[m]) {
            unsigned h=hash(p.digits[4],p.digits[3]);
            bloom[h>>5]|=1u<<(h&31);
            ++offsets[p.digits[4]+1];
            rows.push_back({pack(p.digits),p.counts});
        }
        std::sort(rows.begin(),rows.end(),[](auto const& x,auto const& y){return x.key<y.key;});
        for(int i=1;i<=mod[4];i++) offsets[i]+=offsets[i-1];
    }
};

struct Statistics { Key words=0,weighted_words=0,lifts=0,probes=0,exact=0,feasible=0; };
struct Search {
    int qa,qb,ba,bb;
    SignatureIndex index;
    Roster probe;
    std::array<Digit,12> powers{};
    std::array<int,4096> mask_weight{};
    Counts residue{},lift{};
    std::array<int,13> tail{};
    Statistics stats;

    Search(int a,int b):qa(a),qb(b),ba(cap-169*a),bb(cap-169*b),
        index(build(a,ba)),probe(build(b,bb)) {
        for(int i=0;i<12;i++) for(int k=0;k<5;k++) powers[i][k]=inverse_power(i+1,k+2,13*mod[k]);
        for(int m=1;m<4096;m++) {
            int i=__builtin_ctz(unsigned(m));
            mask_weight[m]=weight(i)+mask_weight[m&(m-1)];
        }
    }

    void join(int left_cost,int right_cost) {
        ++stats.lifts;
        Digit difference{};
        for(int k=0;k<5;k++) {
            std::int64_t sum=0;
            for(int i=0;i<12;i++) sum-=std::int64_t(lift[i])*powers[i][k];
            int remainder=norm(sum,13*mod[k]); assert(remainder%13==0);
            difference[k]=remainder/13;
        }
        int slack=std::min(ba-left_cost,bb-right_cost);
        Mask right_support=0;
        for(int i=0;i<12;i++) if(lift[i]<0) right_support|=1u<<i;
        for(int mask:probe.masks) {
            if(mask_weight[mask&~right_support]>slack) continue;
            stats.probes+=probe.by_mask[mask].size();
            for(auto const& b:probe.by_mask[mask]) {
                Digit target{};
                target[4]=add(b.digits[4],difference[4],mod[4]);
                target[3]=add(b.digits[3],difference[3],mod[3]);
                unsigned h=SignatureIndex::hash(target[4],target[3]);
                if(!(index.bloom[h>>5]&(1u<<(h&31)))) continue;
                for(int k=0;k<3;k++) target[k]=add(b.digits[k],difference[k],mod[k]);
                Key key=pack(target);
                auto begin=index.rows.begin()+index.offsets[target[4]];
                auto end=index.rows.begin()+index.offsets[target[4]+1];
                auto it=std::lower_bound(begin,end,key,[](auto const& row,Key want){return row.key<want;});
                for(;it!=end && it->key==key;++it) {
                    ++stats.exact; int common=0;
                    for(int i=0;i<12;i++) {
                        int ca=(it->counts>>(4*i))&15, cb=(b.counts>>(4*i))&15;
                        common+=weight(i)*std::max({0,ca-std::max(0,lift[i]),cb-std::max(0,-lift[i])});
                    }
                    if(common<=slack) ++stats.feasible;
                }
            }
        }
    }

    void enumerate_lifts(int i,int a,int b) {
        if(a+b+tail[i]>ba+bb) return;
        if(i==12) { join(a,b); return; }
        int w=weight(i);
        for(int z=residue[i];z<=(ba-a)/w;z+=13) {
            lift[i]=z; enumerate_lifts(i+1,a+z*w,b);
        }
        for(int z=13-residue[i];z<=(bb-b)/w;z+=13) {
            lift[i]=-z; enumerate_lifts(i+1,a,b+z*w);
        }
    }

    void run() {
        // Treat the first six raw delta-residues as free and solve the six check equations.
        // Rows below are [V_last | -V_first]. Gaussian reduction gives the six dependent coordinates.
        int matrix[6][12];
        for(int j=0;j<6;j++) for(int i=0;i<6;i++) {
            matrix[j][i]=inverse_power(i+7,j+1,13);
            matrix[j][i+6]=norm(-inverse_power(i+1,j+1,13),13);
        }
        for(int i=0;i<6;i++) {
            int p=i; while(p<6&&!matrix[p][i]) ++p; assert(p<6);
            for(int j=0;j<12;j++) std::swap(matrix[p][j],matrix[i][j]);
            int unit=inverse_power(matrix[i][i],1,13);
            for(int& x:matrix[i]) x=x*unit%13;
            for(int r=0;r<6;r++) if(r!=i) {
                int coefficient=matrix[r][i];
                for(int k=0;k<12;k++) matrix[r][k]=norm(matrix[r][k]-coefficient*matrix[i][k],13);
            }
        }
        for(int word=0;word<4826809;word++) {
            ++stats.words;
            for(int i=0,t=word;i<6;i++,t/=13) residue[i]=t%13;
            for(int i=0;i<6;i++) {
                int v=0; for(int j=0;j<6;j++) v+=matrix[i][j+6]*residue[j];
                residue[i+6]=v%13;
            }
            for(int i=11;i>=0;i--) tail[i]=tail[i+1]+weight(i)*std::min(residue[i],13-residue[i]);
            if(tail[0]>ba+bb) continue;
            ++stats.weighted_words;
            enumerate_lifts(0,0,0);
        }
    }
};

int main(int argc,char** argv) {
    if(argc==2 && std::string(argv[1])=="--self-test") {
        Search equal(1,1);
        equal.join(0,0);
        // With one positive q=1 atom on each side and d=0, the twelve same-residue
        // pairs must survive both exact equality and the common-multiplicity test.
        if(equal.stats.lifts!=1 || equal.stats.exact!=12 || equal.stats.feasible!=12) return 1;
        std::cout<<"12 diagonal positive controls passed\n";
        return 0;
    }
    if(argc!=3) return 2;
    int qa=std::stoi(argv[1]),qb=std::stoi(argv[2]);
    if(qa<4 || qb<4 || qa>13 || qb>13 || qa+qb!=17) return 2;
    Search search(qa,qb); search.run();
    auto s=search.stats;
    std::cout<<"{\"QA\":"<<qa<<",\"QB\":"<<qb<<",\"BA\":"<<search.ba<<",\"BB\":"<<search.bb
       <<",\"profilesA\":"<<search.index.rows.size()<<",\"profilesB\":"<<search.probe.size
       <<",\"words\":"<<s.words<<",\"combined_cost_words\":"<<s.weighted_words
       <<",\"lifts\":"<<s.lifts<<",\"probes\":"<<s.probes<<",\"exact\":"<<s.exact<<",\"feasible\":"<<s.feasible<<"}\n";
}
