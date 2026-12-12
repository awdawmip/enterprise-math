// Exact worst-case decision depth by exhaustive binary splits. C++17.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using U = std::uint64_t;
using Set = std::array<U,3>;

int weight(const Set& a) {
    return __builtin_popcountll(a[0])+__builtin_popcountll(a[1])+__builtin_popcountll(a[2]);
}
Set meet(const Set& a, const Set& b) {
    return {a[0]&b[0],a[1]&b[1],a[2]&b[2]};
}
Set diff(const Set& a, const Set& b) {
    return {a[0]^b[0],a[1]^b[1],a[2]^b[2]}; // b is a subset
}
void include(Set& a,int i) { a[i/64] |= U(1)<<(i%64); }

struct Hash {
    std::size_t operator()(const Set& s) const {
        U k = s[0]+0x9e3779b97f4a7c15ULL*s[1]+0x94d049bb133111ebULL*s[2];
        k = (k^(k>>30))*0xbf58476d1ce4e5b9ULL;
        k = (k^(k>>27))*0x94d049bb133111ebULL;
        return k^(k>>31);
    }
};
struct Cut {
    Set child;
    int priority;
    bool flip;
    bool operator<(const Cut& a) const {
        return priority==a.priority ? child<a.child : priority<a.priority;
    }
};
struct Game {
    int n, colours;
    std::string label;
    Set all{};
    U lookup[24][256]{};
    std::vector<Set> probes;
    std::array<std::unordered_map<Set,bool,Hash>,10> memo;
    std::array<std::vector<Cut>,10> work;

    int count(Set a) const {
        U ans=0;
        for(int j=0;j<3;++j){
            U v=a[j];
            while(v){
                int i=__builtin_ctzll(v)/8;
                ans|=lookup[8*j+i][(v>>(8*i))&255];
                v&=~(U(255)<<(8*i));
            }
        }
        return __builtin_popcountll(ans);
    }

    void read(std::istream& in) {
        if(!(in>>label>>n>>colours)||n<1||n>192||colours<1||colours>64)
            throw std::runtime_error("header");
        for (int i=0;i<n;++i){
            include(all,i);
            int c;
            if(!(in>>c)||c<0||c>=colours)throw std::runtime_error("class");
            for(int k=0;k<256;++k)if((k>>(i%8))&1)lookup[i/8][k]|=U(1)<<c;
            for (int j=0;j<18;++j){
                int src;
                if(!(in>>src)||src<0||src>6)throw std::runtime_error("source");
                for(int bit=1;bit<64;++bit)
                    if(((2*bit)>>src)&1)include(table[j][bit],i);
            }
        }
        if(count(all)!=colours)throw std::runtime_error("missing class");
    }
    Set table[18][64]{};

    bool win(const Set& a,int d) {
        const int c=count(a);
        if(c==1)return true;
        if(c>(1<<d))return false;
        if(auto it=memo[d].find(a);it!=memo[d].end())return it->second;
        auto& w=work[d];
        w.clear();
        for(auto q:probes){
            Set x=meet(a,q);
            if(x==a||x==Set{})continue;
            Set y=diff(a,x);
            if(y<x)std::swap(x,y);
            int u=count(x),v=count(y);
            if(std::max(u,v)>(1<<(d-1)))continue;
            const bool flip=u<v||(u==v&&weight(x)<weight(y));
            w.push_back({x,(std::max(u,v)*129+u+v)*193+weight(flip?y:x),flip});
        }
        std::sort(w.begin(),w.end());
        Set last{};
        for(const auto& e:w){
            if(last==e.child)continue;
            Set u=last=e.child,v=diff(a,u);
            if(e.flip)std::swap(u,v);
            if(win(u,d-1)&&win(v,d-1)){
                memo[d].emplace(a,true);
                return true;
            }
        }
        memo[d].emplace(a,false);
        return false;
    }

    bool known(const Set& a,int d) const {
        if(count(a)==1)return true;
        auto it=memo[d].find(a);
        return it!=memo[d].end()&&it->second;
    }

    void witness(std::ostream& out,const Set& a,int d,int powers) const {
        if(count(a)==1){
            for(int j=0;j<3;++j)if(a[j]){
                int i=64*j+__builtin_ctzll(a[j]);
                U colour=lookup[i/8][1<<(i%8)];
                out<<' '<<-1-__builtin_ctzll(colour);
                return;
            }
        }
        if(d<1)throw std::runtime_error("depth");
        for(int j=0;j<3*powers;++j)for(int i=1;i<64;++i){
            Set yes=meet(a,table[j][i]);
            if(yes==a||yes==Set{})continue;
            Set no=diff(a,yes);
            if(known(no,d-1)&&known(yes,d-1)){
                out<<' '<<64*j+i;
                witness(out,no,d-1,powers);
                witness(out,yes,d-1,powers);
                return;
            }
        }
        throw std::runtime_error("no witness");
    }

    void run(int powers,std::ostream& out){
        for(auto& m:memo)m.clear();
        probes.clear();
        for(int j=0;j<3*powers;++j)for(int i=1;i<64;++i){
            Set q=table[j][i];
            if(q!=all&&q!=Set{})probes.push_back(std::min(q,diff(all,q)));
        }
        std::sort(probes.begin(),probes.end());
        probes.erase(std::unique(probes.begin(),probes.end()),probes.end());
        for(int d=0;d<=9;++d)if(win(all,d)){
            out<<label<<' '<<powers<<' '<<d;
            witness(out,all,d,powers);
            out<<std::endl;
            if(!out)throw std::runtime_error("write");
            std::cout<<label<<','<<n<<','<<colours<<','<<powers<<','<<probes.size()<<','<<d<<std::endl;
            return;
        }
        throw std::runtime_error("raw bound");
    }
};

int main(int argc,char** argv){
    if(argc!=2)return 2;
    std::ofstream certificates(argv[1]);
    if(!certificates)return 2;
    std::cout<<"slice,maps,classes,powers,splits,minimum"<<std::endl;
    for(int i=0;i<6;++i){
        Game g;
        g.read(std::cin);
        g.run(1,certificates);
        g.run(6,certificates);
    }
    std::string extra;
    if(std::cin>>extra)throw std::runtime_error("extra input");
}
