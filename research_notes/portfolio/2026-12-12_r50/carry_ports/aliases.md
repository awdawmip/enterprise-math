# 在每个倍增块独立扣掉若干趋势

[单网格前件](../../../portable_direct/2026-12-02_r2_rhcarry_single_grid_mellin_density_f053bba0.md)用 Mellin 变换在竖直方向的周期性排除了每块一个未知常数掩盖全部离线零点的可能。这里同时处理固定多段、固定多项独立系数，并允许[移动权](moving.md)的变换只在部分水平线附近延拓。

## 1. 可以扣除的空间

在 $1=t_0<t_1<\cdots<t_J=2$ 作任一固定有限分割。$V$ 为有限维实函数空间，每个基函数在各 $[t_j,t_{j+1})$ 上是有限个
$$
                        t^\lambda(\log t)^r
$$
的实线性组合，其中 $\lambda\in\mathbb R\setminus(1/2,1)$、$r\in\mathbb Z_{\ge0}$。系数可在相邻段独立指定，空间取定后不再随块变。特别可取逐段常数、多项式、$\sqrt t$，或这些函数的固定有限种组合。也允许零空间。对序列 $f$ 定义
$$
 \Delta_N(f;V)=\min_{\phi\in V}
       \left(\sum_{N\le n<2N}\frac{|f(n)-\phi(n/N)|^2}{n^2}\right)^{1/2}.
$$
每块单独取极小值，拟合系数没有预设上界或跨块约束。

**定理。** 取 $f$ 为[移动权普通素数观察 $B$](moving.md)、[原始进位 $J$ 或对数权转移 $Y$](../carry_gram/identities.md)。则
$$
 \boxed{\displaystyle
 \limsup_{k\to\infty}
   \frac{\log(1+\Delta_{2^k}(f;V)^2)}{k\log2}=2\Theta-1.}          \tag{9}
$$
只须证明 $B,Y$ 的下界。上界由未扣除的估计给出。$Y-J$ 的块范数为 $O(N^{-1/6}\log(2N))$，而到子空间的距离对输入为 1-Lipschitz。

## 2. 假设剩余量增长较慢

反设对某个 $1/2<a<\Theta$ 有
$\Delta_N(f;V)\ll N^{a-1/2}$，其中 $N=2^k$。取基 $\phi_1,\ldots,\phi_D$。零空间的情形由 Mellin 奇性直接排除，以下 $D\ge1$。用最优系数在实区间上定义
$$
 P(x)=\sum_{j=1}^D c_{k,j}\phi_j(x/N),\qquad N\le x<2N.
$$
有 $c_{k,j}\ll N$。事实上 $f(n)=O(n)$，由 Chebyshev 界直接得到。将离散 Gram 矩阵乘 $N$，它趋于
$\big(\int_1^2\phi_i(t)\phi_j(t)dt/t^2\big)_{ij}$，极限正定，故投影的范数界给所需结论。有限个小块可任意取有限的最优系数。

基函数有界且变差有限。每个整数格上把 $\phi_j(\lfloor x\rfloor/N)$ 换成 $\phi_j(x/N)$ 的差模至多为该格变差。各格变差的平方和 $O(1)$，故乘上系数后在 $L^2([N,2N],dx/x^2)$ 只付 $O(1)$。于是
$$
 \mathcal R(s)=\int_1^\infty(f(\lfloor x\rfloor)-P(x))x^{-s-1}dx
$$
在 $\Re s>a$ 全纯，每块积分的绝对值界为 $O(N^{a-\Re s})$，对紧子集局部一致。

令 $\mathcal F_f$ 为 $f(\lfloor x\rfloor)$ 的同一 Mellin 积分，$\omega=2\pi/\log2$。在 $1<\Re s<2$，任意整数 $\ell$ 都有
$$
 \mathcal F_f(s+i\ell\omega)-\mathcal R(s+i\ell\omega)
    =\sum_{j=1}^D M_{\ell j}(s)C_j(s),\quad
 M_{\ell j}(s)=\int_1^2\phi_j(t)t^{-s-i\ell\omega-1}dt,
 \quad C_j(s)=\sum_{k\ge0} c_{k,j}2^{-ks}.                          \tag{10}
$$
$M_{\ell j}$ 是整函数。右端所有 $\ell$ 共享同一列未知量，原因是 $2^{-ik\ell\omega}=1$。

## 3. 选择没有相应零点的行

取一个高度使该高度最右非平凡零点 $\rho=\beta+i\gamma$ 有 $\beta>a$。称正整数 $\ell$ 可用，若在高度 $\gamma+\ell\omega$ 没有任何实部 $\ge a$ 的 $\zeta$ 零点。不可用的 $\ell$ 在 $1\le\ell\le M$ 中仅有 $o(M)$ 个。这一步用经典 Ingham 零密度估计
$$
 N(a,T)\ll_a T^{3(1-a)/(2-a)}\log^5(2T)=o(T).
$$
参见[前件的输入说明](../../../portable_direct/2026-12-02_r2_rhcarry_single_grid_mellin_density_f053bba0.md)与 [Chourasiya、Simonič 所述的经典界](https://arxiv.org/abs/2507.15184)。这里 $a>1/2$ 固定。

在 $s=\rho$ 处，所有可用行形成的矩阵列秩仍为 $D$。若否，有非零复系数的线性组合 $\phi$，所有可用 $\ell$ 上
$$
        \int_0^{\log2} e^{-\rho v}\phi(e^v)e^{-i\ell\omega v}\,dv=0 .
$$
逐段积分，左边是以 $e^{-i\omega\log t_j}$ 的 $\ell$ 次幂乘上 $\ell$ 的有理函数后求和。分母是 $(\rho+i\ell\omega-\lambda)^{r+1}$ 的因子，因 $\beta\in(1/2,1)$ 而对所有整数 $\ell$ 非零。清分母、合并相同相位，就得到
$\sum_\nu P_\nu(\ell) z_\nu^\ell$，其中 $|z_\nu|=1$ 且互异，$P_\nu$ 为多项式。若最高次为 $m$，除以 $\ell^m$ 后在正整数上的平方模均值趋于各 $m$ 次系数模方之和，因不同单位相位的比值有零均值。可用行上为零又保证此均值为零，因为该序列有界且例外为零密度。这迫使所有多项式为零。原积分遂对全部整数 $\ell$ 都为零。Fourier 完备性推出 $\phi=0$ 几乎处处，矛盾。

## 4. 回代到原始频率

选取 $D$ 个可用行，使 $M$ 的相应子矩阵 $M_*(\rho)$ 可逆。由[移动权式 (7)](moving.md)或[转移式 (4)](../carry_gram/identities.md)，(10) 这些行的左端沿 $s=\sigma+i\gamma$ 从 $1<\sigma<2$ 向左直到 $\sigma=\beta$ 均有全纯延拓。记这些左端为列向量 $H_*(s)$，另把 $\ell=0$ 的左端记作 $H_0(s)$，相应的系数行记作 $M_0(s)$。起初
$$
       \det M_*(s)\ H_0(s)
             =M_0(s)\operatorname{adj}(M_*(s))H_*(s).
$$
沿同一水平线向左延拓至 $\beta$ 右侧，这一恒等式不受沿途行列式零点影响。右边在 $s=\rho$ 有界，左边乘 $s-\rho$ 从右逼近却由[式 (8)](moving.md)或 $Y$ 的留数给出非零极限。矛盾，故 (9) 成立。证明只用到同高度最右的零点，不需 $\Theta$ 在某一高度取得。
