# T6 binary layer 5: separate-budget exact join in nested quotient

Driver EM-DVR-DEBB5E, 2026-11-29, shared informed context, Driver-authored continuation. Preserve earlier contributors. Exact source predecessor bd3cf3da52933fc0724a77ce0dd27797dce86859:research_notes/driver/2026-11-29_t6_binary_layer5_nested_quotient_signed_cost.md (blob fe1ad58183244142fb7a7807ff8d596192eec47b), its assumptions, H,K,J, guard, and complete 2572 disjoint top pairs. Reuse its 475 combined-budget survivors.

For each residue s in H Z^6/J Z^6, let M(s) be the minimum mass of a nonnegative layer-4 roster with that residue. Compute M by positive-only Dijkstra with all guard-admissible layer-4 atoms, truncated at 2331. Positive edges have exact costs; every actual roster gives a path and every finite path gives a roster. For a top pair with residual budgets a,b and required layer-4 difference t, a repair in this relaxed quotient with separate budgets exists iff some s has M(s)<=a and M(s-t)<=b. Opposite layer-4 common atoms may be permitted in this relaxation; all true repairs are covered. Enumerate the cheaper-budget side in nondecreasing M order; stop only after its budget is exceeded. The other side is determined in the quotient. For a<=b take y=s-t, otherwise y=s+t. This is an exact test of the *relaxed quotient* with separate budgets, not exact original-moment feasibility; layers 1..3 remain unconstrained except by their lattice.

Executed local C++17 results: predecessor signed graph reproduced (386378 rosters, 153672 pairs, 2572 disjoint, 134 signed edges, 2097152 reachable, 475 combined-budget survivors, min relaxed max bound 1355). Positive-only graph reaches 2083821 residues at mass <=2331. Actual separate-budget join scans 4465432 states across 475 pairs; 241 pairs survive; minimum exact relaxed maximum-side mass among feasible joins =1463. No additional denominator exclusion yet. At most 241 of original 2572 disjoint pairs can satisfy exact moments; no requirement that they be a subset of the prior 1284 without intersecting. Remaining mathematical obligation: enumerate actual affordable layer-4 rosters in matched residue fibers, enforce next-layer constraints and test lower layers, without replaying already rejected top pairs. No clean independent decisive review or task completion.

## Reproducer extension to the exact previous source code

In predecessor code, replace the block beginning with `int surv=0,minmax=C+1;for(auto[a,b,t]:pairs)` and ending immediately before the original `cout<<"rosters "` with the following:
```cpp
int surv=0,minmax=C+1;vector<Pair> remain;
for(auto[a,b,t]:pairs){if(D[t]<=a+b){surv++;remain.push_back({a,b,t});minmax=min(minmax,(2*C-a-b+D[t]+1)/2);}}
```
Retain the original cout, then insert the following before the closing main brace:
```cpp
map<int,int> pos;
for(int m=1;16*m-1<=C;m+=2)if(guard(16*m)){
  int s=key(red(solve(vec(m,4)),K),K);
  if(!pos.count(s)||pos[s]>16*m-1)pos[s]=16*m-1;
}
E.clear();for(auto[s,c]:pos)E.push_back({unpack(s),c});
D.assign(Q,C+1);bucket.assign(C+1,{});D[0]=0;bucket[0].push_back(0);
vector<int> order;
for(int c=0;c<=C;c++)for(int s:bucket[c]){
  if(D[s]!=c)continue;order.push_back(s);A x=unpack(s);
  for(auto&[e,d]:E){if(c+d>C)continue;
    int y=key(red(add(x,e),K),K);
    if(c+d<D[y]){D[y]=c+d;bucket[c+d].push_back(y);}
  }
}
int n=0;long long scans=0;int best=C+1;
for(auto[a,b,t]:remain){
  A tar=unpack(t);bool ok=false;
  for(int s:order){
    if(D[s]>min(a,b))break;
    int y=key(red(a<=b?sub(unpack(s),tar):add(unpack(s),tar),K),K);scans++;
    if(D[y]<=max(a,b)){
      ok=true;int m=max(C-min(a,b)+D[s],C-max(a,b)+D[y]);best=min(best,m);
    }
  }n+=ok;
}
cout<<"positive reachable "<<order.size()<<" two budget survivors "<<n<<" scanned "<<scans<<" min exact relaxed max "<<best<<"\n";
```
All arithmetic integral, no floating point. No formal checker claim.
