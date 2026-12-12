# 离散校正的全阶估计

## 1. 先截断再作差

记 $w_N(u)=N^{-2}-(N+u)^{-2}$。按[既有单格恒等式](../../../RH_ROAD_AUDIT_20260909/RETURN.md)，在 [本文记号](README.md) 下，
$$
C_X(a):=D_a(X)-Q_a(X)
=\sum_{N=1}^X\int_0^1 E_a(N+u)^2w_N(u)\,du
-c_a^2\left(1+\frac1{12}\sum_{N=1}^X N^{-2}\right).
\tag{13}
$$
这是 $E_a(N+u)=B_{a,N}+c_a(1/2-u)$ 展开无权平方积分后得到的精确等式，包含 $(0,1)$ 的 $c_a^2$。把 $c_0$ 定为零，则 $E_0$ 恒为零。即使两种无穷能量都发散，右边仍有独立的极限。

## 2. 无条件的统一导数界

用经典 Vinogradov–Korobov 型 Möbius 求和界
$$
M(x)=\sum_{n\le x}\mu(n)\ll x\exp(-c\Phi(\log x)),\qquad
\Phi(v)=v^{3/5}\log(2+v)^{-1/5}.
$$
这是[原道路的 Möbius 全阶恒等式](../../../driver/2026-11-15_rh_road_exact_mobius_sawtooth_allorder_identity.md)第 2 节已列的外部算术输入。只使用某个 $c>0$ 的存在。以下 $c$ 可在各步缩小。令
$$
L_k=(k!)^{5/3}\log(2+k)^{k/3},\qquad k\ge0 .
$$
对任意固定 $c>0$，有 $v^k e^{-c\Phi(v)}\ll A^k L_k$。事实上写 $z=\Phi(v)$，$v\ll z^{5/3}\log(2+z)^{1/3}$。$z\le k$ 时用 $k^k\le e^k k!$，$z>k\ge1$ 令 $z=ku$，用 $\log(2+z)\le u\log(2+k)$ 和 $\sup_{u\ge1}u^2 e^{-cu}<\infty$。$k=0$ 直接成立。还可随时把 $\log x$ 因子吸收到指数常数的缩小中。

对 $0\le a\le1/8$、$x\ge1$，Abel 求和给
$$
\left|\sum_{n\le x}\mu(n)n^{-a}(-\log n)^k\right|
\ll A^k L_k\, x e^{-c\Phi(\log x)} .
\tag{14}
$$
具体地，边界项用上面的幂估计，积分中导数在去掉 $n^{-a}/n$ 后至多是 $a(\log n)^k+k(\log n)^{k-1}$，$k=0$ 省去后一项。$kL_{k-1}\ll L_k$。剩下的积分 $\int_1^x e^{-c\Phi(\log t)}dt$ 分在 $\sqrt x$ 前后即可。再分部求和，余级数
$$
\left|\sum_{n>Y}\mu(n)n^{-1-a}(-\log n)^k\right|
\ll A^k L_k\, e^{-c\Phi(\log Y)} .
\tag{15}
$$
这里用 $\int_{\log Y}^\infty e^{-c\Phi(v)}dv\ll e^{-(c/2)\Phi(\log Y)}$。这也证明各阶导数级数对 $a$ 一致收敛，可在 $a=0$ 取右导数，和为 $c_a^{(k)}$。

在 $\sum_{n\le x}R_a(n)=\sum_{d\le x}\mu(d)d^{-a}\lfloor x/d\rfloor$ 中以 $Y=\sqrt x$ 分开。求 $k$ 阶导数后，$d\le Y$ 处把整部换成 $x/d$ 的代价至多 $Y\log^k(2x)$，主项补全用式 (15)。$d>Y$ 先枚举 $r\le x/Y$，再对 $Y<d\le x/r$ 用式 (14)，得到至多常数乘
$$
A^k L_k e^{-c\Phi(\log Y)}
\sum_{r\le x/Y}(x/r+Y).
$$
从而对 $x\ge1$ 有
$$
|\partial_a^k E_a(x)|\ll A_1^k L_k\,x e^{-c\Phi(\log x)}.
\tag{16}
$$
起点常数在 $k=0$ 时也可吸收。将式 (16) 代入 (13)，利用 $0\le w_N\le2/N^3$、$L_jL_{k-j}\le L_k$，可逐阶求导并得
$$
\sup_{0\le a\le1/8}|C^{(k)}(a)|\ll A_2^kL_k,\qquad
\sup_{0\le a\le1/8}|C^{(k)}(a)-C_X^{(k)}(a)|
\ll A_2^k L_k\,e^{-c\Phi(\log X)}.
\tag{17}
$$
这里 $C=\lim C_X$。因 $C_X(0)=C_X'(0)=0$，实际能量差的截断误差还可取 $O(a^2e^{-c\Phi(\log X)})$。

在零点作 $k-1$ 阶 Taylor 展开的余量绝对值至多
$$
C_1(A_2a)^k(k!)^{2/3}\log(2+k)^{k/3}.
$$
取 $k=\lfloor c_1 a^{-3/2}/\sqrt{\log(1/a)}\rfloor$，$c_1>0$ 充分小，利用 $k!\le k^k$，该界至多 $C_1 2^{-k}$。这里没有断言无条件 Taylor 级数收敛。

## 3. 二阶符号和 RH 下解析性

令 $\psi(x)=\sum_{p^j\le x}\log p$。由 $R'_0(n)=\Lambda(n)$ 和 $c'_0=1$，
$$
C''(0)/2
=\sum_{N\ge1}\int_0^1(\psi(N)-N-u)^2 w_N(u)\,du
-1-\zeta(2)/12
\ge 1/3-\zeta(2)/12 .
$$
下界只取 $N=1$，该格积分为 $4/3$。这给出了既有审计二阶差的无条件截断极限版本。在 RH 下 $d_2=q_2+C''(0)/2$。

最后假设 RH。此时[同轮右侧带估计](../rh_horizon/upper.md)在 $\sigma=3/4$ 对足够小的复 $|a|$ 仍成立。因 $\sigma+\Re a\ge5/8$ 有统一正间距，证明中的对数导数界可对复线段积分，$s=1$ 仍可去。右线 $\Re s=2$ 的原始级数对这些 $a$ 绝对收敛。于是
$$
\int_1^\infty |E_a(x)|^2x^{-5/2}dx\ll |a|^2 .
$$
将式 (13) 中的平方理解为解析平方，尾部用绝对值平方估计，得到 $O(|a|^2 X^{-1/2})$，在小复圆盘上一致。各 $C_X$ 全纯，故 $C$ 解析。这就把[连续分解](analytic.md)转到离散端，保留同一个互异高度余项。
