"""Independent literal packet, full brute panels and native decision-tree checks for R43."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,product
import json

from probes import Experiment,Design
from r37_certificate import produce,verify,entry_width


def walk(m,i,q,b):
    seen,found=set(),set()
    while (i,q,b) not in seen:
        seen.add((i,q,b))
        if q in m.accepting:found.add(('A',b))
        a=m.rules.get((m.word[i],q))
        if a is None:break
        q,d=a;i+=d;b=1
        if not 0<=i<len(m.word):
            found.add(('X',int(i>=len(m.word)),q,1));break
    return found


def literal_packet(m):
    N=m.states*len(m.word);h=(N+7)//8;b=entry_width(m.states)
    data=bytearray(2*h)
    for v in range(N):
        ans=walk(m,*divmod(v,m.states),0)
        if any(z[0]=='X' for z in ans):data[v//8]|=1<<(v%8)
        if ans & {('A',0),('A',1)}:data[h+v//8]|=1<<(v%8)
    for side,q in product((0,1),range(m.states)):
        ans=walk(m,side*(len(m.word)-1),q,0)
        e=next((1+z[1]*m.states+z[2] for z in ans if z[0]=='X'),0)
        row=4*e+2*int(('A',0) in ans)+int(('A',1) in ans)
        data.extend(row.to_bytes(b,'little'))
    return bytes(data)


def packets(e,stats):
    rows=[]
    for a in range(len(e.actions)):
        row=[]
        for F in range(1<<e.s):
            m=e.model(a,F);native=produce(m);assert native==literal_packet(m)
            read=verify(m,native)
            assert e.read(native)==e.signature(a,F)
            for side,q,b in product((0,1),range(e.s),(0,1)):
                assert read.outputs(('I',side,q,b))==walk(m,side*(len(e.word)-1),q,b)
            row.append(native);stats['native_packets']+=1;stats['named_entries']+=4*e.s
        rows.append(tuple(row))
    return rows


def audit(e,stats,emit=False):
    rows=packets(e,stats);d=Design(e)
    panel=d.fixed();depth,tree=d.adaptive();representatives=[g[0] for g in e.classes]
    for a,b in combinations(range(len(rows)),2):
        assert (rows[a]==rows[b])==(e.class_of[a]==e.class_of[b])
        for f in range(1<<e.s):assert (rows[a][f]==rows[b][f])==(e.signature(a,f)==e.signature(b,f))
    chosen_sigs={tuple(rows[i][f] for f in panel) for i in representatives}
    assert len(chosen_sigs)==len(e.classes)
    exclusions=[]
    for size in range(len(panel)):
        for p in combinations(range(1<<e.s),size):
            witness=next(((a,b) for a,b in combinations(representatives,2) if all(rows[a][f]==rows[b][f] for f in p)),None)
            assert witness is not None
            if emit:exclusions.append([list(p),list(witness)])
    # A separate recursion groups actual native packet bytes (with no predicted profiles).
    @lru_cache(None)
    def optimal(subset):
        if len(subset)<=1:return 0
        best=len(subset)
        for f in range(1<<e.s):
            groups={}
            for i in subset:groups.setdefault(rows[i][f],[]).append(i)
            if len(groups)>1:best=min(best,1+max(optimal(tuple(g)) for g in groups.values()))
        return best
    assert depth==optimal(tuple(representatives))
    for i,row in enumerate(rows):
        node=tree;used=0
        while 'F' in node:
            f=node['F'];sig=e.read(row[f]);used+=1
            dest=next(k for k in node['branches'] if all(e.signature(g[0],f)==sig for j,g in enumerate(e.classes) if int(k)>>j&1))
            node=node['branches'][dest]
        assert node['class']==e.class_of[i] and used<=depth
    assert len(panel)<=e.s and depth<=len(panel)
    stats['instances']+=1;stats[f'fixed_{len(panel)}_adaptive_{depth}']+=1
    if emit:
        sep=[]
        for i,j in combinations(range(len(e.classes)),2):
            f=next(f for f in panel if rows[representatives[i]][f]!=rows[representatives[j]][f]);sep.append([i,j,f])
        return dict(states=e.s,actions=e.actions,profiles=e.profiles,classes=e.classes,minimum_fixed=panel,
                    smaller_panels_and_colliding_actions=exclusions,class_pairs_and_separating_F=sep,
                    minimum_adaptive=depth,adaptive_tree=tree)


def domain():
    stats=Counter()
    for s in (1,2):
        actions=[None]+list(product(range(s),(-1,0,1)))
        for word in ('aa','aab','aba','baa','abba'):
            for a in sorted(set(word)):
                if word.count(a)!=2:continue
                for q in range(s):
                    keys=[k for k in product('ab',range(s)) if k!=(a,q)]
                    for table in product(actions,repeat=len(keys)):
                        rules={k:v for k,v in zip(keys,table) if v is not None}
                        audit(Experiment(word,s,rules,a,q),stats)
    assert stats['instances']==4140 and stats['native_packets']==115440
    return dict(stats)


def families():
    out=[]
    for s in range(1,10):
        nested=Experiment('aa',s,{('a',j):(j-1,0) for j in range(1,s)},'a',0)
        verify_tree=s<=5
        panel_expected=tuple(1<<j for j in range(s))
        d=Design(nested) if verify_tree else None
        if d is not None:
            assert len(d.fixed())==s and d.adaptive()[0]==s.bit_length()
        special=[nested.actions.index(None)]+[nested.actions.index((j,0)) for j in range(s)]
        for f in range(1<<s):
            k=(f&-f).bit_length()-1 if f else s
            for a,b in combinations(range(s+1),2):
                assert (nested.signature(special[a],f)!=nested.signature(special[b],f))==((a-1>=k)!=(b-1>=k))
        row=dict(s=s,threshold_fixed=s,threshold_adaptive=s.bit_length(),exact_dp=verify_tree)
        if s>=2:
            rules={('b',r):((r+1)%s,1) for r in range(s)};rules['a',1]=((1+1)%s,1)
            e=Experiment(('a'+'b'*(s-2)+'c')*2,s,rules,'a',0)
            ref=e.actions.index((1,0))
            for i in range(s):
                action=e.actions.index((i,1));missing=(i-1)%s
                assert [f for f in range(1<<s) if e.signature(ref,f)!=e.signature(action,f)]==[1<<missing]
            if verify_tree:
                d=Design(e);assert len(d.fixed())==d.adaptive()[0]==s
            row['complement_fixed']=row['complement_adaptive']=s
        out.append(row)
    return out


def exit_twin_family():
    out=[]
    for m in range(2,9):
        q=m;s=m+1
        word='a'+'b'*(m-2)+'c'+'a'+'b'*(m-2)+'d'
        rules={('b',q):(q,-1),('d',q):(q,-1)}
        for i in range(m):
            rules['a',i]=rules['b',i]=((i+1)%m,1)
            rules['d',i]=(i,1)
        e=Experiment(word,s,rules,'a',q)
        projected={}
        for c in e.classes:
            projected.setdefault(e.signature(c[0],0),[]).append(c)
        assert len(e.classes)==3*m+3 and len(projected)==2*m+2
        for i in range(m):
            x=e.actions.index((i,0));y=e.actions.index(((i+1)%m,1))
            assert [f for f in range(1<<s) if e.signature(x,f)!=e.signature(y,f)]==[1<<i,(1<<i)|(1<<q)]
        no=e.actions.index(None);stay=e.actions.index((q,0));right=e.actions.index((q,1))
        assert e.profiles[stay]==e.profiles[right]!=e.profiles[no]
        panel=[(1<<i)|((1<<q) if i==0 else 0) for i in range(m)]
        assert len({tuple(e.signature(c[0],f) for f in panel) for c in e.classes})==len(e.classes)
        checked=m<=4
        if checked:
            d=Design(e);assert len(d.fixed())==m and d.adaptive()[0]==2
            stats=Counter();packets(e,stats)
        out.append(dict(states=s,nonadaptive=m,adaptive=2,classes=len(e.classes),empty_F_blocks=len(projected),
                        exact_DP_and_native=checked))
    return out


def fixtures():
    out={};c=Counter()
    for name,word,s,rules in [('aa_singleton','aa',2,{}),('baab_invisible','baab',1,{}),
                              ('aa_adaptive_gap','aa',3,{('a',1):(0,0),('a',2):(1,0)})]:
        e=Experiment(word,s,rules,'a',0);out[name]=audit(e,c,True)
        if name=='aa_singleton':
            x,y=e.actions.index((0,0)),e.actions.index((1,0))
            assert e.signature(x,0)==e.signature(y,0) and e.signature(x,2)!=e.signature(y,2)
        elif name=='baab_invisible':
            x,y=e.actions.index(None),e.actions.index((0,0));assert e.profiles[x]==e.profiles[y]
    return out


if __name__=='__main__':
    print(json.dumps(dict(finite=domain(),examples=fixtures(),parameter_families=families(),linear_gap=exit_twin_family()),indent=2,sort_keys=True))
