# Gourevitch 余差的精确收敛半径与 $p=1601$ 的例外

全篇 $p\ge5$ 为素数，$\chi=(-1)^{(p-1)/2}$，$\nu=v_p$，$q=q_p(2)=(2^{p-1}-1)/p$。取[秩七双变量余差](../pi_seven_residue/exact.md)的 $L\in\mathbf Z_p\langle x,y\rangle$，令 $L_k$ 为其总次数 $k$ 的齐次部分，$\ell(y)=L(0,y)$，$\nu(L_k)$ 指所有系数的最低赋值。对应的原始截断和标准化余差为
$$
 b_n=\frac{\binom{2n}{n}^7}{2^{20n}},\qquad
 W_M=\sum_{j<M} b_j(168j^3+76j^2+14j+1),
 \qquad
 \frac{W_{pM}-\chi p^3 W_M}{(pM)^7 b_{pM}}=\ell(M)
 \quad (M\ge1).
$$
因此 $\ell(0)$ 是原始标准化余差在 $M\to0$ 时的极限，见[特殊值式 (25)](../pi_seven_residue/value.md)。

## 1. 精确斜率

**定理一。** 对每个 $k\ge0$，
$$
 \boxed{\displaystyle
 \nu(L_k)\ge B_p(k):=k-\left\lfloor\frac{k+3}{p-1}\right\rfloor.}
\tag{1}
$$
每个 $r\ge1$ 的 $k=p^r-4$ 都取等。具体地，取
$$
 D_p(x,y)=-6q\,y^p
      -2\sum_{j=1}^{(p-1)/2}\frac{4^j-1}{j}\,x^{2j}y^{p-2j}
           \in\mathbf F_p[x,y].
$$
在上述次数上有
$$
 \boxed{\displaystyle
 \frac{L_{p^r-4}}{p^{B_p(p^r-4)}}\equiv
   (-1)^{r+1}\,512\chi\,
   \frac{D_p(x,y)^{p^{r-1}}}{y^2(3y^2-4x^2)}\pmod p .}
\tag{2}
$$
右端的商为多项式，且总是非零。特别地，这个次数的纯 $y$ 项归一化后为 $(-1)^r1024\chi q\bmod p$。

**定理二。** 取幂级数在原点的收敛半径，双变量时取两坐标同半径的开多圆盘。则
$$
 \boxed{\displaystyle
 R(L)=p^{(p-2)/(p-1)},\qquad
 R(\ell)=
 \begin{cases}
    p^{(p-2)/(p-1)},&2^{p-1}\not\equiv1\pmod{p^2},\\
    p,&2^{p-1}\equiv1\pmod{p^2}.
 \end{cases}}
\tag{3}
$$
第二支即基数 2 的 Wieferich 素数。在这一支，$\ell(t/p)$ 逐系数整，且其模 $p$ 级数是非有理二次代数函数。例子有 $1093,3511$。双变量半径在这两个素数上依旧由 (2) 控制。

[齐次估计](growth.md)用离散单位对数的导数控制全部系数，有限集合分划的循环平移动作给出无穷多个达到下界的次数。[标量半径](radius.md)用半步差分的交错单位积处理 (2) 的纯 $y$ 项消失的情形。

## 2. 下一位与特殊素数

对 $p\ge7$ 定义 $c_p=\ell'(0)/p\bmod p$。由 (1) 得
$$
 \ell(M)-\ell(0)\equiv p c_p M\pmod{p^{2+\nu(M)}} .
\tag{4}
$$
[低次公式](low.md)用有限域中的短积系数及单位逆幂和给出每个 $L_k/p^k\bmod p$（$0\le k\le p-6$），特别可求 $c_p$。例如 $p=7,11,13,17,19,23,29$ 时依次为 $5,10,5,4,4,14,20$。

**定理三。** 在 $7\le p\le1601$ 的素数中，恰有 $p=1601$ 满足 $c_p=0$。对 $p=1601$，有
$$
 \frac{L(x,y)-L(0,0)}{p^2}\equiv793y+306y^2+526x^2\pmod p .
\tag{5}
$$
存在唯一 $\alpha\in1499+p\mathbf Z_p$ 使 $\ell(\alpha)=\ell(0)$，且每个正整数 $M$ 满足
$$
 \boxed{\displaystyle
 \nu\bigg(\frac{W_{pM}-p^3 W_M}{(pM)^7 b_{pM}}-\ell(0)\bigg)
       =2+\nu(M)+\nu(M-\alpha).}
\tag{6}
$$
若遇到精确零值，则 $\nu(0)=+\infty$。这里多出一支的是相对极限值的误差。$p=1601$ 时 $\ell(0)\equiv1587\bmod p$，原标准化余差本身始终是单位。

[例外分支](exception.md)还给出双变量等值集在每层模 $p^s$ 的点数。关于 $c_p$ 的排查仅限上述有限区间，不推断更大素数的分布。

## 3. 复算与范围

使用 Python 3.10 以上标准库。
```sh
python3 -B -I verify.py | cmp verification.json -
```
[程序](verify.py)从原始二项式项比和插值重建 $\ell$，证明有限区间的结论和 (5) 中的数值。例外点计算另含水平逆平方和及低次公式复核。见[结果](verification.json)。定理一、二的无限范围来自解析证明。程序在若干素数与多个幂次作一致性检验。

本稿属于 `EM-PI-POWER-SPECTRAL-SELECTOR` 的 R50 知情作者研究，EM-DVR-3EFD0A，PORTABLE，待独立审查。对象见 [Zudilin，式 (31)](https://arxiv.org/pdf/0805.2788)、[Guillera，第 4.5 节](https://arxiv.org/pdf/2503.00570v1)。只处理 $p\ge5$，三进结果见[同轮双变量稿](../pi_three_full/README.md)。本文保留全部截断、分母与精确端项，无正式领取、准入、审查、状态变更或原生实验。
