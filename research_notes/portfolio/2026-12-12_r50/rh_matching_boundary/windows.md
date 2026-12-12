# 局部计数、整数换算和单侧极限

保持[主文](README.md)及[逐点展开 (5)](spectral.md)的假设。记
$$
P_{\mathbf a,u}(t)=\sum_\lambda
e^{i\lambda t}\,c_\lambda(\mathbf a,u),\qquad
c_\lambda(\mathbf a,u)=\frac{v_{m_\lambda,\mathbf a}(u)}{\rho_\lambda(\rho_\lambda-1)} .
$$
在固定 $\eta_0\le u\le1,\ \eta_0>0$ 上，此级数对 $\mathbf a\in[0,\infty]^k$ 绝对一致收敛，且对 $u,\mathbf a$ 的连续性关于全部 $t$ 一致。由共轭对称它为实值。因而 (5) 的右边可直接用 $P_{\mathbf A,u}(Uu)$。若误差不趋零，取违例子列再按 $\mathbf A$ 的紧性取收敛子列，便与 (5) 矛盾。

## 1. 全前缀控制及局部两侧

先取 $u=1$，得 $|\mathcal E_{\bf h}(X)|\ll_k B\sqrt X$。对任意 $y\le X$ 若 $y$ 趋向无穷，同一结论可在 $y$ 上端应用，厚度未变，且 $B(\log y)\le B(U)$，这里 $B(V)=\prod_i Vh_i/(1+Vh_i)$。有界 $y$ 上用
$$
\mathcal E_{\bf h}/B=\prod_i(h_i+1/U) D_{\bf h}
$$
与[单格界 (6)](../rh_transfer/transform.md)即可。用取违例子列的方法得统一的 (1)。

取[已认证的简单零点](simple.md)的正纵坐标 $\lambda_0$。当 $m=1$，$V=f$，逆变换逐因子卷积得到
$$
v_{1,\mathbf a}(u)=
\prod_{a_i<\infty}(1+a_i)
\int_{\substack{x_i\ge0\\\sum x_i\le u}}
e^{-\sum a_i x_i}\prod_{a_i<\infty}dx_i ,
$$
积分变量只取有限节点，空时取 1。故在 $u\in[\eta_0,1]$ 上严格为正。由连续性和紧性有统一下界，因此 $|c_{\lambda_0}(\mathbf a,u)|\ge c>0$。

任意长为 $L$ 的区间 $I$ 上，
$$
\left|L^{-1}\int_I P_{\mathbf a,u}\,dt\right|=O(1/L),\qquad
\left|L^{-1}\int_I P_{\mathbf a,u}(t)e^{-i\lambda_0t}\,dt
-c_{\lambda_0}(\mathbf a,u)\right|=O(1/L).
$$
这是绝对一致求和与 $\lambda_0$ 及 0 附近的离散性，不需全局最小间距。固定足够大的 $L$，两项误差至多 $c/8$。由调制积分下界，绝对值的区间平均至少 $7c/8$，有符号平均绝对值至多 $c/8$。两侧平均均至少 $3c/8$。

现在取 $I\subset[\eta_0 U,U]$。在每个长 $L$ 的 $I$ 内把 $u=t/U$ 固定为区间右端除以 $U$，所产生的误差为 $o(1)$，且对所有这样的 $I$ 一致。再用 (5)，实读数 $e^{-t/2}J(e^t)$ 的两侧平均均至少 $c/4$。由其一致上界，两侧超过 $c/8$ 的集合各有至少固定正长度。令 $I=[U-L,U]$，取 $\eta_0=1/2$，则变回 $y=e^t$，每个集合的长度至少为 $c' X$。在任意同一单位格，$J(y)/\sqrt y$ 的振幅由单格界及 (1) 至多 $O_k(\log^{k+2}(2y)/\sqrt y)$。去掉两个端点格后，所有覆盖这些集合的整数格仍在相应一侧超过 $c/16$。取 $K=e^L$ 得到主文 (2)。

## 2. 极限公式

令 $\mathcal T$ 为 $\prod_\lambda\mathbb S^1$ 内 $\{(e^{i\lambda t})_\lambda:t\in\mathbb R\}$ 的闭包，$\mu$ 为其归一 Haar 测度。令 $\Psi(x)$ 为 $|x|^r$ 或 $\max(\pm x,0)^r$，$r>0$。沿 $\mathbf A\to\mathbf a$，有
$$
\boxed{\displaystyle
\frac1U\int_{X^\eta}^X\Psi\left(\frac{J(y)}{\sqrt y}\right)\frac{dy}y
\ \longrightarrow\
\int_\eta^1\int_{\mathcal T}
\Psi\left(\sum_\lambda c_\lambda(\mathbf a,u)\,z_\lambda\right)
\,d\mu(z)\,du .
}\tag{12}
$$
对 $0<\eta<1$，由 (5)、一致有界及 $\Psi$ 的一致连续性，左边可代以 $\int_\eta^1\Psi(P_{\mathbf a,u}(Uu))du$。右边被积函数在 $[\eta,1]\times\mathcal T$ 上连续，且为实读数的函数，因群内 $z_{-\lambda}=\overline z_\lambda$。由 Stone–Weierstrass 定理，只须核算连续的 $u$ 系数乘有限坐标的角色单项式。沿原轨道其频率是 $\sum n_\lambda\lambda$。若该和为 0，角色在整个闭包恒为 1。若不为 0，则沿轨道由 Riemann–Lebesgue 引理衰减，群平均也为 0。由此得 (12)。此步骤保留了全部实际线性频率关系。

当 $\eta=0$，左边 $1\le y\le X^{\eta_0}$ 的贡献由 (1) 至多 $O_{k,r}(\eta_0)$。右边在 $u\downarrow0$ 处取广义积分，应用已证的正下限区间收敛与同一界即可延拓。整数版对 $\eta>0$ 由格内振幅趋零和 $\sum |1/n-\log(1+1/n)|=O(1)$ 得到，端点费用除以 $U$ 后也消失。对 $\eta=0$ 再截去相同短前段。

右侧严格正。固定 $0<u\le1$，级数在群上均值为零，且不同 $\lambda$ 的角色两两正交。简单零点给出一个非零系数，于是群上平方均值严格正，正部负部都各有正测度。取 $\Psi(x)=x^2$ 即得 (4)。一般情形沿任何 $\mathbf A$ 收敛子列均有严格正的极限，配合紧性与 (1) 得 (3)。
