// J <= 2 at depth six. The kernel is the pinned r2/lower.cpp up to main().
#include "kernel.hpp"
#include <string>

namespace total_two {
using namespace std;
struct Work {
    U prefixes = 0, products = 0, multi = 0, five = 0, compatible_outside = 0;
    U extended = 0, complete = 0, hits = 0;
    U single = 0, accepted_single = 0;
};
Work logbook[7];
set<Mask> smooth_candidates;
map<State,bool> single_cache[7];
set<State> prefixes[7];

// Necessary feasibility with at most ONE quadratic node in the whole subtree.
// linear, wall_product, other_product and Smooth are inherited. In particular,
// after a quadratic first question BOTH remaining subtrees are linear.
bool single(State s, int d) {
    int c = wall_count(s);
    if (c > (1<<d) || outputs(s) > (1<<d)) return false;
    if (linear(s,d)) return true;
    if (!d) return false;
    auto [it, fresh] = single_cache[d].emplace(s,false);
    if (!fresh) return it->second;
    ++logbook[d].single;
    bool ok = (!c && d == 1) || wall_product(s,d,c);
    if (!ok && d>=2) {
        int h = 1<<(d-1);
        for (auto t : tests) {
            State x = s&t, y = s^x;
            int a = wall_count(x), b = wall_count(y);
            if (a > h || b > h || a+b >= 2*h) continue;
            if ((a < h && linear(x,d-1) && single(y,d-1)) ||
                (b < h && linear(y,d-1) && single(x,d-1))) {
                ok = true;
                break;
            }
        }
        if (!ok && c <= (1<<d)-2)
            ok = other_product(s,d) || Smooth(s,d).possible();
    }
    if (ok) ++logbook[d].accepted_single;
    return it->second = ok;
}

// The two quadratics have to occur on a common path by the previous K6
// theorem. Before the first one every sibling is therefore purely linear.
void gather(State s, int d) {
    if (!prefixes[d].insert(s).second) return;
    ++logbook[d].prefixes;
    if (d<=2) return;
    int h = 1<<(d-1);
    for (auto t : tests) {
        State x = s&t, y = s^x;
        if (wall_count(y)<=h+1 && outputs(y)<=h && linear(x,d-1)) gather(y,d-1);
        if (wall_count(x)<=h+1 && outputs(x)<=h && linear(y,d-1)) gather(x,d-1);
    }
}

bool possible_side(State pure, State other, int d) {
    return wall_count(other)<=(1<<d) && outputs(other)<=(1<<d) && linear(pure,d);
}
bool attempt(State a, State b, int d) {
    return (possible_side(a,b,d) && single(b,d)) ||
           (possible_side(b,a,d) && single(a,d));
}

struct Completion {
    const Smooth& ctx;
    Work& w;
    bool extend(const Five& ids, int i, Mask p, Mask m) {
        if (i==5) {
            assert((p|m)==ctx.active && !(p&m));
            ++w.complete;
            if (ctx.d == 6) {
                // Never stop on the first relaxed completion. Every distinct
                // surviving root division will be checked in exact.py.
                smooth_candidates.insert(min(p,m));
                return false;
            }
            return true;
        }
        int x=ids[i];
        Mask here = start[x]&ctx.active;
        for (auto z : ctx.options[x]) {
            Mask pp=p|z, mm=m|(here^z);
            ++w.extended;
            if (attempt(ctx.s&State{pp,pp},ctx.s&State{mm,mm},ctx.d-1)
                && extend(ids,i+1,pp,mm)) return true;
        }
        return false;
    }
    void fill(Five ids, Mask p, Mask m) {
        ++w.compatible_outside;
        sort(ids.begin(),ids.end(),[&](int x,int y){
            auto a=ctx.options[x].size(), b=ctx.options[y].size();
            return a!=b ? a>b : x<y;
        });
        if (extend(ids,0,p&ctx.active,m&ctx.active)) ++w.hits;
    }
};

// Callback(A,B) can cache work or solve directly. Its arguments are the
// partial children with all the five pivot endpoints temporarily omitted.
template<class Callback>
void list_five(const Smooth& ctx, Callback examine) {
    int n=ctx.points.size();
    assert(n>=5);
    for (int a=0; a<n-4; ++a) for (int b=a+1; b<n-3; ++b)
    for (int c=b+1; c<n-2; ++c) for (int d=c+1; d<n-1; ++d)
    for (int e=d+1; e<n; ++e) {
        Five ids{ctx.points[a],ctx.points[b],ctx.points[c],ctx.points[d],ctx.points[e]};
        auto [p,m] = outside[index_of(ids)];
        ++logbook[ctx.d].five;
        examine(ids,p,m);
    }
}

void after_linear(State s, int d) {
    auto& w = logbook[d];
    int need = max(0,wall_count(s)-(1<<d)+1);
    // Equal restricted partitions, up to exchange, have the same effect
    // as factors of a product because all sampled signs are strict.
    vector<State> forms;
    vector<int> active;
    set<State> seen;
    for (auto t : tests) {
        State x=s&t;
        if (!seen.insert(min(x,s^x)).second) continue;
        forms.push_back(x);
        // The last pair is the same-output reverse ray, never a forced wall.
        active.push_back(bool((x.p^x.m)&s.p&s.m&(bit(125)-1)));
    }
    for (int i=0; i<int(forms.size()); ++i) for (int j=0; j<i; ++j) {
        if (active[i]+active[j]<need) continue;
        ++w.products;
        State x=forms[i]^forms[j];
        if (attempt(x,s^x,d-1)) ++w.hits;
    }
    // A constant partition on this subset leaves only one quadratic and
    // depth d-1 for all its points, already excluded by a direct check.
    assert(!single(s,d-1));
    if (need) return;
    for (auto z : many_zeros) {
        ++w.multi;
        State x=s&State{z,z};
        if (attempt(x,s^x,d-1)) ++w.hits;
    }
    Smooth ctx(s,d);
    Completion complete{ctx,w};
    list_five(ctx,[&](Five ids,Mask p,Mask m) {
        if (attempt(s&State{p,p},s&State{m,m},d-1)) complete.fill(ids,p,m);
    });
}

// Small failure certificates can be shared between unrelated first roots.
// A genuine tree for S would restrict to every T contained in S. No
// realizability of relaxed tangent assignments is needed for this implication.
struct Batch {
    vector<State> failed;
    set<State> survivors;
    U implications=0, common_tests=0, leaves=0;
    bool contained_failure(State s) const {
        for (auto x : failed) if ((x&s)==x) return true;
        return false;
    }
    void reduce(const vector<State>& jobs) {
        State core=full;
        vector<State> pending;
        for (State s : jobs) {
            if (contained_failure(s)) { ++implications; continue; }
            core=core&s;
            pending.push_back(s);
        }
        if (pending.empty()) return;
        // The threshold controls only grouping. Singletons always get checked.
        if (pending.size()==1 || wall_count(core)>=27) {
            ++common_tests;
            if (common_tests%1000==0)
                cerr << "common checks " << common_tests << ", processed "
                     << implications+leaves << " targets\n";
            if (!single(core,5)) {
                failed.push_back(core);
                implications+=pending.size();
                return;
            }
            if (pending.size()==1) {
                ++leaves;
                survivors.insert(core);
                return;
            }
        }
        // Split by a coordinate which occurs on roughly half the targets.
        int best=0, at=-1;
        for (int j=0; j<2*ng; ++j) {
            Mask v=bit(j%ng);
            int cnt=0;
            for (auto s : pending) cnt+=bool(v&(j<ng ? s.p : s.m));
            int score=min(cnt,int(pending.size())-cnt);
            if (score>best) { best=score; at=j; }
        }
        assert(at>=0);
        vector<State> pos, neg;
        for (auto s : pending) {
            bool set=(at<ng ? s.p : s.m)&bit(at%ng);
            (set ? pos : neg).push_back(s);
        }
        reduce(neg);
        reduce(pos);
    }
};

struct Trial {
    int kind;  // 0 product, 1 many exact zeros, 2 five auxiliary pivots
    State x,y;
    int i,j;
    Five ids;
    bool first_pure, second_pure;
};

void roots() {
    vector<Trial> trials;
    set<State> targets;
    auto& w=logbook[6];
    U offered[3]{}, passed[3]{};
    auto record=[&](int kind, State x, State y, int i, int j, Five ids) {
        int a=wall_count(x), b=wall_count(y);
        if (a>32 || b>32 || a+b>63 || outputs(x)>32 || outputs(y)>32) return;
        bool xp=linear(x,5), yp=linear(y,5);
        if (!xp && !yp) return;
        offered[kind]+=int(xp)+int(yp);
        if (xp) targets.insert(y);
        if (yp) targets.insert(x);
        trials.push_back({kind,x,y,i,j,ids,xp,yp});
    };
    int n=tests.size();
    assert(n==2795);
    for (int i=0; i<n; ++i) for (int j=0; j<=i; ++j) {
        State x=tests[i]^tests[j];
        ++w.products;
        record(0,x,full^x,i,j,{});
    }
    for (auto z : many_zeros) {
        ++w.multi;
        record(1,{z,z},{all^z,all^z},0,0,{});
    }
    Smooth ctx(full,6);
    Completion fill{ctx,w};
    list_five(ctx,[&](Five ids, Mask p, Mask m) {
        record(2,{p,p},{m,m},0,0,ids);
    });
    cerr << targets.size() << " distinct targets from products and conics\n";
    Batch batch;
    batch.reduce(vector<State>(targets.begin(),targets.end()));
    assert(batch.implications+batch.leaves==targets.size());
    cerr << batch.leaves << " remaining targets before pivot completion\n";
    for (const auto& e : trials) {
        bool xp=e.first_pure && batch.survivors.count(e.y);
        bool yp=e.second_pure && batch.survivors.count(e.x);
        if (!xp && !yp) continue;
        passed[e.kind]+=int(xp)+int(yp);
        if (e.kind==0) {
            assert(e.i==26 && e.j==20 && !xp && yp);
            ++w.hits;
        } else if (e.kind==1) {
            ++w.hits;
        } else {
            fill.fill(e.ids,e.x.p,e.y.p);
        }
    }
    assert(passed[0]==1 && passed[1]==0 && w.hits==1);
    cout << "{\"root_orientations\":[";
    for (int kind=0; kind<3; ++kind) {
        if (kind) cout << ',';
        cout << '[' << offered[kind] << ',' << passed[kind] << ']';
    }
    cout << "],\"targets\":" << targets.size()
         << ",\"common_tests\":" << batch.common_tests
         << ",\"failed_subsets\":" << batch.failed.size()
         << ",\"ruled_out\":" << batch.implications
         << ",\"not_excluded_by_batch\":" << batch.leaves;
}

void report() {
    cout << ",\"levels\":[";
    for (int d=1;d<=6;++d) {
        auto& w=logbook[d];
        if (d>1) cout << ',';
        cout << "{\"depth\":" << d << ",\"prefix_states\":" << w.prefixes
             << ",\"first_products\":" << w.products << ",\"first_exact_conics\":" << w.multi
             << ",\"first_pivots\":" << w.five << ",\"fill_calls\":" << w.compatible_outside
             << ",\"partial_fills\":" << w.extended << ",\"complete_fills\":" << w.complete
             << ",\"first_hits\":" << w.hits << ",\"single_subproblems\":" << w.single
             << ",\"single_not_excluded\":" << w.accepted_single
             << ",\"second_smooth_checks\":" << stats[d].smooth
             << ",\"second_pivots\":" << stats[d].projected << '}';
    }
    cout << "],\"smooth_masks\":[";
    bool first=true;
    for (Mask v : smooth_candidates) {
        if (!first) cout << ',';
        first=false;
        cout << '[' << U(v>>64) << ',' << U(v) << ']';
    }
    cout << "]}\n";
}
}  // namespace total_two

int main() {
    using namespace total_two;
    init_states();
    linear_bank();
    local_words();
    lift_all();
    gather(full,6);
    assert(prefixes[2].empty() && prefixes[3].empty());
    for (int d=4; d<=5; ++d) {
        for (auto s : prefixes[d]) after_linear(s,d);
        assert(!logbook[d].hits);
        cerr << "linear prefixes with remaining depth " << d << " finished\n";
    }
    roots();
    report();
}
