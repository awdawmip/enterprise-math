# 增长奇层的相对误差与任意固定逆对数尺度的选层判据

本篇增加的输入为[同轮全层式 (8)](../../rh_layers/all_orders.md)对**每个预先固定的阶数** $M$ 成立，仍只在预先固定的标记圆盘上使用其余项。显式有限和另按[同轮层尾证明](../../rh_layers/tail.md)的方法，在增长圆盘上估计。这里全部截断取 $r=1/2,\ \xi=\xi_*$，与该轮另一任务的 $r=2/3$ 分开。

令 $H=1+\log L$，$K>0$ 为任意预先固定的实数，$J=\lfloor KH/\log H\rfloor$。沿用[复标记推导](analytic.md)的 $H_{ij},\ b_1,\ S_0,\ d_j,\ Q_{\xi_*}$ 等记号，令
$$
 a_2(z)=\sum_{p>z}\frac{(p-1)\log p}{p^3},
 \qquad b_1=\gamma+\sum_{p\le z}\frac{\log p}{p-1}.
$$
这里 $a_2(z)$ 仅指上式的系数，和[选层证明](selection.md)中的 $0,1$ 选择量分开。

## 1. 可增长的范围

对所有奇数 $3\le j\le J$，有一致的相对精度
$$
\begin{aligned}
 \frac{A_j(Xt)}{Xt}
 &=-\frac{s d_j h(t)}L+
 \frac{s}{L^2}\left[
 d_j Q_{\xi_*}(t)+d_{j-2}\{2L a_2(z)-4 b_1 h(t)\}
 \right]+O_K(|d_{j-2}| L^{-3+o(1)}),\\
 \frac{2L^2}X\langle P,A_j\rangle_\chi
 &=-2s^2 M_0\{2L a_2(z)d_{j-2}+\sigma^2d_j\}
       +O_K(|d_{j-2}|L^{-1+o(1)}).
\end{aligned}
\tag{1}
$$
对所有偶数 $2\le j\le J$，
$$
 \frac{A_j(Xt)}{Xt}
 =2s c_j-\frac{2s b_1 d_{j-1}}{L}
        +O_K(|c_j| L^{-2+o(1)}).
\tag{2}
$$
标量 $c_j=c_j(1/2)$。$o(1)$ 在指数中表示仅依赖固定参数、趋于零的量。所有 $t$ 和所列 $j$ 均一致。

**证明。** 将[全层式 (8)](../../rh_layers/all_orders.md)右侧显式项的积分记为 $G_M(w)$，取整数 $M>K+6$。对余项只在 $|w|=2$ 用 Cauchy 界，故实际第 $j$ 层与 $[w^j]G_M(w)$ 之差至多 $O_M(2^{-j}(H/L)^M)$。

现在只对 $G_M$ 用 $2\le q\le J,\ |w|\le q$。在 $|S|,|U|\le c_0/H$，大素数部分的对数尾为 $O((1+q)^2/z)$。事实上，$q p^{-1+2c_0/H}=o(1)$ 对 $p>z$ 一致，输入 Euler 因子的三个一次项相消，余项 $\ll (1+q)^2p^{-2+4c_0/H}$，求和用 $z^{4c_0/H}=O(1)$。$p\le z$ 的部分和 $Z_0$ 部分合计有界于 $e^{Cq}$，因为对数变化受 $O((1+q)(1+\sum_{p\le z}\log p/p)/H)=O(1+q)$ 控制。故
$$
 |H_{ij}|\ll_M H^{i+j} e^{Cq},\qquad
 \left|\partial_S^i\partial_U^j\mathcal R(0,0)\right|
 \ll_M (1+q)^2 H^{i+j}/z
 \quad(i+j<M).
$$
生成函数的一阶以上 $r$ 导数在 $1/2$ 邻域有界于 $O_M((1+q)^M e^{Cq})$。因此 $i+j\ge3$ 的显式导数项合计 $O_M(H^{C_M}e^{C_Mq}/L^3)$。

低阶按[奇投影的代数](analytic.md)做，但保留两个随 $z$ 变化的完整系数，不先把 $b_1-\log z$ 置入余项。大素数尾在 $w$ 上的几何展开及上述导数界给
$$
\begin{aligned}
 [H_{01}]_{\rm e}
 &=c_S+w^2 a_2(z)+O((1+q)^4/z^2),\\
 [H_{01}]_{\rm o}
 &=-w b_1+O((1+q)^3/z),\\
 [(2w-1)H_{11}-4wH_{02}]_{\rm e}
 &=4w^2 c_S b_1+O((1+q)^6 H^3/z).
\end{aligned}
$$
第一式中 $w^2$ 之后的余项从四次起，给出的 $z^{-2}$ 只取较弱界。第三式用 $g_1-c_S=O(1/z)$ 以及二次对数导数中的 $b_2$ 相消。于是
$$
\begin{aligned}
 [G_M]_{\rm o}
 &=s w+s S_0(w)\left[-\frac hL+
 \frac{Q_{\xi_*}+w^2(2L a_2(z)-4b_1 h)}{L^2}\right]
 +O_M(H^{C_M}e^{C_Mq}/L^3),\\
 [G_M]_{\rm e}
 &=2s[\mathscr C(w,1/2)]_{\rm e}
   -\frac{2s b_1 w S_0(w)}L+O_M(H^{C_M}e^{C_Mq}/L^2).
\end{aligned}
\tag{3}
$$
注意在奇投影内保留 $2L a_2(z)$ 的必要性。若先只知 $2L a_2(z)=120+O(\rho)$，再把该误差乘增长圆的 $e^{Cq}$，将无法由此得到所列的相对余项。

对第 $j$ 项选 $q=j$，(3) 误差的系数多出 $j^{-j}$。由[偶层界 (7)](selection.md)和 $d_j$ 的阶乘式，相应的 $|c_j|,|d_{j-2}|$ 均至少为 $j^{-j}e^{-Cj}$。因 $J=o(\log L)$，系数代价 $H^{C_M}e^{C_M j}$ 为 $L^{o(1)}$。而 $j^{-j}e^{-Cj}\ge L^{-K+o(1)}$，故原先固定圆盘获得的 $M$ 阶余项也被吸收。证明 (1) 首式与 (2)。恢复 $P/(Xt)=-s-s h/L+O(L^{-2})$，利用 $\int\chi h=0$，得到 (1) 第二式。闭整数费用由[一般转移估计](analytic.md)可忽略至上述精度。

同样在 $q=J$ 估计 $G_M$，其零阶项也有 $e^{C J}$ 界，因为在 $r=1/2$ 可用[正弦积分式 (6)](selection.md)和奇部 $w/2$，在邻域内再积分一次导数。取所有 $j>J$ 的系数绝对和并计入固定圆的原余项，得到
$$
 \sum_{j>J} \frac{|A_j(Xt)|}{Xt}
 \ll_M \frac{H^{C_M}e^{C_MJ}}{(J-1)J^J}
        +2^{-J}(H/L)^M
 \le L^{-K+o(1)} .
\tag{4}
$$
同一尾界对 $\sum_{j>J}(|c_j|+|d_j|)$ 由阶乘式直接成立。由 $2L a_2(z)=120+O(\rho)$，(1) 给出直到 $J$ 的所有奇层的混合项符号，$j\equiv1\pmod4$ 为正，$j\equiv3\pmod4$ 为负，对充分大的 $X$ 同时成立。

## 2. 所有整层选择的统一量级

用[选择量定义](selection.md)中的 $U,a,a_j,A,B,C$。对于固定 $K>0$，(1)、(2) 给
$$
 \frac{U(Xt)}{Xt}
 =2s A-\frac{s C}{L}h(t)
 +O_K\left(L^{-1+o(1)}\left(|A|+\frac{|C|}{L}\right)
                  +L^{-K+o(1)}\right).
\tag{5}
$$
理由是对 $j\le J$，$|d_{j-1}/c_j|\ll j^2$ 对偶数成立，$|d_{j-2}/d_j|\ll j^2$ 对奇数成立。按选层证明的统一尾比，所有存在差异的 $|c_j|$ 之和为 $O(|A|)$，所有存在差异的奇层 $|d_j|$ 之和为 $O(|C|)$。式 (4) 和原全源 $F/(Xt)=O(e^{-c\sqrt L})$ 支付剩余项。所有选择都允许随窗口变化。

于是
$$
 \boxed{
 \sqrt{\frac{E_\chi(U)}X}
 =
 s\sqrt{4M_0 A^2+V_\chi C^2/L^2}\big(1+O_K(L^{-1+o(1)})\big)
 +O_K(L^{-K+o(1)}).}
\tag{6}
$$
这里先对主式取 $L^2(\chi)$ 范数，再用三角不等式和两个固定正矩。闭整数转移费在取根号后仍小于任意逆对数。

**判据。** 设 $m,n$ 分别为首个与 $a$ 不同的偶数合数层、奇数合数层下标。若某一族没有差异，对应量按零处理。对任意预先固定的 $\beta>0$，
$$
 \boxed{
 E_\chi(U)=o(X/L^{2\beta})\quad\Longleftrightarrow\quad
 L^\beta\,\frac{\pi^m}{(m+1)!}\to0,\qquad
 L^{\beta-1}\,\frac{\pi^{n-1}}{n!}\to0 .}
\tag{7}
$$
在 (6) 取 $K>\beta+1$，用 $|A|\asymp\pi^m/(m+1)!$ 与 $|C|\asymp\pi^{n-1}/n!$ 即证。若 $U$ 含 $A_3$ 且 $\beta\ge1$，第二个极限强制 $a$ 最终为 1。$\beta=1$ 恢复[前篇的临界判据](selection.md)。这里 $\beta$ 和 $K$ 都须事先固定，不对随 $X$ 趋于无穷的逆对数阶数作结论。
