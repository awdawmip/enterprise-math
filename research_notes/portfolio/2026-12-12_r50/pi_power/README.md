# 两条秩五加权超同余的全部幂次、商特征线及秩七检验

令 $W_N=\sum_{n=0}^{N-1} b_n w(n)$，取下表任一行。

| 族 | $b_n$ | $w(n)$ |
|---|---|---|
| A | $\binom{2n}{n}^4\binom{4n}{2n}/2^{16n}$ | $120n^2+34n+3$ |
| B | $(-1)^n\binom{2n}{n}^5/2^{12n}$ | $20n^2+8n+1$ |

**本稿给出证明。** 对一切素数 $p\ge5$、正整数 $a,N$，
$$
 \boxed{\displaystyle W_{p^a N}\equiv p^2 W_{p^{a-1}N}\pmod{p^{5a}}.}
$$
因此第一层的 $W_p/(p^2 w(0))$ 在模 $p^3$ 下等于一。所有 $W_{p^a}/p^{2a}$ 均为单位，相邻两项之差属于 $p^{3a}\mathbf Z_p$。第一层误差的五次幂指数在 $p=5$ 对两族都达到。A 的 $p=3,a=N=1$ 情形由 Zudilin 定理二给出。B 在 $p=3,a=N=1$ 只有四次幂整除。

这两族分别对应 [Zudilin，Ramanujan-type supercongruences，定理二和式 (25)](https://arxiv.org/pdf/0805.2788)。特别，A 的 $a=N=1$ 已有完整的 WZ 证明。本稿证明任意整倍截断和任意幂次，并明确给出所需三位相对增益的来源。这里不主张文献优先权。

## 证明结构

1. [整块转移](block.md) 令所有参数共同平移 $Y$，另给若干参数附加平移 $X$，剥出每个 $p$ 长块里的 $p$ 因子，对剩余单位积作限制幂级数插值。
2. [两个秩五族](rank5.md) 在 $X=m+1/2$ 处得到精确终止和。一次块转移给出伸缩因子 $p^2$ 和一个可去的单位。去掉该单位后，偏离 $p^2 w$ 的部分在所有终止泛函的公共核中。该核模 $p$ 没有非零的四次及以下多项式，因此整个偏差被 $p^5$ 整除，且每次继续转移都再获得五个因子。这里的形式受 [同轮秩三的共同核论证](../jt2/powers.md) 启发。
3. [有限秩商定理](quotient.md) 再处理 $p\ge7$。把差分 $\mathcal D h=z\prod_j(Y+\alpha_j)h(Y+1)-Y^r h(Y)$ 的像除去。诱导转移的初等因子严格为 $1,p,\ldots,p^{r-1}$，证明用到模 $p$ 的超几何微分方程及 $p$ 曲率。两族的 $[w]$ 都是精确特征值 $p^2$ 的本原特征向量。还有一个明确的整系数限制幂级数 $L$，满足
   $$
   W_{p^a N}-p^2 W_{p^{a-1}N}=p^{5a}N^5 b_{p^a N}L(p^{a-1}N).
   $$
4. [秩七检验](rank7.md) 对 Gourevitch 权 $(1,14,76,168)$ 证明若干素数下 $a$ 至 8、12 或 24 的 $p^{7a}$ 同余，每一组都覆盖所有 $N$。另给出了照搬秩五终止变形时遇到的 784 个满秩障碍。没有得到秩七所有素数、所有层的结论。

## 和 #1195 的系数选择条件对接

按 [CP31](https://github.com/awdawmip/enterprise-math/issues/1195#issuecomment-5576753904) 置
$$
 M_j(N)=\sum_{n<N}b_n n^j,\qquad
 R_{\nu j}=M_j(\nu p)-\chi p^c M_j(\nu),
 \quad 1\le\nu\le c,\quad0\le j\le c .
$$
令 $\boldsymbol a$ 是权的升幂系数列。A、B 取 $c=2,\chi=1$，C 为上面的秩七例，取 $c=3,\chi=(-1)^{(p-1)/2}$。在各自已证范围内，第一层定理正给
$$
 R\boldsymbol a\in p^{2c+1}\mathbf Z_p^c .
$$
全层结果另给出对任意 $\nu$ 的相应条件。在整块转移中，中间标量来自终止和 (12) 中 $(2m+1)^2$ 的伸缩。$p\ge7$ 的秩五两例同时有有限秩商上的精确特征线。这一分析由实际的有限加权和出发，未把复数射影系数本身当作 Artin 特征的证明。

取 $s_p=v_p(\det R_{\widehat0})$，即删去第零列的子式赋值。下表为 [有理数原式复算](selectors_local.py) 的 [完整整数行与子式记录](selectors.json)，各行只乘了 2 的幂。首坐标在这两个素数处都是单位。

| 族 | $s_7$ | $s_{11}$ | $Q=7^{2c+1-s_7}11^{2c+1-s_{11}}$ | 高度 $H$ |
|---|---:|---:|---:|---:|
| A | 1 | 1 | 35,153,041 | 120 |
| B | 2 | 1 | 5,021,863 | 20 |
| C | 5 | 3 | 717,409 | 168 |

由 CP31 的子式损失公式，各精确核射线在指定首坐标图内给出模 $p^{2c+1-s_p}$ 的系数比。三例均满足 $Q>2H^2$，故按 [CP32](https://github.com/awdawmip/enterprise-math/issues/1195#issuecomment-5576765125) 的楔积界，在该图内可唯一恢复高度至多 $H$ 的有理射线。这里只应用已有辨识定理。

## 复算

在本目录使用 Python 3.10 以上标准库，保持断言开启。

```sh
python3 -BI verify.py | cmp checked.json -
python3 -BI rank7.py | cmp rank7.json -
python3 -BI selectors_local.py | cmp selectors.json -
```

[verify.py](verify.py) 的 WZ 网格与行列式计算属于定理一的有限代数步骤。[rank7.py](rank7.py) 的模运算承担定理四与变形障碍的有限证书。其余小截断值用于检错。没有用素数样本推断全素数命题。

## 依据和范围

本稿沿 [前段交接](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/1195_research_handoff_index_20260909.md)、[后段交接](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/1195_research_handoff_postcp16_20260909.md) 及 [第二代 p 进任务书](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/1195_RANK_SPINE_PADIC_BRIDGE_GEN2_20260909.md) 中的公开数学问题推进。

* [CP27](https://github.com/awdawmip/enterprise-math/issues/1195#issuecomment-5576623215) 记载的 Roberts–Rodriguez Villegas Hodge 缺口框架属于既有背景。本文未使用普通单位根的加速假说。
* [CP28](https://github.com/awdawmip/enterprise-math/issues/1195#issuecomment-5576660404) 给出逐项赋值视角。重复的半参数在正中下标尚未触发，所以对本稿两族，核在 $n=(p-1)/2$ 的赋值分别为 1 和 0，不能一律写成 2。这里讨论的是整个和的中间尺度。
* [CP29](https://github.com/awdawmip/enterprise-math/issues/1195#issuecomment-5576674540) 的强可除格解释保留其几何假设。[CP30](https://github.com/awdawmip/enterprise-math/issues/1195#issuecomment-5576697400) 已指出逐项配对不足。本文的转移商显式给出中间本征值和完整误差深度。没有构造与晶体实现之间的比较同构，也不声称得到代数循环或特定几何直和分裂。
* CP33–CP34 的负指标首项及非齐次 Frobenius 扩张未参与证明。秩七下一步可直接求七维转移商中该特征向量等式的任意精度证明。几何上另需把差分余核与给定的算术实现对接。

归属为 `EM-PI-POWER-SPECTRAL-SELECTOR` 的 R50 知情 Driver 作者研究，EM-DVR-3EFD0A，PORTABLE，尚待独立核验。没有正式领取、正式状态更改、准入或原生实验。
