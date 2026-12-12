# 逐点非对角为何必然变号

沿用[式 (1)–(6)](identities.md)和[式 (10)](width.md)。结论一律针对全体整数起点。记
$$
 \underline\delta(A)=
 \liminf_{R\to\infty}\inf_{z\ge0}
    \frac1R\sum_{\substack{e^z\le n<e^{z+R}\\n\in A}}\frac1n
$$
为均匀下对数密度。

## 1. 结果

**无条件。** 对两个符号分别有
$$
 \limsup_{n\to\infty}\frac{\pm Y(n)}{\sqrt n\log\log\log n}
 \ge\frac1{\sqrt2},\qquad
 \limsup_{n\to\infty}\frac{X(n)}{n(\log\log\log n)^2}\ge\frac12.   \tag{11}
$$
若 RH 失败，三个上极限都为 $+\infty$。$X(n)/n$ 的实聚点集恰是 $[-D_*,\infty)$，$Y(n)/\sqrt n$ 与 $J(n)/\sqrt n$ 的实聚点集均为 $\mathbb R$。特别地，逐点不等式 $X(n)\le0$ 对充分大 $n$ 不成立，尽管[整段的最终非正性](width.md)恰与 RH 等价。

令
$$
 \mathcal A(h)=\limsup_{N\to\infty} T_h(N)/h ,
 \qquad T_h(N)=\sum_{N\le n<Ne^h}Y(n)^2/n^2 .
$$
则也无条件有
$$
 \liminf_{h\downarrow0}\frac{\mathcal A(h)}{\log^2(1/h)}
         \ge\frac12.                                             \tag{12}
$$
由 (2) 这说明对**每个**充分小的固定 $h>0$，$X_h(N)>0$ 在任意大的整数起点上出现。若 RH 失败，$\mathcal A(h)=+\infty$ 对每个 $h>0$ 都成立。若 RH 成立，$\mathcal A(h)$ 对固定 $h>0$ 有限。

**在 RH 下。** $Y(n)/\sqrt n$ 在每个非空开区间取值的整数集都有正的 $\underline\delta$。$J(n)/\sqrt n$ 也有此性质，$X(n)/n$ 在每个与 $[-D_*,\infty)$ 相交的开区间也如此。更定量地，给定 $0<c<1/\sqrt2$，所有充分小的 $h>0$ 和两个符号都有
$$
 \underline\delta\{n:\ \pm Y(n)>c\sqrt n\log(1/h)\}
 \ \ge\ \exp\{-C_c h^{-1}\log(1/h)\log\log(1/h)\}.              \tag{13}
$$
这里允许 $C_c$ 随 $c$ 变化。相同估计适用于 $J(n)$，也适用于满足
$X_h(N)>c^2h\log^2(1/h)$ 的整数起点 $N$。

## 2. RH 失败时

取实数 $1/2<\alpha<\Theta$。若有常数 $C>0$ 使 $\pm Y(n)\le C n^\alpha$ 最终成立，用[式 (4)](identities.md)取 $C x^\alpha\mp Y(\lfloor x\rfloor)$ 的 Mellin 积分。删掉有限前段得到非负被积函数。该积分的绝对收敛横坐标 $\sigma_c$ 至少等于某个 $\beta>\alpha$，因为相应非实零点给极点。它在实轴上 $\Re s>\alpha$ 的每一点却都局部全纯，实区间 $(0,1)$ 无 $\zeta$ 零点可用交错级数证明。这不可能。确实，若在 $\sigma_c$ 处解析，则对充分小的 $\delta>0$，中心 $\sigma_c+\delta$ 的 Taylor 级数可在 $\sigma_c-\delta$ 处求和。将 $x^{2\delta}$ 按 $\log x$ 展开，用非负性逐项积分，便给 $\sigma_c-\delta$ 处的收敛，与定义矛盾。

故两个符号的增长都超过任一上述 $n^\alpha$ 的常数倍，结合 (2) 得 (11)。若某个固定 $h>0$ 有 $\mathcal A(h)<\infty$，以 $N_{i+1}=\lceil N_i e^h\rceil$ 从任一充分大 $N_0$ 起覆盖倍增窗，至多用 $\lceil L/h\rceil$ 次，得到 $T_L(N_0)$ 一致有界，从而与 (4) 矛盾。这也证明本情形的 (12)。

## 3. RH 下在有限位置恢复对数奇性

定义全实轴上的局部 $L^2$ 函数
$$
 Z_0(v)=-\sum_\rho \frac{m_\rho}{\rho}e^{i\gamma v},
 \qquad Q(v)=bZ_0(v)-\sqrt2\,Z_0(v+L).
$$
$Q$ 即[式 (10)](width.md)的函数。这些级数按高度对称取极限。由[式 (6)](identities.md)及其后的不等式，在任意长度不超过 1 的实区间 $I$，截到 $|\gamma|\le T$ 后有
$$
 \|Q-Q_T\|_{L^2(I)}+\|Z_0-Z_{0,T}\|_{L^2(I)}
       \ll \frac{\log(2T)}{\sqrt T},\qquad
 \sum_{|\gamma|\le T}|A_\rho|\ll \log^2(2T).                       \tag{14}
$$
对负半轴也成立，因为实部全部等于 $1/2$，分部积分中平移只改变相位。反射后出现一个连续有界修正
$$
 Z_0(-v)+Z_0(v)
   =-\sum_\rho \frac{m_\rho}{|\rho|^2} e^{i\gamma v},
 \qquad |Z_0(-v)+Z_0(v)|\le S<0.048 .
$$
另一方面，显式公式给出在 $v>0$ 除素数幂跳点外的一个代表
$$
 Z_0(v)= e^{-v/2}\big(E(e^v)+\log(2\pi)+\tfrac12\log(1-e^{-2v})\big).
$$
因此 $Z_0(v)=\frac12\log v+O(1)$ 当 $v\downarrow0$，而 $Z_0$ 在 $L$ 和 $-L$ 的邻域有界。于是
$$
 Q(-L+r)=\frac1{\sqrt2}\log(1/r)+O(1),\qquad
 Q(-L-r)=-\frac1{\sqrt2}\log(1/r)+O(1)
 \qquad(r\downarrow0).                                          \tag{15}
$$
有界误差一致。这里出现的是零点级数在有限位置的奇性。下一节把该性质移到任意远的正半轴，因而不要求原算术在 $0<x<1$ 有值。

还可检查 $Q$ 在 $0<v<\log(3/2)$ 连续且 $v\downarrow0$ 时趋于 $-\infty$。在 $-L<v<0$ 也连续且左端趋于 $+\infty$。两段的值域重叠。确由显式式子
$$
 Z_0(\log(7/5))>0,\qquad Z_0(\log(10/7))>0.048,\qquad
 Z_0(\log(14/5))<0.
$$
[程序](check.py)以有理数核对这些严格界。故 $Q(\log(7/5))>0$，由反射界 $Q(\log(7/10))<0$。

## 4. 定量平移与整数化

给定 $T\ge3$、$0<\eta<1/2$，称实数 $s$ 满足近似回返条件，若
$$
    \|\gamma s/(2\pi)\|_{\mathbb R/\mathbb Z}\le\eta
                              \quad(0<\gamma\le T).
$$
条件个数 $k\ll T\log T$，重零不重复列。回返集合在任意足够长实区间上的长度占比下极限至少为 $\eta^k$，对区间起点一致。事实上把
$\max(1-\|u\|_{\mathbb R/\mathbb Z}/\eta,0)$
代入这 $k$ 个坐标后相乘。各自的 Fourier 系数是
$\eta(\sin(\pi m\eta)/(\pi m\eta))^2$，在 $m=0$ 时取 $\eta$。绝对可和且非负，故平移均值收敛到所有共振项的系数之和，至少是常数项 $\eta^k$。有限截断下的非零频率均值对起点一致趋零，余项绝对可和。这个下界没有使用零点纵坐标线性无关性。

对这样的 $s$，在任意长度为 $h\le1$ 的区间 $I$ 上由 (14)
$$
 h^{-1/2}\|Q(\,\cdot+s)-Q\|_{L^2(I)}
  \ll\frac{\log(2T)}{\sqrt{hT}}+\eta\log^2(2T).                      \tag{16}
$$
于是固定 $c<c'<1/\sqrt2$，在 (15) 的左右两段各取长度 $h$ 的区间。两段上相应符号的 $Q$ 都至少是 $c'\log(1/h)$，只差零测集。给定任意小的固定 $\varepsilon>0$，取 $T=C/h$、$\eta=c_0/\log(1/h)$，先选足够大的 $C$，再选足够小的 $c_0>0$，使 (16) 至多为 $\varepsilon\log(1/h)$。对足够大的回返 $s$，由[式 (6)](identities.md)，换为 $y(\,\cdot+s)$ 后至多付出同样的附加误差。

取 $\varepsilon$ 足够小。于是平移后的每段上，至少一半长度有相应符号的 $y$ 超过 $c\log(1/h)$，其平方平均的平方根还可任取接近 $c'\log(1/h)$ 的下界。对一般非空开区间，用第 3 节的两段连续值域选一小段 $I$，$Q(I)$ 距目标区间的两端有正余量。固定该段，先取 $T$ 大再取 $\eta$ 小，同样可使平移后至少半段落在目标区间内。

把回返 $s$ 在长区间上积分。每个被覆盖的点至多对应长度 $|I|$ 的平移参数，所以去掉固定长度的端部后，目标集的长度占比下极限至少为 $\eta^k/2$。当 $h$ 趋零时，这给出 (13) 的数量级。整数化时 $v\in[\log n,\log(n+1))$ 内有
$y(v)=Y(n)/\sqrt n+O(n^{-1/2})$，由 (1) 与 Chebyshev 界即可。每格长度与 $1/n$ 相差 $O(n^{-2})$，长区间两端最多各裁一格。取稍小的 $c$ 或稍窄的目标区间便得到整数版。再由 (2)、(3) 同时得到 $X$ 与 $J$ 的结论。

对平方积分的窗口可直接取左端点 $v$，令 $N=\lfloor e^v\rfloor$。将 $[v,v+h)$ 换成 $[\log N,\log\lceil Ne^h\rceil)$ 时移动量为 $O(1/N)$。由 (14) 先截到固定高度再使用有限和的有界性，可见任意长度趋零的区间上 $\int |Q|^2$ 一致趋零。用 (6) 得 $y$ 在正半轴的远端也如此。故对每个固定 $h$ 上述端点调整只付 $o(1)$。选平方均值下界的系数严格大于 $c$，再由 (2) 扣去 $D_*h+o(1)$，对充分小的 $h$ 便得 (13) 后的 $X_h$ 结论。让 $c\uparrow1/\sqrt2$ 得 (12)。

## 5. 峰值出现的尺度

为得到 (11) 还需控制回返首次出现的位置。对向量 $(\gamma T/(2\pi))_{0<\gamma\le T}$ 的前 $\lceil1/\eta\rceil^k+1$ 个非负整数倍按单位方盒分格，必有两个同格。取其差 $q\ge1$，则 $s=qT$ 是回返，且
$$
 T\le s\le T\lceil1/\eta\rceil^k.
$$
仍取上一节的 $T=C/h,\ \eta=c_0/\log(1/h)$。此时 $s\to\infty$，(6) 的误差一致可略。两个相邻区间内都能取到所需数值的整数 $n$，有
$$
 \log n=s+O(1),\qquad
 \log\log\log n\le\log T+O(\log\log T).
$$
由此得到两个符号的上极限至少为 $c$，让 $c\uparrow1/\sqrt2$ 便证明 (11)。

最后，(1) 给 $Y(n+1)-Y(n)=O(\log(2n))$，故 $Y(n)/\sqrt n$ 的相邻步长趋零。由无条件的正负无界性可知每个实数都是其聚点。再用 (2)、(3) 便得所述无条件聚点集。
