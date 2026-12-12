# 阶乘归一化与每个 $p^r-4$ 次的首位

本篇证明[定理一](README.md)。记 $[f]_j$ 为总次数 $j$ 的齐次部分，$z=1/64$，$\mathscr A=\mathbf Z_p\langle x,y\rangle$。

## 1. 差分方程和中心单位

采用[秩七双变量式 (1) 到 (4)](../pi_seven_residue/exact.md)，
$$
 \begin{aligned}
 A&=z(y+1/2)^3((y+1/2)^2-4x^2)^2,&
 B&=y^3(y^2-x^2)^2,\\
 w&=168y^3+76y^2+14y+1-16x^2(6y+1),&
 \mathcal D h&=A(x,y)h(x,y+1)-B(x,y)h(x,y),\\
 b_i(x,y)&=\prod_{j=0}^{i-1}\frac{A(x,y+j)}{B(x,y+j+1)},&
 F(x,y)&=\sum_{i=0}^{p-1}b_i(x,y)w(x,y+i).
 \end{aligned}
$$
$F$ 在原点的全部系数是 $p$ 进整数，因为分母只涉及 $1,\ldots,p-1$。前述结果给出 $L\in\mathscr A$ 和单位 $\phi\in1+p\mathscr A$，满足
$$
 p^7\mathcal D(\phi L)=\phi F(px,py)-\chi p^3 w .
\tag{7}
$$
$\phi,L$ 都关于 $x$ 偶，前者由下式可见，后者由 (7) 的唯一性。这里 $b_i(0,0)$ 是[原和](README.md)的 $b_i$。

写 $\eta=(-2,-2,0,0,0,2,2)$，$\theta=(-1,-1,0,0,0,1,1)$。[单位对数的离散原函数](../jt2_gamma/limit.md)满足 $J(0)=0$，$J(t)-J(t-1)=l(t)$，其中 $l(t)=\log(t^{p-1})/(p-1)$ 在单位上定义，非单位处取零。由[中心归一化](../pi_seven_residue/exact.md) 有
$$
 \log\phi=(p-1)y\log z+
 \sum_i J(-1/2+p(y+\eta_i x))-\sum_i J(p(y+\theta_i x)).
$$
$J(t)$ 与 $J(-1/2+t)$ 在 $t\in p\mathbf Z_p$ 上都是奇函数。将单位乘积按奇偶下标拆分给
$$
 J(-1/2+pt)=J(2pt)-J(pt)-2(p-1)t\,l(2).
$$
所以令 $P_n=(2^n-1)\sum_i(y+\eta_i x)^n-\sum_i(y+\theta_i x)^n$，得到
$$
 \log\phi^{-1}=20(p-1)l(2)y+
 \sum_{\substack{n\ge3\\n\ {\rm odd}}}
     p^n\frac{I_{1-n}}{n(n-1)}P_n ,
\qquad
 I_k=\lim_{s\to\infty}p^{-s}
      \sum_{\substack{1\le u\le p^s\\p\nmid u}} u^k .
\tag{8}
$$
本篇的 $I_k$ 是不带模四特征的单位平均值。对 (8) 中 $k=1-n$ 的极限，先将 $J(t+p^s)-J(t)$ 写成 $\sum_{u=1}^{p^s}l(t+u)$，求 $n-1$ 阶导数，在零点除以 $p^s$ 后取极限。各分支局部解析，而 $n$ 为奇数，故 $J^{(n)}(0)=-(n-2)!\, I_{1-n}$，即得 (8) 中的符号与常数。

**平均值的精度。** 对这些 $k$ 有
$$
 I_k\equiv p^{-1}\sum_{u=1}^{p-1}u^k\pmod p,
 \quad \nu(I_k)\ge-1,\quad
 p I_{1-p}\equiv-1\bmod p .
\tag{9}
$$
从第 $s$ 层到第 $s+1$ 层，将 $u$ 替成 $u+tp^s,\ 0\le t<p$。一次项的平均值增量为
$\tfrac{k(p-1)}2\sum_{u}u^{k-1}$，该和按模 $p^s$ 成对相消，因为 $k$ 偶。二次项中 $p^{-1}\sum_t t^2$ 整，贡献至少 $s$ 位。次数 $j\ge3$ 时即使平均损失一位，仍至少有 $(j-1)s-1\ge s$ 位。于是 (9) 成立。当 $p-1\nmid k$ 时，有限域单位的幂和为零模 $p$，故 $I_k$ 整。

## 2. 对数到指数

记
$$
 C_n=n!p^{-n}[\log\phi^{-1}]_n .
$$
每个 $C_n$ 系数都整。一次项来自 $20\log(2^{p-1})$，有 $C_1\equiv20q\,y\bmod p$。对奇数 $n\ge3$，有 $C_n=(n-2)! I_{1-n}P_n$。$n<p$ 时 $I_{1-n}$ 整。$n=p$ 时按 Frobenius 展开，因 $\sum\eta_i=\sum\theta_i=0$，所以 $P_p\equiv0\bmod p$。$n>p$ 的奇数满足 $n-2\ge p$，阶乘足以消去 (9) 中的一位分母。

对 $\phi^{\pm1}$，指数展开均给整系数
$$
 n!p^{-n}[\phi^{\pm1}]_n\in\mathbf Z_p[x,y].
$$
具体地，对 $\phi^{-1}$，该式左端等于对一个 $n$ 元集合的全部分划求和，每个分划贡献 $\prod_{B'} C_{|B'|}$，$B'$ 遍历其所有块。按每种块大小的个数分类，就得到指数展开中的阶乘因子。对 $\phi$ 将每个 $C_j$ 换成 $-C_j$ 即可。由 Legendre 计数，记 $\lambda=(p-2)/(p-1)$，对 $n\ge1$，
$$
 \nu([\phi^{\pm1}]_n)\ge n-\nu(n!)
  =\lambda n+\frac{s_p(n)}{p-1}\ge\lambda n+\frac1{p-1},
\tag{10}
$$
其中 $s_p(n)$ 是 $p$ 进数字和。

**精确子列。** 令 $n=p^r$，$r\ge1$，把分划的底集取为循环群 $\mathbf Z/n\mathbf Z$，由平移作用在分划上。非固定轨道的大小是 $p$ 的倍数，且轨道内权相同。一个平移不变的分划恰好是某个子群的所有陪集，因零所在的块对相减封闭，其他块由它平移得到。故
$$
 n!p^{-n}[\phi^{-1}]_n
    \equiv\sum_{a=0}^r C_{p^a}^{\,p^{r-a}}
    \equiv(C_1^p+C_p)^{p^{r-1}}\pmod p.
$$
这里 $a\ge2$ 时 $(p^a-2)!$ 至少含两位，故 $C_{p^a}\equiv0$。由 (9)、$(p-2)!\equiv1\bmod p$ 以及 $P_p\equiv0$，有
$$
 C_1^p+C_p\equiv20q\,y^p-P_p/p\equiv-D_p(x,y)\pmod p .
$$
确实，$P_p/p$ 的纯 $y$ 项系数是 $14q$。$x^{2j}$ 项用 $\binom{p}{2j}/p\equiv-1/(2j)\bmod p$，得到[主文](README.md)中的 $D_p$。每剥一层 $p$ 倍数，$n!$ 的单位部分模 $p$ 增加一个 $-1$ 因子，因每层有奇数个完整的非零剩余类组，故 $n!/p^{\nu(n!)}\equiv(-1)^r$。于是
$$
 p^{-n+\nu(n!)}[\phi^{-1}]_n
     \equiv(-1)^{r+1}D_p(x,y)^{p^{r-1}}\pmod p .
\tag{11}
$$

## 3. 移到差分原函数

写
$$
 Q=p^{-7}(F(px,py)-\chi p^3 w\phi^{-1}),\qquad
 h=\phi L,\qquad \mathcal D h=\phi Q.
$$
两者都由 (7) 整。把[主文](README.md)的 $B_p(k)$ 也用于整数 $k<0$，即
$$
 B_p(k)=\left\lceil\lambda(k+4)+\frac1{p-1}-4\right\rceil .
$$
当 $k\ge0$，$[Q]_{k+7}$ 中 $F$ 的贡献赋值至少 $k$，而 $w$ 总次数至多三，所配 $\phi^{-1}$ 的次数至少 $k+4$。代入 (10)，
$$
 \nu([Q]_{k+7})\ge B_p(k).
$$
$-7\le k<0$ 时由整性亦成立。乘回 $\phi$，次数 $i\ge1$ 的因子与 $[Q]_{k+7-i}$ 的乘积赋值至少
$$
 \lambda(k+4)+\frac1{p-1}-4+\frac1{p-1}.
\tag{12}
$$
因此 $\nu([\mathcal D h]_{k+7})\ge B_p(k)$。

对于任意正整数 $d$，若 $h\bmod p^d$ 非零，则
$$
 \deg(\mathcal D h\bmod p^d)=7+\deg(h\bmod p^d).
$$
因为最高齐次部分的乘数为
$$
 P=[A-B]_7=-\frac3{64}y^3(7y^2-4x^2)(3y^2-4x^2).
\tag{13}
$$
它在每个 $p\ge5$ 下都非零，包括 $p=7$。最高项系数若有公共 $p$ 因子，可先去掉它们再约化到有限域核对非零。因 $B_p(k)$ 单调，取 $d=B_p(k)>0$ 得 $\deg(h\bmod p^d)<k$，亦即 $\nu([h]_k)\ge B_p(k)$。乘回 $\phi^{-1}$ 时同样用 (12)，得 $\nu(L_k)\ge B_p(k)$。

## 4. 在临界次数比较首位

仍令 $n=p^r,\ k=n-4,\ e=B_p(k)$。这时
$$
 e=k-\nu(n!)=\lambda(k+4)+\frac1{p-1}-4,\qquad
 B_p(k+1)=e+1 .
$$
因此 (12) 严格大于 $e$，$\phi Q$ 与 $Q$ 的 $k+7$ 次部分模 $p^{e+1}$ 相同，$h$ 与 $L$ 的 $k$ 次部分亦同。$h$ 的更高次部分模 $p^{e+1}$ 都消失。故 (7) 在该次数上化为
$$
 P\,\frac{L_k}{p^e}
   \equiv-\chi [w]_3\, p^{-n+\nu(n!)}[\phi^{-1}]_n
       \pmod p .
$$
这里 $F$ 的贡献至少有 $k>e$ 位，$w$ 的低次部分所乘的 $\phi^{-1}$ 次数严格大于 $n$，由 (10) 也不贡献。由 $[w]_3=24y(7y^2-4x^2)$、(11)、(13)，在 $\mathbf F_p[x,y]$ 中消去非零因子即得[主文式 (2)](README.md)。这也证明该式的分母整除分子。$D_p$ 的 $x^2 y^{p-2}$ 系数等于 $-6\bmod p$，总是单位，故右边非零，赋值必达到 $e$。

本证明使用整个双变量最高齐次部分。在 $p=7$ 若提前置 $x=0$，(13) 会退化成零，因而不能作这一步消元。
