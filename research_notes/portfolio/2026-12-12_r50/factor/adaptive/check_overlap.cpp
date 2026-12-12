// Finite stress tests for overlap.md. C++17, no external libraries.
// Number rows from the earliest, using one bit per index in all four masks.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using Mask = std::uint64_t;

int count(Mask x) {
    return __builtin_popcountll(x);
}
Mask prefix(int k) {
    return (Mask(1) << k) - 1;
}
Mask last(Mask x) {
    return x ? Mask(1) << (63 - __builtin_clzll(x)) : 0;
}
bool initial_segment(Mask set, Mask part) {
    return !part || (set & (2 * last(part) - 1)) == part;
}
bool paired(Mask M, Mask W) {
    while (M) {
        if (2 * count(M & W) < count(M)) return false;
        M ^= last(M);
    }
    return true;
}

struct Table {
    Mask all, marks, opposite, full, weak;
    int weight() const {
        return 2 * count(all) - count(marks & ~full);
    }
    void shape() const {
        assert(initial_segment(all, marks));
        assert(initial_segment(all, full));
        assert(!opposite || opposite == last(marks));
        assert(!(weak & (~all | full)));
        assert(!(weak & ~last(all) & (~marks | opposite)));
    }
};
struct Rows {
    Mask on, on_marks, on_opposite;
    Mask off, off_marks, off_opposite;
};
struct Cols {
    Mask on, off, full, weak;
};

std::vector<Rows> row_profiles(const Table& v) {
    std::vector<Rows> profiles;
    int n = count(v.all);
    for (int m=0; m<=n; ++m) {
        Mask low = prefix(m), rest = v.all ^ low;
        profiles.push_back({rest, rest & v.marks, rest & v.opposite,
                            low, low & v.marks, low & v.opposite});
        // Split all rows of greater valuation, then allow an equal row.
        for (int active : {0,1}) {
            Mask high_on = active ? v.opposite : v.marks ^ v.opposite;
            Mask high_off = v.marks ^ high_on;
            Mask on = low & ~high_off, off = low & ~high_on;
            // Once every old mark has split, marks in each child agree.
            Mask tail = v.marks & rest ? v.opposite : 0;
            profiles.push_back({on | rest, on | (rest & v.marks),
                                (on | rest) & tail,
                                off, off, off & tail});
            if (m==n) continue;
            Mask eq = Mask(1) << m;
            if (v.marks & eq) {
                // A possibly opening marked contact is already covered
                // by the preceding profile, where the row simply passes.
                Mask yes = on | (rest ^ eq);
                Mask no = off | eq;
                profiles.push_back({yes, yes & v.marks, yes & v.opposite,
                                    no, no, no & v.opposite});
            } else {
                // The equal row may enter both children on the sign
                // opposite to the one opening the greater rows.
                profiles.push_back({on | rest, on | eq, on ? eq : 0,
                                    off | eq, off | eq, 0});
            }
        }
    }
    return profiles;
}

std::vector<Cols> col_profiles(const Table& v) {
    std::vector<Cols> profiles;
    int n = count(v.all);
    for (int c=0; c<=n; ++c) {
        Mask low = prefix(c), rest = v.all ^ low;
        profiles.push_back({low, rest, v.full, v.weak});
        if (c==n) continue;
        Mask eq = Mask(1) << c;
        for (int active : {0,1}) {
            Mask on = low | (rest & v.full) | (active ? rest : 0);
            Mask off = (rest & v.full) | (active ? 0 : rest);
            if (v.weak & eq) {
                for (int bit : {0,1}) {
                    profiles.push_back({(on & ~eq) | (bit ? eq : 0),
                                        (off & ~eq) | (bit ? 0 : eq),
                                        v.full & low, v.weak});
                }
            } else {
                // If no contact is present, the same upper-bound
                // challenge is obtained inside the full prefix by
                // permitting a new weak column there. Beyond it the
                // response is a deterministic prefix or all open.
                profiles.push_back({on | eq, off | eq, v.full & low,
                                    v.weak | eq});
            }
        }
    }
    return profiles;
}

// Is there an obstruction on the supplied indices? Trim illegal weak
// columns, preserving order. There is no need to identify the particular
// allocation in the paper, since a single impossible child suffices.
bool obstructed(Mask I, Mask M, Mask T, Mask A, Mask W, int cap) {
    if (2 * count(I) <= cap) return false;
    M &= I;
    T &= I;
    if (T == M) T = 0;
    I &= ~(W & ~last(I) & (~M | T));
    Table v{I, M & I, T & I, A & I, W & I};
    v.shape();
    return v.weight() > cap ||
        (v.weight()==cap && !v.full && !paired(v.marks, v.weak));
}

std::uint64_t check_first(const Table& v, int d) {
    int cap = 1 << (d-1);
    v.shape();
    const auto xx = row_profiles(v);
    const auto yy = col_profiles(v);
    std::uint64_t checked = 0;
    for (const auto& x : xx) for (const auto& y : yy) {
        ++checked;
        if (obstructed(x.on & y.on, x.on_marks, x.on_opposite,
                       y.full, y.weak, cap)) continue;
        bool found = false;
        for (int k=0; k<=count(v.all); ++k) {
            Mask L = prefix(k), R = v.all ^ L;
            if (obstructed((x.off & L) | (y.off & R),
                           (x.off_marks & L) | (v.marks & R),
                           (x.off_opposite & L) | (v.opposite & R),
                           (v.full & L) | (y.full & R),
                           (v.weak & L) | (y.weak & R), cap)) {
                found = true;
                break;
            }
        }
        assert(found);
    }
    return checked;
}

std::uint64_t overweight(int d) {
    int cap = 1 << d;
    std::uint64_t checked = 0;
    for (int n=cap/2+1; n<=cap; ++n) {
        Mask I = prefix(n);
        for (int p=2*n-cap-1; p<=n; ++p) {
            int a = p-(2*n-cap-1);
            if (d==2 && a>=2) continue;  // Earlier two-full-column lemma.
            Mask M = prefix(p), A = prefix(a);
            for (int opposite : {0,1}) {
                if (opposite && p<2) continue;
                Mask T = opposite ? last(M) : 0;
                Mask W = ((M & ~T) | last(I)) & ~A;
                Table v{I,M,T,A,W};
                assert(v.weight()==cap+1);
                checked += check_first(v,d);
            }
        }
    }
    return checked;
}

std::uint64_t equality(int d) {
    int cap = 1 << d;
    std::uint64_t checked = 0;
    for (int p=2; p<=cap; p+=2) {
        int n = (cap+p)/2;
        Mask I = prefix(n), M = prefix(p);
        for (int opposite : {0,1}) {
            Mask T = opposite ? last(M) : 0;
            Mask free_bits = M & ~T & ~last(I);
            for (Mask bits=free_bits;;bits=(bits-1)&free_bits) {
                Mask W = bits | last(I);
                if (!paired(M,W)) {
                    Table v{I,M,T,0,W};
                    assert(v.weight()==cap);
                    checked += check_first(v,d);
                }
                if (!bits) break;
            }
        }
    }
    return checked;
}

int main() {
    for (int d=2; d<=5; ++d)
        std::cout<<"overweight "<<d<<" "<<overweight(d)<<"\n";
    for (int d=2; d<=4; ++d)
        std::cout<<"unpaired "<<d<<" "<<equality(d)<<"\n";
}
