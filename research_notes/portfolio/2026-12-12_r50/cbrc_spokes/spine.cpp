// A certificate specifies only the two sets of values that meet the origin.
// Derive intervals for other sites, project the midpoint and independently
// check EVERY original quadruple. Requires C++17 and assertions.
#ifdef NDEBUG
#error Assertions are mandatory
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

struct Interval {
    int low,high;
};

struct Table {
    const int B,K,M;
    std::vector<Interval> h;
    std::vector<int> vals;
    int edits=0;
    Table(int b,int k): B(b),K(k),M(7*B),h((M+1)*(2*M+1),{0,k}),vals(h.size()) {
        for (int x=0;x<=M;++x) h[at(x,0)] = x?Interval{K,K}:Interval{-K,-K};
    }
    int at(int x,int y) const {
        assert(std::abs(x)<=M && std::abs(y)<=M);
        return (M+y)*(M+1)+std::abs(x);
    }
    Interval& F(int r,int v) {return h[at(2*r-v,r-v)];}
    int left(int r) const {return 2*r-std::min(B,r+B);}
    int right(int r) const {return 2*r-std::max(-B,r-B);}
    void read() {
        for (int side:{0,1}) for (int sign:{-1,1}) {
            std::string s;
            std::cin>>s;
            assert(int(s.size())==(2+side)*B);
            int m=0;
            for (char c:s) {
                ++m;
                int t=sign*m,v=c-'0';
                assert(0<=v && v<=K);
                (side?F(0,t):F(t,0))=Interval{v,v};
            }
        }
        assert(h[at(2,1)].high==0 && h[at(-1,-1)].high==0);
    }
    void meet(Interval& q,int low,int high) {
        if (low>q.low) { q.low=low; ++edits; }
        if (high<q.high) { q.high=high; ++edits; }
        assert(q.low<=q.high);
    }
    void propagate() {
        do {
            edits=0;
            for (int r=-2*B;r<=2*B;++r) for (int s=r+1;s<=2*B;++s) {
                for (int i:{r,s}) {
                    int j=r+s-i,lo=-4*K,hi=4*K;
                    for (int v=left(i);v<=right(i);++v) {
                        Interval a=F(s,v),b=F(r,v);
                        lo=std::max(lo,a.low-b.high-K);
                        hi=std::min(hi,a.high-b.low+K);
                    }
                    for (int v=left(j);v<=right(j);++v) {
                        auto& a=F(s,v);
                        auto& b=F(r,v);
                        meet(a,b.low+lo,b.high+hi);
                        meet(b,a.low-hi,a.high-lo);
                    }
                }
            }
            std::cout<<"edits "<<edits<<'\n';
        } while (edits);
        for (std::size_t i=0;i<h.size();++i)
            vals[i]=K+std::clamp(K/2,h[i].low,h[i].high);
    }
    int Q(int x,int y) const {return vals[(M+y)*(M+1)+std::abs(x)];}
    void verify() const {
        std::vector<std::uint64_t> values(2*K+1),hist(2*K+1);
        for (int x=0;x<=M;++x) for (int y=-M;y<=M;++y) {
            int z=Q(x,y);
            assert(z==Q(-x,y));
            if (y==0) assert(z==(x?2*K:0));
            else assert(K<=z && z<=2*K);
            ++values[z];
        }
        assert(Q(2,1)==K && Q(-1,-1)==K);
        for (int a=-B;a<=B;++a) for (int b=-B;b<=B;++b)
            for (int c=-B;c<=B;++c) for (int d=-B;d<=B;++d) {
                int k=a-2*b-c+2*d;
                int v=Q(a+k,b+k)+Q(c-k,d-k)-Q(a,b)-Q(c,d);
                assert(-K<=v && v<=K);
                ++hist[K+v];
            }
        std::cout<<"table";
        for (auto n:values) std::cout<<' '<<n;
        std::cout<<"\ndefects";
        std::uint64_t count=0;
        for (auto n:hist) {std::cout<<' '<<n; count+=n;}
        auto l=std::uint64_t(2*B+1);
        assert(count==l*l*l*l);
        std::cout<<"\ninputs "<<count<<'\n';
    }
};

int main() {
    int b,k;
    std::cin>>b>>k;
    assert(std::cin && 1<=b && b<=500 && 2<=k && k<=8 && k%2==0);
    Table t(b,k);
    t.read();
    t.propagate();
    t.verify();
}
