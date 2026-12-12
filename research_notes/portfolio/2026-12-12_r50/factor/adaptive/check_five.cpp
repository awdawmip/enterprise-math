// Compile with c++ -O3 -std=c++17 check_five.cpp -o /tmp/check_five
// Assertion-free builds still check the final counts and abort on any survivor.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <string>
#include <utility>
#include <vector>

using std::vector;
using U = std::uint64_t;
U bit(int i) { if (i < 0 || i >= 64) std::abort(); return U{1} << i; }
bool subset(U x, U y) { return (x & ~y) == 0; }
void require(bool cond) {
    if (!cond) {
        std::cerr << "unexpected survivor or incomplete enumeration\n";
        std::exit(1);
    }
}

// Positive branch, four complete diagonal groups and two terminals.
// One piece per Q2 status present in each group.
namespace positive {
struct Axis {
    vector<int> level, closure, allowed;
    int active = 0, all = 0;
    explicit Axis(const std::string& shape) {
        vector<int> groups;
        for (int i = 0; i < 5; ++i) {
            int group = 0;
            for (char b : {'0', '1'}) if (shape[i] == b || shape[i] == '*') {
                int flag = 1 << level.size();
                group |= flag;
                if (b == '1') active |= flag;
                level.push_back(i);
            }
            groups.push_back(group);
            all |= group;
        }
        // closure[m] contains the prefix forced by complete groups in m.
        for (int m = 0; m <= all; ++m) {
            int prefix = 0, force = 0;
            for (int g : groups) {
                prefix |= g;
                if ((m & g) == g) force = prefix;
            }
            closure.push_back(force);
            if (!(force & ~m)) allowed.push_back(m);
        }
    }
};

struct Table {
    const Axis &x, &y;
    int rows, cols;
    U horizontal[256]{}, vertical[256]{}, far = 0, near = 0;

    Table(const Axis& a, const Axis& b, bool both_failed, bool q2)
        : x(a), y(b), rows(a.level.size()), cols(b.level.size()) {
        require(rows <= 8 && cols <= 8);
        for (int i = 0; i < rows; ++i) for (int j = 0; j < cols; ++j) {
            U cell = bit(i * cols + j);
            horizontal[1 << i] |= cell;
            vertical[1 << j] |= cell;
            if (q2 != bool((x.active >> i) & (y.active >> j) & 1)) continue;
            int u = x.level[i], v = y.level[j];
            if (u == 4 || (v == 4 && both_failed) || u + v < 4) far |= cell;
            else near |= cell;
        }
        for (int m = 1; m <= x.all; ++m)
            horizontal[m] = horizontal[m & (m-1)] | horizontal[m & -m];
        for (int m = 1; m <= y.all; ++m)
            vertical[m] = vertical[m & (m-1)] | vertical[m & -m];
    }
    U rect(int i, int j) const { return horizontal[i] & vertical[j]; }
    int row_projection(U cells) const {
        int r = 0;
        for (int i = 0; i < rows; ++i)
            if (cells & horizontal[1 << i]) r |= 1 << i;
        return r;
    }
    int col_projection(U cells) const {
        for (int i = 1; i < rows; i *= 2) cells |= cells >> (i * cols);
        return int(cells & y.all);
    }

    // A,B are the Q3 always-yes pieces, C,D the possibly-yes pieces.
    // At Q4 all target cells need a yes and all opposite cells a no.
    bool one_yes(U target, U opposite, int A, int B, int C, int D) const {
        U live = target & rect(C,D);
        int i = row_projection(live), j = col_projection(live);
        int r = i | x.closure[i & A], c = j | y.closure[j & B];
        return !(opposite & rect(r & C, c & D));
    }
    bool one_no(U target, U opposite, int A, int B, int C, int D) const {
        int r0 = row_projection(target) & ~A;
        int c0 = col_projection(target) & ~B;
        int r1 = row_projection(target & ~vertical[B]) & C;
        int c1 = col_projection(target & ~horizontal[A]) & D;
        int r = x.closure[(r0 | A) & (r1 | ~C)];
        int c = y.closure[(c0 | B) & (c1 | ~D)];
        r0 |= r & ~A;
        c0 |= c & ~B;
        int any_row = r0 | r1 | (r & C), any_col = c0 | c1 | (c & D);
        return !(opposite & (rect(r0,any_col) | rect(any_row,c0)));
    }
    bool solvable() const {
        for (int A : x.allowed) for (int B : y.allowed) {
            // A conflict on the compulsory Q3 yes rectangle persists.
            if (!one_yes(far,near,A,B,A,B) && !one_yes(near,far,A,B,A,B)) continue;
            for (int r = x.all ^ A; ; r = (r-1) & (x.all ^ A)) {
                for (int c = y.all ^ B; ; c = (c-1) & (y.all ^ B)) {
                    int C = A | r, D = B | c;
                    if ((one_yes(far,near,A,B,C,D) || one_yes(near,far,A,B,C,D))
                        && (one_no(far,near,A,B,C,D) || one_no(near,far,A,B,C,D)))
                        return true;
                    if (!c) break;
                }
                if (!r) break;
            }
        }
        return false;
    }
};

void verify() {
    vector<Axis> choices;
    for (char a : {'0','1','*'}) for (char b : {'0','1','*'})
        for (char c : {'0','1','*'}) {
            if ((b == '1' && a != '1') || (c == '1' && b != '1')) continue;
            choices.emplace_back(std::string("11") + a + b + c);
        }
    require(choices.size() == 15);
    for (bool both_failed : {false,true}) {
        int first = 0, second = 0;
        for (const auto& x : choices) for (const auto& y : choices) {
            if (!Table(x,y,both_failed,true).solvable()) ++first;
            else {
                require(!Table(x,y,both_failed,false).solvable());
                ++second;
            }
        }
        require(first + second == 225);
        std::cout << "positive  terminals_failed=" << 1 + both_failed
                  << "  excluded_yes=" << first << "  excluded_no=" << second << '\n';
    }
}
} // namespace positive

// Negative branch. Ranks preserve the order and parity of valuations.
// The lowest 3-adic level may be virtual. See the proof for that reduction.
namespace negative {
constexpr int top = 28, above = 29;
enum Mode { High, Unit, Odd, Even, Contact };
struct Query {
    Mode mode;
    int cut, z;
    int rank() const {
        if (mode == High) return top + 4;
        if (mode == Unit) return 0;
        return 4*cut + (mode == Contact ? 4 : mode == Odd ? 3 : 2);
    }
    bool gap() const { return mode == Odd || mode == Even; }
};

vector<Query> options(int p, bool root) {
    vector<Query> q{{High,7,1}};
    // At the root, a 3-adic unit is covered by Odd at cut zero.
    // A 5-adic unit is excluded by the triangle before this search.
    int limit = root ? 2 : p;
    if (!root) for (int z = 1; z < p; ++z) q.push_back({Unit,0,z});
    for (Mode m : {Odd,Even,Contact}) {
        if (p == 5 && m == Even) continue;
        for (int cut = int(p==5); cut <= 6; ++cut)
            for (int z = 1; z < limit; ++z) q.push_back({m,cut,z});
    }
    return q;
}

int square(int t, int p) {
    int r = (t % p + p) % p;
    return r == 1 || (p == 5 && r == 4);
}

struct Point {
    int level, height, v, r;
    bool valid;
    // 2 denotes a leading contact of a nonunit shift or cancellation at level 0.
    int answer(int h, int z, int p) const {
        if (!h) {
            int t = height ? z*(z+2*v) : r + z*z;
            if (t % p) return square(t,p);
            return height ? 0 : 2;
        }
        if (h > height) return int(valid);
        if (h < height) return !(h % 2) && square(2*v*z,p);
        if (z == r) return 2;
        return !(height % 2) && square(2*v*(z-r),p);
    }
};

struct Group {
    Point pt;
    U first, second;
    U span() const { return first | second; }
};
struct Panel {
    vector<Group> groups;
    vector<U> masks;
    U used = 0, fail1 = 0, pass2 = 0;
    std::array<U,7> at_least{};
    int p, size = 0;

    void add(Point pt, bool no, bool yes, bool paired = false) {
        U a = bit(size++);
        U b = paired ? bit(size++) : 0;
        groups.push_back({pt,a,b});
        used |= a | b;
        if (no) fail1 |= a | b;
        if (yes) pass2 |= a | b;
        if (pt.valid) for (int k = 0; k <= pt.level; ++k) at_least[k] |= a | b;
    }

    void expand(U fixed, vector<std::pair<U,U>>& choices) {
        if (choices.empty()) {
            masks.push_back(fixed);
            return;
        }
        auto pair = choices.back();
        choices.pop_back();
        expand(fixed | pair.first,choices);
        expand(fixed | pair.second,choices);
        choices.push_back(pair);
    }
    // A gap placed immediately above bound. z=0 models odd valuation.
    void add_masks(int h, int z, bool gap = false) {
        U fixed = 0;
        vector<std::pair<U,U>> choices;
        for (const Group& g : groups) {
            const auto& a = g.pt;
            int b = gap ? (a.height <= h ? int(a.valid) : square(2*a.v*z,p))
                        : a.answer(h,z,p);
            if (b == 1) fixed |= g.span();
            if (b == 2) choices.emplace_back(g.first,g.second);
        }
        expand(fixed,choices);
    }

    Panel(int prime, Query a, Query b) : p(prime) {
        const int T = a.rank(), S = b.rank();
        if (p == 5) add({0,0,0,S ? 1 : (b.z*b.z)%p,true},false,S != 0);
        for (int i = int(p == 5); i <= 6; ++i) {
            for (int v = 1; v < p; ++v) for (int r = 1; r < p; ++r) {
                if (!square(-2*v*r,p)) continue;
                Point pt{i,4*i+4,v,r,true};
                int q = pt.answer(T,1,p), w = pt.answer(S,b.z,p);
                add(pt,q != 1,w == 1,p == 3 && q != 2 && w != 2);
            }
        }

        for (int v = 1; v < p; ++v) {
            // A nonsquare just above every true level.
            Point end{6,above,v,1,false};
            add(end,a.mode != High && end.answer(T,1,p) == 0,
                end.answer(S,b.z,p) == 1);

            // A nonsquare passing Q2 at its own height.
            if (S <= (p == 5 ? 0 : 4) || S > top) continue;
            for (int r = 1; r < p; ++r) {
                if (!(S % 2) && square(-2*v*r,p)) continue;
                Point trap{0,S,v,r,false};
                if (trap.answer(S,b.z,p) == 0) continue;
                bool ambiguous = T == S || (a.gap() && b.gap() && a.cut == b.cut);
                add(trap,!ambiguous && trap.answer(T,1,p) == 0,true);
                break;
            }
        }
        require(size <= 64);
        std::set<int> heights{0};
        for (const auto& g : groups) heights.insert(g.pt.height);
        for (int h : heights) {
            for (int z = 1; z < p; ++z) add_masks(h,z);
            for (int z = 0; z < p; ++z) add_masks(h,z,true);
        }
        std::sort(masks.begin(),masks.end());
        masks.erase(std::unique(masks.begin(),masks.end()),masks.end());
    }
};

struct Row {
    U self, far, near;
};
struct Need {
    U rows = 0, cols = 0, avoid = 0;
    void include(U r, U yes, U no) {
        if (yes) {
            rows |= r;
            cols |= yes;
            avoid |= no;
        }
    }
    bool conflict() const { return (cols & avoid) != 0; }
};

vector<U> restrict_to(const vector<U>& masks, U live) {
    vector<U> out;
    out.reserve(masks.size());
    for (U m : masks) out.push_back(m & live);
    std::sort(out.begin(),out.end());
    out.erase(std::unique(out.begin(),out.end()),out.end());
    return out;
}

struct Grid {
    vector<Row> rows;
    vector<U> x, y;
    Grid(const Panel& a, const Panel& b, bool q2) {
        U live_x = 0, live_y = 0;
        for (const Group& g : a.groups) {
            U active = (a.fail1 & g.first) ? b.used : b.fail1;
            U yes2 = (a.pass2 & g.first) ? b.pass2 : 0;
            active &= q2 ? yes2 : ~yes2;
            if (!active) continue;
            live_x |= g.span();
            live_y |= active;
            U near = g.pt.valid ? active & b.at_least[6-g.pt.level] : 0;
            rows.push_back({g.first,active ^ near,near});
            if (g.second) rows.push_back({g.second,active ^ near,near});
        }
        std::reverse(rows.begin(),rows.end());
        x = restrict_to(a.masks,live_x);
        y = restrict_to(b.masks,live_y);
    }

    bool covers(const Need& need, U a, U b, bool side, bool far_yes) const {
        if (need.conflict()) return false;
        if (!need.rows) return true;
        for (U m : x) if (subset(need.rows,m)) {
            U extra = m & ~need.rows, ban = need.avoid;
            for (const Row& r : rows) if (extra & r.self) {
                U hit = (a & r.self) ? b : 0;
                ban |= (side ? hit : ~hit) & (far_yes ? r.near : r.far);
            }
            if (ban & need.cols) continue;
            for (U n : y)
                if (subset(need.cols,n) && !(n & ban)) return true;
        }
        return false;
    }
    bool one(U a, U b, bool side) const {
        Need far, near;
        for (const Row& r : rows) {
            U mask = (a & r.self) ? b : 0;
            if (!side) mask = ~mask;
            U f = r.far & mask, n = r.near & mask;
            far.include(r.self,f,n);
            near.include(r.self,n,f);
            if (far.conflict() && near.conflict()) return false;
        }
        return covers(far,a,b,side,true) || covers(near,a,b,side,false);
    }
    bool solvable() const {
        for (U a : x) for (U b : y)
            if (one(a,b,false) && one(a,b,true)) return true;
        return false;
    }
};

bool keeps(Query q, int i) {
    return q.mode == Odd ? i < q.cut : q.mode != Contact || i != q.cut;
}
bool triangle(Query a, Query b) {
    int n = 0, marked = 0;
    for (int i = 0; i < 6; ++i) if (keeps(a,i) && keeps(b,5-i)) {
        ++n;
        if (i >= a.cut) ++marked;
    }
    return n - marked/3 > 4;
}

void verify() {
    auto a = options(3,true), b = options(5,true);
    auto c = options(3,false), d = options(5,false);
    int pos = 0, tri = 0;
    vector<std::pair<int,int>> neg;
    for (int i = 0; i < int(a.size()); ++i) for (int j = 0; j < int(b.size()); ++j) {
        if (a[i].mode == High && b[j].mode == High) {
            require(triangle(a[i],b[j]));
            ++tri;
        }
        else if (std::min(6,a[i].cut) + std::min(6,b[j].cut) >= 10) ++pos;
        else if (triangle(a[i],b[j])) ++tri;
        else neg.emplace_back(i,j);
    }
    std::cout << "root  positive=" << pos << "  triangle=" << tri
              << "  negative=" << neg.size() << "  unit5=separate\n";
    require(pos == 51 && tri == 39 && neg.size() == 196);
    std::cout << "second  3-adic=" << c.size() << "  5-adic=" << d.size() << std::endl;
    require(c.size() == 45 && d.size() == 53);

    int first = 0, second = 0;
    for (Query u : c) {
        vector<Panel> X;
        for (Query q : a) X.emplace_back(3,q,u);
        for (Query v : d) {
            vector<Panel> Y;
            for (Query q : b) Y.emplace_back(5,q,v);
            for (auto ij : neg) {
                const Panel &x = X[ij.first], &y = Y[ij.second];
                if (!Grid(x,y,true).solvable()) ++first;
                else {
                    require(!Grid(x,y,false).solvable());
                    ++second;
                }
            }
        }
    }
    require(first + second == 467460);
    std::cout << "negative  excluded=yes(" << first << ")+no(" << second << ")"
              << "  total=" << first + second << "  survivors=0\n";
}
} // namespace negative

int main() {
    positive::verify();
    negative::verify();
}
