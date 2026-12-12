# 秩七余差的一阶导数、混合调和矩与二阶误差

以下 $p$ 是任意奇素数，$\nu=v_p$。写 $\epsilon$ 为模四奇特征，$\chi=\epsilon(p)$，并置
$$
 b_n=\frac{\binom{2n}{n}^7}{2^{20n}},\qquad
 W_M=\sum_{j<M} b_j(168j^3+76j^2+14j+1),\qquad
 \ell(M)=\frac{W_{pM}-\chi p^3 W_M}{(pM)^7 b_{pM}}
 \quad(M\ge1).
$$
由[五及以上素数的双变量余差](../pi_seven_residue/exact.md)及[三进双变量稿](../pi_three_full/analytic.md)，在中心坐标 $x=X,\ y=X+Y$ 下有 $L\in\mathbf Z_p\langle x,y\rangle$，关于 $x$ 为偶函数，且 $\ell(y)=L(0,y)$。本篇同时求出 $L_y(x,0)$ 和全部 $[x^{2j}y]L$ 的调和表示，并给出更高混合系数的有限求法。

## 1. 有限调和式

对正整数 $v$ 置
$$
 \beta(v)=\begin{cases}
    -16,&v\equiv0\bmod4,\\
      8,&v\equiv1,3\bmod4,\\
      0,&v\equiv2\bmod4,
 \end{cases}
 \qquad \gamma=-20\log(2^{p-1}).
$$
定义
$$
 \begin{aligned}
 A(v)&=\sum_{\substack{1\le u\le v\\p\nmid u}}\epsilon(u)u^{-2},&
 V(v)&=\sum_{\substack{1\le u\le v\\p\nmid u}}\beta(u)u^{-1},\\
 A^*(v)&=\frac{A(v)+A(v-1)}2,&
 K(v)&=-\frac{\beta(v)}v A^*(v)
        +\mathbf1_{p\mid v}\frac{\epsilon(v)}{v^2}
              \left(V(v)+\frac{\gamma}{p}\right).
 \end{aligned}
\tag{1}
$$
空和取零。此处出现的 $1/v,1/v^2$ 允许含 $p$ 的分母。

**定理一。** 对任意正整数 $m$，
$$
 \boxed{\displaystyle
 m^2 L_y(m,0)+2m L(m,0)
        =\frac{1024}{p}\sum_{v=1}^{4pm} K(v),\qquad
 L(m,0)=\frac{1024}{(pm)^2} A(4pm).}
\tag{2}
$$
第一式从水平 WZ 的一阶展开得到，第二式沿用已有的水平逆平方和。推导见[消去两个尺度的交叉项](finite.md)。

## 2. 特殊值与全部一次混合系数

沿每个模四剩余类，$K$ 延拓为 $\mathbf Z_p$ 上局部解析函数。在 $v=0$ 附近两个显式极点逐点相消。记 $K^{(r)}$ 为保持模四分支的导数，置
$$
 D_r=\lim_{s\to\infty}\frac1{4p^s}\sum_{v=1}^{4p^s}K^{(r)}(v),
 \qquad
 I_k=\lim_{s\to\infty}\frac1{4p^s}
       \sum_{\substack{1\le v\le4p^s\\p\nmid v}}\epsilon(v)v^k .
$$

**定理二。** 对每个 $j\ge0$，
$$
 \boxed{\displaystyle
 [x^{2j}y]L(x,y)
       =\frac{1024}{p}\frac{(4p)^{2j+2}}{(2j+2)!}D_{2j+1},
 \qquad D_{2j}=-8(2j+1)!\,I_{-3-2j}.}
\tag{3}
$$
尤其 $\ell(0)=-16384 I_{-3}$，$\ell'(0)=8192p D_1$。$D_1$ 由 (1) 的混合调和和确定，不预设可化为单个 Dirichlet 特殊值。证明见[局部解析和取矩](moments.md)。

## 3. 去掉常数项与一次项之后

对 $M\ge1$ 记
$$
 E_p(M)=\frac{W_{pM}-\chi p^3 W_M}{(pM)^7 b_{pM}}
                   +16384 I_{-3}-8192p M D_1 .
$$
**定理三。** 对所有奇素数，$\nu(E_p(M))\ge2+2\nu(M)$。在 $3\le p\le1601$ 的奇素数中，除了 $7,23,1597$，每个 $M$ 都取等。其余三种情形各有唯一的额外根 $\rho_p\in\mathbf Z_p^\times$，使得
$$
 \boxed{\nu(E_p(M))=e_p+2\nu(M)+\nu(M-\rho_p).}
\tag{4}
$$

| $p$ | $e_p$ | $\rho_p\bmod p$ | $\rho_p\bmod p^2$ |
|---:|---:|---:|---:|
|7|2|1|15|
|23|3|5|281|
|1597|3|1182|1202126|

约定 $\nu(0)=+\infty$。这些额外根针对同时去掉常数与一次项的误差。[仅去掉常数项的 $1601$ 分支](../pi_seven_symbol/exception.md)对应另一种误差。有限区间的分类未向更大素数外推。

[有限精度算法](algorithm.md)证明定理三，并给出任意 $[x^a y^b]L$ 的递归计算和各步所需精度。使用 Python 3.10 以上标准库，运行
```sh
python3 -B -I verify.py | cmp verification.json -
```
[程序](verify.py)与[输出](verification.json)中 `screen` 和 `roots` 的有限数值用于定理三。`mixed` 在四个素数的十二组参数下用原始含参截断和独立的水平消元双向核对 $0\le b\le5$ 的 $[y^b]L(m,y)$，另检验 36 个精确有理等式。

本稿属于 `EM-PI-POWER-SPECTRAL-SELECTOR` 的 R50 知情作者研究，EM-DVR-3EFD0A，PORTABLE，待独立审查。原对象见 [Zudilin，式 (31)](https://arxiv.org/pdf/0805.2788)、[Guillera，第 4.5 节](https://arxiv.org/pdf/2503.00570v1)。保留原始上下参数、截断和完整端项。无正式领取、准入、审查、状态变更或原生实验。
