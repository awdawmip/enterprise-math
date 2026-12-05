// Exact deterministic robustness of a transversal under every choice of deleted markers.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

using Point = std::array<int,3>;

struct Tile {
    int m, side;
    std::vector<Point> points;
    std::vector<unsigned char> occupied;

    explicit Tile(int modulus) : m(modulus), side(2*m), occupied(side*side*side,0) {
        const std::string four="0571073125054001037043065231414226327663476723504661553465211662";
        std::uint32_t state=44;
        for(int x=0;x<m;++x) for(int y=0;y<m;++y) for(int z=0;z<m;++z) {
            state ^= state<<13; state ^= state>>17; state ^= state<<5;
            const int mask = m==4 ? four[points.size()]-'0' : (state >> 29);
            Point t={x+m*(mask&1),y+m*((mask>>1)&1),z+m*((mask>>2)&1)};
            points.push_back(t);
            occupied[index(t)]=1;
        }
    }
    int index(const Point& t) const {return (t[0]*side+t[1])*side+t[2];}
    bool has(Point t) const {
        for(int x:t) if(x<0 || x>=side) return false;
        return occupied[index(t)]!=0;
    }
};

Point shift(Point a,Point b,int sign) {
    for(int j=0;j<3;++j) a[j]+=sign*b[j];
    return a;
}

void analyze(int m) {
    Tile tile(m);
    int directions=0, min_edges=std::numeric_limits<int>::max(), min_cut=min_edges;
    Point min_direction{};
    std::vector<Point> cut_witness;
    for(int a=-m;a<=m;++a) for(int b=-m;b<=m;++b) for(int c=-m;c<=m;++c) {
        Point v={a,b,c};
        if(v < Point{0,0,0} || (a%m==0 && b%m==0 && c%m==0)) continue;
        ++directions;
        int edges=0;
        std::vector<Point> cover;
        for(Point t:tile.points) {
            if(tile.has(shift(t,v,-1)) || !tile.has(shift(t,v,1))) continue;
            int length=1;
            while(tile.has(shift(t,v,1))) {
                t=shift(t,v,1);
                if(length%2==1) cover.push_back(t);
                ++length;
            }
            edges+=length-1;
        }
        min_edges=std::min(min_edges,edges);
        if(static_cast<int>(cover.size())<min_cut) {
            min_cut=static_cast<int>(cover.size());
            min_direction=v;
            cut_witness=cover;
        }
    }
    // Independently check that deleting the witness really destroys this difference.
    for(Point t:cut_witness) tile.occupied[tile.index(t)]=0;
    for(Point t:tile.points) if(tile.has(t) && tile.has(shift(t,min_direction,1))) throw "cut failed";
    for(Point t:cut_witness) tile.occupied[tile.index(t)]=1;
    // Prefix sums on the two in-face coordinates give exact counts for every m by m window.
    Point scores{};
    for(int axis=0;axis<3;++axis) {
        const int n=tile.side,j=(axis+1)%3,k=(axis+2)%3;
        for(int level=0;level<n;++level) {
            std::vector<int> sums((n+1)*(n+1),0);
            auto at=[&](int u,int v)->int& {return sums[u*(n+1)+v];};
            for(int u=0;u<n;++u) for(int v=0;v<n;++v) {
                Point x{};x[axis]=level;x[j]=u;x[k]=v;
                at(u+1,v+1)=at(u,v+1)+at(u+1,v)-at(u,v)+tile.has(x);
            }
            for(int u=m;u<=n;++u) for(int v=m;v<=n;++v)
                scores[axis]=std::max(scores[axis],at(u,v)-at(u-m,v)-at(u,v-m)+at(u-m,v-m));
        }
    }
    std::cout<<"{\"m\":"<<m<<",\"points\":"<<tile.points.size()<<",\"unsigned_directions\":"<<directions
             <<",\"min_edges\":"<<min_edges<<",\"minimum_deletion_cut\":"<<min_cut
             <<",\"cut_direction\":["<<min_direction[0]<<","<<min_direction[1]<<","<<min_direction[2]<<"]"
             <<",\"face_scores\":["<<scores[0]<<","<<scores[1]<<","<<scores[2]<<"]}";
}
int main(){
    std::cout<<"[";analyze(4);std::cout<<",";analyze(16);std::cout<<"]\n";
}
