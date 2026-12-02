# P022：强制剩余类中的两个 Franel 等深实例，及其更早的可见缺陷

2026-12-02，前台 informed 轮巡，作者计算与推导。母问题 P022_OBSERVATION_HISTORY_IDENTIFIABILITY。本单元推进的是冻结刊发 TP2-E4537008BB8B0CCFF88F 的数论边界。12 月 2 日的前沿在 p≤20000 的 563 个强制素数上未见标量 Hasse 零，已给出 p³ 展开；原尺度公式另有更早缺陷的假设。[任务书](https://github.com/awdawmip/enterprise-math/blob/6f8c59e9ece55e8cb5e85e176bc236229ceb02d8/research_tasks/P022_COMPOSITE_FRANEL_EQUAL_DEPTH_ESCAPE_20260827.md) · [最近的双侧展开及原作者出处](https://github.com/awdawmip/enterprise-math/blob/7bad67d6d8d28bcaa886ebae98b7dd580061a1fc/research_notes/portable_direct/2026-12-02_r2_p022_franel_matched_depth_jets_e53c86d1.md) · [准确尺度等式及其前提](https://github.com/awdawmip/enterprise-math/blob/603ef1c72245612359f8b59cab7a492de21a9166/src/enterprise_math/p022_barlow_forced_midpoint_scale_hasse.py)

## 两个确证的例子

令 Fⱼ=Σₖ binom(j,k)³，p=6k−1，n=2k−1=(p−2)/3，m=(p−1)/2。两个素数都为 23 mod 24。在 1≤j≤n 中，两者第一次出现 Fⱼ≡0 mod p 的下标恰为 n。本表给出模 p² 的最小非负剩余。

| p | n | m | Fₙ mod p² | Fₙ₊₁ mod p² | Fₘ mod p² | (Fₙ/p,Fₘ/p) mod p |
|---:|---:|---:|---:|---:|---:|---:|
| 536111 | 178703 | 268055 | 224063303562 | 120819186597 | 274476501447 | (417942,511977) |
| 663983 | 221327 | 331991 | 80775523899 | 172364437171 | 427332154987 | (121653,643589) |

Fₙ₊₁ mod p 分别为 139415、426218。按已固定的 Whipple 桥，2⁻ⁿFₙ 与标量 Hasse 值 mod p 相同。因此强制扇区确有 Hasse 零，且两侧深度确可同为一。二者都推翻“强制扇区内两侧总不等深”的猜想。两例中的首商均为非零剩余类，且左右数值不同。[原 Whipple 桥](https://github.com/awdawmip/enterprise-math/blob/603ef1c72245612359f8b59cab7a492de21a9166/src/enterprise_math/p022_barlow_franel_third_index_minus_hasse.py)

对 p=536111，2n−1=3·5·23827，2n+1=419·853。对 p=663983，2n−1=3·147551，2n+1=5·223·397。四者均为合数。n 是第一次 Franel 零，故 Dₙ 的三角关系只消去 p-单位，vₚ(Dₙ)=1。对 n+1 使用 Δₙ₊₁=Fₙ₊₁Ψ(n+1)/(2FₙΨ(2n+1))。Ψ(n+1) 只用下标 <n；2n+1 为奇合数，其每个素因子至多 (2n+1)/3，故 Ψ(2n+1) 的递归也仅用下标 <n。于是 vₚ(Δₙ₊₁)=−1。原精确尺度等式给出 vₚ(Dₚ)=−1+1−0−1=−1。两个标量 Hasse 真零、等深真例都已在更早下标 n 被捕获。

同一论证给出后续搜索的必要筛选。若 n 是首零且希望穿过 Dₙ 与下一段仍未被捕获，2n−1 必须为素数；若 2n+1 为合数，上面的 Δₙ₊₁ 推导仍会给出负估值。因此 2n±1 须均为素数。对 n>2 这要求 n≡0 mod 3，从而在原强制类内 p≡29 或 47 mod 72。首零早于 n 的分支需保留其自身缺陷记录。

## 搜索与复核

搜索利用原 Hasse 多项式的精确项比，无需求逆即可筛选。对 20000<p≤900000 的两个强制剩余类，用 Eratosthenes 筛枚举了 17266 个素数。对每个 p 置 h=(p−5)/6、T=R=1，按 j=0,…,h−1 同时更新（模 p）：T′=(6j+5)(3j+1)²T，R′=54(j+1)³R+T′。这里 R 等于当前部分和乘上可逆公分母 54^(j+1)((j+1)!)³。筛出上表两例，再独立用定义和 Franel 三项递推核验。结论只需这两个证书；下面是无需项目依赖、可逐行复跑的复核。

```python
from math import isqrt
for p in (536111, 663983):
    assert all(p % d for d in range(2, isqrt(p) + 1))
    k, n, m, mod = (p+1)//6, (p-2)//3, (p-1)//2, p*p
    f = [1, 2]
    for i in range(1, m):
        num = (7*i*i + 7*i + 2)*f[-1] + 8*i*i*f[-2]
        f.append(num * pow((i+1)**2, -1, mod) % mod)
    assert next(j for j in range(1,m+1) if f[j] % p == 0) == n
    for j in (n,n+1,m):
        choose = total = 1
        for h in range(1,j+1):
            choose = choose*(j+1-h)*pow(h,-1,mod) % mod
            total = (total + choose**3) % mod
        assert total == f[j]
    print(p, n, m, f[n], f[n+1], f[m])
```

以下 C++17 循环复现整个增量窗口。实测项比更新 1,277,148,643 次，最大测试素数 899981。将每个素数的最终 R（最小非负剩余）相加模 1000000007 得校验值 827384021。

```cpp
#include <cstdint>
#include <iostream>
#include <vector>
int main() {
    using U = std::uint64_t;
    const U limit = 900000;
    std::vector<bool> prime(limit+1,true);
    prime[0]=prime[1]=false;
    for (U d=2; d*d<=limit; ++d) if (prime[d])
        for (U i=d*d; i<=limit; i+=d) prime[i]=false;
    U count=0, steps=0, checksum=0;
    for (U p=20001; p<=limit; ++p) {
        if (!prime[p] || (p%24!=5 && p%24!=23)) continue;
        U term=1, sum=1, h=(p-5)/6;
        for (U j=0; j<h; ++j) {
            U b=3*j+1, c=j+1;
            U numerator=(6*j+5)*b%p*b%p;
            U denominator=54*c*c%p*c%p;
            term=term*numerator%p;
            sum=(denominator*sum+term)%p;
        }
        if (!sum) std::cout << p << '\n';
        ++count; steps+=h; checksum=(checksum+sum)%1000000007;
    }
    std::cout << count << ' ' << steps << ' ' << checksum << '\n';
}
```

## 另一条可检验的归约

对所有 p>5、p≡5 mod 6，令 χ 为二次特征，χ(0)=0。对 t∉{0,−1,8}，定义光滑属一曲线

    E_t: y²=(s²−4)((s−t)²−4(t+1)),    a_t=p+1−#E_t(F_p)

这里取光滑射影模型。两二次因子各自无重根、且无公共根的条件恰给出上述排除值；首项系数为 1，故有两个有理无穷远点。则有逐素数的精确等价：

    F_((p−2)/3) ≡ −1/2 − Σ_{u∈F_p*, u≠−1,2} a_(u³)/u   (mod p).

证明取 Laurent 多项式 P=(1+x)(1+y)(1+1/(xy))。Pⁿ 的常数项为 Fₙ，各指数绝对值至多 n<p−1，故在 (Fₚ*)² 对 Pⁿ 求和模 p 即取出 Fₙ。对非零 t 固定 P=t，以 x 为参数解 y 的二次方程。x≠0,−1 时，令 s=x+1/x，其判别式除以平方 x² 后为 (s−t)²−4(t+1)。将 x 改为 s 给出 1+χ(s²−4) 重数。设 Cₜ=Σₛχ((s²−4)((s−t)²−4(t+1)))。扣除 x=−1 的项并用 Σₛχ((s−t)²−4(t+1))≡−1 mod p（t=−1 时整数和值为 p−1），得 #P⁻¹(t)≡−4+Cₜ mod p。对光滑 t，Cₜ=−1−aₜ。在 t=−1、8 的退化纤维，约去平方因子并扣其零点，均得 Cₜ=−1−χ(−3)。因 p≡5 mod 6，χ(−3)=−1，且 (−1)ⁿ+8ⁿ=−1/2。再用 Σ_{t≠0}tⁿ=0，及立方置换 t=u³、tⁿ=u⁻¹，得到所示等式。用二项式定义与逐 s 特征和在全部 38 个 5<p<400、p≡5 mod 6 的素数上独立核对，其中 20 个在强制扇区。p=107 的非强制真零给出平滑纤维矩为 53=−1/2 mod 107。

公开文献检索以 Franel 特定下标、截断超几何和椭圆曲线迹为关键词。Sun 的主同余给出整段加权 Franel 和在素数 p>3 时的模 p² 值，未覆盖这里单一下标的等深问题。Schoof 对有限域上给定 Weierstrass 模型的椭圆曲线提供确定性精确点数算法，能逐光滑纤维提供 aₜ，不直接确定跨纤维的加权和。上述直接计数推导适用于这个特殊三次拉回族。后续应按“首零是否为 n、2n±1 是否素数、已出现的缺陷”解释更多真零；原母问题的全段逃逸与乘法可辨识性保持开放。[Sun, Congruences for Franel numbers](https://arxiv.org/abs/1112.1034) · [Schoof, Elliptic curves over finite fields and the computation of square roots mod p](https://doi.org/10.1090/S0025-5718-1985-0777280-6)
