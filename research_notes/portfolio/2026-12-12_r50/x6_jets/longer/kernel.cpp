// Candidate generator for the abstract binary deck. Input compiled by certify.py.
// All exact lifted BRC coefficients are checked separately by the Python entry.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

using i64 = std::int64_t;
using u64 = std::uint64_t;
constexpr int NMAX = 64;
using Row = std::array<i64, NMAX>;
struct Entry {
    u64 tag;
    u64 mask;
};

int n, dim;
i64 scale;
Row divisor, quotient, c;
std::array<Row, NMAX> linear;
std::array<std::array<u64, NMAX>, NMAX> pair_tag;
std::array<u64, NMAX> nodes, hits, counts;
std::array<u64, NMAX> col, bits;
std::vector<Entry> table;
std::vector<int> front, link_to;
bool filter_pairs;
u64 pos_mask, neg_mask, target, total_left, total_right;
int free_count;

u64 mixed(u64 a) {
    a += 0x9e3779b97f4a7c15ULL;
    a = (a ^ (a >> 30)) * 0xbf58476d1ce4e5b9ULL;
    a = (a ^ (a >> 27)) * 0x94d049bb133111ebULL;
    return a ^ (a >> 31);
}

void setup_tags(int h) {
    for (int i = 0; i < n; ++i) {
        for (int j = i + 1; j < n; ++j) {
            u64 z = 0;
            int id = 0;
            for (int d = 1; d <= h; ++d) {
                for (int b = 0; 2*b < d; ++b) {
                    u64 t = mixed(++id);
                    for (int a = 0; a < d-b; ++a) t *= i;
                    for (int a = 0; a < b; ++a) t *= j;
                    z += t;
                }
            }
            pair_tag[i][j] = pair_tag[j][i] = z;
        }
    }
}

void match(int j, u64 tag, u64 mask, int len) {
    if (j == free_count) {
        const u64 key = target-tag;
        int bucket = int(mixed(key) & (front.size()-1));
        for (int i = front[bucket]; i >= 0; i = link_to[i]) {
            if (table[i].tag != key) continue;
            ++counts[len];
            const auto q = mask | table[i].mask;
            std::cout << "pair " << len << ' ' << (q | pos_mask) << ' '
                      << (q | neg_mask) << '\n';
        }
        return;
    }
    match(j+1, tag, mask, len);
    match(j+1, tag+col[j], mask | bits[j], len);
}

void check_overlap(int len) {
    pos_mask = neg_mask = target = 0;
    free_count = 0;
    for (int i = 0; i < len; ++i) {
        if (c[i] == 0) {
            bits[free_count] = u64(1) << i;
            u64 z = 0;
            for (int j = 0; j < len; ++j) {
                if (c[j] > 0) z += pair_tag[i][j];
                if (c[j] < 0) z -= pair_tag[i][j];
            }
            col[free_count++] = z;
        } else {
            (c[i] > 0 ? pos_mask : neg_mask) |= u64(1) << i;
            for (int j = 0; j < i; ++j) {
                if (c[i] == c[j]) {
                    if (c[i] > 0) target -= pair_tag[i][j];
                    else target += pair_tag[i][j];
                }
            }
        }
    }
    int k = free_count/2;
    if (k > 23) throw std::runtime_error("unexpected large half");
    total_left += u64(1) << k;
    total_right += u64(1) << (free_count-k);
    table.clear();
    table.push_back({0,0});
    for (int j = 0; j < k; ++j) {
        const auto m = table.size();
        for (std::size_t i = 0; i < m; ++i) {
            const auto z = table[i];
            table.push_back({z.tag + col[j], z.mask | bits[j]});
        }
    }
    // All colliding keys are kept in the chain. Unsigned wrap is intentional.
    front.assign(table.size()*2, -1);
    link_to.resize(table.size());
    for (int i = 0; i < int(table.size()); ++i) {
        int bucket = int(mixed(table[i].tag) & (front.size()-1));
        link_to[i] = front[bucket];
        front[bucket] = i;
    }
    match(k, 0, 0, len);
}

void finish() {
    for (int j = dim; j < n; ++j) {
        i64 z = 0;
        for (int r = j-dim+1; r <= std::min(j,n-dim); ++r) {
            z += divisor[r]*quotient[j-r];
        }
        if (z < -1 || z > 1) return;
        c[j] = z;
    }
    int len = n;
    while (!c[len-1]) --len;
    if (!hits[len]) {
        std::cout << "example " << len << ' ';
        for (int k = 0; k < len; ++k) std::cout << "-0+"[c[k]+1];
        std::cout << '\n';
    }
    ++hits[len];
    if (filter_pairs) check_overlap(len);
}

void visit(int j, i64 budget) {
    ++nodes[j];
    if (j == dim) {
        finish();
        return;
    }
    i64 a = 0;
    for (int i = 0; i < j; ++i) a += c[i] * linear[j][i];
    i64 shift = 0;
    for (int i = 1; i <= std::min(j,n-dim); ++i) shift += divisor[i]*quotient[j-i];
    for (int z = (j ? -1 : 1); z <= 1; ++z) {
        const i64 approx = std::abs(a + z*linear[j][j]);
        const i64 low = std::max<i64>(0, approx-(j+1));
        if (low > 8*scale) continue;
        const i64 cost = low*low + (z ? 0 : scale*scale);
        if (cost > budget) continue;
        c[j] = z;
        quotient[j] = z-shift;
        visit(j+1, budget-cost);
    }
}

void report(const char *kind, const std::array<u64,NMAX> &values, int last) {
    std::cout << kind;
    for (int i = 0; i <= last; ++i) std::cout << ' ' << values[i];
    std::cout << '\n';
}

int main(int argc, char **argv) {
    if (argc != 2) return 1;
    const int h = std::atoi(argv[1]);
    std::cin >> n >> dim >> scale;
    if (n < 1 || n >= NMAX || dim < 1 || dim > n || scale != (1<<24)) return 1;
    for (int j = 0; j <= n-dim; ++j) std::cin >> divisor[j];
    for (int j = 0; j < dim; ++j) {
        for (int i = 0; i <= j; ++i) std::cin >> linear[j][i];
    }
    if (!std::cin || divisor[0] != 1 || h < 0 || h > 10) return 1;
    filter_pairs = h > 0;
    setup_tags(h);
    visit(0, n*scale*scale);
    report("nodes", nodes, dim);
    report("hits", hits, n);
    report("counts", counts, n);
    std::cout << "halves " << total_left << " " << total_right << '\n';
}
