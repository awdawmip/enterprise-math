# 一个块共用一个硬截点

## 1. 主结论

用[式 (1) 前的定义](extract.md)。每个块任取一个实数 $0\le y=y_N\le N$，整块都观测 $G_y(n)$，包括逐点更新的 $N<p\le n$。原始计数中心仍为全行的 $\alpha_n$。以下上界对全部 $y$ 成立，
$$
                \Delta_N(G_y;V)^2\ll N^{2\Theta-1}(1+\log N)^6.         \tag{18}
$$
由[同轮硬截误差 (11)](../carry_ports/cutoff.md)与[全行界 (3)、(5)](../carry_gram/identities.md)直接得到，$y<2$ 用 $y=2$ 和 $O(1)$ 即可。

**定理 2。** 任给常数 $C_0>0$，只要每个充分大块满足
$0\le y_N\le C_0 N/\log N$，就有
$$
 \boxed{\displaystyle
 \lim_{N\to\infty}\frac{\log(1+\Delta_N(G_{y_N};V)^2)}{\log N}
                                =2\Theta-1.}                         \tag{19}
$$
选点不需单调，相邻块无须共用规则，允许按该块的全部算术数据选点。如果存在一枚实部为 $\Theta>1/2$ 的零点，可将允许范围扩大到任意 $y_N=o(N)$。在 RH 下所有 $0\le y_N\le N$ 均由 (18) 得 (19)。另见[较大截点](short.md)。

这一结论包括[前稿的第二个平均族](../carry_ports/family.md)的每一个成员。即使让 $\tau_N$ 逐块选到最小能量处，$y_N=\tau_N N/\log N$，$1\le\tau_N\le60$，同一极限也成立。前稿从一族的平方平均得到上极限，没有由平均推出每一个参数。

## 2. 固定截点的两个额外项

对 $x=Ne^u$，$n=\lfloor x\rfloor$，置
$$
 R(t)=\kappa(t)-\tfrac12,\qquad c=\tfrac12-g,\qquad
 \mathcal J_N(u)=bE(x)-E(2x),\qquad
 \mathcal F_{y,N}(u)=\int_{(0,y]}R(x/z)\,dE(z).
$$
由[连续行 (13)](ratio.md)，将全行减去 $(0,y]$ 部分，几乎处处有
$$
          G_y(n)=\mathcal J_N(u)-cE(y)-\mathcal F_{y,N}(u)
                              +O(\sqrt N).                           \tag{20}
$$
全行的积分等于 $\mathcal J_N(u)+O(\sqrt N)$，可取 (13) 中 $y=0$ 再用[全行式 (1)–(3)](../carry_gram/identities.md)得到。$y$ 是整块共同的常数，故 $cE(y)$ 被 $p(-D)$ 的检验消去。$\mathcal F_{y,N}$ 的频率从 $N/y$ 起。

以后的 $y$ 可取 $\ge2$。记 $K=N/y$，$W=\min(T,K)$。本页证明时假设 $K\to\infty$。在一个固定分段内部用[抽取引理](extract.md)，$\ell=1$，$H=W$。$\mathcal J_N$ 按零点展开后 $A_N(\rho)=2^\rho-b$ 一致有界，平滑误差 $O(1)$。对 $\mathcal F_{y,N}$ 不先逐个零点取模。我们将证明
$$
       \left|\int_I \Psi(u)\mathcal F_{y,N}(u)\,du\right|
       \ll e^{-c_*W}\left(|E(y)|+\int_0^y|E(z)|\,dz/z\right),
                         \qquad c_*>0.                              \tag{21}
$$

## 3. 高斯对周期余项的压制

对任一固定 $j$ 阶导数，$\Psi^{(j)}$ 是 $p(-D)$ 与该导数作用在一组高斯截断上的结果。先考察其中一个全高斯
$\Phi(u)=\sqrt{W/(2\pi)}\exp(-W(u-u_i)^2/2)$，
$0\le u_i\le L$。对 $X\ge W$，
$$
        \int_{\mathbb R}\Phi^{(j)}(u)R(Xe^u)\,du
                                    \ll_j e^{-c_0 W}.                \tag{22}
$$
证明可取 $R$ 的 Fejér 和。其常数项为零，非零 Fourier 系数绝对值 $\ll 1/|h|$。对每个非零模式将 $u$ 的积分线移至 $u+i\,\operatorname{sgn}(h)\theta$，其中 $\theta>0$ 是小的绝对常数。高斯使两端的竖边趋零，移动途中相位的模不超过 1。移动后按绝对值求和，得到上界
$$
 C_j W^{j+1/2} e^{W\theta^2/2}
 \int_{\mathbb R}(1+|u-u_i|)^j e^{-W(u-u_i)^2/2}
     \sum_{h\ge1}\frac{e^{-2\pi h X e^u\sin\theta}}{h}\,du.
$$
在 $|u-u_i|\le1$ 时，和为 $O_\theta(e^{-2\pi e^{-1}W\sin\theta})$，而 $2\pi e^{-1}\sin\theta>\theta^2$。在其余部分，由 $-\log(1-e^{-z})$ 得和为 $O_\theta(1+|u|)$，用高斯尾部。取例如 $\theta=1/8$，两部分均有严格指数衰减。Fejér 和有一致上界，在 $u$ 的几乎每一点收敛，故 (22) 成立。

恢复 $\chi$ 及其导数的代价由实轴高斯尾界为 $O(e^{-c_d' W})$。由 (3) 中 $\sum|r_i|\le1$，对所有 $z\le y$ 有
$$
 B_\Psi(z)=\int_I\Psi(u)R(Ne^u/z)\,du\ll e^{-c_*W},\qquad
 z B_\Psi'(z)=\int_I\Psi'(u)R(Ne^u/z)\,du\ll e^{-c_*W}.
$$
导数式来自把 $\log z$ 的平移移到光滑紧支撑函数上，无须逐点微分 $\kappa$。对 $\int_{(0,y]}B_\Psi\,dE$ 分部积分得到 (21)，原点端因 $E(z)=-z$ 消失。

## 4. 极慢下降截点下的端点

标准点态界 $|E(y)|\ll y^\Theta\log^2(2y)$ 足以证明 $K\gg T$ 的情形。如果 $K$ 增长非常慢，(21) 的 $e^{-c_*K}$ 未必吸收 $\log^2 y$，故另证一个只损失 $K$ 次幂的界。首先有
$$
                     \int_0^y |E(z)|\,dz/z\ll y^\Theta .              \tag{23}
$$
在每个 $[U,2U]$，$U\ge2$，用[全行式 (6) 后的局部平方估计](../carry_gram/identities.md)，取 $E$ 对应的零点系数 $-m_\rho/\rho$，得 $L^2(dz/z)$ 范数 $O(U^\Theta)$。Cauchy 不等式和二进求和给 (23)。

设 $r=\deg p$，在检验区间 $I$ 内取固定非负光滑函数 $\eta$，支撑在内部且积分为 1。另用
$$
                    \Xi(u)=K^{-r}p(-D)
                       \big(\eta(u)e^{-2\pi i K e^u}\big).
$$
有 $\|\Xi\|_\infty\ll1$，$\|\Xi'\|_\infty\ll K$，且
$$
      \int_I \Xi(u)R(K e^u)\,du
        =(2\pi i)^r p_r\,\widehat R(1)\int_I e^{ru}\eta(u)\,du+O(1/K).
$$
这里 $p_r$ 为首项系数，$\widehat R(1)=\int_0^1 R(t)e^{-2\pi it}dt=i/\pi\ne0$。只需在 $p(-D)$ 中保留全部导数落在指数相位上的最高次项，其余为 $O(1/K)$。对 $R(t)e^{-2\pi i t}$ 减去均值后，用有界周期原函数及 $t=Ke^u$ 分部积分即可。故左边的模最终有正下界。

对 $B_\Xi$ 如第 3 节作分部积分。端点系数 $B_\Xi(y)$ 恰是上面有正下界的量，积分内的 $z B_\Xi'(z)$ 只用 $O(K)$。在 (20) 中配对 $\Xi$，固定拟合函数及 $cE(y)$ 均被消去。(1) 和 $\|\mathcal J_N\|_{L^2(du)}\ll N^\Theta$ 给出
$$
      |E(y)|\ll N^\Theta+K y^\Theta
                               +\sqrt N\,(1+\Delta_N(G_y;V)).          \tag{24}
$$
该估计从待研究的实际行恢复端点，不需要对 $\psi(y)$ 假设统一的平方根界。

## 5. 完成下界

若 $K\ge T$，在 (21) 中用标准点态界和 (23)，以 $e^{-c_* T}$ 吸收 $\log^2(2y)$。若 $K<T$，改用 (23)、(24)，以 $e^{-c_* K}$ 吸收 $K$。这样[抽取引理 (5)、(8)、(9)](extract.md)与 (20)、(21) 一起给出
$$
 \begin{aligned}
 C W^C\sqrt N(1+\Delta_N(G_y;V))
 &\ge c_{\rho_0} N^{\beta_0}
    \exp\!\left(-C_{\rho_0,a}W^{\delta_a}\log^6(2W)\right)\\
 &\hspace{4mm} -C W^C N^a-C N^\Theta e^{-c' W}.                     \tag{25}
 \end{aligned}
$$
$c'>0$ 不依赖 $a,\rho_0$。常数 $c_{\rho_0}>0$ 来自 $|2^{\rho_0}-b|>0$。

若 $K\ge T/C_0$，则 $W\ge T/\max(1,C_0)$，与[式 (17)](ratio.md)一样先定 $c'$，再取 $0\le\Theta-\beta_0<c'/(2\max(1,C_0))$ 的任意固定离线零点，得到 (19)。这里无需 $\Theta$ 取得。若 $\beta_0=\Theta>1/2$，则任何 $K\to\infty$ 都使 (25) 的最后一项小于主项的任意固定正比例，因为 $W^{\delta_a}\log^6(2W)=o(W)$。倒数第二项同理。又 $W\le T$，主项的损失为 $N^{o(1)}$，所以此时得到任意 $y_N=o(N)$ 的结论。
