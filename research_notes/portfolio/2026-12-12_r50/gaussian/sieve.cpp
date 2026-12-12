// Shift-uniform Gaussian ideal sieve. All bounds are integer bounds.
// Usage: sieve side_length maximum_ideal_norm
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <utility>
#include <vector>

namespace {
using Int = std::int64_t;
struct Gaussian {
    Int a, b;
    Int norm() const { return a*a + b*b; }
    Gaussian operator*(Gaussian z) const { return {a*z.a-b*z.b, a*z.b+b*z.a}; }
};
struct Range { Int low, high; };

std::vector<Gaussian> factors;
int side;
Int visits = 0, sorts = 0;

[[noreturn]] void fail() {
    std::fprintf(stderr,"integer sieve consistency failure\n");
    std::exit(2);
}

bool prime(int x) {
    if (x < 2) return false;
    for (int i=2; i*i<=x; ++i) if (x%i == 0) return false;
    return true;
}

void make_factors(int bound) {
    for (int a=1; a*a<=bound; ++a) {
        if (a%4 == 3 && prime(a)) factors.push_back({a,0});
        for (int b=1; a*a+b*b<=bound; ++b) {
            const int n = a*a+b*b;
            if (n%4 == 1 && prime(n)) factors.push_back({a,b});
        }
    }
    std::sort(factors.begin(),factors.end(),[](Gaussian x,Gaussian y){
        return x.norm() == y.norm() ? x.a < y.a : x.norm() < y.norm();
    });
}

Int inverse(Int x, Int n) {
    Int r=n, s=x, a=0, b=1;
    while (s) {
        Int q=r/s;
        Int t=r-q*s; r=s; s=t;
        Int c=a-q*b; a=b; b=c;
    }
    if (r!=1) fail();
    return (a%n+n)%n;
}

// Maximal number of the listed residues in any half-open cyclic interval.
// The sorted input is duplicated with the second copy shifted by the period.
int most(const std::vector<Int>& z, Int length) {
    const int count=int(z.size()/2);
    int best=0, end=0;
    for (int i=0;i<count;++i) {
        while (end<i+count && z[end]-z[i]<length) ++end;
        best=std::max(best,end-i);
    }
    return best;
}

Range primitive(Int a, Int b, int m) {
    const Int n=a*a+b*b, blocks=m/n;
    const int r=int(m%n);
    const Int base=blocks*(m+r);
    if (r==0) return {base,base};
    const Int step=(a*inverse(b,n))%n;
    if ((step*step+1)%n!=0) fail();
    std::vector<Int> values(2*r);
    Int value=0;
    for(int i=0;i<r;++i) {
        values[i]=value;
        value+=step;
        if (value>=n) value-=n;
    }
    std::sort(values.begin(),values.begin()+r);
    ++sorts;
    for(int i=0;i<r;++i) values[r+i]=values[i]+n;
    return {base+r-most(values,n-r),base+most(values,r)};
}

// Upper and lower counts for the ideal in a translated side-by-side square.
// Signs can be reflected. Either reflection preserves the family of squares.
Range local(Gaussian d) {
    const Int a=std::abs(d.a), b=std::abs(d.b);
    const Int g=std::gcd(a,b);
    const int m=int(side/g);
    const auto small=primitive(a/g,b/g,m);
    if (side%g==0) return small;
    return {small.low,primitive(a/g,b/g,m+1).high};
}

Int estimate(Gaussian d, int k, bool upper) {
    ++visits;
    if(d.norm()>Int(side)*side) {
        if(!upper) return 0;
        // Only unit multiples of d can be differences of two points.
        return std::max(std::abs(d.a),std::abs(d.b))<side ? 2 : 1;
    }
    const Range raw=local(d);
    if(raw.low<0 || raw.high<raw.low || raw.high>Int(side)*side) fail();
    Int result=upper?raw.high:raw.low;
    for(int j=0;j<k;++j) {
        if(!upper && result<=0) return 0;
        Gaussian child=d*factors[j];
        if(upper && child.norm()>Int(side)*side) break;
        result-=estimate(child,j,!upper);
    }
    if(upper && result<0) fail();
    return std::max<Int>(result,0);
}
} // namespace

int main(int argc,char** argv) {
    if(argc!=3) return 1;
    side=std::atoi(argv[1]);
    const int bound=std::atoi(argv[2]);
    if(side<1 || side>20000 || bound<1 || bound>5000) return 1;
    make_factors(bound);
    const Int count=estimate({1,0},int(factors.size()),true);
    std::printf("side=%d bound=%d ideals=%zu survivors=%lld visits=%lld sorts=%lld\n",
                side,bound,factors.size(),(long long)count,(long long)visits,(long long)sorts);
}
