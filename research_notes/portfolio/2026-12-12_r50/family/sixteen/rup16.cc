// Reverse unit propagation. The input uses native signed 32-bit integer records.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <stdexcept>
#include <vector>
using namespace std;

static void require(bool ok) {
    if (!ok) throw runtime_error("invalid clause or invalid proof");
}
static int number() {
    int32_t x;
    require(fread(&x, sizeof(x), 1, stdin) == 1);
    return x;
}

class Checker {
    struct Watch {
        int id;
        int blocker;
    };
    int n;
    vector<signed char> values;
    vector<int> trail, seen;
    size_t head = 0;
    vector<vector<Watch>> watch;
    vector<vector<int>> imply;
    vector<vector<int>> clauses;
    vector<int> last_step;
    int step = 0;

    int value(int x) const {
        return x > 0 ? values[x] : -values[-x];
    }

    bool assign(int x) {
        if (value(x)) return value(x) > 0;
        values[abs(x)] = x > 0 ? 1 : -1;
        trail.push_back(x);
        return true;
    }

    bool propagate() {
        while (head < trail.size()) {
            int x = -trail[head++];
            for (int y : imply[n + x]) {
                if (value(y) <= 0 && !assign(y)) return false;
            }
            auto &list = watch[n + x];
            for (size_t j = 0; j < list.size();) {
                Watch w = list[j];
                // An optional hint can only discard a proved nonbinary clause.
                // Already propagated permanent consequences remain valid.
                if (last_step[w.id] && last_step[w.id] < step) {
                    list[j] = list.back();
                    list.pop_back();
                    continue;
                }
                // This literal belongs to the clause. It need not still be watched.
                if (value(w.blocker) > 0) {
                    ++j;
                    continue;
                }
                auto &c = clauses[w.id];
                if (c[0] == x) swap(c[0], c[1]);
                require(c[1] == x);
                list[j].blocker = c[0];
                if (value(c[0]) > 0) {
                    ++j;
                    continue;
                }
                size_t k = 2;
                while (k < c.size() && value(c[k]) < 0) ++k;
                if (k < c.size()) {
                    swap(c[1], c[k]);
                    watch[n + c[1]].push_back({w.id, c[0]});
                    list[j] = list.back();
                    list.pop_back();
                } else {
                    if (!assign(c[0])) return false;
                    ++j;
                }
            }
        }
        return true;
    }

    void insert(vector<int> c, int stamp, int through) {
        // Remove duplicates and literals already false at the permanent level.
        size_t length = 0;
        for (int x : c) {
            if (value(x) > 0) return;
            if (value(x) < 0 || seen[n + x] == stamp) continue;
            if (seen[n - x] == stamp) return;
            seen[n + x] = stamp;
            c[length++] = x;
        }
        c.resize(length);
        if (length == 0) {
            conflict = true;
        } else if (length == 1) {
            conflict = !assign(c[0]) || !propagate();
        } else if (length == 2) {
            imply[n + c[0]].push_back(c[1]);
            imply[n + c[1]].push_back(c[0]);
        } else {
            int id = static_cast<int>(clauses.size());
            watch[n + c[0]].push_back({id, c[1]});
            watch[n + c[1]].push_back({id, c[0]});
            last_step.push_back(through);
            clauses.push_back(move(c));
        }
    }

    void reverse_unit(const vector<int> &c) {
        size_t mark = trail.size();
        require(head == mark);
        bool clash = false;
        for (int x : c) {
            if (!assign(-x)) {
                clash = true;
                break;
            }
        }
        require(clash || !propagate());
        while (trail.size() > mark) {
            values[abs(trail.back())] = 0;
            trail.pop_back();
        }
        head = mark;
    }

public:
    bool conflict = false;
    explicit Checker(int size)
        : n(size), values(n + 1), seen(2 * n + 1), watch(2 * n + 1), imply(2 * n + 1) {}

    void read(int stamp, int proof_step, int through) {
        vector<int> c;
        for (int x = number(); x; x = number()) {
            require(-n <= x && x <= n);
            c.push_back(x);
        }
        if (conflict) return;
        step = proof_step;
        if (step) reverse_unit(c);
        insert(move(c), stamp, through);
    }
};

int main(int argc, char **argv) {
    try {
        int n = number(), m = number(), p = number();
        require(0 < n && n <= 10000000 && m >= 0 && p >= 0 && m + int64_t(p) < INT32_MAX);
        Checker c(n);
        require(argc == 1 || argc == 2);
        ifstream hints;
        if (argc == 2) {
            hints.open(argv[1]);
            require(bool(hints));
        }
        for (int i = 1; i <= m; ++i) c.read(i, 0, 0);
        for (int i = 1; i <= p; ++i) {
            int through = 0;
            if (argc == 2) {
                require(bool(hints >> through));
                require(!through || (i <= through && through <= p));
            }
            c.read(m + i, i, through);
        }
        if (argc == 2) require((hints >> ws).eof());
        require(c.conflict && fgetc(stdin) == EOF && !ferror(stdin));
        puts("accepted");
    } catch (const exception &) {
        fputs("invalid clause or invalid proof\n", stderr);
        return 1;
    }
}
