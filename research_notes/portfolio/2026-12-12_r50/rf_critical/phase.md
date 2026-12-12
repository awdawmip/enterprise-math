# 从一个取样方向得到全部循环方向

## 引理

设 $s\ge3$ 为奇数。令 $\mathcal K$ 为 $s$ 周期、均值为零的复向量空间，$S$ 为循环前移一格，$(Sp)_i=p_{i-1}$。$P=(I+S)/2$。设 $T$ 是 $\mathcal K$ 上原点处的解析映射芽，满足
$$
T(0)=0,\qquad T'(0)=P,\qquad T S=S T .
$$
给定趋向原点的两条轨道 $p_{t+1}=T(p_t)$、$q_{t+1}=T(q_t)$。用 $\mathcal I$ 表示沿联合轨道比任意几何级数都衰减得快的解析函数芽，即
$$
f\in\mathcal I\quad\Longleftrightarrow\quad
\forall\,0<r<1,\quad f(p_t,q_t)=o(r^t).
$$
则

1. 对每个 $f\in\mathcal I$，存在 $t_f$，使 $f(p_t,q_t)=0$ 对所有 $t\ge t_f$ 成立。
2. 若 $f\in\mathcal I$，则对每个整数 $j$，$f(S^jp,S^jq)$ 也属于 $\mathcal I$。特别地，对足够晚的每个 $t$ 和全部 $j$，有精确等式 $f(S^jp_t,S^jq_t)=0$。

引理针对解析函数芽，轨道可在实子空间上。下证只用有限矩阵、解析逆函数定理和两个标准局部代数事实。

## 一、下降快于任意几何级数便最终为零

设 $A=\mathbb C\{p,q\}$ 是选定线性坐标后的收敛幂级数环，极大理想为 $\mathfrak m$。有限变量的这一局部环是 Noether 环，见 Weierstrass 除法定理的标准推论。具体地，对变量个数归纳。任取非零理想中的一个非零元，作线性变换使它在末变量轴上的限制非零。由除法，模去这一元得到的商是少一个变量的收敛级数环上的有限模，故理想的像也是有限生成的。加回所选元即得有限生成。

令 $C f=f(Tp,Tq)$，$B f=f(Sp,Sq)$。$P$ 在 $\mathcal K$ 上的特征值为 $(1+\xi)/2$，其中 $\xi^s=1,\ \xi\ne1$。因 $s$ 奇，特征值全部非零，故 $C$ 为解析自同构。沿轨道处处有界的系数乘以 $\mathcal I$ 中元素仍在 $\mathcal I$，并且可作和，故 $\mathcal I$ 是理想。$C,C^{-1}$ 分别将轨道向后续和先前时刻移动一步，有限多项开头无关，因而二者都保持该理想。

令列向量 $g$ 列出 $\mathcal I$ 的有限多个生成元。若理想为零则结论直接成立。否则 $C^{-1}g=M g$，其中 $M$ 为解析函数矩阵。代入充分晚的 $(p_{t+1},q_{t+1})$，存在常量 $A_0\ge1$ 使
$$
\|g(p_t,q_t)\|\le A_0\|g(p_{t+1},q_{t+1})\|.
$$
反复使用此式，再选 $0<r<1/A_0$，可知左端必须为零。故全部生成元在充分晚的时刻同时消失，每个给定的理想元素也如此。

## 二、每个有限次数上，循环回拉都是迭代回拉的多项式

考察有限维空间 $A/\mathfrak m^k$，$k\ge1$。$B^s=I$，故空间按 $B$ 的特征值分解，且因 $C B=B C$，每个分量都为 $C$ 所保持。

在两份向量上都取 $S$ 的特征坐标，坐标的 $B$ 特征值记为 $\xi_i$。从而单项式 $x^\nu$ 的 $B$ 特征值为 $\prod_i \xi_i^{\nu_i}$。按总次数排列，该单项式经 $C$ 作用变为自身乘上
$$
\gamma_\nu=\prod_i\left(\frac{1+\xi_i}{2}\right)^{\nu_i}
$$
再加上更高次数项。关键在于
$$
\gamma_\nu\ne0,\qquad
\frac{\gamma_\nu}{\overline{\gamma_\nu}}=\prod_i \xi_i^{\nu_i}.
$$
所以不同 $B$ 特征分量上 $C$ 的特征值集合不交。三角矩阵虽可有重根，分量间的最小多项式仍两两互素。在每个分量上规定多项式模对应最小多项式的余数为该分量的 $B$ 特征值。由多项式中国剩余定理，存在同一个多项式 $W_k$ 使
$$
B=W_k(C)\qquad\text{在 } A/\mathfrak m^k\text{ 上}.
$$

## 三、回到收敛级数

对任意 $f\in\mathcal I$，上式和 $C\mathcal I=\mathcal I$ 意味着
$$
Bf\in\mathcal I+\mathfrak m^k\qquad(\text{每个 }k\ge1).
$$
用 Krull 交定理的局部形式。在 Noether 局部环上的有限模 $M$ 中，若理想 $\mathfrak a$ 包含于极大理想，则 $\bigcap_{k\ge1}\mathfrak a^k M=0$。这里 $M=A/\mathcal I$、$\mathfrak a=\mathfrak m$，故 $Bf\in\mathcal I$。重复作用且 $B^s=I$，再用第一节即得结论。只需同时处理 $s$ 个平移，故各自的起始时刻可统一取最大值。

为说明所用交定理的依据，令 $N=\bigcap_k\mathfrak a^k M$。次数分解的环 $\bigoplus_{k\ge0}\mathfrak a^k z^k$ 由有限个 $\mathfrak a$ 的生成元乘 $z$ 生成，按 Hilbert 基定理是 Noether 环。模 $\bigoplus_{k\ge0}\mathfrak a^k M z^k$ 为其有限模，故子模 $\bigoplus_{k\ge0}(\mathfrak a^k M\cap N) z^k$ 有限生成，可取齐次生成元。超过各生成元次数后，每层为 $\mathfrak a$ 乘前层，所以 $N=\mathfrak a N$。$N$ 有限生成，由 Nakayama 引理得 $N=0$。末步也可对生成元列写 $v=Dv$，其中 $D$ 各项在 $\mathfrak a$ 内。$\det(I-D)$ 是单位，故 $v=0$。
