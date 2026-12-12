// Exact falling-factorial congruences and full side budgets.
#ifdef NDEBUG
#error "Assertions required"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using U=std::uint64_t;
using Dig=std::array<int,6>;
using Mult=std::array<std::uint16_t,17>;
using List=std::vector<int>;
constexpr int C=2331,L=30240;
int vp(int x,int p) {
    int v=0;
    assert(x>0);
    while(x%p==0) {x/=p; ++v;}
    return v;
}
int ipow(int p,int v) {
    int n=1;
    while(v-->0) n*=p;
    return n;
}
int cost(const List& ds) {
    int c=0;
    for(int d:ds) c+=d-1;
    return c;
}
struct Pair {
    List a,b;
    void normalize(bool first) {
        std::sort(a.begin(),a.end());
        std::sort(b.begin(),b.end());
        if(first && b<a) std::swap(a,b);
    }
    bool operator<(const Pair& rhs) const {
        return a==rhs.a ? b<rhs.b : a<rhs.a;
    }
};
using Rows=std::vector<Pair>;
struct State {
    Dig z;
    Mult n;
    bool operator<(const State& rhs) const { return z<rhs.z; }
};
using Table=std::vector<State>;
struct Layer {
    int q,p,t,h;
    Dig mod{};
    std::array<Dig,C+2> values{};
    List atoms,tail;
    U raw=0,profiles=0;
    explicit Layer(const List& D,int divisor) : q(divisor),p(q%2==0?2:3),
            t(vp(L,p)-vp(q,p)+1),h(ipow(p,t)) {
        assert(t>=1 && q==ipow(p,vp(q,p)));
        int jfac=1;
        for(int j=1;j<=6;++j) {
            jfac*=j;
            mod[j-1]=ipow(p,t*j+vp(jfac,p));
            assert(0<mod[j-1] && mod[j-1]<=4782969);
        }
        for(int d=2;d<=C+1;++d) if(L%d==0) {
            int x=L/d;
            for(int j=1;j<=6;++j) {
                int m=mod[j-1],z=1;
                for(int i=0;i<j;++i) {
                    int k=i;
#ifdef ALTERNATE
                    k=j-1-i;
#endif
                    z=std::int64_t(z)*(x-k*h)%m;
                }
                values[d][j-1]=z<0 ? z+m : z;
            }
#ifdef ALTERNATE
            std::reverse(values[d].begin(),values[d].end());
#endif
        }
#ifdef ALTERNATE
        std::reverse(mod.begin(),mod.end());
#endif
        for(int d:D) {
            assert(L%d==0);
            if(d%q==0) atoms.push_back(d);
            else {
                assert(values[d]==Dig{});
                tail.push_back(d);
            }
        }
        assert(!atoms.empty() && atoms.size()<=17);
#ifdef ALTERNATE
        std::reverse(atoms.begin(),atoms.end());
#endif
    }
    Dig add(const Dig& a,int d) const {
        Dig out{};
        for(int j=0;j<6;++j) {
            int r=a[j]+values[d][j];
            out[j]=r>=mod[j] ? r-mod[j] : r;
        }
        return out;
    }
    Dig sig(const List& a) const {
        Dig z{};
        for(int d:a) z=add(z,d);
        return z;
    }
    void visit(int first,int spent,int cap,State& s,Table& all,
               std::array<U,C+1>& hist) const {
        ++hist[spent];
        all.push_back(s);
        Dig old=s.z;
        for(int i=first;i<int(atoms.size());++i) {
            int d=atoms[i];
            if(spent+d-1>cap) {
#ifdef ALTERNATE
                continue;
#else
                break;
#endif
            }
            ++s.n[i];
            s.z=add(old,d);
            visit(i,spent+d-1,cap,s,all,hist);
            --s.n[i];
        }
        s.z=old;
    }
    Table build(const List& fixed) {
        int cap=C-cost(fixed);
        assert(0<=cap && cap<=C);
        std::array<U,C+1> hist{},dp{};
        dp[0]=1;
        for(int d:atoms)
            for(int c=d-1;c<=cap;++c) dp[c]+=dp[c+1-d];
        U total=std::accumulate(dp.begin(),dp.end(),U(0));
        assert(total<6000000);
        Table all;
        all.reserve(total);
        State s{sig(fixed),{}};
        visit(0,0,cap,s,all,hist);
        assert(hist==dp && all.size()==total);
        profiles+=total;
        std::sort(all.begin(),all.end());
        return all;
    }
    void append(List& a,const Mult& n) const {
        for(int i=0;i<int(atoms.size());++i) a.insert(a.end(),n[i],atoms[i]);
    }
    void join(const Pair& fixed,bool first,Rows& out) {
        const Table left=build(fixed.a), other=first?Table():build(fixed.b);
        const Table& right=first?left:other;
        std::size_t i=0,j=0;
        while(i<left.size() && j<right.size()) {
            if(left[i]<right[j]) {++i; continue;}
            if(right[j]<left[i]) {++j; continue;}
            std::size_t u=i+1,v=j+1;
            while(u<left.size() && left[u].z==left[i].z) ++u;
            while(v<right.size() && right[v].z==right[j].z) ++v;
            for(auto x=i;x<u;++x) for(auto y=(first?x+1:j);y<v;++y) {
                ++raw;
                const auto& a=left[x].n;
                const auto& b=right[y].n;
                bool good=true;
                for(std::size_t k=0;k<atoms.size();++k)
                    if(a[k] && b[k]) {good=false; break;}
                if(!good) continue;
                Pair row=fixed;
                append(row.a,a);
                append(row.b,b);
                row.normalize(first);
                assert(cost(row.a)<=C && cost(row.b)<=C && sig(row.a)==sig(row.b));
                out.push_back(std::move(row));
            }
            i=u;
            j=v;
        }
    }
};
void report(const Rows& rows) {
    for(const auto& row:rows) {
        std::cout<<"pair";
        for(int d:row.a) std::cout<<" "<<d;
        std::cout<<" 0";
        for(int d:row.b) std::cout<<" "<<d;
        std::cout<<"\n";
    }
}
void branch(int scale,const List& divisors) {
    List D;
    for(int d=2;d<=C+1;++d) if(scale%d==0) D.push_back(d);
    Rows rows(1);
    bool first=true;
    for(int q:divisors) {
        Layer layer(D,q);
        Rows next;
        for(const auto& row:rows) layer.join(row,first,next);
        std::sort(next.begin(),next.end());
        for(std::size_t i=1;i<next.size();++i) assert(next[i-1]<next[i]);
        std::cout<<"layer "<<scale<<" "<<q<<" "<<layer.atoms.size()<<" "
                 <<rows.size()<<" "<<layer.profiles<<" "<<layer.raw<<" "<<next.size()<<"\n";
        report(next);
        D=std::move(layer.tail);
        rows=std::move(next);
        first=false;
    }
    assert(rows.empty());
}
int main() {
    branch(30240,{27,32,16,9});
    branch(10080,{32,16,9,8});
}
