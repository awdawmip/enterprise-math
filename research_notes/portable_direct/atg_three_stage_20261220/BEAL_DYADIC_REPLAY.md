# Beal 手稿 §6.1：二进局部节省的有理数复算

2026-12-21。固定公开版本 [d8a83e95f278 的 Dtwo 引理](https://github.com/openai/math/blob/d8a83e95f278/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2179-L2336)。本轮向上复算此前 [2^57 高度界](./BEAL_ATG_REPLAY.md) 所用的局部输入，不重复有限穷举。复算以原文的联合两槽下界、三槽补偿与增量引理为输入，不另证 Witt 环局部引理。

## 最紧的 .3065 不是四舍五入

二进阶 m=4、B 偶，取 w=7/8、c=3、d=1。在 x=wu 时，J₂ 的有效直线是 3/2+x/2 和 3−x/2，于 u=12/7 相交。额外孤立 4u 槽只在 1≤u<5/4，项为 3/4−x/2。按 du/u² 分段积分得到 I=41/40+(7/16)log(288/245)。扣除旗高度与目标（S₀=(1/2)log(2/√3)，G₀(4)=.12199）后，下界化为

`(10/13)*(41/40+(7/32)*log(62208/60025))-12199/25000`。

只用 log(t)>2(t−1)/(t+1) 即可得到对 .3065 的严格正余量 `944783/79451450000`。完整复算下界约 .30651253045948。C 偶的 m=4 下界约 .30971950134233，平均严格超过 4/13；A 偶的 Hensel 根给 v₂(1±r) 的值为 {1,m−1}，故 b₂=1，代入原文 tame/额外槽界得到 −5/78+1/26+1/3=4/13。

## 四项及高阶延拓的复算

阶三的两个 4u 槽补偿分别是 Δ/5=1/20、1/10。将 [原文的旗高度](https://github.com/openai/math/blob/d8a83e95f278/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L884-L894) 与积分合并，下列 Python 精确算式可重放。实际执行的是相同算式的 BigInt 版，四项、两增量与两斜率共八项均严格通过，无浮点比较。

```python
from fractions import Fraction as Q

def log_lo(t, N=16):
    r = t if t >= 1 else 1/t
    y = (r-1)/(r+1)
    s = 2*sum((y**(2*k+1)/Q(2*k+1) for k in range(N)),Q(0))
    e = 2*y**(2*N+1)/(Q(2*N+1)*(1-y*y))
    return s if t >= 1 else -(s+e)

b4 = Q(10,13)*(Q(41,40)+Q(7,32)*log_lo(Q(62208,60025)))-Q(12199,25000)
c4 = Q(10,13)*(Q(3,4)+Q(1,8)*log_lo(Q(25,48)))-Q(639,3125)
b3 = Q(10,13)*(Q(4,5)+Q(3,16)*log_lo(Q(25,27)))-Q(36597,100000)
c3 = Q(6,13)-Q(1917,12500)
assert all(a>b for a,b in zip((b4,c4,b3,c3), map(Q,('.3065','.3097','.2383','.3081'))))

t0 = Q(10,13)*(Q(3,10)+Q(1,8)*log_lo(Q(48,25),4))
t1 = Q(10,13)*(Q(7,50)+Q(17,200)*log_lo(Q(250000,250563),1))
assert t0 > Q('.29349') and t1 > Q('.107545')
assert t0/2 > Q('.12199') and t1/2 > Q('.05112')
```

原文的 [增量引理](https://github.com/openai/math/blob/d8a83e95f278/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1934-L2004) 使阶四起每增加一阶至少增加 Tⱼ/2，高于目标 Gⱼ(4)，故上述优势延伸到所有 m≥4，不是有限样本外推。两增量式来自 c=d=1 的孤立下界；对联合槽比较仍依赖原文引理。精确对数上下界来自 atanh 级数与余项的几何上界。

这核对的是 ATG 手稿从局部估计到显式常数的一处关键接口；没有新增 Beal 定理、重新证明底层局部估计或声称独立 Lean 验收。固定版本的 [Lean 说明](https://github.com/openai/math/blob/d8a83e95f278/lean/docs/385.md#L7-L11) 仍是另一条证明路径。
