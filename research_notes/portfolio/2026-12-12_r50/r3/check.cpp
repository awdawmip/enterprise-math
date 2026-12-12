// Exhaustion of 50-element independent sets by a balanced cyclic cut.
// C++17. AVX-512 is optional. There is no search cutoff.
#include "phase_graph.hpp"
#if defined(__AVX512F__) && !defined(R3_PORTABLE)
#include <immintrin.h>
#endif

using namespace r3;
constexpr int required=50;
constexpr Groups all=(1u<<n)-1;

struct alignas(64) Columns {
    Groups column[64]{}; // 61 live phase columns, three zero padding columns
};

// Exact intersection. Return the bit mask of nonempty residual columns.
inline Bits intersect(const Columns& x,const Columns& y,Columns& z) {
    Bits live=0;
#if defined(__AVX512F__) && !defined(R3_PORTABLE)
    for (int j=0;j<64;j+=16) {
        const auto m=_mm512_and_si512(_mm512_load_si512(x.column+j),
                                     _mm512_load_si512(y.column+j));
        _mm512_store_si512(z.column+j,m);
        live|=Bits(_mm512_test_epi32_mask(m,m))<<j;
    }
#else
    for (int j=0;j<p;++j) {
        z.column[j]=x.column[j]&y.column[j];
        live|=Bits(z.column[j]!=0)<<j;
    }
#endif
    return live;
}

// An ordering heuristic only. Every fixed nonzero step is valid.
// Favour many conflicts at the early distances 1,...,9.
int choose_step(const Graph& g) {
    int frequency[p]{};
    for (int i=0;i<n;++i) for (int j=0;j<n;++j)
        for (Bits h=g.forbidden[i][j];h;) ++frequency[take(h)];
    int best=-1, step=0;
    for (int d=1;d<=p/2;++d) {
        int score=0;
        for (int r=1;r<=9;++r) score+=(10-r)*frequency[mod(d*r)];
        if (score>best) { best=score; step=d; }
    }
    return step;
}

struct Search {
    Columns next[p][n];
    int last[required]{}, first_test[required]{}, jump[required+1]{};
    Bits through[required]{};
    std::uint64_t calls=0, attempts=0;
    int maximum_depth=0;

    Search(const Graph& g,int step) {
        check(step>0 && step<p,"step");
        for (int s=0;s<p;++s) for (int i=0;i<n;++i)
            for (int r=s+1;r<p;++r) {
                Bits delta=bit(mod((r-s)*step));
                Groups candidates=0;
                for (int j=0;j<n;++j)
                    if (!(delta&g.forbidden[i][j])) candidates|=1u<<j;
                next[s][i].column[r]=candidates;
            }
        for (int k=0;k<required;++k) {
            last[k]=p*k/required;
            through[k]=bit(last[k]+1)-1;
        }
        jump[required]=required;
        for (int k=required-1;k>=0;--k) {
            first_test[k]=jump[k+1];
            // The last test in a run of consecutive deadlines dominates.
            jump[k]=(k+1==required || last[k+1]>last[k]+1) ? k : jump[k+1];
        }
    }
    bool visit(int used,int start,const Columns& domains) {
        ++calls;
        maximum_depth=std::max(maximum_depth,used);
        for (int s=start;s<=last[used];++s) {
            for (Groups h=domains.column[s];h;) {
                ++attempts;
                int i=take(h);
                if (used+1==required) return true;
                Columns child;
                Bits live=intersect(domains,next[s][i],child);
                if (count(live)<required-1-used) continue;
                int k=first_test[used];
                while (k<required && count(live&through[k])>=k-used) k=first_test[k];
                if (k==required && visit(used+1,s+1,child)) return true;
            }
        }
        return false;
    }
    bool feasible() {
        Columns root;
        std::fill(root.column,root.column+p,all);
        return visit(0,0,root);
    }
};

int main(int argc,char** argv) {
    check(argc==1 || argc==2 || argc==3,"usage: check [direction [step]]");
    int target=argc>1 ? std::stoi(argv[1]) : -1;
    check(target>=-1 && target<=p,"direction");
    const auto patterns=Generator().build();
    std::cout<<"direction,step,calls,attempts,max_prefix,outcome\n";
    int directions=0, loops=0;
    for (int t=0;t<=p;++t) if (target==-1 || t==target) {
        Graph g(patterns,t);
        if (g.loop) {
            std::cout<<t<<",0,0,0,0,loop"<<std::endl;
            ++loops;
            continue;
        }
        int step=argc==3 ? std::stoi(argv[2]) : choose_step(g);
        Search proof(g,step);
        bool found=proof.feasible();
        std::cout<<t<<','<<step<<','<<proof.calls<<','<<proof.attempts
                 <<','<<proof.maximum_depth<<','<<(found?"found":"excluded")<<std::endl;
        check(!found,"50-element independent set");
        ++directions;
    }
    if (target==-1) check(directions==59 && loops==3,"direction count");
}
