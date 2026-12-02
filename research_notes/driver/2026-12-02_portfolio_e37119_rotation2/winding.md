# R1160A｜四个高度盒中双原子 Machin 公式的主支和 Pareto 前沿

2026-12-02，前台组合研究。沿用 EM-FREE-B2817C 的 H=1000 基准、EM-X6-C7A253 的高斯原子生成与上轮跨幂压缩定理。输入为两个不同的既约原子 0<a<b≤H，系数为非零整数。排名同时最小化广义 Lehmer 量 μ=Σ1/log₁₀(b/a) 和两个分母的总位数。运算在冻结的二维高斯证书载体上进行。本文是作者校验的有限计算与推导。[H=1000 原基准](https://github.com/awdawmip/enterprise-math/blob/2d2521ba49bd282c9a13abc9d7f48a636c1a3ef3/research_notes/GREGORY_MACHIN_RATIONAL_SUPPORT2_H1000_PARETO_20260904.md) · [前轮定理及原作者链](https://github.com/awdawmip/enterprise-math/blob/2b0567d947a66e94b15f18153e5211fc5601f9e9/research_notes/portable_direct/2026-12-02_r2_r1160a_cross_power_linear_pareto_filter_01fb0470.md)

## 有限结论

在所列每一个高度盒中，仅要求目标端点与进一步要求角和恰为 π/4，得到相同的 Pareto 前沿；两种条件筛出的可行原子对数量不同。

| 分母上界 H | 跨幂端点可行对 | 其中主支可行对 | Pareto 点数 | 最优 μ 约值 |
| ---: | ---: | ---: | ---: | ---: |
| 1,000 | 376 | 320 | 7 | 1.722671 |
| 10,000 | 2,976 | 2,772 | 7 | 1.722671 |
| 100,000 | 27,054 | 26,314 | 8 | 1.551483 |
| 1,000,000 | 259,956 | 257,166 | 9 | 1.348181 |

前两栏只计不同幂的原子对。同幂互补对全部可达主支，其中只需保留 (1/2,1/3) 作 Pareto 比较，其余由前轮的 Hutton 支配定理排除。先前的七个点在四盒中均保留，总位数分别为 4、5、7、10、11、14、16。新增的两个有限排名点已有公开公式来源。

- **22 位**。12 atan(3/79)+5 atan(1457/22049)=π/4。Gosper 在 MIT HAKMEM 第 138 项同时列出此恒等式及 H=1000 的最优恒等式。[HAKMEM，原文第 68 页](https://w3.pppl.gov/~hammett/work/2009/AIM-239-ocr.pdf#page=69)
- **27 位**。17 atan(3/79)+5 atan(24478/873121)=π/4。Farhi 从 Euler 双原子公式的连分数递推明确得到相同系数和原子。[Farhi，具体应用第 9 页](https://arxiv.org/pdf/2601.10300#page=9)

Gasull、Luca、Varona 已给出不设高度上限时任意小 Lehmer 量的构造；其受限分类针对 2-整数及其倒数等特定参数。本轮消除重复研究的落点是以上两式的**有限盒双资源排名**。[Gasull、Luca、Varona，2023](https://arxiv.org/pdf/2302.00154)

## 可核验的整数提升

设本根的辐角 θ∈(0,π/4)。继承跨幂定理，只需枚举满足 M=|g|²≤⌊√(2H²)⌋、M 非完全幂的本原奇范数根 g，每一幂取 gᵏ、(1+i)gᵏ 两支并作折叠。记 hₖ=⌊4kθ/π⌋。比较 gᵏ 的两个整数坐标的符号与绝对值大小即可求 hₖ mod 8。由 h₀=0 及 hₖ−hₖ₋₁∈{0,1} 唯一恢复整值。非零自由向量排除幂恰在轴或对角线上。

对分支 e∈{0,1} 置 J=hₖ+e。将原子折入第一八分区后，它的角为 tθ+rπ/4，其中 J 偶时 (t,r)=(k,e−J)，J 奇时 (t,r)=(−k,J+1−e)。这是对相邻八分区交替平移与反射的直接展开。两原子的自由基元关系是 c=(t₂,−t₁)/gcd(|t₁|,|t₂|)。其真实角和恰为 sπ/4，s=c₁r₁+c₂r₂。所有整数关系均为 c 的整数倍，所以 s 为奇数时可到达目标端点，恰当且仅当 |s|=1 时可达主支；后者系数就是 sc。由此在流式生成阶段即可区别绕行，无需数值反三角函数。

同一总位数内，将两斜率从小到大排序，并用整数交叉乘积去掉在两个斜率上都偏大的原子对。剩余的 μ 次序由严格有理区间判定。用 b/a=2ᵖv，1≤v<2。取 t=(v−1)/(v+1)，近似 ln v 的前 18 项为 2Σⱼ₌₀¹⁷t²ʲ⁺¹/(2j+1)，余项介于 0 与 2t³⁷/[37(1−t²)] 之间。ln 2 同理取 t=1/3。对正区间取倒数、相加即可比较，公共因子 ln 10 在排序中抵消。代码断言每个比特桶的第一名和每个跨桶比较区间严格分离。

校验重现了前轮四个跨幂可行计数和 H=1000 的全部七个点；另对 H=1000 的全部 376 个跨幂端点对逐次相乘实际原子、逐步跟踪扇区，独立核对带符号 s。两个大盒榜首也经正高斯对角乘积核对。它们的角和分别小于斜率加权和 1369279/1741871、54197981/68976559，均小于 1 弧度，故落主支。可接续问题是利用连续变动的高度上界，判别是否出现短暂进入再退出 Pareto 集的中间点；当前表只给四个指定盒。支持三原子保持独立前沿。[R1160A 正式刊物](https://github.com/awdawmip/enterprise-math/blob/6f8c59e9ece55e8cb5e85e176bc236229ceb02d8/research_task_records/RS-R1160A-GREGORY-MACHIN-RATIONAL-ATOM-GENERATOR/TP2-5921B8980D65DE72B6E5.json)

<details>
<summary>复算脚本（Python 3 标准库）</summary>

```python
from fractions import Fraction
from functools import lru_cache
from math import gcd,isqrt
from itertools import combinations
from collections import Counter
Hs=(1000,10000,100000,1000000)
stores={(H,mode):{} for H in Hs for mode in ('endpoint','principal')}
counts={H:Counter() for H in Hs}
def add(H,mode,atoms,coeff):
    (a,b),(c,d)=atoms
    key=b.bit_length()+d.bit_length()
    if a*d>c*b: a,b,c,d=c,d,a,b; coeff=coeff[::-1]
    peers=stores[H,mode].setdefault(key,[])
    for p,q,r,s,_ in peers:
        if p*b<=a*q and r*d<=c*s: return
    peers[:]=[old for old in peers if not(a*old[1]<=old[0]*b and c*old[3]<=old[2]*d)]
    peers.append((a,b,c,d,coeff))
def octant(x,y):
    if x>0 and y>0: return int(y>x)
    if x<0 and y>0: return 2+int(-x>y)
    if x<0 and y<0: return 4+int(-y>-x)
    assert x>0 and y<0
    return 6+int(x>-y)
def fold(x,y):
    return min(abs(x),abs(y)), max(abs(x),abs(y))
def direct_octant(x, y):
    if y == 0:
        return 0 if x > 0 else 4
    if x == 0:
        return 2 if y > 0 else 6
    if x > 0 and y > 0:
        return int(y >= x)
    if x < 0 and y > 0:
        return 2 + int(-x >= y)
    if x < 0 and y < 0:
        return 4 + int(-y >= -x)
    return 6 + int(x >= -y)

def direct_multiple(a1, b1, c1, a2, b2, c2):
    # Independently lift the two actual atom words one factor at a time.
    x, y, sheet = 1, 0, 0
    for p, q, coefficient in ((a1,b1,c1), (a2,b2,c2)):
        if coefficient < 0:
            p = -p
        for _ in range(abs(coefficient)):
            x, y = x*q-y*p, x*p+y*q
            step = (direct_octant(x,y)-sheet) % 8
            if coefficient < 0 and step:
                step -= 8
            assert abs(step) <= 1
            sheet += step
    assert abs(x) == abs(y) and x != 0
    return sheet

B=isqrt(2*max(Hs)**2)
pp=set()
for b in range(2,isqrt(B)+1):
    p=b*b
    while p<=B: pp.add(p);p*=b
for H in Hs:
    for mode in ('principal','endpoint'):add(H,mode,((1,2),(1,3)),(1,1))
for b in range(2,isqrt(B)+1):
    for a in range(1,min(b-1,isqrt(B-b*b))+1):
        M=b*b+a*a
        if M%2==0 or gcd(a,b)!=1 or M in pp: continue
        x,y=1,0
        h=k=0
        norm=1
        atoms=[]
        while norm*M<=2*max(Hs)**2:
            x,y=x*b-y*a,x*a+y*b;k+=1;norm*=M
            oct8=octant(x,y)
            step=(oct8-h)%8
            assert step in (0,1)
            h+=step
            for e,(X,Y) in enumerate(((x,y),(x-y,x+y))):
                p,q=fold(X,Y)
                if q>max(Hs):continue
                J=h+e
                r,t=(e-J,k) if not J%2 else (J+1-e,-k)
                atoms.append((p,q,k,r,t))
        for (a1,b1,k1,r1,t1),(a2,b2,k2,r2,t2) in combinations(atoms,2):
            if k1==k2:continue
            g=gcd(t1,t2)
            c1,c2=t2//g,-t1//g
            s=c1*r1+c2*r2
            if s%2==0:continue
            if max(b1,b2)<=1000:
                assert direct_multiple(a1,b1,c1,a2,b2,c2)==s
            mult=s%8;mult=mult if mult<4 else mult-8
            assert mult*s%8==1
            for H in Hs:
                if max(b1,b2)>H: continue
                counts[H][abs(s)]+=1
                add(H,'endpoint',((a1,b1),(a2,b2)),(mult*c1,mult*c2))
                if abs(s)==1:add(H,'principal',((a1,b1),(a2,b2)),(s*c1,s*c2))
@lru_cache(None)
def unitlog(n,d,N=18):
    t=Fraction(n-d,n+d); powt=t; f=Fraction(0)
    for j in range(N):
        f+=2*powt/(2*j+1);powt*=t*t
    return f,f+2*powt/((2*N+1)*(1-t*t))
@lru_cache(None)
def invlog(b,a):
    e=b.bit_length()-a.bit_length()
    if (a<<e)>b:e-=1
    lo2,hi2=unitlog(2,1);lo,hi=unitlog(b,a<<e)
    return 1/(e*hi2+hi),1/(e*lo2+lo)
def interval(t):
    a,b,c,d,_=t
    a1,b1=invlog(b,a);a2,b2=invlog(d,c)
    return a1+a2,b1+b2
for H in Hs:
    assert sum(counts[H].values()) == {1000:376,10000:2976,100000:27054,1000000:259956}[H]
    print('H',H,'cross',sum(counts[H].values()),'per |s|',dict(sorted(counts[H].items())))
    for mode in ('endpoint','principal'):
        last=None; pts=[]
        for bits,peers in sorted(stores[H,mode].items()):
            ix=sorted((interval(v),v) for v in peers)
            (lo,hi),v=ix[0]
            assert all(hi<iv[0] for iv,_ in ix[1:])
            if last is None or hi<last[0]:
                last=(lo,hi); pts.append((bits,v))
            else:assert lo>last[1]
        print(mode,pts)

for a,b,c,d,m,n in ((3,79,1457,22049,12,5), (3,79,24478,873121,17,5)):
    assert direct_multiple(a,b,m,c,d,n)==1
    assert m*Fraction(a,b)+n*Fraction(c,d)<1
```

</details>
