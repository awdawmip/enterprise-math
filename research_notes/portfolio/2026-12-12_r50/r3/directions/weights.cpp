// Minimum mean of the representatives 0,...,60 of a polynomial's
// values in F_61. Exhaustive up to degree seven, with affine symmetry.
#include "../phase_graph.hpp"

namespace {
using namespace r3;
using Table=std::array<int,p>;
constexpr int max_degree=7;

struct Minimum {
    std::array<std::array<Table,p>,max_degree+1> monomial{};
    int best=p;
    int degree=0;
    std::uint64_t bases=0;
    std::array<int,max_degree+1> coeff{}, witness{};

    Minimum() {
        for (int t=0;t<p;++t) {
            int z=1;
            for (int k=0;k<=max_degree;++k) {
                for (int a=0;a<p;++a) monomial[k][a][t]=a*z%p;
                z=z*t%p;
            }
        }
    }
    void test_constants(const Table& f) {
        ++bases;
        int total=0;
        Table freq{};
        for (int v:f) { ++freq[v]; total+=v; }
        check(total%p==0,"power sum");
        int mean=total/p;
        for (int c=0;c<p;++c) {
            if (mean<best) {
                best=mean;
                witness=coeff;
                witness[0]=c;
            }
            // Adding one wraps exactly the input values equal to 60-c.
            mean+=1-freq[p-1-c];
        }
        check(mean*p==total,"constant orbit");
    }
    void assign(int k,const Table& f) {
        if (k==0) { test_constants(f); return; }
        for (int a=0;a<p;++a) {
            coeff[k]=a;
            Table next;
            for (int t=0;t<p;++t) {
                const int value=f[t]+monomial[k][a][t];
                next[t]=(value>=p ? value-p : value);
            }
            assign(k-1,next);
        }
    }
    void solve(int d) {
        best=p;
        degree=d;
        bases=0;
        coeff.fill(0);
        bool seen[p]{};
        for (int a=1;a<p;++a) if (!seen[a]) {
            for (int h=1;h<p;++h) seen[monomial[d][a][h]]=true;
            coeff[d]=a;
            // Translation in the argument kills the degree-(d-1) term
            // for d>=2. Scaling normalizes the leading coefficient.
            assign(std::max(0,d-2),monomial[d][a]);
        }
        std::uint64_t expected=std::gcd(d,p-1);
        for (int k=1;k<=d-2;++k) expected*=p;
        check(bases==expected,"base count");
        int total=0;
        for (int t=0;t<p;++t) {
            int val=0;
            for (int i=d;i>=0;--i) val=(val*t+witness[i])%p;
            total+=val;
        }
        check(total==p*best && best>12,"polynomial weight bound");
        std::cout<<d<<' '<<bases<<' '<<best;
        for (int i=0;i<=d;++i) std::cout<<' '<<witness[i];
        std::cout<<std::endl;
    }
};
}

int main() {
    const auto pset=r3::Generator().build();
    // Common 5-clique in every group. Verify both signs directly.
    for (int i=0;i<r3::n;++i) for (int k=-4;k<=4;++k) if (k) {
        r3::Pattern edge{i,i,r3::mod(k*22),r3::mod(k*55)};
        r3::check(std::binary_search(pset.begin(),pset.end(),edge),"universal five-clique");
    }
    std::cout<<"degree bases minimum_mean coefficients_low_to_high\n";
    Minimum m;
    for (int d=1;d<=max_degree;++d) m.solve(d);
}
