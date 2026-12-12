// Independent plane reconstruction of a selected folded line component.
// Compile without -DNDEBUG. No folded geometry in the flood fill.
#pragma once
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error "Certification requires runtime checks"
#endif

namespace plane {
constexpr int period = 3556995;
constexpr int middle = period / 2;
constexpr int grid = 16384;
constexpr int stride = 2048;
constexpr int origin = stride / 2;
constexpr int start = origin * stride + origin;
using Point = std::pair<int,int>;
using Points = std::vector<Point>;

inline int fold(int t) {
    t %= period;
    return std::min(std::abs(t), period - std::abs(t));
}

inline int column(int i) {
    if (i < 2) return i * middle;
    int m = 1;
    while (2*m < i) m *= 2;
    return int(1LL * period * (2*i-2*m-1) / (4*m));
}

struct Candidate {
    int index, x, y, size, width, height;

    bool read() {
        int n = std::scanf("%d,%d,%d,%d,%d,%d",
                           &index, &x, &y, &size, &width, &height);
        if (n == EOF) { assert(std::feof(stdin)); return false; }
        assert(n == 6 && 0 <= index && index <= grid && x == column(index));
        assert(0 <= y && y <= middle && 0 < size && size <= 2*(1<<20));
        assert(0 <= width && width < origin-1 && 0 <= height && height < origin-1);
        assert(size > 4813 || width*width + height*height >= 200000);
        return true;
    }
};

inline bool open(int u, int v) {
    long long z = 1LL*u*u + 1LL*v*v;
    return z%5 && z%13 && z%17 && z%29 && z%37 && z%3;
}

struct Reconstruction {
    std::vector<int> lines, id, todo, touched;
    Points points;
    Point least;

    Reconstruction(): lines(middle+1, grid+1), id(stride*stride, 0) {
        for (int k=0; k<=grid; ++k) {
            assert(lines[column(k)] == grid+1);
            lines[column(k)]=k;
        }
    }

    void rebuild(const Candidate& c) {
        for (int t:touched) id[t]=0;
        touched.clear();
        todo.clear();
        points.clear();
        least = {grid+1, period};
        assert(open(c.x, c.y));
        todo.push_back(start);
        touched.push_back(start);
        id[start] = 1;
        int lo=c.x, hi=c.x, bottom=c.y, top=c.y;
        for (int j=0; j<int(todo.size()); ++j) {
            int t = todo[j], a = t%stride, b = t/stride;
            assert(0<a && a<stride-1 && 0<b && b<stride-1);
            int u = c.x + a - origin, v = c.y + b - origin;
            int x=fold(u), y=fold(v);
            least=std::min({least, Point(lines[x],y), Point(lines[y],x)});
            lo=std::min(lo,u); hi=std::max(hi,u);
            bottom=std::min(bottom,v); top=std::max(top,v);
            points.emplace_back(u,v);
            for (int dy=-1; dy<=1; ++dy) for (int dx=-1; dx<=1; ++dx) {
                int z=t+dy*stride+dx;
                if (id[z]) continue;
                touched.push_back(z);
                if (open(u+dx,v+dy)) {
                    todo.push_back(z);
                    id[z]=int(todo.size());
                } else id[z]=-1;
            }
        }
        assert(int(points.size())==c.size && hi-lo==c.width && top-bottom==c.height);
        assert(least<=Point(c.index,c.y));
    }
};

inline long long cross(Point a, Point b, Point c) {
    return 1LL*(b.first-a.first)*(c.second-a.second)
         - 1LL*(c.first-a.first)*(b.second-a.second);
}

inline int distance2(Point a, Point b) {
    int dx=b.first-a.first, dy=b.second-a.second;
    return dx*dx+dy*dy;
}

inline int diameter2(Points v, Point& left, Point& right) {
    assert(!v.empty());
    std::sort(v.begin(),v.end());
    Points h;
    for (int pass=0;pass<2;++pass) {
        int k=int(h.size());
        for (Point p:v) {
            while (int(h.size())>=k+2 && cross(h[h.size()-2],h.back(),p)<=0)
                h.pop_back();
            h.push_back(p);
        }
        std::reverse(v.begin(),v.end());
    }
    int best=-1;
    for (Point p:h) for (Point q:h) if (distance2(p,q)>best) {
        left=p; right=q; best=distance2(p,q);
    }
    return best;
}
} // namespace plane
