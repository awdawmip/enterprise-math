/* Construct exactly the last two n=19 degree sectors from simple cubic
 * graphs of orders 18 and 20. Used only as a representative generator.
 * Link to nautyW1.a with WORDSIZE=32 and MAXN=WORDSIZE. */
#include "nauty.h"
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint32_t Row;
typedef Row Adjacency[20];
static int parent[400];
static int ep[30][2], edge_count;
static long long subdivided, deleted, unpaired;

static void ensure(int ok, const char *message) {
    if (!ok) {
        fprintf(stderr, "%s\n", message);
        exit(1);
    }
}

static int pairid(int i, int j) {
    return i < j ? 20*i+j : 20*j+i;
}

static int root(int i) {
    while (i != parent[i]) i = parent[i];
    return i;
}

static void automorphism(int count, int *p, int *orbits, int numorbits, int stab, int n) {
    (void)count; (void)orbits; (void)numorbits; (void)stab; (void)n;
    for (int e = 0; e < edge_count; ++e) {
        int i = ep[e][0], j = ep[e][1];
        int a = root(pairid(i, j)), b = root(pairid(p[i], p[j]));
        if (a < b) parent[b] = a;
        if (b < a) parent[a] = b;
    }
}

static int connected(const Row *a, int n) {
    Row seen = 1, pending = 1;
    while (pending) {
        int i = __builtin_ctz(pending);
        pending &= pending-1;
        pending |= a[i] & ~seen;
        seen |= a[i];
    }
    return seen == (1u << n)-1;
}

static void write_graph(const Row *a) {
    char s[31];
    memset(s, 63, sizeof(s));
    s[0] = 63+19;
    for (int j = 1; j < 19; ++j) {
        for (Row row = a[j] & ((1u << j)-1); row; row &= row-1) {
            int i = __builtin_ctz(row);
            int pos = j*(j-1)/2+i;
            s[1+pos/6] += 32 >> (pos%6);
        }
    }
    s[30] = '\n';
    ensure(fwrite(s, 1, sizeof(s), stdout) == sizeof(s), "output write");
}

static void drop(const Row *a, int x, Row *b) {
    Row before = (1u << x)-1;
    for (int i = 0; i < 20; ++i)
        if (i != x)
            b[i-(i>x)] = (a[i] & before) | ((a[i] >> 1) & ~before);
}

static void expand(const char *line, int n) {
    graph g[20];
    static DEFAULTOPTIONS_GRAPH(options);
    statsblk stats;
    int lab[20], ptn[20], orbits[20];
    Adjacency a = {0}, b;
    EMPTYGRAPH(g, 1, n);
    int k = 0;
    edge_count = 0;
    for (int j = 1; j < n; ++j) {
        for (int i = 0; i < j; ++i, ++k) {
            int digit = line[1+k/6] - 63;
            ensure(0 <= digit && digit < 64, "graph6 digit");
            if (digit & (32 >> (k%6))) {
                ensure(edge_count < 30, "input edges");
                ep[edge_count][0] = i;
                ep[edge_count++][1] = j;
                parent[pairid(i,j)] = pairid(i,j);
                ADDONEEDGE(g, i, j, 1);
                a[i] |= 1u << j;
                a[j] |= 1u << i;
            }
        }
    }
    ensure(!(k%6) || !((line[1+k/6]-63) & ((1 << (6-k%6))-1)), "graph6 padding");
    for (int i = 0; i < n; ++i)
        ensure(__builtin_popcount(a[i]) == 3, "input degree");
    ensure(connected(a, n), "input connectivity");
    options.userautomproc = automorphism;
    densenauty(g, lab, ptn, orbits, &options, &stats, 1, n, NULL);
    ensure(stats.errstatus == 0, "nauty error");

    // Order 20, vertex orbit. These account for r=16.
    if (n == 20) {
        for (int i = 0; i < n; ++i) {
            if (orbits[i] != i) continue;
            drop(a, i, b);
            if (connected(b, 19)) {
                write_graph(b);
                ++deleted;
            }
        }
    }
    for (int e = 0; e < edge_count; ++e) {
        int x = ep[e][0], y = ep[e][1];
        if (root(pairid(x,y)) != pairid(x,y)) continue;
        if (n == 18) {
            // The unique degree-two vertex is off all triangles.
            memcpy(b, a, sizeof(b));
            b[x] ^= (1u << y) | (1u << 18);
            b[y] ^= (1u << x) | (1u << 18);
            b[18] = (1u << x) | (1u << y);
            write_graph(b);
            ++subdivided;
        } else {
            // The unique degree-two vertex lies in a triangle. Undo its
            // expansion to two adjacent twins with common neighbors u,v.
            Row common = a[x] & a[y];
            if (__builtin_popcount(common) != 2) continue;
            int u = __builtin_ctz(common), v = __builtin_ctz(common & (common-1));
            ensure(!(a[u] >> v & 1), "isolated K4");
            drop(a, x, b);
            u -= u > x;
            v -= v > x;
            b[u] |= 1u << v;
            b[v] |= 1u << u;
            write_graph(b);
            ++unpaired;
        }
    }
}

static void read_graphs(const char *file, int n) {
    FILE *fp = fopen(file, "rb");
    ensure(fp != NULL, "input file");
    char line[80];
    int width = 2+(n*(n-1)/2+5)/6;
    while (fgets(line, sizeof(line), fp)) {
        ensure(line[0] == 63+n && strlen(line) == (size_t)width && line[width-1] == '\n',
               "graph6 order or width");
        expand(line, n);
    }
    ensure(feof(fp), "input read");
    fclose(fp);
}

int main(int argc, char **argv) {
    ensure(argc == 3, "usage: lift19 cubic18.g6 cubic20.g6");
    nauty_check(WORDSIZE, 1, 20, NAUTYVERSIONID);
    read_graphs(argv[1], 18);
    read_graphs(argv[2], 20);
    ensure(fflush(stdout) == 0, "output flush");
    fprintf(stderr, "r=16 %lld, r=18 %lld + %lld\n", deleted, subdivided, unpaired);
    return 0;
}
