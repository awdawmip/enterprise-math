// Standalone integer verification of the positive-word DAG, using GMP.
// Subdiagonals are stored by their gap m and their column u.
#include <gmpxx.h>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
#include <utility>
using namespace std;
using Z = mpz_class;
using Term = pair<int, Z>;
using Nodes = vector<vector<Term>>;

struct Matrix {
    int d;
    vector<vector<Z>> h;
    explicit Matrix(int d): d(d), h(d) {
        for (int i=0; i<d; ++i) h[i].resize(d-i);
    }

    static Matrix symbol(int d, int a) {
        Matrix M(d);
        for (int u=0; u<d; ++u) {
            M.h[0][u] = 1;
            Z t = a;
            for (int m=1; m+u<d; ++m) {
                M.h[m][u] = t;
                t *= -a*(m+u);
            }
        }
        return M;
    }

    Matrix multiply(const Matrix& B, int lowA, int lowB) const {
        Matrix C(d);
        for (int i=lowA; i<d; ++i)
            for (int j=lowB; j+i<d; ++j)
                for (int u=0; u+i+j<d; ++u)
                    mpz_addmul(C.h[i+j][u].get_mpz_t(), h[i][u+j].get_mpz_t(), B.h[j][u].get_mpz_t());
        return C;
    }

    Matrix repeat(const Z& n) const {
        if (n==1) return *this;
        Matrix Y = symbol(d, 0);
        Matrix P = Y;
        for (int e=1; e<d && n>=e; ++e) {
            // Multiply by the strict part only. Diagonal zero is implicit.
            P = multiply(P, 1, e-1);
            Z t;
            mpz_bin_ui(t.get_mpz_t(), n.get_mpz_t(), e);
            for (int i=e; i<d; ++i)
                for (int u=0; u+i<d; ++u)
                    mpz_addmul(Y.h[i][u].get_mpz_t(), t.get_mpz_t(), P.h[i][u].get_mpz_t());
        }
        return Y;
    }
};

Matrix evaluate(const Nodes& nodes, int d, int a, int left, int right) {
    vector<Matrix> mem;
    mem.reserve(nodes.size());
    mem.push_back(Matrix::symbol(d, a));
    mem.push_back(Matrix::symbol(d, 1));
    for (size_t i=2; i<nodes.size(); ++i) {
        Matrix y = Matrix::symbol(d, 0);
        // Read the textual product from right to left.
        for (auto it=nodes[i].rbegin(); it!=nodes[i].rend(); ++it) {
            auto [prev, e] = *it;
            y = mem[prev].repeat(e).multiply(y, 0, 0);
        }
        mem.push_back(move(y));
    }
    Matrix result(d);
    for (int i=0; i<d; ++i)
        for (int j=0; j+i<d; ++j)
            result.h[i][j] = mem[left].h[i][j] - mem[right].h[i][j];
    return result;
}

int main(int argc, char** argv) {
#ifdef NDEBUG
#error "Assertions are required"
#endif
    int n, left, right;
    string hex;
    if (!(cin >> n >> left >> right >> hex)) return 1;
    assert(n>=2 && 0<=left && left<n && 0<=right && right<n && left!=right);
    const Z length(hex, 16);
    Nodes nodes(n);
    vector<Z> A(n), B(n);
    A[0] = B[1] = 1;
    for (int i=2; i<n; ++i) {
        int k;
        cin >> k;
        assert(cin && k>0);
        for (int l=0; l<k; ++l) {
            int j;
            cin >> j >> hex;
            Z e(hex, 16);
            assert(cin && e>0 && 0<=j && j<i);
            nodes[i].emplace_back(j, e);
            A[i] += e*A[j];
            B[i] += e*B[j];
        }
    }
    assert(!(cin >> hex));
    assert(A[left] == A[right] && B[left] == B[right] && A[left]+B[left] == length);
    if (argc != 1) {
        assert(argc == 3 && string(argv[1]) == "--check-layer");
        int k = stoi(argv[2]);
        assert(1<=k && k<=25);
        for (int a=0; a<=k; ++a) {
            Matrix diff = evaluate(nodes, k+1, a, left, right);
            for (int m=0; m<k; ++m)
                for (const auto& z : diff.h[m]) assert(z==0);
            cout << diff.h[k][0] << "\n";
        }
        return 0;
    }
    vector<Z> lead;
    for (int a=0; a<=11; ++a) {
        Matrix diff = evaluate(nodes, 12, a, left, right);
        for (int m=0; m<=10; ++m)
            for (const auto& z : diff.h[m]) assert(z==0);
        lead.push_back(diff.h[11][0]);
    }
    Z scale = lead[3]/(-6);
    assert(scale!=0);
    for (int a=0; a<=11; ++a) {
        Z z = a*(1-a)*scale;
        for (int i=0; i<8; ++i) z *= a-2;
        assert(lead[a]==z);
    }
    Matrix diff = evaluate(nodes, 24, 2, left, right);
    int retained = 0;
    for (int m=0; m<23; ++m)
        for (int u=0; u+m<23; ++u) {
            assert(diff.h[m][u]==0);
            ++retained;
        }
    Z expected = -512*scale;
    for (int i=0; i<4; ++i) expected *= (4-i)*(24+i);
    assert(diff.h[19][4]==expected && expected!=0);
    cout << "{\n"
         << "  \"nodes\": " << n << ",\n"
         << "  \"length_bits\": " << mpz_sizeinbase(length.get_mpz_t(), 2) << ",\n"
         << "  \"formal_points\": 12,\n"
         << "  \"formal_first_dimension\": 12,\n"
         << "  \"formal_scale\": " << scale << ",\n"
         << "  \"formal_scale_bits\": " << mpz_sizeinbase(scale.get_mpz_t(), 2) << ",\n"
         << "  \"fixed_first_dimension\": 24,\n"
         << "  \"fixed_zero_entries\": " << retained << ",\n"
         << "  \"witness_row\": 23,\n"
         << "  \"witness_column\": 4,\n"
         << "  \"witness\": " << expected << ",\n"
         << "  \"witness_bits\": " << mpz_sizeinbase(expected.get_mpz_t(), 2) << "\n}\n";
}
