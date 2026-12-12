// Adapted from ../t6_shape/modular/enumerate.cpp for normalized, square and
// rectangular kernels, general caps, and signed weights. Search a lattice under two separate one-sided budgets. All exclusions
// use integer inequalities on the supplied basis. Direction guesses need
// no approximation guarantee.
#ifdef NDEBUG
#error "Assertions required"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using I=std::int64_t;
using Wide=__int128_t;
constexpr int M=128;
I C; constexpr I R=1<<14, Q=1<<16, limit=1<<26;
using V=std::array<I,M>;
int n,rank_count;
I Z;
V B[M],g[M],P[M][M],diag{},slack{};
std::vector<int> frozen[M],fresh[M];
V tries{},over{},cut{};
std::vector<V> solutions;

I dot(const V& a,const V& b) {
    return std::inner_product(a.begin(),a.begin()+n,b.begin(),I(0));
}
I loss(const V& q,int i) {
    I v=0;
    for(int j=0;j<i;++j) v+=std::abs(dot(q,B[j]));
    return Z*v;
}
void get(V& row,I bound) {
    for(int j=0;j<n;++j) {
        std::cin>>row[j];
        assert(std::cin && -bound<=row[j] && row[j]<=bound);
    }
}
void setup() {
    std::cin>>n>>rank_count>>Z>>C;
    assert(std::cin && n>=1 && n<=M && rank_count>=1 && rank_count<=n && Z>=1 && Z<=256 && C>=1 && C<=2500);
    for(int i=0;i<rank_count;++i) get(B[i],3000);
    for(int i=0;i<rank_count;++i) {
        get(g[i],limit);
        diag[i]=dot(g[i],B[i]);
        assert(diag[i]>0);
        slack[i]=loss(g[i],i);
        for(int j=0;j<n;++j) get(P[i][j],R);
    }
    for(int k=0;k<n;++k) {
        int t=0;
        while(t<rank_count && B[t][k]==0) ++t;
        assert(t<rank_count);
        fresh[t].push_back(k);
        for(int i=0;i<=t;++i) frozen[i].push_back(k);
        for(int i=0;i<t;++i) assert(g[i][k]==0);
    }
}
I floor_ratio(I a,I b) {
    assert(b>0);
    return a/b-(a%b<0);
}
bool separate(int i,const V& r,V y,I a,I b) {
    for(int k:frozen[i]) y[k]=0;
    V q=y;
    for(int step=0;step<10;++step) {
        int h=0,l=0;
        for(int k=0;k<n;++k) {
            if(q[k]>q[h]) h=k;
            if(q[k]<q[l]) l=k;
        }
        I ap=q[h]>0?a:0, bp=q[l]<0?b:0;
        I upper=ap*q[h]-bp*q[l];
        I gap=R*upper-dot(q,y);
        if(gap<0) {
            for(int k:frozen[i]) assert(q[k]==0);
            // This one strict inequality is the entire separator certificate.
            return dot(q,r)>upper+loss(q,i);
        }
        if(!gap || step==9) break;
        V w;
        for(int k=0;k<n;++k) w[k]=ap*P[i][h][k]-bp*P[i][l][k]-y[k];
        I denom=dot(w,w);
        if(!denom) break;
        Wide alpha=(Wide(8)*gap*Q)/(Wide(5)*denom);
        if(alpha>(I(1)<<30)) break;
        for(int k=0;k<n;++k) {
            I v=q[k]-I(alpha)*w[k]/Q;
            if(v>limit || v<-limit) return false;
            q[k]=v;
        }
        for(int k:frozen[i]) q[k]=0;
    }
    return false;
}
void walk(int i,bool started,const V& r,const V& hint,I a,I b) {
    if(i<0) {
        if(started) {
            I plus=0,minus=0;
            for(int k=0;k<n;++k) {
                plus+=std::max(r[k],I(0));
                minus+=std::max(-r[k],I(0));
            }
            assert(plus==C-a && minus==C-b && plus+minus>0);
            solutions.push_back(r);
        }
        return;
    }
    I v=dot(g[i],r);
    I H=std::max(I(0),*std::max_element(g[i].begin(),g[i].begin()+n));
    I L=std::min(I(0),*std::min_element(g[i].begin(),g[i].begin()+n));
    I low=std::max(started?-Z:I(0),-floor_ratio(v+b*H-a*L+slack[i],diag[i]));
    I high=std::min(Z,floor_ratio(-v+a*H-b*L+slack[i],diag[i]));
    for(I z=low;z<=high;++z) {
        assert(tries[i]<1000000000000LL);
        ++tries[i];
        V s=r;
        for(int k=0;k<n;++k) s[k]+=z*B[i][k];
        I x=a,y=b;
        for(int k:fresh[i]) {
            if(s[k]>0) x-=s[k];
            else y+=s[k];
        }
        if(x<0 || y<0) {++over[i]; continue;}
        Wide coeff=Wide(v+z*diag[i])*Q/diag[i];
        V t{};
        if(-(I(1)<<30)<=coeff && coeff<=(I(1)<<30)) {
            for(int k=0;k<n;++k) {
                I w=hint[k]+I(coeff)*g[i][k]/Q;
                t[k]=std::clamp(w,-limit,limit);
            }
        }
        if(separate(i,s,t,x,y)) {++cut[i];continue;}
        walk(i-1,started||z!=0,s,t,x,y);
    }
}
void put(const V& row,int count) {
    for(int k=0;k<count;++k) std::cout<<(k?" ":"")<<row[k];
    std::cout<<"\n";
}
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    setup();
    walk(rank_count-1,false,{},{},C,C);
    put(tries,rank_count);
    put(over,rank_count);
    put(cut,rank_count);
    for(const auto& row:solutions) put(row,n);
}
