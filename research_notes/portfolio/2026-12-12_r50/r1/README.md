# R284 联合残差在全部合法整数预算上非零

**作者证明及精确计算，待独立审查。** 对所有正整数 $d$ 及整数 $q\ge64$、$4q\ge d^2$，冻结的联合残差满足

$$
\boxed{C(q,d)\ne0.}
$$

这给出母题 `MP-R1-R284-INTEGER-NONZERO` 的全范围排除。由 [R284JR](../../../portable_direct/R284JR_GLOBAL_BUDGET_POLYNOMIAL_AND_INTEGER_ROOT_EXCLUSION_20261127.md) 的必要条件，原计数模型在此范围也没有 $qK=32/3$。实数预算可以有根。结论限于冻结的辅助算术问题，未作原生空间或动力学归属，也未作正式审查和状态变更。

[固定次数多项式与无界排除](arithmetic.md) · [有限证书及实根位置](certificates.md) · [复算入口](verify.py) · [运行结果](verification.json)

## 关键一步

令 $n=\lfloor d/3\rfloor$。若正整数预算 $q$ 是根，则 $q+1,\ldots,q+n$ 中所有大于 $4d+4$ 的素因子，**计入重数后的乘积**，都要整除同一个小整数 $N(q,d)$。在可能出现实根的区间内，$d\ge5000$ 时有

$$
140d^{15}<N(q,d)<400000d^{15}.
$$

取负预算 $q_0=-r$、$1\le r\le n$ 作代数代入。在这些点上，两个有限支撑恰好使卷积等于完整的双边二项式卷积，且端点项确切为零。Vandermonde 恒等式将 $r$ 个别取值的计算统一到一个固定次数多项式。对每个大素因子分别把 $-r$ 换回 $q$，便能把全部整除义务合并。原正预算处的端点和两个分支始终保留。

| 整数范围 | 用来排除零点的证据 |
|---|---|
| $1\le d\le80$ | 清分母多项式的前向差分与 70 对相邻整数 |
| $81\le d\le4999$ | 实根唯一性与 4919 对严格异号的相邻整数 |
| $5000\le d\le800000$ | 全带覆盖，每个预算可取九个大素数，乘积已大于 $N$ |
| $d\ge800000$ | 二项式的素因子质量与显式 Chebyshev 上界，覆盖全部更大预算 |

最后两行都在下述区间 $J_d$ 内计算。区间外用 [R284KC](../../../portable_direct/R284KC_CENTERED_SCALE_AND_REAL_UNIQUENESS_ONSET_20261128.md) 的实根位置。两行在 $d=800000$ 处重叠。

## 冻结定义

以下用 $u=q+d$、$m=2q+d$。对 $k=0,\ldots,d$，令 $l=d-k$ 且

$$
R_j(k)=\prod_{i=0}^{k-1}\frac{j-i}{j+i+3},\qquad
a_k=(k+1)(l+1)R_u(k)R_m(l),\qquad
b_k=(k+1)lR_u(k)R_m(l-1).
$$

$l=0$ 时直接取 $b_k=0$。记

$$
\begin{aligned}
V&=\sum_k a_k,\quad Q=\sum_k b_k,\quad
A=\sum_k\frac{(u-k)(u+k+2)}{2u(2u+1)}(a_k+b_k),\\
E&=\frac{R_u(d)q(2d+3)(m+2)}{2(2u+1)(4m+2)},\\
W&=A+E,\quad Z=qA+Q+V,\\
C(q,d)&=3q(4q+3d+1)^2WQ-32(3q+d+1)Z^2 .
\end{aligned}
$$

对 $d\ge600$，KC 对此完整残差的定理给出合法实区间里唯一的根，且根落在 $(4d^2/5,4d^2/3)$。以下用

$$
J_d=\left[\left\lceil\frac{4d^2}{5}\right\rceil,
           \left\lfloor\frac{4d^2}{3}\right\rfloor\right]\cap\mathbb Z.
$$

## 复算与依据

本目录用 Python 3.11、标准库及支持 `__int128` 的 C++17 编译器。以下指令顺序执行，临时编译文件在运行结束时释放。运行会核验并重放仓库内 [KC 的原始有理数证书](../../../portable_direct/R284KC_certificate.py)，无外部素数表、近似素数检测或网络输入。

```sh
python3 verify.py > /tmp/r284-check.json
cmp verification.json /tmp/r284-check.json
```

科学输入可在提交 `41423fa71e8363d49a95576783231840efbd24ae` 核对。

- [HA](../../../portable_direct/R284HA_BINOMIAL_PORT_MOMENTS_AND_DIAGONAL_CORRECTION_20261125.md) 给出二项式矩，[IX](../../../portable_direct/R284IX_BUDGET_PRIME_COMMON_CERTIFICATE_20261127.md) 在 $q=0$ 做过双边卷积。此处把双边卷积延至长达 $\lfloor d/3\rfloor$ 的非退化负整数段，提取跨整段共用的多项式。
- [JR](../../../portable_direct/R284JR_GLOBAL_BUDGET_POLYNOMIAL_AND_INTEGER_ROOT_EXCLUSION_20261127.md) 给出完整整数清分母式。[KA](../../../portable_direct/R284KA_EFFECTIVE_JOINT_SCALING_AND_FINITE_JET_REMAINDER_20261128.md)、[KC](../../../portable_direct/R284KC_CENTERED_SCALE_AND_REAL_UNIQUENESS_ONSET_20261128.md)、[KD](../../../portable_direct/R284KD_FINITE_BRIDGE_AND_MODULAR_FALLBACK_20261128.md) 给出实变量归一化、尾段定理和有限区间方法。这里沿用 KC 的解析估计及其精确证书，其余有限段重新计算。
- [NF](../../../portable_direct/R284NF_FACTORIAL_DENOMINATOR_AND_ENDPOINT_BRIDGE_20261201.md) 的相邻根桥已到 $d=5650$。[NH](../../../portable_direct/R284NH_INWARD_POLES_AND_QUARTIC_WITNESS_20261201.md) 和[后续逐阶提升](../../../portable_direct/2026-12-03_r3_r284_diagonal_padic_jet_52bafc53.md) 提供局部素数证据。本证明以 $5000$ 作为独立衔接点，不依赖这些局部证据覆盖全部预算。
