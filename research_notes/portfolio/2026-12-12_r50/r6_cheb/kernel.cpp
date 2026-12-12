// Appended to the hash-checked PREFIX-1206 moment recurrence by raw.py.
// Use only integer arithmetic. The polynomial normalization is P(0).
Z power(int b, int n) {
    Z v;
    mpz_ui_pow_ui(v.get_mpz_t(), b, n);
    return v;
}

void output(const Z& u, const Z& v, int bits) {
    assert(v > 0);
    Z num = u << bits, a;
    mpz_fdiv_q(a.get_mpz_t(), num.get_mpz_t(), v.get_mpz_t());
    assert(a*v <= num && num < (a+1)*v);
    cout << a << '\n';
}

void kernel(int n, int bits) {
    // P(x)=35^n T_n((37-2x)/35). Use its ODE starting at the leading term.
    vector<Z> p(n+2);
    p[n] = power(4,n)/2;
    if (n%2) p[n] = -p[n];
    for (int i=n-1; i>=0; --i) {
        Z num = 72L*(i+1)*(i+2)*p[i+2] - 37L*(i+1)*(2*i+1)*p[i+1];
        long den = 2L*(n-i)*(n+i);
        assert(mpz_divisible_ui_p(num.get_mpz_t(), den));
        mpz_divexact_ui(p[i].get_mpz_t(), num.get_mpz_t(), den);
    }
    assert(2*p[0] == power(49,n)+power(25,n));
    Z at1=0, at36=0;
    for (int i=n; i>=0; --i) {
        at1 += p[i];
        at36 = at36*36+p[i];
    }
    assert(at1 == power(35,n) && at36 == (n%2?-at1:at1));
    output(at1, p[0], bits);
    // Initial normalized integrals from 0 to 1, indexed by twice the power.
    Z d=1;
    for (int i=1; i<=2*n+5; ++i) mpz_lcm_ui(d.get_mpz_t(),d.get_mpz_t(),i);
    for (int h=0; h<4; ++h) {
        Z sum=0;
        for (int i=0; i<=n; ++i) sum += p[i]*(d/(2*i+h+2));
        output(2*sum,d*p[0],bits);
    }
    // Exact whole-band grouped moments against the same polynomial.
    for (int q=0; q<=2; ++q) {
        vector<Z> f;
        if (!q) f = moments({0},{6},n+3);
        if (q==1) f = moments({0,1},{4,2},n);
        if (q==2) f = moments({0,1,2},{4,1,1},n);
        for (int r=0; r<=(q?0:3); ++r) {
            Z sum=0;
            for (int i=0; i<=n; ++i) {
                Z v=f[i+r];
                if (q) {
                    v*=q;
                    assert(mpz_divisible_ui_p(v.get_mpz_t(),i+q+1));
                    mpz_divexact_ui(v.get_mpz_t(),v.get_mpz_t(),i+q+1);
                }
                sum += v*p[i];
            }
            output(sum,(q?q:1)*p[0],bits);
        }
    }
}

int main() {
    static_assert(sizeof(long)>=8);
    kernel(7, 128);
    kernel(8000, 6500);
}
