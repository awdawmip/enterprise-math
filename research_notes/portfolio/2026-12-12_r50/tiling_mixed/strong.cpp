// Deterministic greedy construction for the small primes in covers.md.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

bool prime(int p) {
    for (int t=2; t*t<=p; ++t) if (p%t==0) return false;
    return true;
}

vector<int> solve(int p) {
    int N = p*p;
    vector<int> count(N), anchor(N), score(N), points(p);
    vector<unsigned char> unused(N, 1), chosen(N);
    vector<int> result;
    int bad = N;
    auto line = [p](int z, int r) {return r*p+(r*(z/p)+z%p)%p;};
    auto generate = [&](int l) {
        int y=l%p, r=l/p;
        for (int x=0; x<p; ++x) {
            points[x] = x*p+y;
            y -= r;
            if (y<0) y += p;
        }
    };
    while (bad) {
        copy(unused.begin(), unused.end(), score.begin());
        for (int l=0; l<N; ++l) {
            if (count[l]==0 || count[l]>=3) continue;
            generate(l);
            int sum=0;
            for (int i:points) sum += unused[i];
            if (!sum) continue;
            int a=anchor[l];
            for (int x=0; x<p; ++x) {
                int z=points[x];
                int gain=sum-unused[z];
                if (count[l]==1 && x!=a) {
                    // The three exceptional positions are 2a-x, 2x-a and (x+a)/2.
                    int u=2*a-x;
                    if (u<0) u+=p;
                    if (u>=p) u-=p;
                    int v=2*x-a;
                    if (v<0) v+=p;
                    if (v>=p) v-=p;
                    int w=(x+a)%p;
                    if (w%2) w+=p;
                    gain -= unused[points[u]]+unused[points[v]]+unused[points[w/2]];
                }
                score[z]+=gain;
            }
        }
        int best=-1;
        for (int z=0; z<N; ++z)
            if (!chosen[z] && (best<0 || score[z]>score[best])) best=z;
        assert(best>=0 && score[best]>0);
        result.push_back(best);
        chosen[best]=1;
        int before=bad;
        auto mark=[&](int z){bad-=unused[z];unused[z]=0;};
        mark(best);
        for (int r=0; r<p; ++r) {
            int l=line(best,r);
            ++count[l];
            if (count[l]==1) anchor[l]=best/p;
            if (count[l]==2 || count[l]==3) {
                generate(l);
                int a=anchor[l], x=best/p;
                for (int i=0; i<p; ++i) {
                    if (count[l]==2 && ((i-2*a+x)%p==0 || (i-2*x+a)%p==0 || (2*i-x-a)%p==0)) continue;
                    mark(points[i]);
                }
            }
        }
        assert(before-bad==score[best]);
    }
    return result;
}

int main() {
    cout << "{\n";
    bool initial=true;
    for (int p=211; p<367; ++p) if(prime(p)) {
        auto R=solve(p);
        cerr << p << " " << R.size() << " <= " << p/4 << "\n";
        assert(int(R.size())<=p/4);
        if (!initial) cout << ",\n";
        initial=false;
        cout << "  \"" << p << "\": [";
        for (size_t i=0; i<R.size(); ++i) {
            if(i) cout << ",";
            cout << "[" << R[i]/p << "," << R[i]%p << "]";
        }
        cout << "]" << flush;
    }
    cout << "\n}\n";
}
