// Second batch. Change probe positions only. No training position may be chosen.
#include "trial.cpp"

namespace strata {
using namespace survey;
constexpr int K=12;
constexpr const char* labels[K]={"full_brc","child_radix","offset_radix","pdqsort",
    "std_sort","range_or_radix","flat_frequency","probe5","three","trim4","mix64","prime64"};
constexpr const char* families2[]={"rare_fixed","rare_scaled","rare_wide","three_clean",
    "pilot5","seed_aware","prime_aware","extremal5","uniform"};

unsigned prime(std::size_t n) {
    switch(n) {
        case 16384: return 239;
        case 65536: return 997;
        case 262144: return 4079;
        case 1048576: return 16363;
        default: return 0;
    }
}

// Each fine stratum has one training position. Invert the original sampler.
std::size_t position(unsigned j,unsigned rank,std::size_t n) {
    const auto width=n/1024;
    const auto stratum=16*j+rank/(width-1);
    auto k=rank%(width-1);
    u64 state=(0xB0E9400520261108ULL ^ u64(n) ^ (u64(1024)*0xd1b54a32d192ed03ULL))
              +u64(stratum)*0x9e3779b97f4a7c15ULL;
    auto forbidden=std::size_t(u128(brc_sampled_detail::next_mixed(state))*width>>64);
    return stratum*width+k+(k>=forbidden);
}

struct Code {
    unsigned p,v;
    unsigned coeff[5]{};
    Code(std::size_t n,u64 seed):p(prime(n)),v(n/64-16) {
        if(!p) throw std::invalid_argument("unregistered size");
        for(int i=0;i<5;i++) {
            coeff[i]=seed%p;
            seed/=p;
        }
    }
    unsigned address_rank(unsigned j) const {
        unsigned y=coeff[4];
        for(int i=3;i>=0;i--) y=(j*y+coeff[i])%p;
        return y+(y<v-p && (coeff[1]&1) ? p : 0U);
    }
};

template<bool Prime>
bool choose(const Values& a,u64 seed,int* reads=nullptr,int* calls=nullptr) {
    auto n=a.size();
    if(!prime(n)) return false;
    const auto budget=brc_sampled_detail::cell_budget(n);
    brc_probe::Engine rng{seed};
    Code code(n,seed);
    Sample sample{};
    for(int b=0;b<2;b++) {
        for(unsigned i=0;i<32;i++) {
            auto j=2*i+b;
            unsigned r=Prime?code.address_rank(j):unsigned((u128(rng())*code.v)>>64);
            sample[32*b+i]=a[position(j,r,n)];
        }
        if(reads) *reads=32*(b+1);
        if(!fits(sample,32*(b+1),TRIM,budget,calls)) return false;
    }
    return true;
}

void sort2(int m,Values& a,u64 seed) {
    if(m<10) return sort_method(m,a,seed);
    bool on=m==10?choose<false>(a,seed):choose<true>(a,seed);
    if(on) child_sort<ChildMode::radix>(a,seed);
    else offset_radix(a,nullptr);
}

Values generate2(int f,int n,u64 seed,u64 probe) {
    static constexpr int back[]={0,1,2,3,7,9,-1,-1,5};
    if(back[f]>=0) return generate(back[f],n,seed,probe);
    std::mt19937_64 rng(seed);
    Values a(n);
    Code code(n,probe);
    if(f==6) {
        for(int i=0;i<n;i++) {
            auto w=rng();
            a[i]=brc_probe::training_position(i,n)?BASE+(w%3)*STEP+(w&2047):w;
        }
        for(unsigned j=0;j<64;j++) {
            auto i=position(j,code.address_rank(j),n);
            a[i]=j<4?FAR:BASE+(j%3)*STEP+(rng()&2047);
        }
    } else {
        for(unsigned j=0;j<64;j++) {
            for(unsigned i=j*n/64;i<(j+1)*n/64;i++)
                a[i]=BASE+(j%3)*STEP+(rng()&2047);
            if(j<5) a[position(j,code.v-code.p,n)]=FAR;
        }
    }
    return a;
}

void test() {
    u64 positions=0;
    unsigned arrays=0,seed_tests=0;
    std::mt19937_64 rng(0x06cbd7a251404b18ULL);
    for(int n:SIZES) {
        const unsigned p=prime(n), v=n/64-16;
        for(unsigned j=0;j<64;j++) {
            int previous=-1;
            for(unsigned r=0;r<v;r++) {
                auto i=position(j,r,n);
                require_case(i/(n/64)==j && int(i)>previous && !brc_probe::training_position(i,n),
                             "rank does not enumerate eligible positions");
                previous=int(i);
                ++positions;
                const auto c0=r<p?r:(r-p+p-j)%p;
                const auto witness=r<p?c0:c0+p;
                require_case(Code(n,witness).address_rank(j)==r,"missing address witness");
            }
        }
        const auto x=generate2(7,n,rng(),rng());
        const u128 period=u128(p)*p*p*p*p;
        for(u64 t=0;t<2048;t++) {
            const u128 key=t<8?(v-p)+t*period:rng();
            if(key>(~u64(0))) continue;
            require_case(choose<true>(x,u64(key))==(key%period!=v-p),"extremal transcript");
            ++seed_tests;
        }
    }
    for(int n:{16384,65536}) for(int f=0;f<9;f++) {
        auto seed=rng();
        auto a=generate2(f,n,rng(),seed), correct=a;
        std::sort(correct.begin(),correct.end());
        for(int m=0;m<K;m++) {
            auto y=a;
            sort2(m,y,seed);
            require_case(y==correct,"second trial mismatch");
            ++arrays;
        }
    }
    std::cout<<positions<<" nontraining address witnesses, "<<seed_tests
             <<" extremal seed checks, "<<arrays<<" full-array checks\n";
}

void measure2(const std::filesystem::path& folder) {
    std::filesystem::create_directories(folder);
    std::ofstream raw(folder/"raw.csv"),diag(folder/"diagnostics.csv");
    require_case(bool(raw)&&bool(diag),"csv2");
    raw<<"family,n,bank,rep,order,method,wall_ns,cpu_ns,checked\n";
    diag<<"family,n,bank,input_seed,probe_seed,input_tag,output_tag,model,actual_misses,scan,"
          "slots,old,trim,mix,prime,reads_prime,dp_calls,hot_trim_ns,hot_mix_ns,hot_prime_ns\n";
    std::mt19937_64 order(0xd415d23f05266a91ULL);
    std::vector<std::tuple<int,int,int>> jobs;
    for(int f=0;f<9;f++) for(int n:SIZES)
        for(int b=0;b<BANKS;b++) jobs.emplace_back(f,n,b);
    std::shuffle(jobs.begin(),jobs.end(),order);
    unsigned count=0;
    for(auto [f,n,bank]:jobs) {
        u64 seed=0x1683d950c241eeb3ULL ^ (u64(f)<<40) ^ u64(n)
                     ^ (0x9e3779b97f4a7c15ULL*(bank+1));
        u64 probe=0x843c2a74e68c153fULL ^ (u64(f)<<32) ^ (u64(bank)<<23) ^ u64(n);
        const auto a=generate2(f,n,seed,probe);
        auto golden=a;
        std::sort(golden.begin(),golden.end());
        ProbeStats stats;
        auto traced=a;
        child_sort<ChildMode::radix>(traced,probe,&stats);
        require_case(traced==golden,"diagnostic mismatch");
        const auto& row=stats.rows.at(0);
        int dp=0,reads=0;
        const auto old=holdout::three(a,probe), trim=route(a,probe);
        const auto mix=choose<false>(a,probe), priv=choose<true>(a,probe,&reads,&dp);
        if(f==4) require_case(!trim,"pilot5 must reject");
        if(f==5) require_case(trim,"old seed-aware route");
        if(f==6) require_case(priv,"known private seed must pass");
        if(f==7) require_case(priv==(u128(probe)%(u128(prime(n))*prime(n)*prime(n)*prime(n)*prime(n))
                             !=u128(n/64-16-prime(n))),"extremal seed");
        long hot[3]{};
        for(int v=0;v<3;v++) {
            int j=(v+bank)%3;
            volatile unsigned wins=0;
            auto start=tick();
            for(unsigned t=0;t<HOT;t++) {
                const auto salt=probe+t;
                wins=wins+(j==0?route(a,salt):(j==1?choose<false>(a,salt):choose<true>(a,salt)));
            }
            hot[j]=(tick()-start)/HOT;
        }
        diag<<families2[f]<<','<<n<<','<<bank<<','<<seed<<','<<probe<<','<<fingerprint(a)<<','
            <<fingerprint(golden)<<','<<row.model_selected<<','<<row.actual_misses<<','
            <<row.scan_visits<<','<<row.counter_slots<<','<<old<<','<<trim<<','<<mix<<','
            <<priv<<','<<reads<<','<<dp<<','<<hot[0]<<','<<hot[1]<<','<<hot[2]<<'\n';
        std::array<int,K> methods{};
        std::iota(methods.begin(),methods.end(),0);
        for(int rep=0;rep<REPS;rep++) {
            std::shuffle(methods.begin(),methods.end(),order);
            for(int j=0;j<K;j++) {
                int m=methods[j];
                long sorted_cpu,checked_cpu;
                Clock::time_point sorted,checked;
                const auto start=Clock::now();
                const auto start_cpu=tick();
                {
                    Values work=a;
                    sort2(m,work,probe);
                    sorted_cpu=tick();
                    sorted=Clock::now();
                    require_case(work==golden,"timed mismatch");
                    checked=Clock::now();
                    checked_cpu=tick();
                }
                const auto done_cpu=tick();
                const auto done=Clock::now();
                raw<<families2[f]<<','<<n<<','<<bank<<','<<rep<<','<<j<<','<<labels[m]<<','
                   <<ns((sorted-start)+(done-checked))<<','
                   <<((sorted_cpu-start_cpu)+(done_cpu-checked_cpu))<<",1\n";
                ++count;
            }
        }
        raw.flush();
        diag.flush();
    }
    require_case(bool(raw)&&bool(diag),"csv2 write");
    std::cout<<count<<" checked timings, "<<jobs.size()<<" checked diagnostics\n";
}
}
int main(int argc,char** argv) {
    strata::test();
    if(argc==2) strata::measure2(argv[1]);
    return argc>2?2:0;
}
