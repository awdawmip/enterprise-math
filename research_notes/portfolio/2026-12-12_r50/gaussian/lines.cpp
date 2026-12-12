// Exact king-graph components meeting prescribed vertical lines.
// Only the y coordinate is folded. All arithmetic tests are integral.
// A boundary hit or a capacity limit aborts the certificate.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>

namespace {
using Word = std::uint64_t;
using Id = std::uint32_t;
constexpr int primes[6] = {3, 5, 13, 17, 29, 37};
constexpr int period = 3556995;
constexpr int top = (period - 1) / 2;
constexpr int shift = 21;
constexpr int pitch = 1 << shift;
constexpr int blocks = 32;
constexpr int middle = 16 * 64 + 31;
constexpr int capacity = 1 << 20;
static_assert(top + 2 < pitch);
static_assert(Word(blocks)*pitch*64 == Word(1) << 32);
static_assert(3*5*13*17*29*37 == period);

struct Residue { std::uint8_t r[6]; };
Residue residue[top + 2];
Word unseen[blocks * pitch];
Word reject[blocks][6][37];
Id queue[capacity];

[[noreturn]] void stop(const char* why, int center, int seed) {
    std::fprintf(stderr, "failure %s, center=%d, seed=%d\n", why, center, seed);
    std::exit(2);
}

// Dyadic subdivision of [0, period/2]. Prefixes of size 2^k + 1 are grids.
int position(int index) {
    if (index == 0) return 0;
    if (index == 1) return top;
    int p = 1;
    while (2*p < index) p *= 2;
    return int(1LL * period * (2*(index - 1 - p) + 1) / (4*p));
}

void prepare(int center) {
    for (int b = 0; b < blocks; ++b) {
        for (int j = 0; j < 6; ++j) {
            const int p = primes[j];
            const int base = (center + 64*b - middle) % p;
            for (int y = 0; y < p; ++y) {
                Word mask = 0;
                for (int k = 0; k < 64; ++k) {
                    const int x = base + k;
                    if ((x*x + y*y) % p == 0) mask |= Word(1) << k;
                }
                reject[b][j][y] = mask;
            }
        }
    }
    std::memset(unseen, 255, sizeof(unseen));
    for (int b = 0; b < blocks; ++b) {
        unseen[b*pitch] = 0;
        unseen[b*pitch + top + 2] = 0;
    }
}

// True rows y=0,...,top have indices y+1. Both adjacent guard rows are zero.
// The all-one marker is never a real mask: every row rejects a residue mod 5.
inline Word& word(Id address) {
    Word& value = unseen[address];
    if (value == ~Word(0)) {
        const auto& r = residue[address & (pitch-1)].r;
        const auto& m = reject[address >> shift];
        value = ~(m[0][r[0]] | m[1][r[1]] | m[2][r[2]] |
                  m[3][r[3]] | m[4][r[4]] | m[5][r[5]]);
    }
    return value;
}

inline void claim(Id address, Word mask, Id& count) {
    Word& available = word(address);
    Word v = available & mask;
    if (!v) return;
    available ^= v;
    do {
        const Id bit = Id(__builtin_ctzll(v));
        queue[count++] = (address << 6) | bit;
        v &= v-1;
    } while (v);
}

inline void three_rows(Id address, Word mask, Id& count) {
    claim(address-1,mask,count);
    claim(address,mask,count);
    claim(address+1,mask,count);
}

void scan(int index) {
    const int center = position(index);
    prepare(center);
    Word total = 0, hash = 14695981039346656037ULL;
    int components = 0, max_size = 0, max_span = 0, max_away = 0;
    int size_seed = -1, span_seed = -1;
    for (int seed = 0; seed <= top; ++seed) {
        Id count = 0;
        claim((middle/64)*pitch + seed + 1, Word(1) << (middle%64), count);
        if (count == 0) continue;
        int lo = middle, hi = middle, bottom = seed, upper = seed, at_zero = 0;
        ++components;
        for (Id i = 0; i < count; ++i) {
            if (count > capacity-9) stop("queue limit", center, seed);
            const Id site = queue[i], address = site >> 6, k = site & 63;
            const int y = int(address & (pitch-1))-1;
            const int x = int((address >> shift)*64 + k);
            if (x == 0 || x == blocks*64-1) stop("strip edge", center, seed);
            lo = std::min(lo,x);
            hi = std::max(hi,x);
            bottom = std::min(bottom,y);
            upper = std::max(upper,y);
            at_zero += (y == 0);
            if (0 < k && k < 63) {
                three_rows(address, Word(7) << (k-1), count);
            } else {
                three_rows(address, k ? Word(3) << 62 : Word(3), count);
                three_rows(k ? address+pitch : address-pitch, k ? Word(1) : Word(1)<<63, count);
            }
        }
        if (bottom == 0 && upper == top) stop("vertical winding", center, seed);
        const int size = int(count)*(1 + int(bottom == 0 || upper == top)) - at_zero;
        const int height = bottom == 0 ? 2*upper :
                           (upper == top ? 2*(top-bottom)+1 : upper-bottom);
        const int span = std::max(hi-lo, height);
        if (size > max_size) { max_size = size; size_seed = seed; }
        if (span > max_span) { max_span = span; span_seed = seed; }
        max_away = std::max({max_away, middle-lo, hi-middle});
        total += count;
        // Diagnostic only. No inference uses collision resistance.
        for (int a : {seed,int(count),lo,hi,bottom,upper,at_zero}) {
            hash ^= Word(a);
            hash *= 1099511628211ULL;
        }
    }
    std::printf("%d,%d,%d,%llu,%d,%d,%d,%d,%d,%016llx\n", index, center,
                components, (unsigned long long)total, max_size, size_seed,
                max_span, span_seed, max_away, (unsigned long long)hash);
    std::fflush(stdout);
}
} // namespace

int main(int argc, char** argv) {
    if (argc != 3) {
        std::fprintf(stderr, "usage: lines first_index past_last_index\n");
        return 1;
    }
    const int first = std::atoi(argv[1]), last = std::atoi(argv[2]);
    if (first < 0 || last > 65537 || first >= last) return 1;
    for (int y = 0; y <= top; ++y) {
        for (int j = 0; j < 6; ++j)
            residue[y+1].r[j] = std::uint8_t(y % primes[j]);
    }
    for (int i = first; i < last; ++i) scan(i);
}
