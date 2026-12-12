// Rectangle lower and upper bounds for group 7 of the fixed R904 quotient.
#include "../phase_graph.hpp"

using namespace r3;
constexpr int selected=7;

Bits symmetric(std::initializer_list<int> offsets) {
    Bits s=0;
    for (int x:offsets) s|=bit(mod(x))|bit(mod(-x));
    return s;
}

struct Axis {
    Bits conflict[p]{};
    explicit Axis(Bits steps) {
        for (int i=0;i<p;++i) conflict[i]=shift(steps,i);
    }

    bool independent(Bits set) const {
        while (set) {
            int i=take(set);
            if (set&conflict[i]) return false;
        }
        return true;
    }

    // Generate each independent set of size at least 'keep' once.
    template<class Emit>
    void list(Bits partial,Bits choices,int keep,Emit& emit) const {
        if (count(partial)>=keep) emit(partial);
        while (choices && count(partial)+count(choices)>=keep) {
            int i=take(choices);
            list(partial|bit(i),choices&~conflict[i],keep,emit);
        }
    }

    int maximum(int lower) const {
        int best=0;
        auto collect=[&](Bits h){ best=std::max(best,count(h)); };
        // A largest set can be translated to contain zero.
        list(1,full&~(conflict[0]|1),lower,collect);
        check(best>=lower,"incorrect claimed lower bound");
        return best;
    }
};

bool has24(Bits h) { return (h&shift(h,24))!=0; }

struct Vertical {
    using List=std::array<std::vector<Bits>,12>;
    const Axis& axis;
    List sets, at_anchor, clean;
    int anchors=0;
    std::uint64_t nodes=0;

    explicit Vertical(const Axis& v) : axis(v) {
        auto collect=[&](Bits h) {
            int k=count(h);
            check(k<=11,"vertical set too large");
            sets[k].push_back(h);
        };
        axis.list(0,full,6,collect);
    }
    // The remaining cells have sizes between 6 and top. The first
    // remaining cells are chosen in descending size, and in increasing
    // index within a tie. The last two need not respect the tie order.
    bool partition(Bits mask,int left,int top,std::size_t start,bool need_clean) {
        ++nodes;
        const int size=count(mask);
        if (left==2) {
            // If still needed, choose a clean cell of either size first.
            for (int k=std::max(6,size-top); k<=std::min(top,size-6); ++k) {
                const auto& pool=need_clean ? clean[k] : at_anchor[k];
                for (Bits y:pool)
                    if ((y&mask)==y && axis.independent(mask^y)) return true;
            }
            return false;
        }
        for (int k=top; k*left>=size; --k) {
            if (size-k<6*(left-1)) continue;
            const auto& pool=at_anchor[k];
            for (std::size_t i=(k==top?start:0); i<pool.size(); ++i) {
                Bits y=pool[i];
                if ((y&mask)!=y) continue;
                if (partition(mask^y,left-1,k,i+1,need_clean && has24(y))) return true;
            }
        }
        return false;
    }
    bool has_clean_in_six() {
        std::set<Bits> seen;
        for (Bits a:sets[11]) {
            if (seen.count(a)) continue;
            ++anchors;
            for (int h=0;h<p;++h) seen.insert(shift(a,h));
            check(has24(a),"clean size 11");
            for (int k=6;k<=11;++k) {
                at_anchor[k].clear();
                clean[k].clear();
                for (Bits b:sets[k]) if (!(a&b)) {
                    at_anchor[k].push_back(b);
                    if (!has24(b)) clean[k].push_back(b);
                }
            }
            if (partition(full^a,5,11,0,true)) return true;
        }
        check(seen.size()==sets[11].size(),"orbit coverage");
        return false;
    }
};

struct Rectangle { Bits x,y; };

Bits interval(int a,int len,int step) {
    Bits ans=0;
    for (int i=0;i<len;++i) ans|=bit(mod((a+i)*step));
    return ans;
}
Bits members(std::initializer_list<int> items) {
    Bits ans=0;
    for (int i:items) ans|=bit(i);
    return ans;
}

void upper(const std::vector<std::pair<int,int>>& offsets) {
    std::vector<Rectangle> cover, tiles;
    for (int i=0;i<39;++i)
        cover.push_back({interval(p*i/39,11,3),interval(6*p*i/39,10,15)});
    int covered[p][p]{};
    for (auto [x,y]:cover) {
        for (auto [a,b]:offsets)
            check(!(shift(x,a)&x) || !(shift(y,b)&y),"non-independent box");
        for (Bits h=x;h;) {
            int s=take(h);
            for (Bits z=y;z;) ++covered[s][take(z)];
        }
    }
    int repeated=0;
    for (const auto& row:covered) for (int k:row) {
        check(k>=1,"uncovered point");
        repeated+=k-1;
    }

    for (int i=0;i<4;++i) for (int j=0;j<7;++j)
        tiles.push_back({interval(11*i,11,3),interval(10*j,j==6?1:10,15)});
    Bits six[]={
        members({19,20,21,22,35,36,37,58,59,60}),
        members({12,13,14,15,29,30,50,51,52,53}),
        members({10,11,31,32,33,34,54,55,56,57}),
        members({8,9,23,24,25,26,46,47,48,49}),
        members({4,5,6,7,27,28,42,43,44,45}),
        members({0,1,2,3,16,17,18,38,39,40,41})};
    for (Bits x:{interval(44,9,3),interval(53,8,3)})
        for (Bits y:six) tiles.push_back({x,y});
    check(tiles.size()==40,"tile count");

    // Zero-based, in the order of construction. Give each pair a
    // common output label and the six remaining tiles distinct labels.
    int pairs[][2]={{28,6},{29,13},{31,21},{32,27},{33,20},{30,24},
                    {34,5},{0,8},{2,26},{18,9},{3,11},{15,12},
                    {14,23},{17,25},{1,10},{4,22},{16,7}};
    int lab[40]{}, colors=0;
    for (auto [i,j]:pairs) {
        check(i!=j && !lab[i] && !lab[j],"duplicate tile");
        lab[i]=lab[j]=++colors;
    }
    int table[p][p]{};
    for (int k=0;k<40;++k) {
        if (!lab[k]) lab[k]=++colors;
        for (Bits h=tiles[k].x;h;) {
            int s=take(h);
            for (Bits q=tiles[k].y;q;) {
                int t=take(q);
                check(!table[s][t],"overlapping tiles");
                table[s][t]=lab[k];
            }
        }
    }
    for (int x=0;x<p;++x) for (int y=0;y<p;++y) {
        check(table[x][y]!=0,"hole");
        for (auto [a,b]:offsets)
            check(table[x][y]!=table[mod(x+a)][mod(y+b)],"equal labels on edge");
    }
    check(colors==23,"number of common outputs");
    std::cout<<"independent_cover="<<cover.size()<<" repeated_incidences="<<repeated
             <<" partition="<<tiles.size()<<" labels="<<colors
             <<" edge_checks="<<p*p*offsets.size()<<'\n';
}

int main() {
    auto patterns=Generator().build();
    std::vector<std::pair<int,int>> offsets;
    Bits horizontal=0, vertical=0;
    for (auto [i,j,a,b]:patterns) if (i==selected && j==selected) {
        offsets.emplace_back(a,b);
        if (!a) vertical|=bit(b);
        if (!b) horizontal|=bit(a);
    }
    check(horizontal==symmetric({8,11,16,17,22,25,28}),"horizontal steps");
    check(vertical==symmetric({5,6,7,8,9,12,19,27,28}),"vertical steps");
    check(offsets.size()==40 && std::binary_search(offsets.begin(),offsets.end(),
          std::make_pair(27,37)),"mixed displacement");
    Axis x(horizontal), y(vertical);
    check(x.maximum(11)==11 && y.maximum(11)==11,"axis maxima");
    check(Axis(horizontal|symmetric({27})).maximum(9)==9,"horizontal 27");
    check(Axis(vertical|symmetric({24})).maximum(10)==10,"vertical 24");
    std::cout<<"horizontal=11 vertical=11 horizontal_27=9 vertical_24=10\n";
    Vertical v(y);
    check(!v.has_clean_in_six(),"six cells with a clean cell");
    std::cout<<"vertical_6_to_11";
    for (int k=6;k<=11;++k) std::cout<<' '<<v.sets[k].size();
    std::cout<<"\nsize11_orbits="<<v.anchors<<" nodes="<<v.nodes
             <<" six_with_clean=0\n";
    upper(offsets);
}
