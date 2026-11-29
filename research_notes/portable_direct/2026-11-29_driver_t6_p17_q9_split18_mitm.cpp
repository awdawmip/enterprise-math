#include <array>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t; using S=array<int,5>;
constexpr int B=2331, CAP=B-(17*18-1);
S mod{}, sg[138];
int power(int a,int n,int m){U r=1,b=a;while(n){if(n&1)r=r*b%m;b=b*b%m;n>>=1;}return r;}
S add(S a,const S& b){for(int k=0;k<5;++k)a[k]=(a[k]+b[k])%mod[k];return a;}
S sub(S a,const S& b){for(int k=0;k<5;++k)a[k]=(a[k]+mod[k]-b[k])%mod[k];return a;}
U key(const S& s){U n=0;for(int k=4;k>=0;--k)n=n*mod[k]+s[k];return n;}
struct E{U k;int w;};
vector<E> idx; const vector<int> A={1,5,6,8,10,12,14,16}, C={2,3,4,7,9,11,13,15};
S target[34]; U nodesA=0,nodesC=0,queries=0,raw=0,hits=0;
template<class F> void dfs(const vector<int>& a,int i,int w,S s,F& f){if(i==(int)a.size()){f(w,s);return;}int j=a[i],c=17*j-1;for(;w<=CAP;w+=c,s=add(s,sg[j]))dfs(a,i+1,w,s,f);}
int main(){int m=1;for(int k=0;k<5;++k){m*=17;mod[k]=m;for(int a=1;a<=137;++a)if(a%17)sg[a][k]=power(power(a,m-m/17-1,m),k+1,m);}
for(int a=18;a<=33;++a)target[a]=sub(sg[137],sg[a]);
auto f=[&](int w,S s){++nodesA;idx.push_back({key(s),w});};dfs(A,0,0,{},f);
sort(idx.begin(),idx.end(),[](E x,E y){return x.k<y.k||(x.k==y.k&&x.w<y.w);});idx.erase(unique(idx.begin(),idx.end(),[](E x,E y){return x.k==y.k;}),idx.end());
auto g=[&](int w,S s){++nodesC;for(int a=18;a<=33;++a){int left=B-(17*a-1)-w;if(left<0)continue;++queries;U k=key(sub(target[a],s));auto it=lower_bound(idx.begin(),idx.end(),k,[](E x,U y){return x.k<y;});if(it!=idx.end()&&it->k==k){++raw;if(it->w<=left){++hits;cout<<"hit a="<<a<<" cost="<<it->w+w+17*a-1<<" key="<<k<<'\n';}}}};dfs(C,0,0,{},g);
auto count=[&](const vector<int>& a){vector<U>d(CAP+1);d[0]=1;for(int j:a)for(int b=17*j-1;b<=CAP;++b)d[b]+=d[b-(17*j-1)];U n=0;for(U x:d)n+=x;return n;};assert(nodesA==count(A)&&nodesC==count(C));
vector<vector<U>>d(9,vector<U>(B+1));d[0][0]=1;for(int a=1;a<=137;++a)if(a%17){int q=a/17,w=17*a-1;for(int j=q;j<=8;++j)for(int b=w;b<=B;++b)d[j][b]+=d[j-q][b-w];}U n1=0,n8=0;for(U x:d[1])n1+=x;for(U x:d[8])n8+=x;assert(n8==1&&d[8][2328]==1);
cout<<"A="<<nodesA<<" distinctA="<<idx.size()<<" C="<<nodesC<<" queries="<<queries<<" raw="<<raw<<" hits="<<hits<<" dp1="<<n1<<" dp8="<<n8<<'\n';}
