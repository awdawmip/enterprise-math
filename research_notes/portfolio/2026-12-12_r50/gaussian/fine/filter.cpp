// Read the exact candidate stream in line order. A prefix suffices for testing.
#include "plane.hpp"
#include <array>
#include <map>
#include <numeric>
#include <tuple>

namespace {
using namespace plane;
constexpr int cap = 4813, threshold = 200000;
using Set = std::vector<int>;
using Shape = std::tuple<int,int,int>;
int count=0, unique_count=0, sizes[3]={}, need[3]={};
long long total=0, reduced=0;
int raw_d2=0, raw_size=0;
Point far1, far2, seed;
std::map<Point,Shape> prior;

struct Filter {
    const Points& points;
    std::vector<Point> edges;
    std::vector<std::array<int,2>> color;
    std::vector<int> parent;

    explicit Filter(const Reconstruction& g): points(g.points), parent(g.points.size()) {
        for (int i=0; i<int(points.size()); ++i) {
            auto [u,v]=points[i];
            color.push_back({((u+9*v)%41+41)%41, ((u-9*v)%41+41)%41});
            for (int dx:{1,stride-1,stride,stride+1}) {
                int j=g.id[g.todo[i]+dx]-1;
                if (j>=0) edges.emplace_back(i,j);
            }
        }
    }

    int root(int i) {
        while (parent[i]>=0) {
            if (parent[parent[i]]>=0) parent[i]=parent[parent[i]];
            i=parent[i];
        }
        return i;
    }

    void check(const Set& indices, bool wide, int layer) {
        ++need[layer];
        if (layer>=2) {
            std::fprintf(stderr,"third filter needed for %zu points\n",indices.size());
            std::exit(2);
        }
        Set pending;
        for (int k=0; k<41; ++k) {
            // -1 = singleton. -2 or lower = size of root with the sign reversed.
            // A sentinel >= n is never queried for connectivity.
            int n=int(parent.size()), largest=0;
            std::fill(parent.begin(),parent.end(),n);
            for (int i:indices) if (color[i][layer]!=k) parent[i]=-1;
            for (auto [i,j]:edges) {
                if (parent[i]==n || parent[j]==n) continue;
                int a=root(i), b=root(j);
                if (a==b) continue;
                if (parent[a]>parent[b]) std::swap(a,b);
                parent[a]+=parent[b];
                parent[b]=a;
                largest=std::max(largest,-parent[a]);
            }
            // The global maximum is >1. Singletons cannot trigger a further test.
            sizes[layer]=std::max(sizes[layer],largest);
            if (!wide && largest<=cap) continue;
            pending.clear();
            for (int i:indices) {
                if (parent[i]<-cap || (wide && parent[i]<=-318)) pending.push_back(i);
            }
            std::vector<Set> sub;
            for (int i:pending) {
                Set members;
                Points v;
                for (int j:indices) if (parent[j]!=n && root(j)==i) {
                    members.push_back(j);
                    if (wide) v.push_back(points[j]);
                }
                assert(int(members.size())==-parent[i]);
                bool far=false;
                if (wide) {
                    Point a,b;
                    far=diameter2(std::move(v),a,b)>=threshold;
                }
                if (far || int(members.size())>cap)
                    sub.push_back(std::move(members));
            }
            // Finish partitioning before recursion reuses parent.
            for (const auto& v:sub) {
                auto [x,y]=points.front();
                std::fprintf(stderr, "%d,%d,%d,%zu,%d,%d\n",
                             x,y,k,v.size(),points[v[0]].first,points[v[0]].second);
                check(v,wide,layer+1);
            }
        }
    }
};

void consume(const Reconstruction& g, const Candidate& c) {
    ++count; total+=c.size;
    auto [w,h]=std::minmax(c.width,c.height);
    Shape shape{c.size,w,h};
    if (g.least!=Point(c.index,c.y)) {
        assert(prior.at(g.least)==shape);
        return;
    }
    bool fresh=prior.emplace(g.least,shape).second;
    assert(fresh);
    ++unique_count; reduced+=c.size;
    raw_size=std::max(raw_size,c.size);
    int d2=0;
    if (w*w+h*h>=threshold) {
        Point a,b;
        d2=diameter2(g.points,a,b);
        if (d2>raw_d2) {
            raw_d2=d2;
            far1=a; far2=b;
            seed={c.x,c.y};
        }
    }
    if (d2>=threshold || c.size>cap) {
        Set v(c.size);
        std::iota(v.begin(),v.end(),0);
        Filter(g).check(v,d2>=threshold,0);
    }
}

void report(int last) {
    std::printf("%d,%d,%lld,%d,%lld,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d\n",
        last,count,total,unique_count,reduced,raw_size,raw_d2,seed.first,seed.second,
        far1.first,far1.second,far2.first,far2.second,need[0],sizes[0],need[1],sizes[1]);
    std::fflush(stdout);
}
} // namespace

int main() {
    Candidate c;
    Reconstruction g;
    Point prev{-1,-1};
    int block=1;
    while (c.read()) {
        assert(prev<Point(c.index,c.y));
        while (c.index>1024*block) report(1024*block++);
        prev={c.index,c.y};
        g.rebuild(c);
        consume(g,c);
    }
    assert(count>0);
    report(prev.first);
}
