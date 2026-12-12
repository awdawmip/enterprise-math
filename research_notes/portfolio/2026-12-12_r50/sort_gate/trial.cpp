// New outer selector. The two sorters it chooses are unmodified.
#include "holdout.cpp"
#include <bit>
#include <ctime>
#include <numeric>
#include <tuple>

namespace survey {
using namespace balance_sort;
using Sample = std::array<u64,64>;
using Signed = __int128;
constexpr int TRIM = 4;
constexpr int METHOD_COUNT = 10;
constexpr int BANKS = 5, REPS = 3;
constexpr int HOT = 64;
constexpr u64 BASE=u64(1)<<44, STEP=u64(1)<<33;
constexpr u64 FAR=BASE+3*STEP;
constexpr std::array<int,4> SIZES={16384,65536,262144,1048576};
constexpr const char* FAMILY[] = {"rare_fixed","rare_scaled","rare_wide","three_clean",
    "narrow","uniform","pilot4","pilot5","masked","seed_aware"};
constexpr const char* METHOD[METHOD_COUNT]={"full_brc","child_radix","offset_radix","pdqsort",
    "std_sort","range_or_radix","flat_frequency","probe5","three","trim4"};

void require_case(bool valid, const char* message) {
    if (!valid) throw std::runtime_error(message);
}

// Exact minimum number of integer slots when up to r records can be outside
// the three intervals. Each duplicate still counts as one sample record.
u128 minimum_slots(const Sample& a,int m,int r) {
    const Signed inf=Signed(1)<<96;
    Signed dp[2][TRIM+1][65];
    for (int e=0;e<=r;e++) for(int i=0;i<=m;i++)
        dp[0][e][i]=i<=e?0:inf;
    for (int k=1;k<=3;k++) {
        auto& prev=dp[(k-1)&1];
        auto& now=dp[k&1];
        for(int e=0;e<=r;e++) {
            now[e][0]=0;
            Signed best=inf;
            for(int i=1;i<=m;i++) {
                best=std::min(best,prev[e][i-1]-a[i-1]);
                now[e][i]=std::min(e?now[e-1][i-1]:inf,best+a[i-1]+1);
            }
        }
    }
    return u128(dp[1][r][m]);
}

enum class Answer {no,yes,dp};

// A span wider than the whole budget separates mandatory components.
Answer shortcut(const Sample& a,int m,int r,u128 budget) {
    struct Part {int mass; u128 width;};
    std::array<Part,4> best{};
    for(int i=0;i<m;) {
        const int start=i++;
        while(i<m && u128(a[i])-a[i-1]<budget) ++i;
        best[3]={i-start,u128(a[i-1])-a[start]+1};
        for(int j=3;j>0 && (best[j].mass>best[j-1].mass ||
              (best[j].mass==best[j-1].mass && best[j].width<best[j-1].width));j--)
            std::swap(best[j],best[j-1]);
    }
    int kept=0;
    u128 used=0;
    for(int i=0;i<3;i++) {
        kept+=best[i].mass;
        used+=best[i].width;
        if(kept>=m-r && used<=budget) return Answer::yes;
    }
    return kept<m-r?Answer::no:Answer::dp;
}

bool fits(Sample a,int m,int r,u128 budget,int* used=nullptr) {
    std::sort(a.begin(),a.begin()+m);
    const auto mode=shortcut(a,m,r,budget);
    if(mode!=Answer::dp) return mode==Answer::yes;
    if(used) ++*used;
    return minimum_slots(a,m,r)<=budget;
}

std::array<std::size_t,32> validation_indices(std::size_t n,u64 seed) {
    brc_probe::Engine draws{seed};
    std::array<std::size_t,32> indices{};
    for(std::size_t j=0;j<32;j++) {
        const auto start=j*n/32, stop=(j+1)*n/32;
        auto i=start+std::size_t(u128(draws())*(stop-start)>>64);
        while(i==start || brc_probe::training_position(i,n)) {
            if(++i==stop) i=start;
        }
        indices[j]=i;
    }
    return indices;
}

bool route(const Values& a,u64 seed,int r=TRIM,int* calls=nullptr,int* reads=nullptr) {
    auto n=a.size();
    if(n<16384) return false;
    const auto budget=brc_sampled_detail::cell_budget(n);
    Sample data{};
    for(int j=0;j<32;j++) data[j]=a[j*n/32];
    if(reads) *reads=32;
    if(!fits(data,32,r,budget,calls)) return false;
    const auto indices=validation_indices(n,seed);
    for(int j=0;j<32;j++) data[j+32]=a[indices[j]];
    if(reads) *reads=64;
    return fits(data,64,r,budget,calls);
}

void sort_method(int which,Values& a,u64 seed) {
    if(which<7) return balance_sort::run(which,a,seed);
    if(which==7) return probe_sort<ProbeMode::gate>(a,seed);
    const bool on=which==8 ? (a.size()>=16384 && holdout::three(a,seed)) : route(a,seed);
    if(on) child_sort<ChildMode::radix>(a,seed);
    else offset_radix(a,nullptr);
}

// f=6 and 7 share the same seed and all but one input value.
// f=8 and 9 differ only at validator indices. f=9 is seed-aware.
Values generate(int f,std::size_t n,u64 seed,u64 probe) {
    std::mt19937_64 rng(seed);
    const u64 width=f==1?n/8:(f==2?n/4:2048);
    Values a(n);
    for(std::size_t i=0;i<n;i++) {
        const u64 x=rng(), y=rng();
        const u64 g=x&31;
        const u64 base=f==4?BASE:BASE+(g%3)*STEP;
        if(f==5) a[i]=x;
        else if(f>=8 && !brc_probe::training_position(i,n)) a[i]=x;
        else if(f<=2 && g==31) a[i]=FAR;
        else a[i]=base+(y&(width-1));
    }
    if(f>=6) {
        for(int j=0;j<32;j++)
            a[j*n/32]=j<(f==7?5:4) ? FAR : BASE+(j%3)*STEP+(rng()&(width-1));
        if(f==9) {
            const auto ix=validation_indices(n,probe);
            for(int j=0;j<32;j++) a[ix[j]]=BASE+(j%3)*STEP+(rng()&(width-1));
        }
    }
    return a;
}

u64 fingerprint(const Values& a) {
    u64 x=0xcbf29ce484222325ULL;
    for(auto v:a) x=(x^v)*0x100000001b3ULL;
    return x;
}

u128 brute(Sample a,int n,int r) {
    std::sort(a.begin(),a.begin()+n);
    u128 best=u128(1)<<64;
    for(unsigned mask=0;mask<(1U<<n);mask++) {
        if(std::popcount(mask)>r) continue;
        const int kept=n-std::popcount(mask);
        if(!kept) return 0;
        // Independent enumeration of all two breakpoints in the retained list.
        Sample y{};
        int k=0;
        for(int i=0;i<n;i++) if(!(mask>>i&1)) y[k++]=a[i];
        auto cost=[&](int i,int j)->u128{return i==j?0:u128(y[j-1])-y[i]+1;};
        for(int i=0;i<=kept;i++) for(int j=i;j<=kept;j++)
            best=std::min(best,cost(0,i)+cost(i,j)+cost(j,kept));
    }
    return best;
}

void selftest() {
    std::mt19937_64 rng(0x7b134827a51490d9ULL);
    unsigned checked=0, cases=0;
    for(int i=0;i<500;i++) {
        Sample x{};
        const int n=1+rng()%12;
        for(int j=0;j<n;j++) {
            auto z=rng();
            x[j]=i%3==0 ? z : i%3==1 ? z%11 : (z&1 ? ~u64(0)-z%7 : z%7);
        }
        std::sort(x.begin(),x.begin()+n);
        for(int r=0;r<=TRIM;r++) {
            auto ref=brute(x,n,r);
            require_case(minimum_slots(x,n,r)==ref,"bad minimum");
            for(auto budget:{u128(1),u128(17),u128(1)<<64,std::max(u128(1),ref),
                             ref>1?ref-1:u128(1)}) {
                require_case(fits(x,n,r,budget)==(ref<=budget),"bad shortcut");
                ++checked;
            }
        }
    }
    for(std::size_t n:{0,1,255,256,257,16383,16384,16385,65536}) for(int f=0;f<3;f++) {
        Values a(n);
        for(auto& v:a) v=f==0 ? rng() : f==1 ? (rng()&1 ? 0 : ~u64(0)) : 0;
        Values good=a;
        std::sort(good.begin(), good.end());
        for(int method=0;method<METHOD_COUNT;method++) {
            auto v=a;
            sort_method(method,v,rng());
            require_case(v==good,"bad boundary sort");
            ++cases;
        }
    }
    for(int f=0;f<10;f++) for(auto n:{16384,16491,65536}) {
        const auto probe=rng();
        auto a=generate(f,n,rng(),probe),good=a;
        require_case(route(a,probe,0)==holdout::three(a,probe),"r=0 mismatch");
        std::sort(good.begin(),good.end());
        for(int method=0;method<METHOD_COUNT;method++) {
            auto v=a;
            sort_method(method,v,probe);
            require_case(v==good,"bad family sort");
            ++cases;
        }
    }
    std::cout<<"shortcut checks "<<checked<<", full-array checks "<<cases<<"\n";
}

long tick() {
    timespec t{};
    require_case(clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t)==0,"cpu clock");
    return t.tv_sec * 1000000000L + t.tv_nsec;
}

void measure(const std::filesystem::path& folder) {
    std::filesystem::create_directories(folder);
    std::ofstream raw(folder/"raw.csv"),diag(folder/"diagnostics.csv");
    require_case(bool(raw)&&bool(diag),"csv");
    raw<<"family,n,bank,rep,order,method,wall_ns,cpu_ns,checked\n";
    diag<<"family,n,bank,input_seed,probe_seed,input_tag,output_tag,model,actual_misses,scan,"
          "slots,old,trim,reads_old,reads_trim,dp_calls,hot_three_ns,hot_trim_ns\n";
    std::mt19937_64 order(0x853e4c129b61e297ULL);
    std::vector<std::tuple<int,int,int>> jobs;
    for(int f=0;f<10;f++) for(int n:SIZES)
        for(int b=0;b<BANKS;b++) jobs.emplace_back(f,n,b);
    std::shuffle(jobs.begin(),jobs.end(),order);
    unsigned count=0;
    for(auto [f,n,bank]:jobs) {
        int cohort=f==7?6:(f==9?8:f);
        u64 seed=0x754d381d69f28cb1ULL ^ (u64(cohort)<<40) ^ u64(n)
                     ^ (0xd1b54a32d192ed03ULL*(bank+1));
        u64 probe=0xc02a134962ddfb9dULL ^ (u64(cohort)<<32) ^ (u64(bank)<<23) ^ u64(n);
        const auto a=generate(f,n,seed,probe);
        auto golden=a;
        std::sort(golden.begin(),golden.end());
        ProbeStats stats;
        auto traced=a;
        child_sort<ChildMode::radix>(traced,probe,&stats);
        require_case(traced==golden,"diagnostic mismatch");
        const auto& row=stats.rows.at(0);
        int dp=0,reads=0,reads_old=0;
        const auto old=holdout::three(a,probe), better=route(a,probe,TRIM,&dp,&reads);
        require_case(old==route(a,probe,0,nullptr,&reads_old)&&(!old||better),"gate relation");
        if(f==6 || f==7 || f==9)
            require_case(!old && better==(f!=7),"planted gate failed");
        long hot[2]{};
        for(int v=0;v<2;v++) {
            int j=(v+bank)%2;
            volatile unsigned wins=0;
            const auto start=tick();
            for(unsigned t=0;t<HOT;t++) {
                const auto salt=probe+t;
                wins=wins+(j?route(a,salt):holdout::three(a,salt));
            }
            hot[j]=(tick()-start)/HOT;
        }
        diag<<FAMILY[f]<<','<<n<<','<<bank<<','<<seed<<','<<probe<<','<<fingerprint(a)<<','
            <<fingerprint(golden)<<','<<row.model_selected<<','<<row.actual_misses<<','
            <<row.scan_visits<<','<<row.counter_slots<<','<<old<<','<<better<<','
            <<reads_old<<','<<reads<<','<<dp<<','<<hot[0]<<','<<hot[1]<<'\n';
        std::array<int,METHOD_COUNT> methods{};
        std::iota(methods.begin(),methods.end(),0);
        for(int rep=0;rep<REPS;rep++) {
            std::shuffle(methods.begin(),methods.end(),order);
            for(int j=0;j<METHOD_COUNT;j++) {
                int m=methods[j];
                long sorted_cpu,checked_cpu;
                Clock::time_point sorted,checked;
                const auto start=Clock::now();
                const auto start_cpu=tick();
                {
                    Values work=a;
                    sort_method(m,work,probe);
                    sorted_cpu=tick();
                    sorted=Clock::now();
                    require_case(work==golden,"timed mismatch");
                    checked=Clock::now();
                    checked_cpu=tick();
                }
                const auto done_cpu=tick();
                const auto done=Clock::now();
                raw<<FAMILY[f]<<','<<n<<','<<bank<<','<<rep<<','<<j<<','<<METHOD[m]<<','
                   <<ns((sorted-start)+(done-checked))<<','
                   <<((sorted_cpu-start_cpu)+(done_cpu-checked_cpu))<<",1\n";
                ++count;
            }
        }
        raw.flush();
        diag.flush();
    }
    require_case(bool(raw)&&bool(diag),"csv write");
    std::cout<<count<<" checked timings, "<<jobs.size()<<" checked diagnostics\n";
}
}
int main(int argc,char** argv) {
    survey::selftest();
    if(argc==2) survey::measure(argv[1]);
    return argc>2?2:0;
}
