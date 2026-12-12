# 短窗上确界与额外独立性假设的影响

本页从头到尾假设 RH。额外条件 LI 指不同的正零点纵坐标在 $\mathbf Q$ 上线性无关。**LI 只用于下述等号和精确分布的部分**。不把 LI、单零或低位零点数值作为前面各页的假设。

记
$$
 C_0=\frac1{2\pi}\int_0^{2\pi}|\sqrt2\,e^{iv}-b|\,\frac{dv}{2\pi}.
$$
对[短窗](excursions.md)的 $\mathcal A(h)$ 有
$$
 \limsup_{h\downarrow0}\frac{\mathcal A(h)}{\log^4(1/h)}
       \le C_0^2 .
$$
在 RH 加 LI 下，这里是极限且等于 $C_0^2$。把 $T_h$ 换成 $X_h$ 结论不变。另在 RH 加 LI 下，给定实数 $V$、任一符号，集合
$\{n:\ \pm Y(n)>V\sqrt n\}$ 有均匀对数密度 $d(V)$，且
$$
       \lim_{V\to\infty}\frac{\log\log(1/d(V))}{\sqrt V}
       =\frac1{\sqrt{C_0}}.                                       \tag{17}
$$
$J$ 与 $Y$ 在此结论中可以互换。均匀对数密度指[前页](excursions.md)的平均对长区间起点一致有极限。

## 1. 绝对系数和的首项

沿用[式 (6)](identities.md)，在 RH 下
$$
 P(T):=\sum_{|\gamma|\le T}|A_\rho|
          =(C_0+o(1))\log^2 T.                                    \tag{18}
$$
只须对任意固定正整数 $k$ 知道
$\sum_{0<\gamma\le T}m_\rho e^{ikL\gamma}=O_k(T)$。这是经典 Landau 公式的弱形式，下面给出所需推导。

置 $r=2^k$。对 $r^s\zeta'(s)/\zeta(s)$ 用竖边 $-1,2$、下边高度 1、上边高度 $T'\in[T,T+1]$ 的矩形。上边与每个零点纵坐标相距 $\gg1/\log T$，由单位窗计数可取。在此边有 $\zeta'/\zeta\ll\log^2 T$。具体可把 $\xi'/\xi(s)$ 与 $\xi'/\xi(2+iT')$ 相减，按 Hadamard 乘积，纵坐标距离至多 1 的 $O(\log T)$ 个零点各付 $O(\log T)$，其余用差分后的平方衰减共付 $O(\log T)$。基点由绝对收敛和 Stirling 公式为 $O(\log T)$。右边的积分为 $O_k(T)$。左边由函数方程，除了有界项，$\zeta'/\zeta$ 仅有 $-\log(t/(2\pi))$，乘 $e^{it\log r}$ 后该项积分为 $O_k(\log T)$。下边固定。留数定理给
$\sum_{0<\gamma\le T'} m_\rho r^\rho=O_k(T)$，改回 $T$ 只付 $O_k(\log T)$。由 RH 除以 $\sqrt r$ 即得。

于是按重数取 $\gamma L\bmod 2\pi$ 的角平均趋于均匀平均，先对三角多项式再对连续函数成立。用
$\sum_{0<\gamma\le T}m_\rho\sim T\log T/(2\pi)$，以 $1/\gamma$ 分部求和，再用共轭对称，得 (18)。$1/|\rho|$ 与 $1/|\gamma|$ 的差为 $O(|\gamma|^{-3})$。

## 2. 短窗上界及可达性

按[式 (14)](excursions.md)，任意长 $h\le1$ 的区间上 $Q$ 的均方根至多
$$
 P(T)+O(\log(2T)/\sqrt{hT}).
$$
取 $T=1/h$ 并像前页整数化即得上界。若另有 LI，取
$T=(h\log(1/h))^{-1}$。对每个固定 $h$，在任意远的中心位置，能使所有 $0<\gamma\le T$ 的 $A_\rho e^{i\gamma s}$ 同时距正实轴的辐角至多 $1/\log(1/h)$。这由连续参数的 Kronecker 等分布得到，因任一非零整系数组合频率均非零。整个区间内辐角再变至多 $Th/2$。共轭合并后截断和在每点至少为 $(1-o(1))P(T)$，余项均方根为 $O(\log^{3/2}(1/h))$。先固定 $h$ 让中心趋于无穷再令 $h\downarrow0$，得到下界。由 (2)，非对角仅有固定常数差。

## 3. 对数密度尾部

以下仍用 LI。取独立均匀单位复数 $U_\gamma$，每个不同的正纵坐标一个。对数极限分布为实随机变量
$$
            V_*=\sum_{\gamma>0}2\Re(A_\rho U_\gamma).
$$
由单位高窗计数
$\sum_{\gamma>T}|A_\rho|^2\ll\log^2(2T)/T$，上式在概率空间的 $L^2$ 中收敛。相应的算术分布收敛可先对有界 Lipschitz 函数作有限截断，采用 Kronecker 等分布，再用 (14) 在单位窗的均方误差，最后用 (6)、(3) 做回代。有限截断均值对长区间起点一致，故极限也一致。任取一个正纵坐标单独分离，其分布有密度且独立于余项，从而总分布无原子。用连续上下函数夹逼半轴指标，两个符号的均匀对数密度都是 $\Pr(V_*>V)$。

固定 $0<\epsilon<1$，取 $T=\exp((1-\epsilon)\sqrt{V/C_0})$。由 (18)，低段最大可能值至多为 $(1-c_\epsilon)V$，某个 $c_\epsilon>0$。单项指数矩满足
$$
 \mathbf E\exp(2\lambda\Re(A_\rho U_\gamma))
   =\sum_{j\ge0}\frac{|\lambda A_\rho|^{2j}}{(j!)^2}
   \le\exp(\lambda^2|A_\rho|^2)
 \qquad(\lambda\in\mathbf R).
$$
相乘后取几乎处处收敛子列并用 Fatou 不等式。对 $\lambda>0$ 优化 Markov 界得
$$
 d(V)\le\exp\left(-\frac{c_\epsilon^2 V^2}
                              {4\sum_{\gamma>T}|A_\rho|^2}\right)
 \le\exp\left(-c'_\epsilon V^2 T/\log^2 T\right).
$$
反向取 $T=\exp((1+\epsilon)\sqrt{V/C_0})$，令每个 $\gamma\le T$ 的正频项的相位都在正实轴一个充分小的固定邻域。此事件概率至少为 $\exp(-C_\epsilon T\log T)$，并使低段和严格大于 $V$。独立余项因对称性以至少 $1/2$ 的概率非负。由此得到反向估计。两次取对数后令 $\epsilon\downarrow0$，证完 (17)。
