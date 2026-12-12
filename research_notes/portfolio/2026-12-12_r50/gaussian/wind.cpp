// A sufficient witness for a winding open walk when the step bound is sqrt(8).
#include <array>
#include <bitset>
#include <cstdint>
#include <cstdio>

namespace {
constexpr int width = 256, period = 3556995, last = (period-1)/2;
constexpr int primes[6] = {3, 5, 13, 17, 29, 37};
using Mask = std::bitset<width>;
std::array<std::array<Mask,37>,6> reject;
}

int main() {
    for (int k=0; k<6; ++k) {
        int p=primes[k];
        for (int x=0; x<p; ++x)
            for (int y=0; y<width; ++y)
                reject[k][x][y]=((x*x+y*y)%p == 0);
    }
    Mask old, prior;
    std::uint64_t total=0;
    int first=0, final=-1;
    for (int x=0; x<=last; ++x) {
        Mask open;
        open.set();
        for (int k=0; k<6; ++k) open &= ~reject[k][x%primes[k]];
        Mask active=x ? (open & (prior | (prior<<1) | (prior>>1) | old)) : open;
        for (;;) {
            Mask next=open & (active | (active<<1) | (active>>1) | (active<<2) | (active>>2));
            if (next == active) break;
            active=next;
        }
        old=prior;
        prior=active;
        total+=active.count();
        if (x==0)
            first=int(active.count());
        if (x==last) final=int(active.count());
        if (prior.none() && old.none()) {
            std::fprintf(stderr,"no forward witness at column %d\n",x);
            return 2;
        }
    }
    std::printf("Q=%d width=%d first=%d final=%d total=%llu\n",
                period,width,first,final,(unsigned long long)total);
    return final>0 ? 0 : 2;
}
