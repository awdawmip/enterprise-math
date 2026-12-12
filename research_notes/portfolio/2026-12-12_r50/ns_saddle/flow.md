# 时间变换与两个驻点

## 1. 原模型

在 $(\mathbb R/2\pi\mathbb Z)^3$ 用归一测度，记 $\Lambda=\sqrt{-\Delta}$，$\mathbb P$ 为实零均值无散场的 Leray 投影，在复化后同样使用。记
$$
 \mathcal C(f,g)=\tfrac12\big((f\cdot\nabla)g+(g\cdot\nabla)f\big),
 \qquad \mathcal B_s=\mathbb P\mathcal C .
$$
背景 $v=\lambda(t)a,\ \lambda(t)=Ae^{-2\nu t}$。$a$ 的正频率 $p_i=\mathbf 1-e_i$，$\mathbf 1=(1,1,1)^T$，$e_i$ 为标准基，取
$$
                 a_{p_i}=\tfrac12(\sqrt2 e_i+i p_i\times e_i)
$$
及共轭负频率。每个正频率乘任意复单位相位并在负频率取共轭，都可经平移得到，因为三个 $p_i$ 组成的矩阵可逆，三个相位角的实线性方程有解。平移在所用空间上等距。$a$ 是旋度本征值 $\sqrt2$ 的精确 Beltrami 场，因此 $v$ 是无外力解。

沿用[有序螺旋式及演化族 (1)–(3)](../ns_feedback/README.md)。具体地，写 $r,\sigma,\tau$ 为正负螺旋度，$e_r(p)$ 为单位螺旋基。合并两次序后，输出 $(k,\tau)$ 的系数是
$$
 \frac12\sum_{p+q=k}\sum_{r,\sigma}
 (r|p|-\sigma|q|)
 \,\overline{e_\tau(k)}\cdot(e_r(p)\times e_\sigma(q))
 \,f_{p,r}g_{q,\sigma}.
$$
[前稿第 1 节](../ns_feedback/README.md)给出每个非共线三元组的精确相位换基。以下在三分量上直接计算同一个投影，输入和输出都保留两个螺旋度。线性化为
$$
      h_t-\nu\Delta h+2\mathcal B_s(v,h)=g .
$$
记 $H_t=e^{\nu t\Delta}$。对应的 $U$ 满足
$$
 U(t,r)=H_{t-r}-2\int_r^t H_{t-w}
              \mathcal B_s(v(w),U(w,r)\cdot)\,dw,\qquad
 G_vg(t)=\int_0^t U(t,r)g(r)\,dr .
$$
存在、全时上界和光滑逼近可沿用[已有因果逆](../../../ns-causal-inverse-newton-basin-20260909.md)。本稿只对光滑数据构造下界，最终一次取值即被全轨道范数控制。

用[主文](README.md)的 $s(t)$，有 $ds/dt=\sqrt2\lambda(t)=\nu(n^2-2s)$。记 $b=a/\sqrt2$，$d(s)=1/(n^2-2s)$，方程成为
$$
 \partial_s h+\mathbb P\big[(b\cdot\nabla)h+(\nabla b)h\big]
                -d(s)\Delta h
       =g/[\nu(n^2-2s)] .                                              \tag{5}
$$
本稿用到的 $s$ 至多为 $O(\log n)$。所有黏性系数均依赖实际时间，未交换热演化与输运。

## 2. 有全频意义的 $L^2$ 上界

对任意单位向量 $w$，记 $n_i=p_i/\sqrt2,\ z_i=w\cdot n_i$。由三对共轭模式的实表达式，$b$ 在每一对上的贡献是 $n_i^\perp$ 内的实单位圆周运动，参数为 $p_i\cdot y$。因此
$$
  |w^T(\nabla b)w|\le\sqrt2\sum_i |z_i|\sqrt{1-z_i^2}\le2.              \tag{6}
$$
最后一步可直接展开。写 $s_1=\sum_{i<j}w_iw_j$，$D_1=\sum_{i<j}w_i^2w_j^2$，则
$$
 \sum_i z_i^2(1-z_i^2)=\tfrac12-D_1+s_1^2/2
       \le\tfrac12+s_1^2/6\le\tfrac23,
$$
因为 $s_1^2\le3D_1$ 且 $-1/2\le s_1\le1$。再用 Cauchy 即得。这是[全频应变证明](../ns_feedback/global.md)第 2 节在不减标量场时的计算。对 (5) 做 $L^2$ 能量估计，$b$ 无散，故无外力从 $r$ 到 $s$ 的实、复算子范数均至多 $e^{2(s-r)}$。误差方程上的这一估计也适用于把空间等比放大 $n$ 并把速度换成 $n b(y/n+y_*)$ 的情形，其速度梯度完全不变。

## 3. 求驻点

置 $t_i=p_i\cdot y$，$C=(\cos t_i)_i,\ D=(\sin t_i)_i$，$P_0=\mathbf1\mathbf1^T-I$，$Jw=\mathbf1\times w$。由六个系数
$$
 b(y)=C-JD/\sqrt2,\qquad
 \nabla b(y)=(-\operatorname{diag}D-J\operatorname{diag}C/\sqrt2)P_0 .
$$
两组相位都可达。

1. 取 $y_*=(\pi/4)\mathbf1$，即 $D=\mathbf1,\ C=0$。此时 $b=0$，记 $u=\mathbf1/\sqrt3$，有
$$
             M_*=\nabla b(y_*)=I-3uu^T .
$$
故 (6) 在 $u$ 上达到等号。并且 $b(y_*+zu)$ 平行于 $u$，因为三个相位在这条直线上始终相同。
2. 取 $D=(1/3,1/3,-1)^T$，$C=(-2\sqrt2/3,2\sqrt2/3,0)^T$，记得到的任一空间点为 $y_\dagger$。此时 $b=0$ 且
$$
 M=\nabla b(y_\dagger)=\frac13
 \begin{pmatrix}2&-1&1\\-1&2&1\\1&1&-4\end{pmatrix},
 \qquad
 \operatorname{spec}M=(1,\beta,-\gamma),\quad
 \beta=\frac{\sqrt{11/3}-1}2,\quad\gamma=1+\beta.
$$
第一特征向量为 $(1,-1,0)^T/\sqrt2$，其余特征值是 $t^2+t-2/3$ 的两根。特别地 $0<\beta<1$。在[双线性下界](strain.md)中采用右手正交特征基 $E_1,E_2,E_3$，只用这个基表示向量与频率分量，环面的实际频率格不作正交整格假设。
