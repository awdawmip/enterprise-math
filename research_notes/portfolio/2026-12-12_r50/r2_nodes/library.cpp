// Complete support-product library. Run through check.py.
// All decisions are exact. A library query is specified by (i,j,sign).
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error "Assertions are part of this verifier"
#endif
using namespace std;
using U = uint64_t;
constexpr int atoms = 1925, factors = 47, labels = 58, pairs = 125;
constexpr int words = (atoms+63)/64;
using Bits = array<U, words>;
U bit(int i) { return U(1) << (i%64); }

struct Side {
    U pos[2]{}, neg[2]{};
};
Side operator&(const Side& a, const Side& b) {
    return {{a.pos[0]&b.pos[0], a.pos[1]&b.pos[1]}, {a.neg[0]&b.neg[0], a.neg[1]&b.neg[1]}};
}
Side operator^(const Side& a, const Side& b) {
    return {{a.pos[0]^b.pos[0], a.pos[1]^b.pos[1]}, {a.neg[0]^b.neg[0], a.neg[1]^b.neg[1]}};
}
// These extra bits are a deterministic projection of live atoms.
struct State {
    Side side;
    Bits b{};
    bool operator==(const State& z) const { return b == z.b; }
};
struct Hash {
    size_t operator()(const State& z) const {
        U h = 1542453510940299ull;
        for (auto x : z.b) h = (h^x)*0x9e3779b97f4a7c15ull;
        return h;
    }
};
State operator&(const State& x, const State& y) {
    State z;
    z.side = x.side & y.side;
    for (int i=0; i<words; ++i) z.b[i] = x.b[i]&y.b[i];
    return z;
}
State operator^(const State& x, const State& y) {
    State z;
    z.side = x.side ^ y.side;
    for (int i=0; i<words; ++i) z.b[i] = x.b[i]^y.b[i];
    return z;
}

struct Test { int i, j, sign; State yes; };
struct Choice { int test, left; };
vector<Test> bank;
State initial;
U legal[atoms];
int near_set[labels], term[labels], val[atoms][factors];
int pos_atom[pairs], neg_atom[pairs], forced[pairs];
Bits covered[labels];
U walls[16][256], sides[2][16][256];
// No task data or branch history enters this memo. The full atom mask and
// the three remaining resource coordinates must match, even after a hash tie.
unordered_map<State,Choice,Hash> memo[7][64][4];
U scans, visited;

int wall_count(const Side& s) {
    U r=0;
    for (int j=0; j<16; ++j)
        r |= walls[j][((s.pos[j/8]&s.neg[j/8]) >> (8*(j%8))) & 255];
    return __builtin_popcountll(r);
}
int forced_labels(const Side& s) {
    U r=0;
    for (int j=0; j<16; ++j) {
        r |= sides[0][j][(s.pos[j/8] >> (8*(j%8))) & 255];
        r |= sides[1][j][(s.neg[j/8] >> (8*(j%8))) & 255];
    }
    return __builtin_popcountll(r);
}
void project(State& z) {
    for (int h=0; h<pairs; ++h) {
        int a = pos_atom[h], b = neg_atom[h];
        if (z.b[a/64]&bit(a)) z.side.pos[h/64] |= bit(h);
        if (z.b[b/64]&bit(b)) z.side.neg[h/64] |= bit(h);
    }
}
void init() {
    int n, k;
    cin >> n >> k;
    assert(n == atoms && k == labels);
    for (int i=0; i<labels; ++i) cin >> near_set[i] >> term[i];
    for (int h=0; h<atoms; ++h) {
        cin >> legal[h];
        assert(legal[h] && !(legal[h] >> labels));
        initial.b[h/64] |= bit(h);
        for (int i=0; i<labels; ++i) if (legal[h]&bit(i)) covered[i][h/64] |= bit(h);
        for (int& v : val[h]) { cin >> v; assert(-1<=v && v<=1); }
    }
    for (int h=0; h<pairs; ++h) {
        int a, b, t;
        cin >> a >> b >> t;
        assert(cin && 0<=a && a<atoms && 0<=b && b<atoms && 0<=t && t<factors);
        assert(__builtin_popcountll(legal[a])==1 && __builtin_popcountll(legal[b])==1);
        assert(!(legal[a]&legal[b]));
        for (int i=0; i<factors; ++i) assert((i==t) == (val[a][i]!=val[b][i]));
        pos_atom[h]=a;
        neg_atom[h]=b;
        forced[h]=t;
        for (int u=0; u<256; ++u) if (u & (1<<(h%8))) {
            walls[h/8][u] |= bit(t);
            sides[0][h/8][u] |= legal[a];
            sides[1][h/8][u] |= legal[b];
        }
    }
    project(initial);
    assert(wall_count(initial.side)==47 && forced_labels(initial.side)==35);
    auto add = [&](int i, int j, int s) {
        Test z{i,j,s,{}};
        for (int h=0; h<atoms; ++h)
            if (val[h][i]*(j<0 ? 1 : val[h][j])*s > 0) z.yes.b[h/64] |= bit(h);
        project(z.yes);
        bank.push_back(z);
    };
    for (int i=0; i<factors; ++i) for (int s : {1,-1}) add(i,-1,s);
    for (int i=0; i<factors; ++i) for (int j=i; j<factors; ++j)
        for (int s : {1,-1}) if (i!=j || s>0) add(i,j,s);
    assert(bank.size()==2303);
}

// A legal leaf requires a common label on ALL its atoms, including zero faces.
int leaf(const State& x) {
    for (int i=0; i<words; ++i) if (x.b[i]) {
        U candidates = legal[64*i+__builtin_ctzll(x.b[i])];
        while (candidates) {
            int q = __builtin_ctzll(candidates);
            candidates &= candidates-1;
            bool ok=true;
            for (int j=i; j<words; ++j) if (x.b[j]&~covered[q][j]) { ok=false; break; }
            if (ok) return q;
        }
        return -1;
    }
    return 0;
}

int capacity(int d, int p) { return p ? (1<<d)-1 : 0; }
bool solve(const State& x, int d, int k, int p);

// d,k,p here are AFTER paying for the root. Return its yes-child budget.
int split(const State& x, const State& q, int d, int k, int p) {
    Side a=x.side&q.side, b=x.side^a;
    int c=wall_count(a), e=wall_count(b), l=1<<d;
    int cap=capacity(d,p);
    k=min(k,2*cap);
    if (c>l-1+min(k,cap) || e>l-1+min(k,cap) || c+e>2*l-2+k) return -1;
    int u=forced_labels(a), v=forced_labels(b);
    if (u>l || v>l) return -1;
    State y=x&q, z=x^y;
    if (y.b==x.b || z.b==x.b) return -1;
    bool rev=c+u<e+v;
    if (rev) { swap(y,z); swap(c,e); }
    int low=max({0,c+1-l,k-cap}), high=min(cap,k-max(0,e+1-l));
    for (int i=low; i<=high; ++i) {
        if (solve(y,d,i,p)) return solve(z,d,k-i,p) ? (rev ? k-i : i) : -1;
    }
    return -1;
}
bool solve(const State& x, int d, int k, int p) {
    if (leaf(x)>=0) return true;
    if (!d) return false;
    k=min(k,capacity(d,p));
    auto& cache=memo[d][k][p];
    auto [it,inserted]=cache.emplace(x,Choice{-1,0});
    if (!inserted) return it->second.test>=0;
    // Recursive calls strictly decrease d. They never insert into this map.
    ++visited;
    int count=k ? int(bank.size()) : 2*factors;
    for (int i=0; i<count; ++i) {
        ++scans;
        auto& q=bank[i];
        int cost=q.j>=0;
        int left=split(x,q.yes,d-1,k-cost,p-cost);
        if (left>=0) { it->second={i,left}; return true; }
    }
    return false;
}
void print_tree(const State& x, int d, int k, int p) {
    int label=leaf(x);
    if (label>=0) { cout << '[' << near_set[label] << ',' << term[label] << ']'; return; }
    k=min(k,capacity(d,p));
    auto [id,left]=memo[d][k][p].at(x);
    auto& t=bank[id];
    State y=x&t.yes;
    int cost=t.j>=0, rest=min(k-cost,2*capacity(d-1,p-cost));
    cout << '[' << t.i << ',' << t.j << ',' << t.sign << ',';
    print_tree(y,d-1,left,p-cost);
    cout << ',';
    print_tree(x^y,d-1,rest-left,p-cost);
    cout << ']';
}

int main() {
    init();
    cout << '[';
    bool first=true;
    for (auto [p,k] : vector<pair<int,int>>{{1,63},{3,2},{3,3},{2,4},{2,5}}) {
        visited=scans=0;
        bool ok=solve(initial,6,k,p);
        if (!first) cout << ',';
        first=false;
        cout << "{\"path\":" << p << ",\"total\":" << k
             << ",\"new_states\":" << visited << ",\"scans\":" << scans << ",\"tree\":";
        if (ok) print_tree(initial,6,k,p);
        else cout << "null";
        cout << '}';
    }
    cout << "]\n";
}
