// C++17, -DORDER=16, 17, 18, or 19. At 19 only r=16 and r=18.
// Inputs: graph6 file and the positive CWM unit-extension table from replay.py.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using U = uint32_t;
using W = uint64_t;
using B = uint8_t;
constexpr int N = ORDER;
#if ORDER == 19
static_assert(N == 19);
#else
static_assert(N >= 16 && N <= 18);
#endif
constexpr U ALL = (1u << N) - 1;
constexpr int NBITS = N*(N-1)/2, WIDTH = 2 + (NBITS+5)/6;
constexpr int STATES = 1 << (1 + N/2);
using Graph = array<U, N>;
using Profile = array<uint16_t, N-2>;
using Seed = array<Profile, N>;
using Colors = array<B, N>;
using Signatures = array<U, N>;
array<uint16_t, STATES> successor{};
vector<char> stream_bytes;
int first(U bits) { return __builtin_ctz(bits); }
int weight(U bits) { return __builtin_popcount(bits); }
void require(bool ok, const char* note) {
    if (!ok) throw runtime_error(note);
}

const char* record(U i) { return stream_bytes.data() + size_t(i)*WIDTH; }
string graph6(U i) { return string(record(i), WIDTH-1); }

Graph decode(U i) {
    const char* s = record(i);
    require(s[0] == 63 + N && s[WIDTH-1] == '\n', "order or line ending");
    for (int k = 1; k < WIDTH-1; ++k)
        require(s[k] >= 63 && s[k] <= 126, "bad graph6 digit");
    require(!((s[WIDTH-2]-63) & ((1 << ((6-NBITS%6)%6))-1)), "padding");
    Graph g{};
    int k = 0;
    for (int v = 1; v < N; ++v) {
        for (int u = 0; u < v; ++u, ++k) {
            if ((s[1+k/6] - 63) & (32 >> (k%6))) {
                g[u] |= 1u << v;
                g[v] |= 1u << u;
            }
        }
    }
    return g;
}

int sector(const Graph& g) {
    int r = 0;
    for (U row : g) {
        require(weight(row) == 2 || weight(row) == 3, "degree");
        r += weight(row) == 3;
    }
    require(!(r&1), "handshake");
    return r;
}

void visit_cycle(Seed& out, U support, int length) {
    for (U active = support; active; active &= active-1) {
        auto& id = out[first(active)][length-3];
        require(id < STATES-1, "CWM overflow");
        id = successor[id];
    }
}

// A spanning tree and its chord basis enumerate the full binary cycle space.
// As degrees are at most three, every nonzero member is a disjoint union of
// simple cycles. Walk one component and admit exactly the single cycles.
Seed cycle_space(const Graph& g, int r) {
    Graph incidence{}, tree_path{};
    array<B, 3*N/2> ends{};
    array<U, 1 + N/2> basis{};
    U seen = 1, pending = 1, done = 0;
    int m = 0, rank = 0;
    while (pending) {
        int v = first(pending);
        pending &= pending - 1;
        for (U neighbors = g[v] & ~done; neighbors; neighbors &= neighbors-1) {
            int w = first(neighbors);
            U e = 1u << m;
            ends[m++] = B(v ^ w);
            incidence[v] |= e;
            incidence[w] |= e;
            if (seen & (1u << w)) {
                require(rank < int(basis.size()), "too many chords");
                basis[rank++] = tree_path[v] ^ tree_path[w] ^ e;
            } else {
                tree_path[w] = tree_path[v] | e;
                seen |= 1u << w;
                pending |= 1u << w;
            }
        }
        done |= 1u << v;
    }
    require(done == ALL && m == N + r/2 && rank == 1 + r/2, "connectivity or rank");
    Seed out{};
    U edges = 0;
    for (U j = 1; j < (1u << rank); ++j) {
        edges ^= basis[first(j)];  // Gray code
        U rest = edges;
        int start = 0;
        while (!(incidence[start] & rest)) ++start;
        U support = 0;
        int v = start;
        do {
            support |= 1u << v;
            U choices = rest & incidence[v];
            require(choices != 0, "odd degree in cycle space");
            int e = first(choices);
            rest ^= 1u << e;
            v ^= ends[e];
        } while (v != start);
        if (!rest) {
            int length = weight(edges);
            require(weight(support) == length && length >= 3, "cycle support");
            visit_cycle(out, support, length);
        }
    }
    return out;
}

// Independent replay for every graph surviving the scalar prefilter.
// Start at the largest vertex. Only the orientation with head < last is read.
void extend(const Graph& g, Seed& out, int start, int head, int last, U path) {
    if (head < last && (g[last] & (1u << start)))
        visit_cycle(out, path, weight(path));
    for (U a = g[last] & ~path & ((1u << start)-1); a; a &= a-1) {
        int v = first(a);
        extend(g, out, start, head, v, path | (1u << v));
    }
}

Seed cycle_paths(const Graph& g) {
    Seed out{};
    for (int start = 2; start < N; ++start) {
        for (U a = g[start] & ((1u << start)-1); a; a &= a-1) {
            int head = first(a);
            extend(g, out, start, head, head, (1u << start) | (1u << head));
        }
    }
    return out;
}

// Exact nonnegative moment. It can reject equality but cannot assert it.
W moment(const Seed& p) {
    W key = 0;
    for (const auto& row : p) {
        W total = 0;
        for (int k = 3; k <= N; ++k) total += W(k*k*k*k) * row[k-3];
        key += total * total;
    }
    return key;
}

// Adjacency-preserving bijections. Seed and degree only prune candidates.
U match(const Graph& a, const Graph& b, Graph choices, U free_rows) {
    if (!free_rows) return 1;
    int i = first(free_rows), n = weight(choices[i]);
    for (U active = free_rows; active && n > 1; active &= active-1) {
        int v = first(active);
        if (weight(choices[v]) < n) {
            n = weight(choices[v]);
            i = v;
        }
    }
    U sum = 0, remaining = free_rows ^ (1u << i);
    for (U images = choices[i]; images; images &= images-1) {
        int j = first(images);
        Graph next = choices;
        U live = remaining;
        for (; live; live &= live-1) {
            int v = first(live);
            U allowed = (a[i] & (1u << v)) ? b[j] : (ALL ^ b[j]);
            next[v] &= allowed & ~(1u << j);
            if (!next[v]) break;
        }
        if (!live) sum += match(a, b, next, remaining);
    }
    return sum;
}

U automorphisms(const Graph& g, const Seed& p) {
    Graph choices{};
    bool rigid = true;
    for (int v = 0; v < N; ++v) {
        choices[v] |= 1u << v;
        for (int w = 0; w < v; ++w) {
            if (weight(g[v]) == weight(g[w]) && p[v] == p[w]) {
                choices[v] |= 1u << w;
                choices[w] |= 1u << v;
                rigid = false;
            }
        }
    }
    return rigid ? 1 : match(g, g, choices, ALL);
}

struct Index {
    W moment;
    U id;
};

struct Candidate {
    U id;
    Graph edges;
    Seed root;
    Colors color;
    Signatures sig;
};

void init_colors(Candidate& c) {
    Seed legend = c.root;
    sort(legend.begin(), legend.end());
    auto end = unique(legend.begin(), legend.end());
    for (int i = 0; i < N; ++i)
        c.color[i] = B(lower_bound(legend.begin(), end, c.root[i]) - legend.begin());
    sort(c.root.begin(), c.root.end());
}

// Bytes: old ID, then ascending neighbor IDs incremented by 1. Trailing zero
// is a terminator only when the neighbor multiset has size two.
void refine(Candidate& c) {
    for (int v = 0; v < N; ++v) {
        B a[3] = {0, 0, 0};
        int k = 0;
        for (U adj = c.edges[v]; adj; adj &= adj-1)
            a[k++] = c.color[first(adj)] + 1;
        if (a[1] < a[0]) swap(a[0], a[1]);
        if (k == 3) {
            if (a[2] < a[1]) swap(a[1], a[2]);
            if (a[1] < a[0]) swap(a[0], a[1]);
        }
        c.sig[v] = (U(c.color[v]) << 24) | (U(a[0]) << 16) | (U(a[1]) << 8) | a[2];
    }
    auto legend = c.sig;
    sort(legend.begin(), legend.end());
    auto end = unique(legend.begin(), legend.end());
    for (int i = 0; i < N; ++i)
        c.color[i] = B(lower_bound(legend.begin(), end, c.sig[i]) - legend.begin());
    sort(c.sig.begin(), c.sig.end());
}

#if ORDER == 19
// The degree-only refinement is a projection of Q30. A discrete partition
// followed by one more round determines the exact 171 adjacency bits.
// Non-discrete graphs retain the entire stable degree-signature multiset.
// Only repeated multisets can leave work to the full cycle observer.
using Exact = array<W, 3>;

struct StableRow {
    Signatures quotient;
    U id;
};

bool degree_discrete(const Graph& g, Exact& encoding, StableRow& row, U& aut) {
    U reached = 1, pending = 1;
    while (pending) {
        int v = first(pending);
        pending &= pending - 1;
        pending |= g[v] & ~reached;
        reached |= g[v];
    }
    require(reached == ALL, "high sector connectivity");
    Candidate c;
    c.edges = g;
    for (int v = 0; v < N; ++v) c.color[v] = B(weight(g[v]) - 2);
    int classes = 2;
    for (int t = 1; t <= N-2; ++t) {
        refine(c);
        int next = 1 + *max_element(c.color.begin(), c.color.end());
        require(classes <= next && next <= N, "degree refinement");
        if (next == classes) {
            row.quotient = c.sig;
            Graph choices{};
            for (int i = 0; i < N; ++i) for (int j = 0; j < N; ++j)
                if (c.color[i] == c.color[j]) choices[i] |= 1u << j;
            aut = match(g, g, choices, ALL);
            require(aut > 0, "degree quotient automorphisms");
            return false;
        }
        if (next == N) {
            encoding.fill(0);
            for (int v = 1; v < N; ++v) {
                for (U a = g[v] & ((1u << v)-1); a; a &= a-1) {
                    int i = c.color[v], j = c.color[first(a)];
                    if (i > j) swap(i, j);
                    int k = j*(j-1)/2+i;
                    encoding[k/64] |= W(1) << (k%64);
                }
            }
            return true;
        }
        classes = next;
    }
    throw runtime_error("degree refinement bound");
}
#endif

struct Depth {
    W merges = 0, pairs = 0, ambiguous = 0, maximum = 1;
    array<W, N+1> within{};
    U a = 0, b = 0;
};

array<Depth, N+1> depth;

void split(Candidate* left, Candidate* right, int t) {
    if (!t) {
        sort(left, right, [](const auto& a, const auto& b) {return a.root < b.root;});
    } else {
        for (auto* i = left; i != right; ++i) refine(*i);
        sort(left, right, [](const auto& a, const auto& b) {return a.sig < b.sig;});
    }
    for (auto* a = left; a != right; ) {
        auto* b = a+1;
        while (b != right && (!t ? a->root == b->root : a->sig == b->sig)) ++b;
        W size = W(b - a);
        if (size > 1) {
            auto& z = depth[t];
            z.merges += size-1;
            z.pairs += size*(size-1)/2;
            z.ambiguous += size;
            z.maximum = max(z.maximum, size);
            array<U,N+1> used{};
            U first_id = UINT32_MAX, second_id = UINT32_MAX;
            for (auto* c = a; c != b; ++c) {
                int r = sector(c->edges);
                z.within[r] += used[r]++;
                if (c->id < first_id) {
                    second_id = first_id;
                    first_id = c->id;
                } else if (c->id < second_id) {
                    second_id = c->id;
                }
            }
            if (!z.b || pair<U,U>(first_id, second_id) < pair<U,U>(z.a, z.b)) {
                z.a = first_id;
                z.b = second_id;
            }
            if (t < N) {
                split(a, b, t+1);
            } else {
                // No seed labels are used in the independent isomorphism test.
                for (auto* i = a; i != b; ++i) for (auto* j = i+1; j != b; ++j) {
                    Graph choices{};
                    choices.fill(ALL);
                    U iso = match(i->edges, j->edges, choices, ALL);
                    require(iso == 0, "duplicate representatives");
                    cout << "collision " << graph6(i->id) << " " << graph6(j->id) << '\n';
                }
            }
        }
        a = b;
    }
}

// The first encountered graph of each sector and a deterministic pair at
// every unresolved depth are also checked against the frozen Python code.
void sample(U id) {
    Graph g = decode(id);
    int r = sector(g);
    Seed p = cycle_space(g, r);
    require(p == cycle_paths(g), "sample cycle check");
    Candidate c{id, g, p, {}, {}};
    init_colors(c);
    cout << "sample " << id << " " << graph6(id) << " " << r;
    for (auto& row : p) for (auto x : row) cout << " " << x;
    for (int t = 1; t <= N; ++t) {
        refine(c);
        for (auto x : c.sig) cout << " " << x;
    }
    cout << "\n";
}

int main(int argc, char** argv) {
    require(argc == 3, "usage: census graph6_file cwm_table");
    ifstream rules(argv[2]);
    for (int j = 0; j < STATES-1; ++j) {
        U from, to, count, total, dominant;
        require(bool(rules >> from >> to >> count >> total >> dominant), "CWM table length");
        require(from == U(j) && to == U(j+1) && count == to && total == to && dominant == 1,
                "CWM unit table");
        successor[from] = uint16_t(to);
    }

    ifstream data(argv[1], ios::binary | ios::ate);
    require(bool(data), "graph6 input");
    auto bytes = data.tellg();
    require(bytes > 0 && bytes % WIDTH == 0, "size");
    require(W(bytes/WIDTH) < UINT32_MAX, "too many lines");
    stream_bytes.resize(size_t(bytes));
    data.seekg(0);
    require(bool(data.read(stream_bytes.data(), bytes)), "read");
    U length = U(bytes/WIDTH);

    vector<Index> table;
    table.reserve(length);
    array<map<U,W>, N+1> orders;
    map<int,U> example;
#if ORDER == 19
    vector<Exact> discrete;
    discrete.reserve(length);
    map<int, U> degree_example;
    array<W, N+1> projected{}, isolated{};
    vector<StableRow> nondiscrete;
    nondiscrete.reserve(length);
#endif
    U excluded = 0;
    for (U i = 0; i < length; ++i) {
        Graph g = decode(i);
        int r = sector(g);
#if ORDER == 19
        require(r == 16 || r == 18, "outside the last two sectors");
        Exact encoding;
        StableRow row;
        row.id = i;
        U order = 0;
        if (degree_discrete(g, encoding, row, order)) {
            ++orders[r][1];
            ++projected[r];
            degree_example.emplace(r, i);
            discrete.push_back(encoding);
        } else {
            ++orders[r][order];
            nondiscrete.push_back(row);
            example.emplace(r, i);
        }
        continue;
#endif
        Seed p = cycle_space(g, r);
        if (!r) {
            ++excluded;
            continue;
        }
        U aut = automorphisms(g, p);
        require(aut > 0, "automorphism");
        ++orders[r][aut];
        example.emplace(r, i);
        table.push_back({moment(p), i});
    }
#if ORDER == 19
    require(!excluded && !nondiscrete.empty(), "high sector counts");
    sort(discrete.begin(), discrete.end());
    require(adjacent_find(discrete.begin(), discrete.end()) == discrete.end(),
            "duplicate discrete representative");
    sort(nondiscrete.begin(), nondiscrete.end(),
         [](const StableRow& a, const StableRow& b) {return a.quotient < b.quotient;});
    for (size_t a = 0; a < nondiscrete.size(); ) {
        size_t b = a+1;
        while (b < nondiscrete.size() && nondiscrete[a].quotient == nondiscrete[b].quotient) ++b;
        if (b-a == 1) {
            ++isolated[sector(decode(nondiscrete[a].id))];
        } else {
            for (size_t k = a; k < b; ++k) {
                U id = nondiscrete[k].id;
                Graph g = decode(id);
                Seed p = cycle_space(g, sector(g));
                require(p == cycle_paths(g), "high degree quotient cycle cross-check");
                table.push_back({moment(p), id});
            }
        }
        a = b;
    }
    require(!table.empty(), "high sector residual sample");
    for (int r : {16, 18})
        cout << "projected " << r << " " << projected[r] << " " << isolated[r] << "\n";
#else
    require(excluded == 1, "expected exactly one excluded cycle");
#endif
    sort(table.begin(), table.end(), [](Index a, Index b) {return a.moment < b.moment;});

    W checks = 0, coarse = 0, largest = 0;
    vector<Candidate> group;
    for (size_t a = 0; a < table.size(); ) {
        size_t b = a+1;
        while (b < table.size() && table[a].moment == table[b].moment) ++b;
        ++coarse;
        largest = max(largest, W(b-a));
        if (b-a > 1) {
            require(b-a < 1000000, "subdivide unexpectedly large bucket");
            group.resize(b-a);
            for (size_t j = a; j < b; ++j) {
                auto& c = group[j-a];
                c.id = table[j].id;
                c.edges = decode(c.id);
                c.root = cycle_paths(c.edges);
                require(c.root == cycle_space(c.edges, sector(c.edges)), "cycle cross-check");
                ++checks;
                init_colors(c);
            }
            split(group.data(), group.data()+group.size(), 0);
        }
        a = b;
    }
#if ORDER == 19
    cout << "count " << N << " " << length << " " << excluded << " "
#else
    cout << "count " << N << " " << table.size() << " " << excluded << " "
#endif
         << coarse << " " << largest << " " << checks << "\n";
    for (int r = 2; r <= N; r += 2)
        for (auto [order, n] : orders[r]) cout << "aut " << r << " " << order << " " << n << "\n";
#if ORDER == 19
    for (auto [r, id] : degree_example) sample(id);
#endif
    for (auto [r, id] : example) sample(id);
    for (int t = 0; t <= N; ++t) {
        auto& z = depth[t];
        cout << "depth " << t << " " << table.size()-z.merges << " " << z.pairs << " "
             << z.ambiguous << " " << z.maximum << " " << z.a << " " << z.b;
        for (int r = 2; r <= N; r += 2) cout << " " << z.within[r];
        cout << "\n";
        if (z.pairs) {
            sample(z.a);
            sample(z.b);
        }
    }
}
