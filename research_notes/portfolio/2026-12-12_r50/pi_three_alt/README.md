# Gourevitch 秩七截断在 $p=3$ 的精确赋值

记
$$
 c_n=\left(\frac{\binom{2n}n}{4^n}\right)^7,\qquad
 b_n=64^{-n}c_n=\frac{\binom{2n}n^7}{2^{20n}},\qquad
 w_0(n)=168n^3+76n^2+14n+1,\qquad
 W_N=\sum_{n=0}^{N-1} b_n w_0(n).
$$
写 $\nu=v_3$。以下给出全体正整数截断上的精确答案。

**定理。** 任意整数 $M\ge1$，
$$
 \boxed{\displaystyle
 \nu(W_{3M}+27W_M)=8+7\nu(M)+7\nu\binom{2M}{M}+\nu(2M+1).}
\tag{1}
$$
更精确地，存在 $U\in 1+3\mathbf Z_3\langle Y\rangle$ 满足
$$
 \boxed{\displaystyle W_{3M}+27W_M=
     3^8 M^7 c_M(M+1/2)\,U(M).}
\tag{2}
$$
这里 $\mathbf Z_3\langle Y\rangle$ 的系数整且随次数趋于零。因 $U$ 模 3 恒等于 1，(2) 还确定了抽出这些因子后的首位。特别地，若 $d\ge2,\ m\ge1$，
$$
 \nu(W_{3^d m}+27W_{3^{d-1}m})=
      7d+1+7\nu(m)+7\nu\binom{2m}{m}.
$$
因为 $M=3^{d-1}m$ 时 $2M+1$ 是单位，且乘以 3 不改变中央二项式的 3 进赋值。$d=1,m=1$ 则有 $\nu(W_3+27W_1)=9$。这里的正号来自 $(-1)^{(3-1)/2}=-1$。

## 证明结构

1. [终止和与整块转移](transfer.md) 把 $z=1/64$ 吸收到权 $z^Y w$ 中，保留原和的精确取值。令 $\mathcal K$ 为全部终止泛函的公共核。一阶余差属于 $\mathcal K$。
2. [公共核的六位收缩](kernel.md) 将整块单位积移到泛函一侧，得到 25 条有理等式。由[整数矩阵](witness.json)可验，三项分块每次迭代在 $\mathcal K$ 中增加至少六个因子 3。这里没有假定能增加七个。
3. [奇偶分离的六维商](quotient.md) 在 $X=0$ 处处理基数一的差分。输入基 $(Y-1/4)^j$ 与输出基 $(Y+1/4)^j$ 将降幂步长从一变为二，分母累计损失至多 $n/4+O(\log n)$。低维商转移的逆矩阵迭代每步平均至多损失 $11/2$ 位，故六位收缩已排除全部余项。
4. [有限精度与精确零点](certificate.md) 用带尾界的 128 点插值确定特征多项式所需系数，以及差分原函数 $h/3^8\bmod3$。在 $Y=-1/2$ 处，三项内和恰好只剩两项，可精确证明 $h(-1/2)=0$。这一步决定了 (1) 中的 $\nu(2M+1)$，无需把一个数值逼近的零点当成精确解。

## 复算

本目录使用 Python 3.10 以上标准库。

```sh
python3 -B -I verify.py --witness | cmp witness.json -
python3 -B -I verify.py | cmp verification.json -
```

[程序](verify.py)先从带参数短积生成整数行，构造并直接检验 21 行证书。第二个命令还从短积比计算六维商的转移矩阵、特征多项式和差分原函数的系数，见[结果](verification.json)。这些有限代数计算和各自的精度证明一起用于定理。

另有 118 个正整数 $M$ 的原和复算。程序直接分离每一步的单位和 3 进赋值，逐项累加到最大截断 $3^{11}$。对 $M\le100$ 还用整二项式独立求和。每处同时检验精确赋值与 $h(M)\bmod3^{24}$，最后一列是后者。工作模数为 $3^{24+15s}$，其中 $s=\lfloor\log_3(6\max M+1)\rfloor$，因为 $\nu(M),\nu\binom{2M}M,\nu(2M+1)$ 均至多 $s$。摘要用 `json.dumps(rows,separators=(',',':'))` 的 UTF-8 字节串按 $M$ 升序计算 SHA-256。该组复算只作检错。

| $M$ | $\nu(M)$ | $7\nu\binom{2M}M$ | $\nu(2M+1)$ | 左侧赋值 |
|---:|---:|---:|---:|---:|
|1|0|0|1|9|
|2|0|7|0|15|
|3|1|0|0|15|
|29524|0|0|10|18|
|59048|0|70|0|78|
|59049|10|0|0|78|

## 来源与边界

母题 `EM-PI-POWER-SPECTRAL-SELECTOR`。对象见 [Zudilin，式 (31)](https://arxiv.org/pdf/0805.2788)、[#1195 CP31 的 D 节](https://github.com/awdawmip/enterprise-math/issues/1195#issuecomment-5576753904)及[同轮秩七有限精度稿](../pi_power/rank7.md)。本文使用[同组的七参数 WZ 终止等式](../pi_seven/wz.md)，并借鉴[秩五奇异商](../pi_residue/singular.md)的去基数方法。保留分母、原权、两个截断和完整端项。此篇只针对 $p=3$，不依赖实数级数求值，未将结论自动推广至其他素数。归属 EM-DVR-3EFD0A 的 PORTABLE 作者研究，待独立审查。无正式领取、审查、准入、状态变更或原生实验。
