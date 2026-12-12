// Exact quarter-valued witness on the ray-constrained box, and a separate
// direct verifier for this or any explicitly supplied table.
#ifdef NDEBUG
#error "Assertions required"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
struct Grid {
    int B,m;
    std::vector<unsigned char> table;
    explicit Grid(int bound):B(bound),m(7*B),table((m+1)*(2*m+1),3) {
        for(int x=0;x<=m;++x) Q(x,0)=x?4:0;
        Q(2,1)=Q(-1,-1)=2;
    }
    unsigned char& Q(int x,int y) {
        return table[(y+m)*(m+1)+std::abs(x)];
    }
    unsigned char& F(int r,int v) {
        return Q(2*r-v,r-v);
    }
    int lower(int r) const {return 2*r-std::min(B,r+B);}
    int upper(int r) const {return 2*r-std::max(-B,r-B);}
    void grow() {
        for(int t=-m/2;t<=m/2;++t) if(t) Q(2*t,t)=2;
        int moves;
        do {
            moves=0;
            for(int r=-2*B;r<=2*B;++r) for(int s=r+1;s<=2*B;++s)
                for(int a:{r,s}) {
                    int b=r+s-a;
                    bool up=false,down=false;
                    for(int v=lower(a);v<=upper(a);++v) {
                        int d=F(s,v)-F(r,v);
                        assert(-2<=d && d<=2);
                        up|=(d==2);
                        down|=(d==-2);
                    }
                    if(!up && !down) continue;
                    for(int w=lower(b);w<=upper(b);++w) {
                        auto& x=F(r,w);
                        auto& y=F(s,w);
                        if((up && x>y) || (down && x<y)) {
                            if(x==3) x=y;
                            else {assert(y==3); y=x;}
                            ++moves;
                        }
                    }
                }
            std::cout<<"changes "<<moves<<"\n";
        } while(moves);
    }
    void read(const std::string& path) {
        std::ifstream input(path,std::ios::binary);
        input.read(reinterpret_cast<char*>(table.data()),table.size());
        assert(input && input.peek()==EOF);
    }
    void check(bool ray) {
        for(int x=-m;x<=m;++x) for(int y=-m;y<=m;++y) {
            assert(Q(x,y)==Q(-x,y));
            if(y==0) assert(Q(x,y)==(x?4:0));
            else {
                assert(Q(x,y)>=2 && Q(x,y)<=4);
                if(ray && std::abs(x)==2*std::abs(y)) assert(Q(x,y)==2);
            }
        }
        assert(Q(2,1)==2 && Q(-1,-1)==2);
        std::array<std::uint64_t,5> histogram{};
        for(int a=-B;a<=B;++a) for(int b=-B;b<=B;++b)
            for(int c=-B;c<=B;++c) for(int d=-B;d<=B;++d) {
                int k=a-2*b-c+2*d;
                int v=Q(a+k,b+k)+Q(c-k,d-k)-Q(a,b)-Q(c,d);
                assert(-2<=v && v<=2);
                ++histogram[v+2];
            }
        std::cout<<"histogram";
        for(auto h:histogram) std::cout<<" "<<h;
        std::cout<<"\n";
    }
};
int main(int argc,char**argv) {
    if(argc==1) {
        Grid g(87);
        g.grow();
        g.check(true);
    } else {
        assert(argc==3);
        int B=std::stoi(argv[1]);
        assert(1<=B && B<=500);
        Grid g(B);
        g.read(argv[2]);
        g.check(false);
    }
}
