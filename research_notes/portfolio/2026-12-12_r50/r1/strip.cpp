// R284KA normalized residual, exact dyadic interval arithmetic.
// This checks the real root location and uniqueness for 81 <= d < 600.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
using namespace std;
#ifdef NDEBUG
#error "Assertions are part of this verifier"
#endif

using I = int64_t;
using Z = __int128_t;
constexpr I scale = I(1) << 43;
I narrow(Z a) {
    assert(numeric_limits<I>::min() <= a && a <= numeric_limits<I>::max());
    return I(a);
}
I down(Z a, I b) {
    assert(b > 0);
    return narrow(a/b - (a%b < 0));
}
I up(Z a, I b) {
    assert(b > 0);
    return narrow(a/b + (a%b > 0));
}
struct Box {
    I lo, hi;
    Box(int v = 0) : lo(narrow(Z(v)*scale)), hi(lo) {}
    Box(I a, I b) : lo(a), hi(b) { assert(a <= b); }
};
Box frac(int n, int d) {
    return {down(Z(n)*scale, d), up(Z(n)*scale, d)};
}
Box operator+(Box x, Box y) {
    return {narrow(Z(x.lo)+y.lo), narrow(Z(x.hi)+y.hi)};
}
Box operator-(Box x, Box y) {
    return {narrow(Z(x.lo)-y.hi), narrow(Z(x.hi)-y.lo)};
}
Box operator*(Box x, Box y) {
    Z a = Z(x.lo)*y.lo, b = Z(x.lo)*y.hi, c = Z(x.hi)*y.lo, d = Z(x.hi)*y.hi;
    return {down(min({a,b,c,d}), scale), up(max({a,b,c,d}), scale)};
}
Box operator/(Box x, Box y) {
    assert(y.lo > 0);
    return x * Box(down(Z(scale)*scale, y.hi), up(Z(scale)*scale, y.lo));
}
struct Jet {
    Box v, t;
    Jet(int a = 0) : v(a), t(0) {}
    Jet(Box a, Box b = 0) : v(a), t(b) {}
};
Jet operator+(Jet a, Jet b) { return {a.v+b.v, a.t+b.t}; }
Jet operator-(Jet a, Jet b) { return {a.v-b.v, a.t-b.t}; }
Jet operator*(Jet a, Jet b) { return {a.v*b.v, a.t*b.v+a.v*b.t}; }
Jet operator/(Jet a, Jet b) {
    Box r = a.v/b.v;
    return {r,(a.t-r*b.t)/b.v};
}

template<class T>
T residual(int d, T s) {
    const Box h = frac(1,d), hh = h*h;
    array<T, 600> U, M;
    U[0] = M[0] = T(1);
    for (int i = 0; i < d; ++i) {
        T x = s*T((d-i)*hh), y = s*T((d+i+3)*hh);
        U[i+1] = U[i]*(T(1)+x)/(T(1)+y);
        M[i+1] = M[i]*(T(2)+x)/(T(2)+y);
    }
    T v(0), j(0), g(0);
    T r = s/(T(1)+s*T(h)), t = r*T(hh);
    for (int k = 0; k <= d; ++k) {
        Box x = frac(k,d), y = frac(d-k,d);
        T weight = U[k]*M[d-k];
        T correction = s*T(y*(2*y+h))/(T(2)+s*T(h*x+hh));
        T vk = T((x+h)*(y+h))*weight;
        T jk = T(x+h)*(T(1)-correction)*weight;
        T G = (T(frac(3,2))*r-T(x*(x+2*h))*r*r)/(T(4)+T(2)*t);
        v = v+vk;
        j = j+jk;
        g = g+G*(T(2)*vk-T(h)*jk);
    }
    v = v*T(h);
    j = j*T(h);
    g = g*T(h);
    T b = v-T(h)*j;
    T a = (v+b)*T(frac(1,4))+T(hh)*g;
    T e = U[d]*T(2+3*h)/(T(4)+s*T(4*h+2*hh))
        *(T(2)+s*T(h+2*hh))/(T(8)+s*T(4*h+2*hh));
    T w = s*T(3+h);
    T P1 = T(24)*w+T(3*h)*w*w, P = T(48)+T(h)*P1;
    T T1 = T(32*(1+h))*s, R = T(96)+T(h)*T1;
    return T(-24)*a*j-T(96*h)*a*g+P1*a*b-T1*a*a+T(h)*P*e*b
        -R*(T(2*h)*a*s*(v+b)+T(hh*h)*s*s*(v+b)*(v+b));
}

int checks[3], splits, deepest;
void cover(int d, I a, I b, int goal, int depth = 0) {
    deepest = max(deepest, depth);
    Box s(a, b);
    if (goal == 0) {
        if (residual(d, Jet(s,1)).t.lo > 0) { ++checks[1]; return; }
    } else {
        auto f = residual(d, s);
        if (goal < 0 ? f.hi < 0 : f.lo > 0) { ++checks[goal+1]; return; }
    }
    ++splits;
    I mid = (a+b)/2;
    assert(a < mid && mid < b);
    cover(d, a, mid, goal, depth+1);
    cover(d, mid, b, goal, depth+1);
}
int main() {
    for (int d = 81; d < 600; ++d) {
        cover(d, 0, 3*scale/4, -1);
        cover(d, 3*scale/4, 5*scale/4, 0);
        cover(d, 5*scale/4, 4*scale, 1);
    }
    assert(checks[0]+checks[1]+checks[2] == 3*(600-81)+splits);
    cout << "{\"d_range\":[81,599],\"negative\":" << checks[0]
         << ",\"positive_derivative\":" << checks[1]
         << ",\"positive\":" << checks[2] << ",\"splits\":" << splits
         << ",\"max_depth\":" << deepest << "}\n";
}
