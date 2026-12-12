// Pure reverse-unit-propagation checker. Proof production needs no trust.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;

static void require(bool b) {
    if (!b) throw runtime_error("invalid clause or invalid proof");
}
static int32_t number() {
    int32_t x = 0;
    require(fread(&x, sizeof(x), 1, stdin) == 1);
    return x;
}

class Checker {
    int n;
    vector<vector<int>> clauses;
    vector<vector<int>> watch;
    vector<int> trail;
    vector<signed char> value;
    size_t cursor = 0;

    int val(int x) const { return x > 0 ? value[x] : -value[-x]; }
    bool force(int x) {
        if (val(x)) return val(x) > 0;
        trail.push_back(x);
        value[abs(x)] = x > 0 ? 1 : -1;
        return true;
    }
    bool propagate() {
        while (cursor < trail.size()) {
            int x = -trail[cursor++];
            auto &w = watch[x+n];
            for (size_t j = 0; j < w.size();) {
                int id = w[j];
                auto &c = clauses[id];
                if (c[1] == x) swap(c[0], c[1]);
                require(c[0] == x);
                if (val(c[1]) > 0) {
                    ++j;
                    continue;
                }
                size_t i = 2;
                while (i < c.size() && val(c[i]) < 0) ++i;
                if (i < c.size()) {
                    swap(c[0], c[i]);
                    watch[c[0]+n].push_back(id);
                    w[j] = w.back();
                    w.pop_back();
                } else {
                    if (!force(c[1])) return false;
                    ++j;
                }
            }
        }
        return true;
    }

public:
    bool contradiction = false;
    explicit Checker(int size):n(size),watch(2*n+1),value(n+1) {}
    vector<int> read() const {
        vector<int> c;
        for (int x = number(); x; x = number()) {
            require(-n <= x && x <= n);
            c.push_back(x);
        }
        return c;
    }
    void insert(vector<int> c) {
        if (contradiction) return;
        sort(c.begin(), c.end());
        c.erase(unique(c.begin(), c.end()), c.end());
        for (int x: c) if (val(x) > 0) return;
        c.erase(remove_if(c.begin(), c.end(), [&](int x){return val(x)<0;}), c.end());
        if (c.empty()) {
            contradiction = true;
        } else if (c.size() == 1) {
            contradiction = !force(c[0]) || !propagate();
        } else {
            int id = clauses.size();
            watch[c[0]+n].push_back(id);
            watch[c[1]+n].push_back(id);
            clauses.push_back(move(c));
        }
    }
    void prove(vector<int> c) {
        if (contradiction) return;
        require(cursor == trail.size());
        size_t mark = cursor;
        bool ok = false;
        for (int x: c) if (!force(-x)) {
            ok = true;
            break;
        }
        require(ok || !propagate());
        while (trail.size() > mark) {
            value[abs(trail.back())] = 0;
            trail.pop_back();
        }
        cursor = mark;
        insert(move(c));
    }
};

int main() {
    try {
        int n = number(), m = number(), k = number();
        require(0 < n && n <= 10000000 && 0 <= m && 0 <= k);
        Checker checker(n);
        for (int i=0; i<m; ++i) checker.insert(checker.read());
        for (int i=0; i<k; ++i) checker.prove(checker.read());
        require(checker.contradiction && fgetc(stdin)==EOF && !ferror(stdin));
        puts("accepted");
    } catch (const exception &ex) {
        cerr << ex.what() << "\n";
        return 1;
    }
}
