# 真实层多项式的任意阶展开与全层绝对偏差

[初等分层证明](README.md)给出了任务指定的增长解。这里沿同一作者登记和辅助标量读数，给出一条独立于逐层计数的解析路线。它把真尾的逐层绝对值也控制住，并确定可达到的最优误差量级。本文说的逐层绝对值是在每个完整算术层内部相加之后取的。本文不用 RH。

## 1. 结论

用前文 $X,L,\ell,z,W,s,x=Xt,\Omega_x,L_R$，并稍作一般化。固定 $0<\delta<1/2$ 和 $C_0>0$，允许

$$
 \delta\le r\le1-\delta,\qquad R=\lfloor e^\xi X^r\rfloor,\quad
 |\xi|\le C_0,\qquad B=\log R .
$$

$W,R$ 在 $1/2\le t\le2$ 的整个窗口保持固定。含重数使用复标记 $w$，记

$$
 \mathcal T(w)=\frac1x\sum_{(n,W)=1} w^{\nu(n)} L_R(n)\Omega_x(n),\qquad
 D(w,r)=\partial_r\mathscr C(w,r)
       =\frac{\sin\pi w}{\pi}e^{w\log((1-r)/r)}.
$$

$\mathscr C$ 是[前文 §4](README.md)的整生成函数。$\mathcal T$ 的一次项是 $h_R\sum_p\Omega_x(p)/x$，还没有减去对数加权普通素数。$j\ge2$ 次系数就是 $A_j(x)/x$。令 $m_i(t)=\int_1^4\Omega_1(v)(\log(tv))^i\,dv$，$m_0=2s$。

**全层一阶式。** 任取固定 $Q>1$，对 $|w|\le Q$ 及上述全部参数，

$$
 \mathcal T(w)=m_0\mathscr C(w,r)+
 \frac{D(w,r)}L\{m_0(\xi+h_z(w))-r m_1(t)\}
 +O_Q((1+\ell)^2/L^2), \tag{1}
$$

其中

$$
 h_z(w)=(1-w)\gamma+
 \sum_{p\le z}\log p\left(\frac1{p(p-1)}-\frac w{p-1}\right)
 +\sum_{p>z}\frac{(1-w)^2\log p}{(p-1)(p-w)}.
 \tag{2}
$$

以下省略对 $\delta,C_0$ 的常数依赖。全式在固定复圆盘上一致，故 $j$ 次系数的余项带有因子 $Q^{-j}$。特别地，令 $d_j(r)=[w^j]D(w,r)$。对原题 $r=2/3,\ \xi=0$，

$$
 \sum_{j\ge2}\left|A_j(x)/x-2s c_j(r)\right|
 =\frac{2s\log z}L\sum_{m\ge1}|d_m(r)|+O(1/L). \tag{3}
$$

[尾项证明](tail.md)进一步给出，对每个固定 $a>0$ 和 $J=\lfloor a\ell/\log\ell\rfloor$，

$$
 \sum_{j>J}|A_j(x)|/x=(2s+o(1))\sum_{j>J}|c_j(r)|=L^{-a+o(1)}. \tag{4}
$$

因而在原题指定的 $a=2$ 下，保留层绝对误差加**带符号**真尾绝对值，也具有 (3) 的整个首项。该真尾本身有上界 $L^{-2+o(1)}$。式 (4) 的下界针对逐层绝对值之和。

## 2. 完整二变量展开

将真实内层中的 $k=md$ 合并。对所有 $n$，恰有

$$
 L_R(n)=\sum_{k\le R} a(n,k),\qquad
 a(n,k)=\frac{\mu^2(k)}{\varphi(k)}
          \prod_{p\mid k,\,p\mid n}(1-p).
 \tag{5}
$$

平方自由性与 $m,d$ 互素合起来正好给 $\mu^2(k)$，因子 $(1-p)$ 来自 $p$ 放在 $m$ 或 $d$ 的选择。取独立复变量 $S,U$，写 $T=S+U$。在 $\Re S,\Re U>0$，$X$ 充分大时有绝对收敛的恒等式

$$
 \mathcal A(S,U)=\sum_{(n,W)=1}\sum_{k\ge1}
       \frac{w^{\nu(n)}a(n,k)}{n^{1+S}k^U}
 =\zeta(1+U)\left(\frac{\zeta(1+S)}{\zeta(1+T)}\right)^w E(S,U).
$$

确切的素数因子为

$$
 A_p=\begin{cases}
 1+p^{-U}/(p-1),&p\le z,\\
 (1-wp^{-1-S})^{-1}\{1+(1-wp^{-S})p^{-U}/(p-1)\},&p>z.
 \end{cases}
$$

这包含 $p$ 在 $n$ 中的**所有重数**。令

$$
 E=\prod_p E_p,\qquad
 E_p=A_p(1-p^{-1-U})
       (1-p^{-1-S})^w(1-p^{-1-T})^{-w}. \tag{6}
$$

在 $S,U,T$ 的实部均大于 $-1/8$ 的带内，$p>z$ 时三个一阶项相消，$E_p=1+O_Q(p^{-7/4})$。例如乘开时先将 $p^{-U}/(p-1)$ 换成 $p^{-1-U}$、将 $p^{-T}/(p-1)$ 换成 $p^{-1-T}$，误差 $O_Q(p^{-15/8})$。小素数的有限乘积照原式保留。

写 $Z(v)=v\zeta(1+v)$，以 $Z(0)=1$ 取解析支，在原点定义

$$
 H(S,U)=Z(U)\{Z(S)/Z(T)\}^w E(S,U)
       =\sum_{i,j\ge0} H_{ij}(w) S^i U^j .
$$

这里 $H_{ij}$ 随 $z$ 变化。在 $U=0$，无论 $p$ 在轮积内外，都有 $(1-1/p) A_p=1$。所以

$$
 H(S,0)=1,\qquad H_{00}=1,\quad H_{i0}=0\ (i>0),\quad H_{01}=h_z(w). \tag{7}
$$

最后一式由 $Z'(0)=\gamma$ 及对 (6) 求对数导数得出。除以 $\log p$，局部贡献在 $p\le z$ 为 $(1-w)/(p-1)-1/p$，在 $p>z$ 为 $(1-w)/(p-1)-(1-w)/(p-w)$，即 (2)。

**任意阶公式。** 记 $I(Y,B)=\mathscr C(w,B/Y)$，导数分别在保持另一变量固定时取。对每个固定正整数 $M$，

$$
 \boxed{\displaystyle
 \mathcal T(w)=\int_1^4\Omega_1(v)
 \sum_{i+j<M}H_{ij}(w)
     (\partial_Y^i\partial_B^j I)(L+\log(tv),B)\,dv
 +O_{M,Q}\left(\left(\frac{1+\ell}L\right)^M\right).} \tag{8}
$$

所有 $H_{ij}$ 都在 $|w|\le Q$ 解析且 $\ll_{i,j,Q}(1+\ell)^{i+j}$。保留 $B=\log\lfloor e^\xi X^r\rfloor$ 时公式已经包括取整；若写成 $rL+\xi$，改变为 $O_{M,Q}(X^{-\delta}/L)$。把 (8) 取 $M=2$ 并展开分母即得 (1)。

## 3. 两个锐截断的处理

我们给出移线所需的平滑与误差细节。取非负光滑质量一函数 $\rho$，支撑在 $[-1,1]$，设 $\rho_\epsilon(h)=\rho(h/\epsilon)/\epsilon$，$\epsilon=L^{-N}$，其中 $N$ 为依赖 $Q,M$ 的足够大固定整数。独立平均
$\Omega_{xe^h}(n)$ 及 $\mathbf1_{k\le R e^b}$，两个偏移都用 $\rho_\epsilon$，外部除数仍为 $x$。

记 $D_0=\max(1,Q)$。对 $1\le y\le 16X$，

$$
 \sum_{m\le y,(m,W)=1}D_0^{\nu(m)}
 \le y\prod_{z<p\le16X}(1-D_0/p)^{-1}
 \ll_Q y L^{C_Q}.
$$

因 $k$ 平方自由，$\prod_{p\mid(k,n)}|1-p|\le\sum_{d\mid k,d\mid n}d$。按 $n=dm$ 展开，完全积性允许 $d,m$ 有公因子。对任意 $k$，得到

$$
 \sum_{n\le16X,(n,W)=1}D_0^{\nu(n)}|a(n,k)|
 \ll_Q X L^{C_Q}\,\tau_b(k)/k ,
$$

其中 $b$ 在本段表示固定整数 $b\ge 2(1+D_0)$，$\tau_b$ 为有序 $b$ 因子函数。的确 $\varphi(k)^{-1}\le 2^{\nu(k)}/k$，而平方自由 $k$ 上 $\tau_b(k)=b^{\nu(k)}$。求和至 $2R$ 只增加对数幂。对短段 $Re^{-\epsilon}\le k\le Re^\epsilon$，在有序分解中选最大因子，余下的乘积 $m\ll R^{1-1/b}$。最大因子的个数至多 $O(\epsilon R/m+1)$。求和于余下 $b-1$ 个因子，得

$$
 \sum_{|\log(k/R)|\le\epsilon}\tau_b(k)/k
 \ll_b (\epsilon+R^{-1/b})L^{b-1}.
$$

因此 $k=R$ 等锐端点一并付清。核在对数尺度上 Lipschitz，平均核的误差是 $O(\epsilon)$。两处共计 $O_{Q,M}(L^{-M-2})$，由此确定足够大的 $N$。

记 $K_\epsilon(u)=\int\rho_\epsilon(h)e^{hu}dh$ 和 $M_t(S)=\int_1^4\Omega_1(v)(tv)^S\,dv$。Mellin 反演与平均的 Perron 公式给平滑值

$$
 \frac1{(2\pi i)^2}
 \int_{\Re S=1/L}\int_{\Re T=2/L}
 e^{(L-B)S+BT}M_t(S)K_\epsilon(1+S)K_\epsilon(U)
 \left(\frac{T}{S}\right)^w\frac{H(S,U)}{U^2}\,dT\,dS ,
 \qquad U=T-S . \tag{9}
$$

这里及下文 $(T/S)^w=\exp(w(\log T-\log S))$，对两个变量分别取主支。式中 $M_t$ 是对第一变量 $n^{-1-S}$ 的反演矩。两个 $U^{-1}$ 分别来自截断和 $\zeta(1+U)$。原直线上 (9) 的算术部分有固定对数幂界，直接用上面的局部因子或其绝对级数即可。$K_\epsilon$ 在有界实部带内对每个 $A$ 为 $O_A((1+\epsilon|\Im u|)^{-A})$。两变量都平滑是为了在截断反演之后仍能任意阶求导。

## 4. 移线与对角极点

以下证明在 (9) 中把 $H$ 换成总次数小于 $M$ 的 Taylor 多项式，代价 $\ll_{M,Q}((1+\ell)/L)^M$。要点是使用嵌套的两条围道，让 $T-S$ 一直离零至少 $c/L$。没有把两次沿同一条割线的积分作绝对估计。

**解析域与增长。** 取 $P=L^{N+3}$，$\eta=c_*/(1+\ell)$。用经典 de la Vallée Poussin 零点自由域 $\zeta(\sigma+iu)\ne0$ 于 $\sigma\ge1-c/\log(2+|u|)$（除去极点）。选足够小的固定 $c_*$，使 $Z$ 在
$|\Re v|\le 16\eta,\ |\Im v|\le 4P$ 无零。另要求 $4\eta<1/8$。在 $|\Re v|\le 3\eta,\ |\Im v|\le 3P$ 上，从实正半轴延续的 $\log Z(v)$ 是 $O_N(1+\ell)$。给出细节以说明复幂的代价。以 $5\eta+i\Im v$ 为心，在半径 $10\eta$ 的圆盘上 $\log|Z|\ll\log(2P)$，由 $\zeta$ 在此带的多项式增长（在 1 处先去极点）即得。圆心处用 $\log(5\eta+i\Im v)$ 和绝对收敛的 Euler 对数，其绝对值之和 $\ll\log(2P)+\log(1/\eta)$。Borel–Carathéodory 在半径 $8\eta$ 给出所需界。分支与正实轴匹配。

在 $S,T$ 的实部介于 $-\eta$ 和 $2/L$，虚部绝对值至多 $P$ 时，(6) 的小素数部分绝对值至多 $\exp(C_Q\sum_{p\le z}p^{-1+2\eta})\ll L^{C_Q}$，因 $\eta\log z=O(1)$。大素数部分有上面给出的绝对界。因而 $H$ 至多为 $L^{O_{N,Q}(1)}$。

还需原点附近的较好界。取 $|S|,|U|\le c_1/(1+\ell)$，$c_1$ 足够小。小素数的
$(1+p^{-U}/(p-1))(1-p^{-1-U})$ 乘积有界，因为每项是 $1+O(p^{-2})$，常数一致。小素数的两项复幂合并后，对数和至多

$$
 C_Q |U|\sum_{p\le z} \frac{\log p}{p}\ll_Q 1 .
$$

$Z$ 因子在此也有界。故 $H\ll_Q 1$。二变量 Cauchy 估计给出 (8) 下所述系数界，且于一半半径的双圆盘内，

$$
 \left|H-\sum_{i+j<M}H_{ij} S^i U^j\right|
 \ll_{M,Q}(1+\ell)^M(|S|+|U|)^M. \tag{10}
$$

**两条围道。** 对差值积分作估计。先把两条虚部都截到 $[-P,P]$，在原直线上 $|S|,|T|,|U|\gg 1/L$。因 $|T|\le |S|+|U|$，虚部超过 $P$ 时至少一个平滑因子在其快速衰减区。由任意阶分部积分，尾为 $O_{M,Q}(L^{-M-2})$，包括 Taylor 多项式的全部项。现在固定 $T$，先移 $S$ 到 $\Re S=-\eta$，绕负实轴留出宽度 $2b_S$ 的割口，$b_S=1/(4L)$。右端封口为原点右半圆，半径 $b_S$。割口的两唇是 $\Im S=\pm b_S,\ -\eta\le\Re S\le0$。此时 $T$ 仍在 $2/L$，不越过 $U=0$。

水平边上 $|\Im S|=P$，$K_\epsilon(1+S)$ 任意幂衰减，指数的模有界，余因子至多 $L^{O_{N,M,Q}(1)}$，可忽略至 $O(L^{-M-2})$。左竖边（在割口外）有 $e^{-\eta(L-B)}\le e^{-\eta\delta L/2}$，即使 $T$ 沿原截断直线，全部只付固定对数幂。于是只需 $S$ 在两唇和小半圆上。

再对这些固定的 $S$ 将 $T$ 移到实部 $-\eta$，同样留口，但取 $b_T=1/(2L)$。整个 $S$ 路径均在 $T$ 留口内或其左端边界上。移线区域没有 $T=S$，且新边界距 $S$ 至少 $b_T-b_S$。$T$ 的水平段由 $K_\epsilon(U)$ 控制，因为此时 $|\Im S|\le b_S$，左竖边由 $e^{-\eta B}$ 控制。两类误差都可忽略至上述精度。此步骤只对差值使用；原始双极点将由第 5 节的精确变换保留。

最后在两条口边上令 $\sigma=LS,\ \theta=LT$。取小到使 $2\eta$ 及两个小半圆所在双圆盘满足 (10) 的 $c_*$。此时
$|\sigma|,|\theta|,|\theta-\sigma|\ge1/4$。面积微元 $L^{-2}$ 与 $U^{-2}$ 的 $L^2$ 抵消。复幂模至多 $C_Q(1+|\sigma|+|\theta|)^{2Q}$。指数模为

$$
 \exp\big((1-B/L)\Re\sigma+(B/L)\Re\theta\big)
 \ll_\delta \exp(-c_\delta(|\sigma|+|\theta|)).
$$

除去 $\{(1+\ell)/L\}^M$ 后，(10) 的其余因子至多是 $|\sigma|+|\theta|$ 的固定次多项式。两条缩放后的围道在任一单位长度带内的长度有一致上界。故绝对积分有界，完成所述替换。小圆离原点只有 $O(1/L)$，这一步不要求 $\Re w$ 小于 1。

## 5. 主项的精确反演

对 $Y>0,B'>0$，将 $I(Y,B')$ 在 $B'\ge Y$ 处扩为 $w$，在第一象限外扩为零。固定 $w$ 时它有界。由[生成函数的双 Laplace 变换](https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/generating/COMPLETE_LAYER_GENERATING_FUNCTION.md)，有

$$
 \int_0^\infty\!\!\int_0^\infty I(Y,B')e^{-SY-UB'}\,dB'\,dY
 =\frac{((S+U)/S)^w-1}{U^2}. \tag{11}
$$

为说明端点与整延拓，先取 $-1<\Re w<1$。写
$I(Y,B')=\int_0^1 D(w,u)\mathbf1_{uY<B'}\,du$，其中
$\int_0^1D(w,u)du=w$。做内外积分得到
$U^{-1}\int_0^1 D(w,u)/(S+uU)\,du$。置 $v=(1-u)/u$ 并作部分分式，对 $-1<\Re w<0$ 可直接使用 $\int_0^\infty v^w/(v+c)\,dv=-\pi c^w/\sin(\pi w)$，立即为 (11)。初取 $S,U$ 实正，随后延到两个右半平面。对有界复 $w$ 集及 $0<r'<1$，$\mathscr C(w,r')$ 在 $\Re w\le0$ 用积分、在 $\Re w\ge0$ 用 $w+\mathscr C(-w,1-r')$ 给出一致有界性。故 (11) 关于 $w$ 的延拓合法。

(9) 在原直线作 $T=S+U$，此时 $\Re U=1/L$。去掉 $H$ 的主核比 (11) 多 $1/U^2$，对应 $\delta_0(Y)(B')_+$。乘 $S^i U^j$ 等于对零延拓后的分布作 $\partial_Y^i\partial_{B'}^j$。两个平滑因子使一切反演可在紧支撑光滑测试函数上进行。具体地，沿实部加指数阻尼后用二变量 Fourier 反演，$S,U$ 的乘法由分部积分转成上述导数。$M_t$ 与 $K_\epsilon$ 的作用是取

$$
 \int_1^4\Omega_1(v)\iint
 \rho_\epsilon(h)\rho_\epsilon(b)e^h
 (\partial_Y^i\partial_{B'}^j I)(L+\log(tv)+h,B+b)\,dh\,db\,dv .
$$

这里 $Y\asymp L$，且 $B'/Y$ 在 $(0,1)$ 内固定紧区间，所有坐标边界和额外 $\delta_0$ 项都没有支撑。导数因而是普通函数，并且同一紧区间的任意固定阶导数为 $O_{i,j,Q}(L^{-i-j})$。去掉 $h,b$ 的平均及 $e^h$ 仅需 $O_{i,j,Q}(\epsilon L^{-i-j})$。与 (7)、(10) 合并即证 (8)。

## 6. 全层误差和轮积

普通素数定理的部分求和给 $\sum_{p\le z}\log p/(p-1)=\log z+O(1)$ 和 $\sum_{p>z}(\log p)/p^2\ll1/z$。故
$h_z(w)=-w\log z+O_Q(1)$。由 (1) 在圆 $|w|=Q>1$ 取系数并相加，

$$
 \sum_{j\ge2}
 \left| A_j(x)/x-m_0 c_j(r)+\frac{m_0\log z}{L}d_{j-1}(r)\right|
 \ll_Q 1/L .
$$

绝对值的反三角不等式给 (3)。由于 $d_1=1$，首常数严格为正。普通素数项对应 $h_z(0)=c_S$。对 $w=1$，$D(1,r)=0$，且 $\mathscr C(1,r)=1$，故没有轮积首项留在全部粗源总量中。对每个固定整数 $w$，所有严格正阶导数都消失，(8) 在可任取 $M$ 的意义下也给出该整数标记的全阶消去。

在临界 $r=1/2$，$D(w,1/2)=\sin(\pi w)/\pi$。式 (2) 的二次系数来自 $p>z$，为 $\sum_{p>z}\log p\,(p-1)/p^3\sim1/z$（将 $(1-w)^2/(p-w)$ 展开）。故在第 3 层有一项 $m_0/(Lz)\sim60m_0/L^2$。这只是一阶系数里随 $z$ 变化的部分。要求临界全二阶必须把 (8) 的二次 Taylor 项和窗内导数一起计入。
