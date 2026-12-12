# Gourevitch 三进余差的双变量精确因子与零极表

令 $\nu=v_3$，$z=1/64$，$(a)_n=\prod_{j=0}^{n-1}(a+j)$。采用[七参数 WZ 终止式](../pi_seven/wz.md)与[中心坐标](../pi_seven_residue/exact.md) $x=X,\ y=X+Y$。原和及参数固定为
$$
 \begin{aligned}
 w(x,y)&=168y^3+76y^2+14y+1-16x^2(6y+1),\\
 b_n(x,x)&=z^n\frac{(1/2-x)_n^2(1/2+x)_n^3(1/2+3x)_n^2}
 {(n!)^2(1+x)_n^3(1+2x)_n^2},\\
 W_M(x)&=\sum_{n=0}^{M-1} b_n(x,x)w(x,x+n).
 \end{aligned}
$$
采用[三进转移第 3 节](../pi_three_alt/transfer.md)的单位 $G(x)$，即
$$
 G(x)=\exp[5J(6x-1)-4J(3x-1/2)-2J(9x-1/2)],
 \qquad G(0)=1 ,
$$
$J(0)=0$，$J(t)-J(t-1)$ 在单位上为 $\tfrac12\log(t^2)$，其余为零。

## 1. 全参数公式

**定理。** 设 $M\ge1$ 是整数，$\mathscr A=\mathbf Z_3\langle x,y\rangle$。存在与 $M$ 无关、关于 $x$ 为偶的 $U\in\mathscr A$ 满足逐系数同余
$$
 \boxed{U(x,y)\equiv 4-3(x^2+y)\pmod9.}
\tag{1}
$$
令 $D_M(x)=W_{3M}(3x)+27G(x)W_M(x)$，则
$$
 \boxed{\displaystyle
 D_M(x)=3^8 M^2(M+x)^3(M+2x)^2\, b_{3M}(3x,3x)
 (M+x+1/2) U(x,M+x).}
\tag{2}
$$
(2) 是 $\mathbf Z_3$ 上的亚纯等式。有分母零点时先按分式消去，再取值或取主部。$x=0$ 时，$W_M=W_M(0)$ 给出 Gourevitch 原和，$b_n(0,0)=\binom{2n}{n}^7/2^{20n}$。此处 $U$ 使用 $b_{3M}(0,0)$ 作归一化，与[无参数精确赋值](../pi_three_alt/README.md)中使用 $c_M$ 的单位相差 $b_{3M}(0,0)/c_M$ 这一因子，精确地说 $U_{\rm old}(M)=U(0,M)b_{3M}(0,0)/c_M$。

置 $L(x,y)=3(y+1/2)U(x,y)$。由[水平式](horizontal.md)，令 $\chi_4$ 为模四奇特征，
$$
 I=\lim_{s\to\infty}\frac1{4\cdot3^s}
       \sum_{\substack{1\le j\le4\cdot3^s\\3\nmid j}}\chi_4(j)j^{-3}.
$$
则 $I/3\equiv4\bmod9$，且对全部 $M\ge1$，
$$
 \boxed{\displaystyle
 \nu\left(
 \frac{W_{3M}+27W_M}{(3M)^7 b_{3M}(0,0)}+16384\,I
 \right)=1+\nu(M).}
\tag{3}
$$
这给出到余差常数的准确误差阶。作为另一方向的结论，沿 $y=0$ 有
$$
 \nu\left(
 \frac{1024}{(3M)^2}
 \sum_{\substack{1\le j\le12M\\3\nmid j}}\chi_4(j)j^{-2}
 +16384\,I\right)=2+2\nu(M).
\tag{4}
$$
更一般地，若 $I_k$ 表示同一平均值将 $j^{-3}$ 换成 $j^k$ 后的极限，则
$$
 [x^{2r}]L(x,0)=-16384\cdot144^r I_{-3-2r},
 \qquad \nu([x^{2r}]L(x,0))=2r+\nu(2r+3)
 \quad (r\ge0).
$$
[水平式第 4 节](horizontal.md)还证明任意不同奇整数 $k,k'$ 有
$\nu(I_k/k-I_{k'}/k')=1+\nu(k-k')$。

## 2. 全部零点与极点

[双变量差分](analytic.md)给出单位 $\phi\in1+3\mathscr A$，满足 $b_{3M}(3x,3x)=G(x)\phi(x,M+x)b_M(x,x)$。把 (2) 中最后的下参消去，得到
$$
 D_M(x)=\frac{3^8 z^M\,G(x)\phi(x,M+x)U(x,M+x)}{((M-1)!)^2}
 \frac{(M+x+1/2)(1/2-x)_M^2(1/2+x)_M^3(1/2+3x)_M^2}
 {(1+x)_{M-1}^3(1+2x)_{M-1}^2}.
\tag{5}
$$
在 $1/2+3x+j$ 中，仅 $j=3r+1$ 时有圆盘内零点，此时为 $3(x+r+1/2)$。其余因子在圆盘上均为单位。故 $D_M$ 在 $\mathbf Z_3$ 上全部零极如下，正重数为零，负重数为极。方括号是条件的示性函数。

| 位置 $a$ | 下标 | 重数 $m_a$ |
|---|---|---|
| $r+1/2$ | $0\le r<M$ | $2$ |
| $-r-1/2$ | $0\le r<M$ | $3+2[3r+1<M]-2[2r+1<M]$ |
| $-M-1/2$ | 无 | $1$ |
| $-i$ | $1\le i<M$ | $-3-2[2i<M]$ |

对不在表中的 $x\in\mathbf Z_3$，逐项取赋值得
$$
 \nu D_M(x)=8-2\nu((M-1)!)+2\lfloor(M+1)/3\rfloor+
                       \sum_a m_a \nu(x-a).
$$
特别地，无参数式中 $2M+1$ 的额外赋值来自第三行随截断移动的单根。这里各类下标以整数计数，未把不同的根按其模 3 剩余类合并。

## 3. 证明和复算

1. [双变量差分](analytic.md) 把 $z^y$ 并入权，在双变量中以 $y$ 的幂次作差分除法。降幂步长可以为一，但每次更换奇偶性都会增加一位赋值。分母总损失因而至多 $n/3+O(\log n)$，小于系数衰减的 $n/2$。再用[三进六维商](../pi_three_alt/quotient.md)消去余式。
2. [有限证书与精确零点](certificate.md) 在 $108\times108$ 整数网格确定双变量原函数到模 $3^{14}$，并直接证明整条 $y=-1/2$ 是精确零集，得 (1)、(2)。
3. [水平式](horizontal.md) 将[同轮的水平 WZ](../pi_seven_residue/axis.md)用于 $p=3$，补上奇异分母与单射的检验，确定 (3)、(4)。

使用 Python 3.10 以上标准库，运行
```sh
python3 -B -I verify.py | cmp verification.json -
```
[程序](verify.py)的 `divide` 连同尾界用于证明。另用 252 组非负整数、半整数参数与截断复算 (2)，其中 75 组端项为零，其余 177 组比较原函数到 14 位。负参数取 $M=1,\ldots,12$，逐项核对 $x=-M$ 处消去分母后的赋值和 $x=-M-1/2$ 处的精确零值，使用 $G(-x)=1/G(x)$。此式由 $J(6x-1)=J(6x)$ 及两组奇函数反射得到。再对 81 个正整数复算水平式，核对 26 个正负奇次矩的两两差和 $s=7$ 的原点值。见[输出](verification.json)。这些原式检验仅作检错。

本稿属于 `EM-PI-POWER-SPECTRAL-SELECTOR` 的 R50 知情作者研究，EM-DVR-3EFD0A，PORTABLE，待独立审查。对象见 [Zudilin，式 (31)](https://arxiv.org/pdf/0805.2788) 和 [Guillera，第 4.5 节](https://arxiv.org/pdf/2503.00570v1)。本篇仅处理 $p=3$。有限和保留原参数、完整端项和单位因子。无正式领取、准入、审查、状态变更或原生实验。
