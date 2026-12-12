# 分母为 $(-27)^n$ 的加权截断及其调和余差

令 $p>3$ 为素数，$\varepsilon=(\tfrac p3)$，并记
$$
 b_n=\frac{\binom{2n}n^2\binom{3n}n}{(-27)^n},
 \qquad V_N=\sum_{n=0}^{N-1}(15n+4)b_n,\qquad
 H_d=\sum_{\substack{1\le j\le\lfloor p^d/3\rfloor\\p\nmid j}}j^{-2}.
$$
这里的 $(-27)^n$ 包含交错符号，$b_N$ 是截断后紧接的一项所用的系数。只考虑有限和。

**定理。** 对任意正整数 $d,m$，
$$
 \boxed{\displaystyle
 V_{p^d m}-\varepsilon p\, V_{p^{d-1}m}
 \equiv -6\,\varepsilon^d H_d\,(p^d m)^3 b_{p^d m}
                 \pmod{p^{4d}} .}
\tag{1}
$$
特别地，$d=m=1$ 时
$$
 V_p\equiv4\varepsilon p+\frac83\varepsilon p^3 H_1\pmod{p^4}.
$$
这里用到 $b_p\equiv b_1=-4/9\bmod p$。$p=5$ 时 $H_1=1$，所以每一层 $m=1$ 的差都恰有 $3d$ 个因子 5。主结论也包括 $p\mid m$，这时可把 $m$ 中的 $p$ 幂并入层数，获得更高精度。

定义 $H_*=\lim_d\varepsilon^d H_d$。由[调和相容式](../jt2_gamma/limit.md)，$H_*\equiv\varepsilon^d H_d\bmod p^d$。对 $m=1$，(1) 因而给出
$$
 \lim_{d\to\infty}\frac{V_{p^d}-\varepsilon p V_{p^{d-1}}}
                    {p^{3d} b_{p^d}}=-6 H_* .
\tag{2}
$$
**加强。** 对全部 $p>3$ 和正整数 $d,m$，还有[双变量精确解析式](exact.md)。其 $X=0$ 截面给出
$$
 \boxed{\displaystyle
 \frac{V_{p^d m}-\varepsilon p V_{p^{d-1}m}}
      {(p^d m)^3 b_{p^d m}}
 \equiv -6 H_*\pmod{p^{d+v_p(m)}} .}
$$
因此 (1) 原样保留 $H_d$ 时，模数可加强到 $p^{4d+3v_p(m)+v_p(b_{p^d m})}$。将 $d$ 换成 $d+v_p(m)$ 并相应移去 $m$ 中的 $p$ 因子，可再多取 $v_p(m)$ 位。即使 $b_{p^d m}$ 有很高赋值，归一化后的精度仍全部保留。

与[分母为 $216^n$ 的和](../jt2_gamma/README.md) 之间也有直接关系。记 $N=p^d m$，该稿原权 $6n+1$ 的差为 $D_{216}=W_N-\varepsilon p W_{N/p}$，本稿差为 $D_{-27}=V_N-\varepsilon p V_{N/p}$。两稿的归一化常数分别为 $-15 H_*$ 与 $-6 H_*$，无权项的比为 $(-8)^N$。故
$$
 5 D_{-27}-2(-8)^N D_{216}
 \equiv0\pmod{p^{4v_p(N)+v_p(b_N)}} .
$$
这里 W216 一侧用其[精确余差式 (4)](../jt2_exact/README.md) 的 $v_p(N)$ 位归一化精度。整个关系没有除以 5。

## 证明结构

* [终止恒等式和有限秩证书](rank.md) 将 [W216 终止法](../jt2/proof.md) 的基数从 $1/2$ 改到 $-4$。新的权为 $6X+15Y+4$，边界有理式也相应变化。$p=5$ 的三次关系要保留 $Y^3$ 列，另删 $XY^2$ 列。
* [转移和收缩](transfer.md) 给出 (1) 的形式，并证明存在一个与截断无关的系数 $\gamma_\infty$。其有限层近似对两个整数参数 $X=0,1$ 同时有效。
* [端点插值](endpoint.md) 由 $n=p,2p,\ldots,4dp$ 处的值恢复双向差分在 $n=0$ 处的一阶信息。关键是将 $p^{-3d}$ 量级的系数界与整系数插值权结合，所需采样点仅线性增长。这样也可在 $p=5$ 对接 [Gauss 双权极限](../jt2_gamma/limit.md)，得 $\gamma_\infty=-6H_*$。无需预设双变量差分商在退化素数处存在。
* [双变量精确式](exact.md) 另给出了一个证明及前述加强。$p=5$ 时 $z-1=-5$ 不可逆，借鉴同轮[秩五参数提升](../pi_residue/lifting.md)，先用[水平差分](horizontal.md)，再构造[二维商](singular.md)，最后[消去参数分母](lifting.md)。本族的二维商初等因子赋值为 $0,2$。

## 复算范围

在本目录运行 Python 3.10 以上标准库。

```sh
python3 -B -I verify.py | cmp verification.json -
```

[程序](verify.py) 中 WZ 多项式的 25 个网格点、用于通用素数的两个有理行列式、五个小素数的整化行列式和 $p=5$ 的二维商矩阵属于证明的有限代数核验。程序还验算了 25 个初始终止和作为检错，见[输出](verification.json)。

* `direct` 直接取整二项式，70 组 $p,d,m$ 同时检查 (1)、[W216 全层调和公式](../jt2_gamma/README.md) 和两种余差的直接关系。$N=p^d m$，输出两种余差均取模 $p^{4d+v}$，$v=v_p(b_N)$。两种基数的 $v$ 相同。
* `shifted` 在 50 组 $p,X,n$ 上先用有理数算[式 (19)](exact.md)（$d=1$）给出的 $L(X,n)$，再从双权和算式 (20) 的 $L(X,0)$。输出的后两项均取模 $p^{1+v_p(n)}$。
* `recurrence` 用项比分离单位与赋值，检查 185 个截断组合。包括 $p=5$ 的前七层，以及整除第一个通用行列式分子的 $43,389,1999$。计算到最大下标 $U$ 时，$v_p(b_j)\le3\lfloor\log_p(3U)\rfloor$ 由二项式阶乘计数给出。模数按最大 $4d$ 加这个上界选取。`harmonic` 为 $\varepsilon^d H_d\bmod p^d$，`extra_match` 记录 (1) 对更强模数 $p^{4d+v}$ 的符合性。$p=5,m=124,d=1$ 时 $v=9$。

每个摘要按程序所列的遍历顺序，将所有行作 `json.dumps(rows,separators=(',',':'))` 的 UTF-8 字节串后计算 SHA-256。各组算例有交集，不作独立样本计数。大范围复算不替代全称证明。

## 归属和边界

本稿为 `EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE` 的 WZ 方法延伸，沿用[整块转移](../jt2/powers.md)与[双向差分](../jt2_gamma/dual.md)。[原始任务](../../../../research_tasks/EMW59A_JT2_UR_NORM_JET_GEN3_20260920.md)的 $2t^2=1$、指定的 Legendre 系数和 Frobenius 位置属于另一组输入，原始端口的对应见 [W216 接口稿](../jt2/ports.md)。本篇不将负参数直接代入该接口，也不由同形余差认定原任务完成。所有等式保留完整的有符号系数、截断及端点。EM-DVR-3EFD0A 的 PORTABLE 作者研究，待独立审查，无正式领取、准入、状态操作或原生实验。未主张优先权。
