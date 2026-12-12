// Two full lines of one color constrain the additive complexity of its other groups.
#include "phase_graph.hpp"
using namespace r3;
struct Test {
    Bits a[p],b[p],c[p];
    int seen=0,both=0;
    bool other(int need,Bits left) {
        if (!need) return true;
        while (count(left)>=need) {
            int j=take(left);
            if (other(need-1,left&b[j])) return true;
        }
        return false;
    }
    void visit(int need,Bits left,Bits right) {
        if (!need) {++seen; both+=other(11,right); return;}
        while (count(left)>=need) {
            int i=take(left);
            visit(need-1,left&a[i],right&c[i]);
        }
    }
    void run(Graph& g,int i,int j) {
        for(int k=0;k<p;++k){
            a[k]=full&~shift(g.forbidden[i][i],k);
            b[k]=full&~shift(g.forbidden[j][j],k);
            c[k]=full&~shift(g.forbidden[i][j],k);
        }
        visit(10,a[0],c[0]);
        check(seen==4323 && !both,"t=61 restricted pair");
        std::cout<<i<<' '<<j<<' '<<seen<<' '<<both<<'\n';
    }
};
int main() {
    int lower[n+1], number=0, weak=0, triples=0, low4=42, low5=50;
    std::fill(lower,lower+n+1,10000);
    auto patterns=Generator().build();
    for (int t=0;t<=p;++t) {
        Graph g(patterns,t);
        bool loop[n]{};
        for (auto [i,j,x,y]:patterns)
            if (i==j && (t==p ? y : mod(x+t*y))==0) loop[i]=true;
        for (int i=0;i<n;++i) if (!loop[i])
        for (int j=0;j<n;++j) if (!loop[j])
        for (int d=1;d<=p/2;++d) if (!(g.forbidden[i][j]&bit(d))) {
            ++number;
            int degrees[n], size=0, total=0;
            for (int h=0;h<n;++h) if (h!=i && h!=j) {
                Bits blocked=g.forbidden[i][h]|shift(g.forbidden[j][h],d);
                degrees[size++]=std::max(8,std::min(p-1,count(blocked)));
            }
            std::sort(degrees,degrees+size);
            int first4=0,first5=0;
            for (int k=1;k<=size;++k) {
                total+=degrees[k-1];
                lower[k]=std::min(lower[k],total);
                if (k==4) first4=total;
                if (k==5) first5=total;
            }
            if (first4>=42 && first5>=50) continue;
            ++weak;
            for (int s=0;s<n;++s) if (!loop[s]) {
                Bits possible=full&~(g.forbidden[i][s]|shift(g.forbidden[j][s],d));
                while (possible) {
                    int e=take(possible);
                    ++triples;
                    int vals[n], cnt=0;
                    for (int h=0;h<n;++h) if (h!=i && h!=j && h!=s) {
                        Bits blocked=g.forbidden[i][h]|shift(g.forbidden[j][h],d)
                                     |shift(g.forbidden[s][h],e);
                        vals[cnt++]=std::max(8,std::min(p-1,count(blocked)));
                    }
                    std::sort(vals,vals+cnt);
                    int cost=std::accumulate(vals,vals+4,0);
                    low4=std::min(low4,cost);
                    low5=std::min(low5,cost+vals[4]);
                }
            }
        }
    }
    std::cout<<"weak "<<weak<<" triples "<<triples<<" certified "<<low4<<' '<<low5<<'\n';
    std::cout<<"pairs "<<number<<'\n';
    for (int k=1;k<n;++k) std::cout<<k<<' '<<lower[k]<<'\n';
    Graph special(patterns,61);
    Test().run(special,12,24);
}
