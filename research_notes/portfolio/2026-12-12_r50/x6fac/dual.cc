// Independent replay after measurement. Known small factors are validation data.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using V=vector<int>;
struct Input { int b,i,p,q; array<int,16> cells; };
#include "dual.h"
static int mod(int64_t k,int p) { int t=k%p; return t<0 ? t+p : t; }
struct Field {
    int p;
    V inv,fact,ifac;
    explicit Field(int ell):p(ell),inv(p),fact(p,1),ifac(p,1) {
        inv[1]=1;
        for(int k=2;k<p;++k) {
            inv[k]=p-(p/k)*inv[p%k]%p;
            fact[k]=fact[k-1]*k%p;
            ifac[k]=ifac[k-1]*inv[k]%p;
        }
    }
    V expansion(int s,int e) const {
        // F=f^e, e<p. Use f F'=e f' F; at k=p or 2p sum multinomials.
        assert(0<=e && e<p && 1<=s && s<=3);
        V a(s*e+1);
        a[0]=1;
        for(int k=1;k<=s*e;++k) {
            if(k%p) {
                int64_t v=int64_t(e+1-k)*a[k-1];
                if(s>1 && k>=s) v+=int64_t(s*(e+1)-k)*a[k-s];
                a[k]=mod(v*inv[k%p],p);
            } else {
                assert(s>1);
                int64_t v=0;
                for(int j=0;j<=k/s;++j) {
                    int i=k-s*j;
                    if(i+j<=e)
                        v+=fact[e]*ifac[i]%p*ifac[j]%p*ifac[e-i-j]%p;
                }
                a[k]=v%p;
            }
        }
        assert(a.back()==1);
        return a;
    }
};
static V frobenius(const V& a,int ell,int other,int r,int s) {
    // f(X^ell)^(other mod ell) times the optional f(X^(ell^2)).
    assert(other<2*ell && gcd(ell,r)==1);
    V x(r);
    for(size_t k=0;k<a.size();++k) {
        int& z=x[k*ell%r];
        z+=a[k];
        if(z>=ell) z-=ell;
    }
    V y=x;
    if(other>=ell) {
        const int t=ell*ell%r;
        for(int i=0;i<r;++i) {
            y[(i+t)%r]+=x[i];
            if(s>1) y[(i+s*t)%r]+=x[i];
        }
    }
    for(int& z:y) z%=ell;
    return y;
}
static V div_exact(V a,const V& b) {
    // Monic, over Z. No tables of cyclotomic coefficients.
    assert(b.back()==1 && a.size()>=b.size());
    V q(a.size()-b.size()+1);
    for(int i=int(q.size())-1;i>=0;--i) {
        q[i]=a[i+b.size()-1];
        if(q[i]) for(size_t j=0;j<b.size();++j) a[i+j]-=q[i]*b[j];
    }
    for(int x:a) assert(!x);
    return q;
}
struct Component {
    int d,e;
    V phi;
    vector<pair<int,int>> w;
    Component(int d_,const map<int,Component>& old):d(d_) {
        V bin(d+1);
        bin[d]=1;
        bin[0]=-1;
        phi=bin;
        for(const auto& [j,c]:old) if(d%j==0) phi=div_exact(phi,c.phi);
        e=int(phi.size())-1;
        auto b=div_exact(bin,phi);
        for(int j=1;j<int(b.size());++j) if(b[j]) w.emplace_back(j,b[j]);
        assert(abs(b[0])==1);
        for(auto& [j,k]:w) k*=b[0]; // normalize constant to 1
    }
    V project(const V& x,int ell) const {
        // W=(X^d-1)/Phi_d, normalized at 0.
        // W*(x mod Phi_d)=(W*x mod X^d-1) in degree < d.
        V a(e);
        for(int k=0;k<e;++k) {
            int64_t z=x[k];
            for(auto [j,v]:w) z+=v*(x[(k+d-j)%d]-(j<=k ? a[k-j] : 0));
            a[k]=mod(z,ell);
        }
        return a;
    }
};
static int hits(const V& x,const V& y) {
    int n=0;
    for(size_t j=0;j<x.size();++j) n+=(x[j]==0)!=(y[j]==0);
    return n;
}
int main() {
    map<int,Component> phi;
    for(int d=1;d<=7680;++d) if(7680%d==0 || 180%d==0 || 256%d==0)
        phi.emplace(d,Component(d,phi));
    for(const auto& t:inputs) {
        int b=15*t.b/512,p=t.p,q=t.q;
        const Field fp(p),fq(q);
        const array<int,9> widths{b,2*b,4*b,8*b,16*b,120,180,240,256};
        printf("%d %d %d",t.b,t.i,p*q);
        for(int s=1;s<=3;++s) {
            const auto f=fp.expansion(s,q%p),g=fq.expansion(s,p);
            map<int,int> fine,cy;
            map<int,uint64_t> hashes;
            array<int,4> hot{};
            for(auto& [r,c]:phi) if(16*b%r==0 || 180%r==0 || 256%r==0) {
                auto u=frobenius(f,p,q,r,s);
                auto v=frobenius(g,q,p,r,s);
                fine[r]=hits(u,v);
                cy[r]=hits(c.project(u,p),c.project(v,q));
                if(find(widths.begin(),widths.end(),r)!=widths.end()) {
                    uint64_t h=0;
                    for(int i=0;i<r;++i) {
                        int x=u[i]+p*mod(int64_t(v[i]-u[i])*fq.inv[p],q);
                        h=h*1000003+x+1;
                    }
                    hashes[r]=h;
                }
                if(r==256) for(int k=0;k<4;++k)
                    for(int i=0;i<(k%2 ? 16 : 8);++i) {
                        int j=k<2 ? i : t.cells[i];
                        hot[k]+=(u[j]==0)!=(v[j]==0);
                    }
            }
            for(int r:widths) {
                int prop=0,all=0;
                for(auto [j,n]:cy) if(r%j==0) {
                    all+=n;
                    if(j<r) prop+=fine.at(j);
                }
                printf(" %d %d %d %016lx",fine.at(r),prop,all,hashes.at(r));
            }
            for(int n:hot) printf(" %d",n);
        }
        putchar('\n');
    }
}
