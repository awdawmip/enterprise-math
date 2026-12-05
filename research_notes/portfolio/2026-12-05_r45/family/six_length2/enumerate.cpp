#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <vector>

using Table = std::array<int,6>;
using Mask = std::uint64_t;
using Signatures = std::array<std::array<int,64>,19>;
using PairSets = std::vector<Mask>;

int encode(const Table& t) {
    int result=0;
    for (int i=5;i>0;--i) result=19*result+t[i];
    return result;
}

Table decode(int code) {
    Table t{};
    for(int i=1;i<=5;++i){t[i]=code%19;code/=19;}
    return t;
}

struct Pivot { int endpoint=0, positive=0; };

Pivot trace(const Table& t,int position) {
    int state=0, visited=0;
    bool positive=false;
    Pivot result;
    while(true) {
        if(positive) result.positive |= 1<<state;
        int here=1<<(6*position+state);
        if(visited&here) return result;
        visited |= here;
        int action=t[state];
        if(!action) return result;
        position+=(action-1)%3-1;
        state=(action-1)/3;
        if(position<0 || position>1) {
            result.endpoint=1+6*(position>1)+state;
            return result;
        }
        positive=true;
    }
}

Signatures signatures(Table t) {
    Signatures sig{};
    for(int a=0;a<19;++a){
        t[0]=a;
        auto left=trace(t,0),right=trace(t,1);
        for(int f=0;f<64;++f) {
            int ends=13*left.endpoint+right.endpoint;
            sig[a][f]=4*ends+2*bool(f&left.positive)+bool(f&right.positive);
        }
    }
    return sig;
}

// Each set is the collection of acceptance probes separating one action pair.
// The depth-limited search is exact because the smallest set must be hit.
bool transversal(PairSets pairs, int budget, std::vector<int>& cert) {
    if(pairs.empty()) return true;
    if(!budget) return false;
    Mask best=pairs.front();
    for(Mask m:pairs) if(__builtin_popcountll(m)<__builtin_popcountll(best)) best=m;
    Mask tried=0;
    for(Mask choices=best;choices;choices&=choices-1){
        int f=__builtin_ctzll(choices);
        Mask bit=Mask(1)<<f;
        // A column already chosen on this branch's siblings may dominate this one.
        Mask dominators=tried;
        PairSets remaining;
        for(Mask p:pairs){
            if(!(p&bit))remaining.push_back(p);
            else dominators&=p;
        }
        tried|=bit;
        if(dominators)continue;
        cert.push_back(f);
        if(transversal(remaining,budget-1,cert))return true;
        cert.pop_back();
    }
    return false;
}

struct Result { char kind; std::vector<int> cert; };
Result classify(const Signatures& sig) {
    PairSets pairs;
    Mask sep[19][19]{};
    for(int a=0;a<19;++a)for(int b=0;b<a;++b){
        Mask allowed=0;
        for(int f=0;f<64;++f)if(sig[a][f]!=sig[b][f])allowed |= Mask(1)<<f;
        sep[a][b]=allowed;
        if(allowed)pairs.push_back(allowed);
    }
    std::sort(pairs.begin(),pairs.end());
    pairs.erase(std::unique(pairs.begin(),pairs.end()),pairs.end());
    for(int omit=0;omit<6;++omit){
        Mask panel=0;std::vector<int> cert;
        for(int i=0;i<6;++i)if(i!=omit){int f=1<<i;panel |= Mask(1)<<f;cert.push_back(f);}
        if(std::all_of(pairs.begin(),pairs.end(),[&](Mask p){return bool(p&panel);}))return {'P',cert};
    }
    std::vector<int> panel;
    if(transversal(pairs,5,panel)) return {'P',panel};

    std::vector<int> anchors;
    for(int first=0;first<64;++first){
        int failed=-1;
        for(int anchor=0;anchor<19 && failed<0;++anchor){
            Mask allowed=~Mask(0);
            for(int a=0;a<19;++a)if(sig[a][first]==sig[anchor][first])
                for(int b=0;b<a;++b)if(sig[b][first]==sig[anchor][first] && sep[a][b])
                    allowed &= sep[a][b];
            if(!allowed)failed=anchor;
        }
        if(failed<0)return {'W',{first}};
        anchors.push_back(failed);
    }
    return {'T',anchors};
}

int main() {
    std::array<int,6> perm={0,1,2,3,4,5};
    std::vector<std::array<int,6>> permutations;
    do {permutations.push_back(perm);}while(std::next_permutation(perm.begin()+1,perm.end()));
    int total=1;for(int i=0;i<5;++i)total*=19;
    std::vector<char> used(total,0);
    int counts[256]{},labelled[256]{};
    for(int code=0;code<total;++code){
        if(used[code])continue;
        Table t=decode(code);
        std::set<int> orbit;
        for(auto p:permutations)for(int sign:{-1,1}){
            Table other{};
            for(int q=1;q<6;++q)if(t[q]){
                int v=(t[q]-1)/3,d=(t[q]-1)%3-1;
                other[p[q]]=3*p[v]+2+sign*d;
            }
            orbit.insert(encode(other));
        }
        assert(*orbit.begin()==code);
        for(int x:orbit){assert(!used[x]);used[x]=1;}
        Result result=classify(signatures(t));
        int key=result.kind;
        ++counts[key];labelled[key]+=orbit.size();
        std::cout<<code<<' '<<orbit.size()<<' '<<result.kind;
        for(int v:result.cert)std::cout<<' '<<v;
        std::cout<<'\n';
    }
    assert(std::all_of(used.begin(),used.end(),[](char b){return b;}));
    for(char k:{'P','T','W'})std::cerr<<k<<" orbits "<<counts[int(k)]<<" labelled "<<labelled[int(k)]<<'\n';
}
