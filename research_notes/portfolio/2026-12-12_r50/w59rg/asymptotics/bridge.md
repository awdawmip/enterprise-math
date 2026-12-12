# 当分支端窗口与比例区相接时

[式 (9)](outer.md) 的适用范围实际延伸到一切 $d\to\infty$、$k\ge1$、$0<z<1$ 且 $\Lambda=d(k+d)(1-z)\to\infty$ 的序列，仍是相对等价。这与 [式 (2)](edge.md) 的有界 $\Lambda$ 窗口合起来，允许 $z$ 向 1 靠近的任意速度。这里只需证明 $z\to1$ 的子列。

## 控制过渡的参数

令 $r=1/(1+q)$ 如式 (9)，$\kappa=k/d$。由鞍点方程消元，

$$
 w=\frac{r^2}{(1-r)(1+\kappa-r)},\qquad
 \frac{r}{1+\kappa}=\frac{wq}{1+wq}\le\frac12,
$$
$$
 t=z(1-r)(1-r/(1+\kappa))
   =1-r(1+1/(1+\kappa)).
 \tag{10a}
$$

最后一个式子确定的 $t\in(0,1)$ 满足 $az(1-t)^2=t(1-z)$，故正是式 (6) 中的 $t$。因此 $1-t$ 介于 $r$ 和 $2r$，$V$ 介于 $r/2$ 和 $2r$。又

$$
 \Lambda=\frac{(dr)^2}{(1-r)(1-r/(1+\kappa))}.
$$

所以 $\Lambda\to\infty$ 等价于 $dr\to\infty$。若 $dr$ 有界，必有 $r\to0$，此时两分母因子都趋于一。

## 鞍点式仍然有效

[正项系数估计](outer.md)的二项分布证明只需把局部估计的尺度 $d$ 换成 $n_*=dr$，把 $X_1$ 换成 $d-X_1$。此时 $d-X_1$ 和 $X_2$ 均值均为 $n_*$，方差分别为 $n_*(1-r)$ 和 $n_*(1-r/(1+\kappa))$，后一项至少为 $n_*/2$。对前一项沿子列考察 $r$ 的极限，小于一时可用局部估计，等于一时在 $\sqrt{n_*}$ 尺度下波动趋于零。因此 $X_1+X_2=d$ 的概率仍渐近于 $1/(I\sqrt{dV})$。

恢复原始二项系数上标时，在和事件条件下，$|X_2/n_*-1|>\epsilon$ 的概率为 $O_\epsilon(1/n_*)$。这沿用前文一个变量作方差界、另一个作点概率界的证明。第 $j$ 项乘子与目标 $r^{-1/2}(1-r/(1+\kappa))$ 之比全局是 $O(\sqrt{n_*})$，尾部贡献因此趋零。在 $j/n_*\to1$ 区域，由有限乘积估计该比值趋一。遂有

$$
 A_d(z)\sim P_d\,\Xi^d,\qquad
 P_d=\frac{C_d}{\sqrt{2V}}\frac{r^{-1/2}}{1+wq}.
 \tag{11a}
$$

## 整个核的估计

将 $d$ 换成任意正指标 $j$，保持 $k,w$ 不变，以 $r_j,t_j,\kappa_j,q_j,\Xi_j,V_j$ 表示相应参数。在 $d/2\le j\le d$ 把 $j$ 暂作连续变量，对 (10a) 首式求导，

$$
 \frac{\partial\log r_j}{\partial\log j}
 =\frac{-\kappa_j/(1+\kappa_j-r_j)}
 {2+r_j/(1-r_j)+r_j/(1+\kappa_j-r_j)}\in[-1/2,0].
$$

故 $r_j\ge r$ 且 $|\partial\log(1-r_j)/\partial\log j|\le1$。此段均有 $jr_j\ge dr/2$，(11a) 对各整数 $j$ 一致适用。又 $r_j/(1+\kappa_j)\le1/2$，可知 $|\partial\log t_j/\partial\log j|\le C r_j$。具体地，$r_j\le1/4$ 时对 $1-t_j=r_j(1+1/(1+\kappa_j))$ 求导，$r_j>1/4$ 时对 $t_j$ 的乘积式求对数导数。

由这些导数界，$P_j/P_d$ 一致有界，在 $d-j=o(d)$ 时一致趋于一。涉及的 $C_j/C_d$ 直接用相邻比求积。$h_j/h_d$ 也有此性质，因为 (3) 给 $h_j/h_{j-1}=1+O(1/j)$，与 $k$ 无关。

令 $U_j=p_j(A)^2$。固定 $k,w$，鞍点方程消掉 $q_j$ 的导数，给出

$$
 \frac{d}{dj}\big[j\log(\Xi_j/z)\big]
 =\log\frac{(1+q_j)(1+wq_j)}{zq_j}=-\log t_j .
$$

因此当 $d/2\le j\le d$，

$$
 \frac{U_j}{U_d}
 =(1+o(1))\frac{h_dP_j^2}{h_jP_d^2}
  \exp\!\left(2\int_j^d\log t_s\,ds\right)
 \le C\exp(-2r(d-j)).
$$

最后用 $1-t_s\ge r_s\ge r$。对任意固定 $R$，在 $0\le d-j\le R/r=o(d)$ 内，指数与 $2(d-j)\log t$ 的差为 $O_R(1/(dr))$，由前述对数导数界及 $r_s=O(r)$ 得到。因此这段 $U_j/U_d=(1+o_R(1))t^{2(d-j)}$。在剩余上半段，和至多 $O(e^{-2R}/r)$。在 $j<d/2$ 部分，$U_j\le U_{\lceil d/2\rceil}$ 由 $p_{j-1}(A)/p_j(A)\le z$ 给出，故该部分总比值至多 $O(d e^{-dr})=o(1/r)$。先令 $d\to\infty$ 再令 $R$ 增大，得到

$$
 \sum_{j=0}^d U_j/U_d\sim(1-t^2)^{-1}.
 \tag{12}
$$

## 恢复实际测度

若 $\kappa\to\infty$，前文的 Gram 估计给 $\lambda_d(\mu_k,A)/\lambda_d(\nu_k,A)=1+O(d/k)$，此处只用 Gram 矩阵的算子范数界，对所有 $A\ge1$ 都有效。此时 $X\to1$ 一致，归一化的正核期望使 $\mathcal D_\phi(t)\to1$。

若 $\kappa$ 保持有界，$w\to0$ 使 $r\to0,\ t\to1$。由 (12)，$U_d/\sum U_j\to0$，结合[一次降阶夹逼](edge.md)得

$$
 1\le\frac{\lambda_d(\mu_k,A)}{\lambda_d(\nu_k,A)}
 \le \frac{z^2\sum_{j=0}^d U_j}{\sum_{j=0}^{d-1} U_j}\longrightarrow 1 .
$$

又 $1\le\phi(X)\le Y^{-1/2}$，由 $Y$ 的线性因子分解，$1\le\mathcal D_\phi(t)\le2/(1+t)\to1$。这就补齐了所有 $z\to1,\ \Lambda\to\infty$ 的子列。由 (12)、(11a) 及 (3) 的范数乘积，得到与 [式 (9)](outer.md) 完全相同的相对首项。这里的相对估计限定在宽度比，不能直接推断 $z\uparrow1$ 时带有公共因子 $(1-z)^{-1}$ 的绝对界。
