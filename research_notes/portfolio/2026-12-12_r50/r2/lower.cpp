// Exact lower bound for the fixed X6 observation problem. Run via verify.py.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <iterator>
#include <map>
#include <numeric>
#include <set>
#include <utility>
#include <vector>
using namespace std;

#ifdef NDEBUG
#error "Assertions are part of this verifier"
#endif
using I = int64_t;
using U = uint64_t;
using Z = __int128_t;
using Mask = __uint128_t;
using Vec = array<I, 3>;
struct Germ { int from, to, wall, direction, positive, negative; };
#include <inputs.hpp>
constexpr int ng = size(G), np = size(P), nw = size(N);
static_assert(ng == 126 && np == 51 && nw == 47);

constexpr Mask bit(int i) { return Mask(1) << i; }
constexpr Mask all = bit(ng) - 1;
template<class T> int sign(T x) { return (x > 0) - (x < 0); }
I dot(Vec a, Vec b) { return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]; }
Vec cross(Vec a, Vec b) {
    return {a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]};
}
Vec primitive(Vec a) {
    I g = gcd(gcd(a[0], a[1]), a[2]);
    assert(g != 0);
    for (I x : a) if (x) { if (x < 0) g = -g; break; }
    for (auto& x : a) x /= g;
    return a;
}
Vec neg(Vec a) { for (auto& x : a) x = -x; return a; }

// An input consists of two sides per germ. A state may retain only one side.
struct State { Mask p, m; };
State operator&(State x, State y) { return {x.p & y.p, x.m & y.m}; }
State operator^(State x, State y) { return {x.p ^ y.p, x.m ^ y.m}; }
bool operator==(State x, State y) { return x.p == y.p && x.m == y.m; }
bool operator<(State x, State y) { return x.p != y.p ? x.p < y.p : x.m < y.m; }
constexpr State full{all, all};

Mask wall[nw], start[np];
vector<State> tests;
vector<Mask> words[np];
U tag_lut[16][256], out_lut[2][16][256];

int wall_count(State s) {
    Mask pairs = s.p & s.m;
    U labels = 0;
    for (int j = 0; j < 16; ++j) labels |= tag_lut[j][(pairs >> (8*j)) & 255];
    return __builtin_popcountll(labels);
}
int outputs(State s) {
    U labels = 0;
    for (int j = 0; j < 16; ++j) {
        labels |= out_lut[0][j][(s.p >> (8*j)) & 255];
        labels |= out_lut[1][j][(s.m >> (8*j)) & 255];
    }
    return __builtin_popcountll(labels);
}

void init_states() {
    for (auto p : P) for (auto x : p) assert(0 <= x && x <= 595);
    for (int i = 0; i < ng; ++i) {
        auto g = G[i];
        Vec l = primitive(cross(P[g.from], P[g.to]));
        assert(l == N[g.wall]);
        assert(g.direction == 1 || g.direction == -1);
        assert(0 <= g.positive && g.positive < 35 && 0 <= g.negative && g.negative < 35);
        start[g.from] |= bit(i);
        wall[g.wall] |= bit(i);
        for (int u = 0; u < 256; ++u) if (u & (1 << (i%8))) {
            // Pair 125 has identical outputs. It cannot force a wall.
            if (g.positive != g.negative) tag_lut[i/8][u] |= U(1) << g.wall;
            out_lut[0][i/8][u] |= U(1) << g.positive;
            out_lut[1][i/8][u] |= U(1) << g.negative;
        }
    }
    assert(wall_count(full) == nw && outputs(full) == 35);
    for (int i = 0; i < ng; ++i) {
        State pair{bit(i), bit(i)};
        assert(wall_count(pair) == int(G[i].positive != G[i].negative));
        assert(outputs(pair) == 1 + wall_count(pair));
    }
}

// Evaluate l = a + z b + z^2 c, taking z small before sampling the germs.
void linear_bank() {
    set<Vec> lines;
    for (int i = 0; i < np; ++i) for (int j = 0; j < i; ++j)
        lines.insert(primitive(cross(P[i], P[j])));
    assert(lines.size() == 1028);
    set<State> seen;
    auto put = [&](Vec a, Vec b, Vec c) {
        int value[np];
        for (int i = 0; i < np; ++i) {
            value[i] = sign(dot(a, P[i]));
            if (!value[i]) value[i] = sign(dot(b, P[i]));
            if (!value[i]) value[i] = sign(dot(c, P[i]));
        }
        State x{};
        for (int i = 0; i < ng; ++i) {
            auto g = G[i];
            int v = value[g.from] ? value[g.from] : g.direction*value[g.to];
            if (v >= 0) x.p |= bit(i);
            if (v > 0) x.m |= bit(i);
            // For v=0 the tested normal is proportional to N[g.wall].
            // Every such test is already listed first in its positive orientation.
            if (!v) assert(primitive(a) == N[g.wall] && a == N[g.wall]);
        }
        if (seen.insert(min(x, full ^ x)).second) tests.push_back(x);
    };
    for (auto n : N) put(n, {}, {});
    assert(tests.size() == nw);
    for (int i = 0; i < nw; ++i) assert((tests[i].p ^ tests[i].m) == wall[i]);
    for (auto v : lines) {
        put(v, {}, {});
        for (auto p : P) if (!dot(v, p)) {
            Vec w = cross(v, p);
            for (auto u : {w, neg(w)}) {
                put(v, u, {});
                put(v, u, p);
                put(v, u, neg(p));
            }
        }
    }
    for (int i = nw; i < int(tests.size()); ++i) assert(tests[i].p == tests[i].m);
}

// A polar through p separates outgoing directions. On its tangent direction,
// allow every sign on each incident germ independently, including opposite rays.
void local_words() {
    for (int i = 0; i < np; ++i) {
        set<Mask> choices{0, start[i]};
        for (auto g : G) if (g.from == i) {
            auto v = cross(P[i], P[g.to]);
            Mask positive = 0, tangent = 0;
            for (int k = 0; k < ng; ++k) if (G[k].from == i) {
                I s = G[k].direction*dot(v, P[G[k].to]);
                if (s > 0) positive |= bit(k);
                if (!s) tangent |= bit(k);
            }
            for (Mask z = tangent; ; z = (z-1) & tangent) {
                choices.insert(positive | z);
                choices.insert(start[i] ^ (positive | z));
                if (!z) break;
            }
        }
        assert(start[i]);
        words[i] = {choices.begin(), choices.end()};
    }
}

// A collision evicts an entry. Both masks and the remaining depth must match.
#ifndef CACHE_BITS
#define CACHE_BITS 22
#endif
struct Entry { State s; int depth; bool value; };
Entry cache[1u << CACHE_BITS];
Entry& memo_slot(State s, int d) {
    Mask t = s.p + 3*s.m;
    U a = U(t)*0xff51afd7ed558ccdULL;
    U b = (U(t >> 64) + U(d)*0xcf987432c45514d1ULL)*0xc4ceb9fe1a85ec53ULL;
    return cache[(a ^ b) >> (64-CACHE_BITS)];
}

bool linear(State s, int d);
bool both(State x, State y, int d) {
    int a = wall_count(x);
    if (a >= (1 << d)) return false;
    int b = wall_count(y);
    if (b >= (1 << d)) return false;
    if (a < b) swap(x, y);
    return linear(x, d) && linear(y, d);
}
bool linear(State s, int d) {
    int c = wall_count(s);
    if (c >= (1 << d)) return false;
    int l = outputs(s);
    if (l > (1 << d)) return false;
    if (l <= 1) return true;
    assert(d > 0);
    Entry& e = memo_slot(s, d);
    if (e.depth == d && e.s == s) return e.value;
    // When all linear nodes must discharge a wall, try only actual supports.
    int n = c == (1 << d)-1 ? nw : int(tests.size());
    bool ok = false;
    for (int i = 0; i < n; ++i) {
        State x = s & tests[i];
        if (both(x, s ^ x, d-1)) { ok = true; break; }
    }
    e = {s, d, ok};
    return ok;
}

// Veronese rows and the symbolic perturbation r_i + z^(2^i) h_i.
using Row = array<I, 6>;
using Cov = array<Z, 6>;
using Five = array<int, 5>;
Row r[np], h[np], mixed[ng];
Row lift(Vec v) {
    auto [x, y, z] = v;
    return {x*x, y*y, z*z, x*y, x*z, y*z};
}
Z eval(const Cov& q, const Row& a) {
    Z v = 0;
    for (int i = 0; i < 6; ++i) v += q[i]*a[i];
    return v;
}

// Expand minors by the last supplied row placed first. The sign convention
// for the resulting normal is immaterial because both branches are tested.
struct Minors {
    Z t[64];
    Minors() { t[0] = 1; }
    template<int k> void next(const Row& a) {
        for (unsigned mask = 1; mask < 64; ++mask) if (__builtin_popcount(mask) == k) {
            Z sum = 0;
            bool flip = false;
            for (unsigned rest = mask; rest; rest &= rest-1) {
                unsigned i = __builtin_ctz(rest);
                Z term = t[mask ^ (1u << i)] * a[i];
                sum += flip ? -term : term;
                flip = !flip;
            }
            t[mask] = sum;
        }
    }
};
Cov cofactor(const Five& ids, unsigned selected) {
    Minors m;
    m.next<1>((selected & 1 ? h : r)[ids[0]]);
    m.next<2>((selected & 2 ? h : r)[ids[1]]);
    m.next<3>((selected & 4 ? h : r)[ids[2]]);
    m.next<4>((selected & 8 ? h : r)[ids[3]]);
    m.next<5>((selected & 16 ? h : r)[ids[4]]);
    Cov q;
    for (int i = 0; i < 6; ++i) q[i] = (i%2 ? -1 : 1)*m.t[63 ^ (1 << i)];
    return q;
}

struct Vertex {
    Five ids;
    Cov q[32];
    unsigned made = 1;
    explicit Vertex(Five s) : ids(s) { q[0] = cofactor(ids, 0); }
    int after_tie(int j) {
        // Insert test row j in exponent order, keeping determinant row order
        // fixed. Delete its bit to select the other five perturbation terms.
        unsigned pos = lower_bound(ids.begin(), ids.end(), j) - ids.begin();
        unsigned low = (1u << pos)-1;
        for (unsigned m = 1; m < 64; ++m) {
            unsigned k = (m & low) | ((m >> 1) & ~low);
            if (!(made & (1u << k))) {
                q[k] = cofactor(ids, k);
                made |= 1u << k;
            }
            auto s = eval(q[k], (m & (1u << pos) ? h : r)[j]);
            if (s) return sign(s);
        }
        assert(false && "the full Vandermonde determinant cannot vanish");
        return 0;
    }
};

constexpr int total = 2349060;
int choose[np+1][6];
pair<Mask, Mask> outside[total];
vector<Mask> many_zeros;
int zero_hist[np+1];

int index_of(const Five& ids) {
    int k = 0;
    for (int i = 0; i < 5; ++i) k += choose[ids[i]][i+1];
    assert(k >= 0 && k < total);
    return k;
}
bool no_three(const Five& ids) {
    for (int i = 0; i < 5; ++i) for (int j = i+1; j < 5; ++j) {
        auto v = cross(P[ids[i]], P[ids[j]]);
        for (int k = j+1; k < 5; ++k) if (!dot(v, P[ids[k]])) return false;
    }
    return true;
}
void build_vertex(const Five& ids) {
    auto& [plus, minus] = outside[index_of(ids)];
    assert(!(plus | minus));
    Vertex v(ids);
    bool earlier = false;
    int zeros = 5;
    for (int j = 0; j < np; ++j) {
        if (find(ids.begin(), ids.end(), j) != ids.end()) continue;
        int s = sign(eval(v.q[0], r[j]));
        if (!s) {
            ++zeros;
            if (j < ids[4]) earlier = true;
            s = v.after_tie(j);
        }
        if (s > 0) plus |= start[j];
        else minus |= start[j];
    }
    // Each nonsingular conic through at least six endpoints is considered
    // only at its first five endpoint zeros.
    if (zeros < 6 || earlier || !no_three(ids)) return;
    ++zero_hist[zeros];
    const auto& q = v.q[0];
    Mask plus_actual = 0;
    for (int i = 0; i < ng; ++i) {
        int s = sign(eval(q, r[G[i].from]));
        if (!s) s = sign(eval(q, mixed[i]));
        if (!s) s = sign(eval(q, r[G[i].to]));
        assert(s != 0);
        if (s > 0) plus_actual |= bit(i);
    }
    many_zeros.push_back(plus_actual);
}
void lift_all() {
    for (int i = 0; i < np; ++i) {
        r[i] = lift(P[i]);
        I power = 1;
        for (auto& z : h[i]) { z = power; power = (power*i)%59; }
    }
    for (int i = 0; i < ng; ++i) {
        auto g = G[i];
        Vec v = P[g.from];
        for (int j = 0; j < 3; ++j) v[j] += g.direction*P[g.to][j];
        mixed[i] = lift(v);
        for (int j = 0; j < 6; ++j) mixed[i][j] -= r[g.from][j] + r[g.to][j];
    }
    choose[0][0] = 1;
    for (int i = 1; i <= np; ++i) {
        choose[i][0] = 1;
        for (int j = 1; j <= 5; ++j)
            choose[i][j] = choose[i-1][j-1] + choose[i-1][j];
    }
    assert(choose[np][5] == total);
    for (int a = 0; a < np-4; ++a) for (int b = a+1; b < np-3; ++b)
    for (int c = b+1; c < np-2; ++c) for (int d = c+1; d < np-1; ++d)
    for (int e = d+1; e < np; ++e) build_vertex({a,b,c,d,e});
    for (auto entry : outside) assert(entry.first | entry.second);
    assert(many_zeros.size() == 210 && zero_hist[6] == 209 && zero_hist[7] == 1);
}

struct Counts {
    U states = 0, smooth = 0, projected = 0, six_plus = 0, outside_pass = 0;
    U complete = 0, product_trials = 0;
};
Counts stats[7];

struct Smooth {
    State s;
    int d;
    Mask active;
    vector<int> points;
    vector<Mask> options[np];
    explicit Smooth(State state, int depth) : s(state), d(depth), active(s.p | s.m) {
        for (int i = 0; i < np; ++i) if (start[i] & active) {
            points.push_back(i);
            set<Mask> local;
            for (auto z : words[i]) local.insert(z & active);
            options[i] = {local.begin(), local.end()};
        }
    }
    bool passes(Mask p, Mask m) {
        return both(s & State{p, p}, s & State{m, m}, d-1);
    }
    bool assign(const Five& ids, int k, Mask p, Mask m) {
        if (k == 5) {
            assert((p | m) == active && !(p & m));
            ++stats[d].complete;
            return true;
        }
        int i = ids[k];
        Mask here = start[i] & active;
        for (Mask x : options[i]) {
            Mask pp = p | x, mm = m | (here ^ x);
            if (passes(pp, mm) && assign(ids, k+1, pp, mm)) return true;
        }
        return false;
    }
    bool possible() {
        ++stats[d].smooth;
        for (Mask p : many_zeros) {
            ++stats[d].six_plus;
            if (passes(p, all ^ p)) return true;
        }
        int n = points.size();
        if (n < 5) return true;  // deliberate relaxation
        for (int a = 0; a < n-4; ++a) for (int b = a+1; b < n-3; ++b)
        for (int c = b+1; c < n-2; ++c) for (int e = c+1; e < n-1; ++e)
        for (int f = e+1; f < n; ++f) {
            Five ids{points[a],points[b],points[c],points[e],points[f]};
            auto [p, m] = outside[index_of(ids)];
            ++stats[d].projected;
            if (!passes(p, m)) continue;
            ++stats[d].outside_pass;
            sort(ids.begin(), ids.end(), [&](int u, int v) {
                return options[u].size() != options[v].size()
                    ? options[u].size() > options[v].size() : u < v;
            });
            if (assign(ids, 0, p & active, m & active)) return true;
        }
        return false;
    }
};

// A product acts by XOR, up to exchanging children. Split the search at
// internal nodes according to whether a factor separates any retained pair.
bool wall_product(State s, int d, int c) {
    Mask pairs = s.p & s.m;
    bool need_two = c == (1 << d);
    for (int i = 0; i < nw; ++i) if (wall[i] & pairs) {
        int n = need_two ? i : int(tests.size());
        for (int j = 0; j < n; ++j) {
            if (i == j || (need_two && !(wall[j] & pairs))) continue;
            State x = s & (tests[i] ^ tests[j]);
            ++stats[d].product_trials;
            if (both(x, s ^ x, d-1)) return true;
        }
    }
    return false;
}
bool other_product(State s, int d) {
    set<State> forms;
    for (auto t : tests) {
        if ((t.p ^ t.m) & s.p & s.m) continue;
        auto x = t & s;
        forms.insert(min(x, s ^ x));
    }
    vector<State> v(forms.begin(), forms.end());
    for (int i = 0; i < int(v.size()); ++i) for (int j = 0; j <= i; ++j) {
        auto x = v[i] ^ v[j];
        ++stats[d].product_trials;
        if (both(x, s ^ x, d-1)) return true;
    }
    return false;
}

map<State, bool> one_memo[6];
bool bounds(State s, int d) {
    assert(d >= 1);
    return wall_count(s) <= (3 << (d-1))-1 && outputs(s) <= (1 << d);
}
bool one(State s, int d) {
    if (!bounds(s, d)) return false;
    auto& memo = one_memo[d];
    auto it = memo.find(s);
    if (it != memo.end()) return it->second;
    ++stats[d].states;
    if (linear(s, d)) return memo[s] = true;
    int c = wall_count(s);
    if (d == 1 && c == 0) return memo[s] = true;  // allow any last-bit partition
    if (c <= (1 << d) && wall_product(s, d, c)) return memo[s] = true;
    if (d >= 2) {
        for (auto t : tests) {
            State x = t & s, y = s ^ x;
            if (!bounds(x, d-1) || !bounds(y, d-1)) continue;
            if (wall_count(x) < wall_count(y)) swap(x, y);
            // Both children still have one quadratic available per path.
            if (one(x, d-1) && one(y, d-1)) return memo[s] = true;
        }
        if (c <= (1 << d)-2 && (other_product(s, d) || Smooth(s, d).possible()))
            return memo[s] = true;
    }
    return memo[s] = false;
}

int main() {
    init_states();
    linear_bank();
    local_words();
    lift_all();
    // A constant-sign root with only five linear levels left cannot work.
    assert(!linear(full, 5));
    int linear_pass = 0, product_pass = 0;
    int n = tests.size();
    for (int i = 0; i < n; ++i) for (int j = 0; j <= i; ++j) {
        State x = tests[i] ^ tests[j];
        ++stats[6].product_trials;
        if (both(x, full ^ x, 5)) ++product_pass;
    }
    bool smooth_pass = Smooth(full, 6).possible();
    for (auto x : tests) {
        State y = full ^ x;
        if (!bounds(x, 5) || !bounds(y, 5)) continue;
        if (wall_count(x) < wall_count(y)) swap(x, y);
        if (one(x, 5) && one(y, 5)) ++linear_pass;
    }
    cout << "{\"linear_partitions\":" << n
         << ",\"linear_root_pass\":" << linear_pass
         << ",\"product_root_pass\":" << product_pass
         << ",\"smooth_root_pass\":" << int(smooth_pass)
         << ",\"five_subsets\":" << total << ",\"six_zeros\":" << zero_hist[6]
         << ",\"seven_zeros\":" << zero_hist[7] << ",\"remaining_depth\":{";
    for (int d = 1; d <= 6; ++d) {
        const auto& t = stats[d];
        if (d > 1) cout << ',';
        cout << '"' << d << "\":{\"subproblems\":" << (d == 6 ? 1 : t.states)
             << ",\"smooth_checks\":" << t.smooth
             << ",\"six_or_more_trials\":" << t.six_plus
             << ",\"pivot_trials\":" << t.projected
             << ",\"outside_pass\":" << t.outside_pass
             << ",\"complete_words\":" << t.complete
             << ",\"product_trials\":" << t.product_trials << '}';
    }
    cout << "}}\n";
    assert(!linear_pass && !product_pass && !smooth_pass);
}
