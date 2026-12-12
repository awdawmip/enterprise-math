# 主行延拓中的零点与可能抵消

## 从局部式到全带

按 [原稿的约定](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L560-L620)，取 $F=\mathbf Q(\sqrt{-3})$，有限阶射线特征 $\eta$ 及固定删去集 $S$。它包含 $6$ 以上的素理想和整个有限表示的坏素理想。以下 $p\notin S$ 表示素理想，$Q=Np$，$\pi_p$ 是模 $3$ 归一的生成元，$\alpha=\pi_p/\sqrt Q$。令
$$
 h=Q^{-1},\quad d=\eta(p)Q^{-x},\quad
 \psi(p)=\bar\alpha^6\eta(p)^6,\quad
 R=\psi(p)Q^{3-6x},\quad y=hR,\quad
 X_p=1-(1-h)d-y .
$$
在 [原稿引理 local-euler](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L3970-L4057) 取 $u=w=1,z=1/6$，即 $j=0,\rho=1,V=W=h,D=d$。代入得
$$
 P^*=\frac{R-hd-d+hR}{1-R}
     =\frac{(1+h)(R-d)}{1-R},\qquad
 P=\frac{1+h}{1-h}+P^*,
\qquad
 H_p(x)=\frac{(1-h^2)X_p}{(1-d)(1-R)}.
$$
本文以末式定义 $H_\eta=\prod_{p\notin S}H_p$，始于 $\Re x>2/3$，其中单个 $d$ 项在商中相消。将结论用于原稿须保留上述输入。

为便于计数，重写 [EM-DIRECT-0C386E 的有限抽取，§3](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-02_r1_oai003_euler_necklace_9449fdde.md)。以 $M(a,b)$ 记含 $a,b$ 个两类字母的本原循环词数，$a,b\ge0$ 且 $a+b>0$。按最小周期分拆所有线性词即得
$$
 \frac{\binom{a+b}{a}}{a+b}=\sum_{k\mid\gcd(a,b)}\frac{M(a/k,b/k)}k .
$$
右侧正是形式乘积 $\prod (1-d^ay^b)^{M(a,b)}$ 取负对数的对应系数。故乘积等于 $1-d-y$。纯项只有 $(1,0),(0,1)$ 各一次。令 $D_n$ 为总次至 $n$ 的部分乘积，$C_n$ 为其中 $b\ge1,M(a,b)>0$ 的指标。取 $\sigma_0>1/3$ 和
$(n+1)\min(\sigma_0,6\sigma_0-2)>1$，$n\ge1$。在 $\Re x\ge\sigma_0$ 上，$D_n$ 无零，大 $Q$ 一致地有
$$
 E_{p,n}=\frac{X_p}{D_n}
 =1+O_n\left(Q^{-1-\sigma_0}+
             (Q^{-\sigma_0}+Q^{2-6\sigma_0})^{n+1}\right).
$$
这里直接保留 $hd$ 在分子中，未另抽 $L^S(x+1,\eta)$。用 $L^S$ 表示删去 $S$ 的有限 Hecke $L$ 函数，可得
$$
 H_\eta(x)=
 \frac{L^S(6x-3,\psi)}{\zeta_F^S(2)}
 \prod_{(a,b)\in C_n} L^S((a+6b)x-2b,\eta^a\psi^b)^{-M(a,b)}
 \prod_{p\notin S} E_{p,n}(x).                                      \tag{1}
$$
最后的乘积正规绝对收敛，大素理想尾积无零，每个小素理想保留原分子零点。每个 $\eta^a\psi^b$ 的角指标是 $-6b$，非零。六次幂消去生成元的单位歧义且在有限处无分歧，故有限导子均有界。用经典 Hecke 延拓，式 (1) 先在初始重叠域由欧拉积成立，再由唯一性给出全 $\Re x>1/3$ 的亚纯延拓。不同 $n$ 仅用于局部表出，无需对无限多个 $L$ 函数取积。

## 哪些点要扣除

只看开带
$$
 \mathcal D=\{1/3<\Re x<5/13\}.
$$
分子参数 $6x-3$ 实部在 $(-1,0)$ 内。此处原始 $L$ 由函数方程、$\Gamma(s+3)$ 及右半平面欧拉积知无零。所有删因子仅可能在相应参数实部为零处有零。分母参数实部等于
$$
 \frac a3+(a+6b)(\Re x-1/3)>0.
$$
故在 $\mathcal D$ 内有精确的带符号阶数式
$$
 \operatorname{ord}_x H_\eta=
 \sum_{p\notin S} \mathbf 1_{X_p(x)=0}
 -
 \sum_{(a,b)\in C_n} M(a,b)\,m_{\eta^a\psi^b}((a+6b)x-2b),            \tag{2}
$$
其中 $m_\chi$ 为原始 $L$ 零阶，$n$ 按任意 $1/3<\sigma_0<\Re x$ 选取。局部根的单性如下。写
$$
 z=\eta(p)\bar\alpha Q^{1/3-x},\quad
 \epsilon=(1-Q^{-1})Q^{-1/3},
 \qquad X_p=1-z^6-\epsilon\alpha z .
$$
若与导数同时为零则 $z^6=-1/5$，$\epsilon=6\cdot 5^{-5/6}>1$，矛盾。且根非零，变量代换导数非零。

设 $0<\Delta<5/13-1/3$，$B=1/\Delta$，限制 $\Re x>1/3+\Delta$，高度 $t=\Im x$ 落在中心 $t_*$、长度至多 $A$ 的区间内。式 (2) 第二和可能非零的通道只剩 $a=0,1,2$ 及 $b\le B/6$。对每个通道，参数虚部窗长度 $O_A(b)$。由 [单位高窗零点界](hecke.md)，这些通道的零点位置总数至多
$$
 O_{A,\eta,S}\big(B^2\log(3+B(1+|t_*|))\big).                     \tag{3}
$$
这里按位置取并集，故无须乘 $M(a,b)$。后者可能随 $b$ 增大，例如 $M(2,b)=\lceil b/2\rceil$。为使 (3) 真能控制损失，还要估每个位置上第一和的大小。

## 每个位置至多两个局部零点

先看同一有理素数 $\ell$。写
$$
 Z=Q^{-x},\quad A_p=(1-h)\eta(p),\quad
 B_p=\bar\pi_p^{\,6}\eta(p)^6/Q,\qquad X_p=1-A_p Z-B_p Z^6.
$$
所有系数代数，故 $X_p=0$ 蕴含 $Z$ 和 $\ell^{-x}$ 代数。用延拓到代数数的赋值 $v$，归一 $v(\ell)=1$。

* 若 $\ell$ 分裂，$Q=\ell$，取 $v$ 在 $p$ 上，$v(A_p)=v(B_p)=-1$。三个和项的最小赋值必须至少取两次，故 $v(Z)=0$ 或 $1$。这已排除正有理 $x$。若共轭素理想 $p'$ 在同一 $x$ 处也给零，$v(A_{p'})=-1,v(B_{p'})=5$，于是只可能 $v(Z)=1$。两个方程相减迫使 $v(\eta(p)-\eta(p'))=5$，因为 $v(B_p-B_{p'})=-1$。但两个相等的单位根之差赋值无限，不同的单位根之差赋值至多 $1/(\ell-1)$。后一事实可直接对比二项展开。若 $v(u-1)>1/(\ell-1)$ 且 $u\ne1$，取素于 $\ell$ 的正整数次幂保持该赋值，取 $\ell$ 次幂使其恰增 $1$，有限次后均不可能达到无穷。
* 若 $\ell$ 惰性，只有一个素理想，$Q=\ell^2$，$v(A_p)=-2,v(B_p)=4$。对 $\mathcal D$ 中的有理 $x$，三个赋值为 $0,-2-2x,4-12x$，中项严格最小，也不可能。分歧素理想已删。

因此每个有理素数至多贡献一次，且发生时 $x\notin\mathbf Q$。若有三个不同的有理素数，则它们的 $-x$ 次幂都代数，违反下节的六指数特例。于是式 (2) 的第一和逐点至多 $2$。从任何所选局部零点子族出发，取全局正零阶时至多损失 (3) 的两倍。这也给出不同位置数至少为总正重数的一半。

## 六指数特例的证明

设不同有理素数 $p_1,p_2,p_3$ 及 $\xi\notin\mathbf Q$ 满足 $p_i^\xi$ 全部代数，正实底数取实对数。取同时包含这些代数数的数域 $K$，次数 $d$。对大整数 $M$ 取 $L=\lceil C M^{3/2}\rceil$，$C^2>2d$，构造
$$
 f(s)=\sum_{0\le a,b<L} c_{ab}\exp((a+b\xi)s),\qquad
 T_N=\left\{\sum_{i=1}^3 u_i\log p_i:\ 0\le u_i<N,\ u_i\in\mathbf Z\right\}.
$$
由唯一分解 $|T_N|=N^3$。在 $T_N$ 上每项指数值均在 $K$ 中。固定一个正整数 $D$ 使各 $Dp_i^\xi$ 为代数整数，乘上公分母 $D^{3LN}$ 后每项为代数整数，各嵌入下模至多 $\exp(C_0 LN)$，某个固定整基中的坐标也满足这种界。

在 $[0,\lfloor\exp(C_1 LM)\rfloor]$ 中独立选各整数 $c_{ab}$。所有 $T_M$ 上清分母的值组成的坐标向量数至多
$\exp(d M^3(C_1+C_2)LM)$，其中 $C_2$ 吸收 $L^2$ 项求和、符号和取整，与 $C_1$ 无关。系数向量数至少 $\exp(C_1 L^2 LM)$。取 $C_1$ 足够大，由抽屉原理作差，得到非全零系数，模至多 $\exp(C_1 LM)$，使 $f$ 在 $T_M$ 全消失。不同 $(a,b)$ 的指数互异，零点处取前 $L^2$ 阶次的导数（从零阶起）给可逆 Vandermonde 矩阵，故 $f$ 非恒零。

令 $A=\log(p_1p_2p_3)$。若 $f$ 在 $T_N$ 全消失，$N\ge M$，则以 $0$ 为中心、半径 $8AN$ 的圆周上 $|f|\le\exp(C_3 LN)$。除去 $\prod_{s_0\in T_N}(s-s_0)$ 后用最大模原理，在 $|s|\le2AN$ 上得
$$
 |f(s)|\le \exp(C_3 LN)(3/7)^{N^3}.
$$
而 $T_{2N}$ 上非零值由清分母后的非零整数范数知模至少 $\exp(-C_4 LN)$。对充分大 $M$，$N^2/L$ 一致趋于无穷，故 $f$ 在 $T_{2N}$ 也全消失。反复加倍再用同一最大模界，使任意固定 $s$ 上 $f(s)=0$，矛盾。
