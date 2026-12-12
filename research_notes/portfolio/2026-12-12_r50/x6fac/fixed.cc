// Fixed finite arithmetic for the cases.py table, C++20 and GMP 6.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <map>
#include <numeric>
#include <vector>
#include <gmpxx.h>
using namespace std;
using U = uint32_t;
using L = uint64_t;
using V = vector<U>;
struct Case { U b, i, n; array<U,16> cell; };
#include "inputs.h"
static L tick() {
    timespec ts;
    if (clock_gettime(CLOCK_PROCESS_CPUTIME_ID,&ts)) abort();
    return L(ts.tv_sec)*1000000000 + ts.tv_nsec;
}
static U plusm(U x, U y, U n) { return x+y >= n ? x+y-n : x+y; }
static U minusm(U x, U y, U n) { return x >= y ? x-y : x+n-y; }

static V layer(U n, U r, U s) {
    // Each of the three monic seeds has support 0,1 and (if s>1) s.
    // Consecutive 96-bit digits of a GMP square contain the linear convolution.
    assert(n < (1u<<30) && r > s && r <= 7680);
    V a(r), buf(6*r);
    a[0]=a[1]=a[s]=1;
    mpz_class g;
    const U hi = ((~L(0))%n+1)%n;
    for (int j=int(bit_width(n))-2; j>=0; --j) {
        fill(buf.begin(),buf.begin()+3*r,0);
        for (U i=0;i<r;++i) buf[3*i]=a[i];
        mpz_import(g.get_mpz_t(), 3*r, -1, sizeof(U), 0, 0, buf.data());
        g*=g;
        fill(buf.begin(),buf.end(),0);
        mpz_export(buf.data(),nullptr,-1,sizeof(U),0,0,g.get_mpz_t());
        for (U i=0;i<r;++i) {
            U off=3*i;
            L lo=L(buf[off]) + (L(buf[off+1])<<32);
            L other=L(buf[off+3*r]) + (L(buf[off+3*r+1])<<32);
            L top=buf[off+2]+buf[off+3*r+2]+(lo+other<lo);
            a[i]=((lo+other)%n+top*hi)%n;
        }
        if ((n>>j)&1) {
            for (U i=0;i<r;++i) {
                U x=plusm(a[i],a[(i+r-1)%r],n);
                buf[i]=s==1 ? x : plusm(x,a[(i+r-s)%r],n);
            }
            copy_n(buf.begin(),r,a.begin());
        }
    }
    return a;
}

static V fold(const V& a,U r,U n) {
    assert(a.size()%r==0);
    V b(a.begin(),a.begin()+r);
    for (U j=r;j<a.size();j+=r)
        for (U i=0;i<r;++i) b[i]=plusm(b[i],a[j+i],n);
    return b;
}

static V cyclo(V a,U n) {
    const U d=a.size();
    // Phi_d(x) = Phi_rad(d)(x^(d/rad(d))). Signed monomial indices
    // are stored one-based. Coefficient of the leading term is one.
    U t=gcd(d,30u), h=d/t;
    U e=0;
    vector<int> c;
    switch(t) {
        case 1: e=1;c={-1};break;
        case 2: e=1;c={1};break;
        case 3: e=2;c={1,2};break;
        case 5: e=4;c={1,2,3,4};break;
        case 6: e=2;c={1,-2};break;
        case 10: e=4;c={1,-2,3,-4};break;
        case 15: e=8;c={1,-2,4,-5,6,-8};break;
        case 30: e=8;c={1,2,-4,-5,-6,8};break;
        default: abort();
    }
    e*=h;
    for (U j=d;j>e;) {
        U x=a[--j];
        for (int z:c) {
            U& y=a[j-e+(abs(z)-1)*h];
            y=z>0 ? minusm(y,x,n) : plusm(y,x,n);
        }
    }
    a.resize(e);
    return a;
}

struct Observation {
    U fine=0, proper=0, phi=0;
    L hash=0;
    auto operator<=>(const Observation&) const = default;
};
struct Timer {
    L begin=0, fine=0, div=0, all=0, first=0;
    U gcds=0, witness=0;
};
static bool proper(U z,U n) {return z>1 && z<n;}
static U scan(const V& v,U n,Timer* t=nullptr) {
    U hits=0;
    for (U x:v) {
        U g=gcd(x,n);
        if (t) ++t->gcds;
        if (proper(g,n)) {
            ++hits;
            if (t && !t->witness) {
                t->first=tick()-t->begin;
                t->witness=g;
            }
        }
    }
    return hits;
}
static L digest(const V& a) {
    L z=0;
    for (U x:a) z=z*1000003+x+1;
    return z;
}
static Observation fresh(U n,U r,U s,Timer& t) {
    t.begin=tick();
    V a=layer(n,r,s);
    Observation o;
    o.fine=scan(a,n,&t);
    t.fine=tick()-t.begin;
    vector<V> divs;
    for (U d=1;d<r;++d) if (r%d==0) {
        divs.push_back(fold(a,d,n));
        o.proper+=scan(divs.back(),n,&t);
    }
    t.div=tick()-t.begin;
    for (auto& b:divs) o.phi+=scan(cyclo(b,n),n,&t);
    o.phi+=scan(cyclo(a,n),n,&t);
    t.all=tick()-t.begin;
    o.hash=digest(a);
    assert((!t.witness)==!(o.fine+o.proper+o.phi));
    assert(!t.witness || (proper(t.witness,n) && n%t.witness==0));
    return o;
}

struct Base {
    U factor=0, multiplications=0, gcds=0, roots=0, steps=0;
    L ns=0;
};
static U root(U n) {
    U a=U(sqrt(double(n)));
    while (L(a)*a>n) --a;
    while (L(a+1)*(a+1)<=n) ++a;
    return a;
}
static Base fermat(U n) {
    L start=tick();
    Base b;
    U a=root(n)+1;
    b.roots=1;
    for (;a<=32768;++a) {
        U delta=a*a-n;
        U r=root(delta);
        ++b.roots;
        b.multiplications+=2; // a*a and r*r outside the root primitive
        ++b.steps;
        if (r*r==delta) {
            b.factor=a-r;
            break;
        }
    }
    b.ns=tick()-start;
    return b;
}
static Base brent(U n) {
    L start=tick();
    Base b;
    for (U c=1;c<=16 && !b.factor;++c) {
        U left=16384, y=2;
        auto step=[&](U x) {
            --left;
            ++b.steps;
            ++b.multiplications;
            return U((L(x)*x+c)%n);
        };
        bool again=false;
        for (U r=1;left>=r && !again && !b.factor;r*=2) {
            U x=y;
            for (U j=0;j<r;++j) y=step(y);
            for (U i=0;i<r && left && !b.factor;i+=32) {
                U w=min({32u,r-i,left}), product=1;
                array<U,32> dif{};
                for (U j=0;j<w;++j) {
                    y=step(y);
                    dif[j]=max(x,y)-min(x,y);
                    product=L(product)*dif[j]%n;
                    ++b.multiplications;
                }
                U g=gcd(product,n);
                ++b.gcds;
                if (proper(g,n)) b.factor=g;
                if (g==n) {
                    for (U j=0;j<w;++j) {
                        ++b.gcds;
                        g=gcd(dif[j],n);
                        if (proper(g,n)) { b.factor=g; break; }
                    }
                    again=true;
                    break;
                }
            }
        }
    }
    b.ns=tick()-start;
    return b;
}
static void printbase(const Base& b,U n) {
    assert(!b.factor || (proper(b.factor,n) && n%b.factor==0));
    printf(" %u %u %u %u %u %lu",b.factor,b.multiplications,b.gcds,b.roots,b.steps,b.ns);
}
static void run(const Case& c) {
    U n=c.n, b=15*c.b/512;
    const U r0=4*b;
    const array<U,9> widths{b,2*b,r0,8*b,16*b,120,180,240,256};
    array<Timer,4> times;
    array<Observation,4> check;
    Base rho,fer;
    for (U k=0;k<5;++k) {
        U which=(k+c.i)%5;
        if (which==0) rho=brent(n);
        else if (which==4) fer=fermat(n);
        else check[which]=fresh(n,r0,which,times[which]);
    }
    printf("%u %u %u",c.b,c.i,n);
    printbase(rho,n);
    printbase(fer,n);
    for (U s=1;s<=3;++s) {
        auto t=times[s];
        printf(" %lu %lu %lu %lu %u %u",t.fine,t.div,t.all,t.first,t.gcds,t.witness);
        map<U,V> coeff;
        map<U,U> fcount,ccount;
        for (U root:{16*b,180u,256u}) {
            if (coeff.count(root)) continue;
            V a=layer(n,root,s);
            for (U d=1;d<=root;++d) if (root%d==0) {
                V v=fold(a,d,n);
                if (coeff.count(d)) {
                    assert(v==coeff.at(d));
                    continue;
                }
                fcount[d]=scan(v,n);
                ccount[d]=scan(cyclo(v,n),n);
                coeff[d]=move(v);
            }
        }
        for (U r:widths) {
            Observation o{fcount.at(r),0,0,digest(coeff.at(r))};
            for (auto [d,num]:fcount) if (r%d==0) {
                if (d<r) o.proper+=num;
                o.phi+=ccount.at(d);
            }
            if (r==r0) assert(o==check[s]);
            printf(" %u %u %u %016lx",o.fine,o.proper,o.phi,o.hash);
        }
        for (U perm=0;perm<=1;++perm) {
            U k=0;
            for (U j=0;j<16;++j) {
                k+=proper(gcd(coeff.at(256)[perm ? c.cell[j] : j],n),n);
                if (j==7 || j==15) printf(" %u",k);
            }
        }
    }
    putchar('\n');
}
int main() {
    for (const auto& c:inputs) {
        run(c);
        if (c.i%64==63) fflush(stdout);
    }
}
