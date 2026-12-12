# 近均匀场的有限观测刚性

## 范围与断言

令 $s\mid n$，$s,m=n/s\ge2$。步长 $0<\lambda\le1$，公共均值 $0<\mu<1$，记 $c=\lambda\mu$，$h=\lambda/2$。假设 $c$ 有理。用 $S$ 表示 $(Su)_i=u_{i-1}$，令
$$
D=S-I,\qquad P=(1-c)I+cS .
$$
细更新为 $F_\lambda(u)=u+h D(u^2)$，逐项平方。只为证明重编环上起点，使每个观测块右端为 $js$，$0\le j<m$。$L$ 表示在这 $m$ 个位置取样。

**局部定理。** 存在只依赖于 $n,s,\lambda,\mu$ 的 $\rho>0$。两态初值都离均匀场 $\mu$ 的最大距离不超过 $\rho$，且初始均值均为 $\mu$。

1. 若 $c\ne1/2$，匹配时刻 $0,\ldots,s^2-1$ 的全部块均值，必有两初态相同，或者两初态均以 $s$ 为周期。
2. 若 $c=1/2$ 且 $s$ 偶，匹配时刻 $0,\ldots,s^2+s-2$ 的全部块均值，必在时刻 $0,\ldots,s-1$ 中某个时刻两态已经相同或均以 $s$ 为周期。

周期均指 $s$ 是一个周期，不要求最小。下文用实空间上的极限证明，分圆域引理只要求公共参数 $c$ 有理。映射均为给定有限环上的代数恒等式。

## 一、引入环差分的原像

记 $\pi$ 为减去全环均值。在均值为零的向量空间上 $D$ 可逆。取唯一的零均值列 $U,V$，使得
$$
u=\mu+DU,\qquad v=\mu+DV .
$$
直接代入可得 $U'=PU+h\pi((DU)^2)$，$V$ 同理。设
$$
d=U-V,\qquad w=(U+V)/2.
$$
则
$$
\begin{aligned}
d'&=P d+\lambda\pi((Dw)(Dd)),\\
w'&=P w+h\pi((Dw)^2+(Dd)^2/4).
\end{aligned}
\tag{1}
$$

对每个位置，取同余模 $s$ 的 $m$ 个位置的平均，所得投影记为 $\Pi$。其像为 $s$ 周期向量。令 $J=I-\Pi$，像空间记为 $\mathcal H$，即每个模 $s$ 类上总和都为零。两投影与 $D,P$ 交换，周期向量与 $\mathcal H$ 向量作逐项乘积仍在 $\mathcal H$ 中。写
$$
k=\Pi d,\quad y=Jd,\quad z=\Pi w,\quad x=Jw.
$$
同一时刻两份块均值相同，恰当且仅当 $Ly=0$。因为块内的 $Dd$ 求和望远镜相消，要求 $Ld$ 的各项相同，再去掉这些值的平均即可。两态相同等价于 $d=0$。两态均为 $s$ 周期等价于 $x=y=0$。

有一个简单的线性恢复式。$P^\ell$ 用到 $I,S,\ldots,S^\ell$，末系数为 $c^\ell\ne0$。所以 $LP^\ell b$，$0\le\ell<s$，按三角形依次恢复 $Lb,LSb,\ldots,LS^{s-1}b$，即恢复整列 $b$。在任一固定有限维范数下有
$$
\|b\|\le C\max_{0\le\ell<s}\|LP^\ell b\|.
\tag{2}
$$

## 二、从任意小的反例取极限

若局部定理不成立，取两初态同时趋于均匀场的反例列。先只用至 $s^2-1$ 的匹配。写 $\epsilon=\|d\|+\|w\|$、$\delta=\|d\|$、$\eta=\|x\|$，初始各变量不带下标，时刻 $\ell$ 添下标。所有常数只依赖固定环与时域。因 $D$ 在零均值列可逆，$\epsilon\to0$。

式 (1) 在这个有界长度的窗口中给出
$$
\|d_\ell\|=O(\delta),\qquad
\|d_\ell\|+\|w_\ell\|=O(\epsilon),\qquad
\|x_\ell\|+\|y_\ell\|=O(\eta+\|y\|).
$$
最后一项由对式 (1) 取 $J$ 得来。纯周期乘积被消去，所有剩项至少含一个非周期因子，逐步归纳即可。更精确地，
$$
y'=Py+\lambda J\big((Dz)(Dy)+(Dx)(Dd)\big).
\tag{3}
$$
所以 $\|y_{\ell+1}-Py_\ell\|\le C(\epsilon\|y_\ell\|+\delta(\eta+\|y\|))$。对有限步递推再用 $\delta\le\epsilon$，得到
$$
y_\ell=P^\ell y+O(\epsilon\|y\|+\delta\eta).
$$
各 $Ly_\ell=0$，由式 (2) 可将右侧 $O(\epsilon\|y\|)$ 吸收，从而
$$
\|y\|=O(\delta\eta),\qquad
\|y_\ell\|=O(\delta\eta),\qquad
x_\ell=P^\ell x+O(\epsilon\eta).
\tag{4}
$$
末式同样从 $Jw'$ 的每个非线性项至少含一个 $x$ 或 $y$ 得到。

反例中 $\delta>0$。若 $\eta=0$，式 (4) 使 $y=0$，两态均为周期态，矛盾。故可取子列使
$$
d/\delta\to K,\qquad x/\eta\to X,\qquad y/(\delta\eta)\to Y.
$$
$K$ 是非零的零均值 $s$ 周期列，因为 $y/\delta\to0$。$X$ 是 $\mathcal H$ 内非零列，$Y\in\mathcal H$。式 (1) 给出 $d_\ell/\delta\to P^\ell K$，式 (4) 给出 $x_\ell/\eta\to P^\ell X$。式 (3) 除以 $\delta\eta$ 后，第一项乘积因 $z_\ell\to0$ 而消失。第二项乘积在极限已属于 $\mathcal H$，所以
$$
Y_\ell=\lim y_\ell/(\delta\eta),\qquad
Y_0=Y,\quad Y_{\ell+1}=P Y_\ell+\lambda(DP^\ell X)(DP^\ell K),\qquad
LY_\ell=0.
$$

## 三、混合项的精确望远镜消去

逐项相乘，有
$$
P(fg)-(Pf)(Pg)=c(1-c)(Df)(Dg).
$$
因而设 $\beta=\lambda/(c(1-c))$，上面的递推恰给出
$$
Y_\ell=P^\ell(Y+\beta KX)-\beta(P^\ell K)(P^\ell X).
$$
注意 $P^\ell K$ 在所有取样位置值相同。令 $Z=Y/\beta+KX\in\mathcal H$。于是对 $0\le\ell<s^2$，
$$
LP^\ell Z=(P^\ell K)_0\,LP^\ell X .
\tag{5}
$$

只对这个符号恒等式作循环移位的特征展开。对每个 $n$ 次单位根 $z$，列 $b_z(i)=z^{-i}$ 满足 $S b_z=z b_z$，$P b_z=p(z)b_z$，$p(z)=1-c+cz$。这些列构成基，且 $Lb_z(j)=(z^s)^{-j}$。$K$ 只含 $z^s=1,\ z\ne1$ 的分量。$X,Z$ 只含 $z^s\ne1$ 的分量。对任一 $m$ 次单位根 $\sigma\ne1$，在式 (5) 取对应的取样分量，即得到[乘积序列引理](spectra.md)的式 (1)。至少一组 $\sigma$ 上 $X$ 的系数不全为零。

当 $c\ne1/2$，引理立即给出矛盾，证明了第一种情形。

## 四、临界偶宽的零特征值

此时 $s$ 偶，$K$ 只能支撑在 $-1$。对每组 $X$ 非零的取样分量，引理给出 $X_0=0$，这里的下标指该组幂序列的第零项，故整列满足 $LX=0$。另一方面，$P$ 在 $\mathcal H$ 上可逆，因为唯一零特征值来自 $-1$，且 $(-1)^s=1$。

若第二项的反例存在，初始至 $s-1$ 每个时刻都没有相等或双周期事件。对每个 $j=0,\ldots,s-1$ 都可以从该时刻重新启动上面的归一化和极限论证。匹配窗口足够长，且
$$
x_j/\eta\to P^j X\ne0
$$
由式 (4) 及可逆性得到。所以从第 $j$ 时刻作归一化，$x_j/\|x_j\|$ 的极限方向恰为 $P^jX$ 的方向。必要时对其余变量再取子列，不改该方向。由刚才的结论，$LP^jX=0$ 对所有 $0\le j<s$ 成立。式 (2) 迫使 $X=0$，矛盾。证毕。
