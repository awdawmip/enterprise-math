# 从有限高度到窗宽的改进充分条件

本页证明[主文 (2)、(3)](README.md)。保留[端点矩估计](edge.md)的 $E=\exp(e^L+2L)$、固定常数 $c_0$、$M=\lceil c_0 E\rceil$ 及乘子 $h_1$。取
$$
 H_0=\frac{256c_0 E e^L}{L},\qquad
 a=e^{-L},\qquad c=\frac L2 e^{-L},\qquad
 A=L+a,\quad C=L+c,\quad J=L+a+c.
$$
假定验证高度 $H\ge H_0$，即主文 (2) 中取 $C_1=\log(256c_0)$。当 $L$ 充分大，$H_0\ge e^{5\max(A,C)}$，可用[有限高度下的素数平移上界](../weil/prime_norm.md)及上述端点矩的第 2 节。由端点矩证明的 (6)、(7) 与最后的带内估计，在主文引理中有
$$
 \kappa=1,\qquad h_1(t)\ge\exp\big(-(16c_0+o(1))LE\big)
 \quad(t\in\mathbb R),\qquad
 |h_1(z)|\le2\quad (|\Im z|\le1/2).
$$

## 1. 第二个乘子

取 $b=2/H_0$，$N=\lfloor c/b\rfloor$，$m=\lfloor N/2\rfloor$。则
$$
 N=(64c_0+o(1))E,\qquad m=(32c_0+o(1))E.
$$
令 $s(z)=\sin(bz)/(bz)$，在 0 处取 1，$v=1-s^2$，并令
$$
 h_2(z)=\sum_{j=m}^N\binom Nj v(z)^j s(z)^{2(N-j)}.
$$
在实轴 $0\le h_2\le1$。如[原二项式构造](../weil/README.md)第 3 节所示，$h_2G$ 的反变换支撑在 $[-2C,2C]$，并且在几何侧可分解成支撑于 $[-C,C]$ 的分量的变换模方。具体地，$s$ 对应 $[-b,b]$ 的均匀概率，$v$ 对应对两个独立同分布均匀变量 $U,V$ 取 $\sqrt 2\sin(z(U-V)/2)$ 的实轴模方平均。每个 $j$ 取 $j$ 个独立的正弦因子，与 $s^{N-j}F$ 相乘，位移总开销至多 $Nb\le c$。原点至少有 $j\ge m$ 阶零。因此每个分量都有前 $m$ 个零矩。

用[素数幂平移范数 (15)](../weil/prime_norm.md)，在大窗取
$$
 R_2=e^C+2C+1,\qquad
 D_0=R_2+2,\qquad T_2=2\pi e^{D_0+1}.
$$
这样平移项至少为 $-R_2 Z_2$，$D(t)\ge D_0$ 在 $|t|\ge T_2$ 成立。两极点仍取 Taylor 多项式，此次用 $m-1$ 次。余项给出主文中的
$$
 \beta_2=4C e^C\left(\frac{(C/2)^m}{m!}\right)^2=o(1).
$$

## 2. 低频和高处的不同估计

因 $e^C=e^L+L/2+o(1)$，
$$
 \log T_2=e^L+2L+L/2+O(1),\qquad
 \frac{T_2}{H_0}=O(Le^{-L/2}).
$$
在 $|t|\le T_2$，$v(t)\le (bt)^2/3$，由 $1-\cos u\le u^2/2$ 和均匀变量的方差即得。故
$$
 h_2(t)\le 2^N\big((bT_2)^2/3\big)^m
 \le \exp\big(-(32c_0+o(1))LE\big).
$$
用 $h_1$ 的实轴下界可取 $\lambda=\exp(-10c_0 LE)$。这一步消耗了大窗伽马门槛相对小窗约 $e^{L/2}$ 的增长，仍有足够的频率间隔压制低频部分。

在 $|\gamma|=|\Re z|\ge H_0,\ |\Im z|\le1/2$ 上，记 $B=|s(z)|^2$。有
$$
 B\le\frac{\cosh^2(b/2)}{(b\gamma)^2}
 \le0.26(H_0/|\gamma|)^2,\qquad
 |v(z)|\le (1-B)(1+O(b^2)).
$$
第二式用 $|v|^2=(1-B)^2+4(\Im s)^2$ 及 $|\Im s|\le b$。因 $N b^2=o(1)$，对所有 $0\le j<m$ 一致有
$$
 |v(z)^j s(z)^{2(N-j)}|
 \le (1+o(1))B(1-B)^j B^{N-1-j}
 \le (1+o(1))B[B(1-B)]^{(N-1)/2}.
$$
最后用 $j\le(N-1)/2$ 及 $B\le1-B$。补足二项式，$4B(1-B)<0.9^2$ 给
$$
 |1-h_2(z)|\le (2+o(1))B(0.9)^{N-1}.
$$
选 $\delta=e^{-2L}$。带上 $1-\delta h_1$ 后，主文引理可取 $d=2(0.9)^{N-1}$，故 $\eta=o(1)$，因 $\log(H_0)=O(e^L)=o(N)$。

## 3. 合并

$\delta D_0+\delta J e^J=o(1)$，$(D_0+7)\lambda=o(\delta)$。由主文 (4) 得
$$
 Q(f)\ge\tfrac12\delta Z_1+Z_2
 \ge\exp\big(-(16c_0+o(1))LE\big)
$$
对光滑、范数为 1 的 $f$ 一致成立。这里 $Z_1$ 直接以 $h_1$ 的实轴下界和 Plancherel 估计。取 $C_2=17c_0$，恢复范数和形式域，即得主文 (3)。

例如在相应零点条件下，令 $\ell=\log\log H$，当 $H$ 充分大时可取
$$
 L=\ell-\frac{3\ell-\log\ell+C_1+1}{\log H}.
$$
将其代回 $e^L+3L-\log L+C_1$ 得 $\log H-1+o(1)$。这是充分条件的一次反解。若要进一步减小高度代价，需要改善每个位置的频率下界，或给出能在 $T_2$ 更靠近 $H_0$ 时仍压制低频的第二乘子。本文未给出必要条件。
