# 有限秩商上的转移、初等因子与精确余差

这里取 [整块转移](block.md) 的一变量版，$r$ 任意，$p\ge5$。$z$ 和 $z-1$ 都须为单位。设
$$
 \mathscr B=\mathbf Z_p\langle Y\rangle,\qquad
 A(Y)=\prod_{j=1}^r (Y+\alpha_j),\qquad
 (\mathcal D h)(Y)= z A(Y)h(Y+1)-Y^r h(Y).
$$
因为 $b_{n+1}(n+1)^r=b_n z A(n)$，有精确端点公式
$$
 M_N(\mathcal D h)=N^r b_N h(N).
 \tag{19}
$$
本篇构造的商是关于 $Y$ 的差分算子的余核。所有特征向量和初等因子均指此处明确定义的转移。若要认同为某个算术几何实现里的晶体 Frobenius，还需另外的比较映射。

## 1　整分解

**定理二。** 一变量转移 $\mathcal T$ 保持 $\mathcal D\mathscr B$。商
$$
 \mathscr E=\mathscr B/\mathcal D\mathscr B
$$
是自由 $\mathbf Z_p$ 模，基为 $1,Y,\ldots,Y^{r-1}$ 的类。诱导的 $\overline{\mathcal T}$ 的初等因子恰为 $1,p,\ldots,p^{r-1}$。

首先有
$$
 \mathcal T(\mathcal D h)=p^r\mathcal D\left(\Phi(Y)h(pY)\right).
 \tag{20}
$$
确实，内和中的差分相消，下端为 $-(pY)^r h(pY)$。上端为 $b_p(0,pY)\,p^r(Y+1)^r h(pY+p)$，其中
$$
 b_p(0,pY)\,(Y+1)^r=z A(Y)V(Y).
$$
这由提取每条短积中含 $p$ 的线性因子得到。结合 $\Phi(Y)V(Y)=\Phi(Y+1)$ 即成 (20)。

每个 $\mathcal D Y^j$ 都是次数 $r+j$、首项系数为单位 $z-1$ 的多项式。对有限多项式逐项从最高次消去，得到
$$
 f=P+\mathcal D h,\qquad \deg P<r .
$$
整分解映射的两部分均不降系数赋值，故由连续性延拓到 $\mathscr B$。若 $(P,h)\ne(0,0)$，除去共同的最高 $p$ 幂再模 $p$，同样的首项论证给出
$$
 \nu(f)=\min\{\nu(P),\nu(h)\}.
 \tag{21}
$$
因此分解唯一。

## 2　模 $p$ 的基本矩阵

把基数暂记为不定元 $t$，在 $\mathbf F_p[t,x]/(x^r)$ 中设
$$
 F(t,x)=\sum_{i=0}^{p-1}t^i
       \prod_{j=1}^r\frac{(\alpha_j+x)_i}{(1+x)_i},
 \quad \theta=t\,d/dt,\quad
 B_{kj}(t)=[x^j]\,(\theta+x)^k F(t,x)
 \quad(0\le k,j<r).
$$
**引理。** 对任意 $t_0\in\overline{\mathbf F}_p\setminus\{0,1\}$，$B(t_0)$ 可逆。

有
$$
 ((\theta+x)^r-tA(\theta+x))F=0 .
$$
中间系数用相邻项递推。零次系数为 $x^r=0$，$t^p$ 项的每条上参积 $(\alpha_j+x)_p$ 都含 $x$ 因子，所以同样为零。把 $(\theta+x)^r F$ 用低阶向量消去，唯一需要的分母是 $1-t$。故
$$
 \theta B=H(t) B-B J,
 \qquad J_{i,i+1}=1
$$
其中 $J$ 其余位置为零，$H$ 的前 $r-1$ 行是上移，最后一行来自上面的消元。为说明核在特殊点上如何传递，令 $\nabla=\theta-H$ 作用于列向量。由 Leibniz 公式在特征 $p$ 下
$$
 (\nabla^p-\nabla)(f v)
   =f(\nabla^p-\nabla)v+(\theta^p-\theta)(f)v
   =f(\nabla^p-\nabla)v.
$$
最后一步用 $\theta^p=\theta$ 在 $\mathbf F_p(t)$ 上成立，因为 $\theta^p$ 也是导子且在 $t$ 上与 $\theta$ 相同。于是 $\nabla^p-\nabla$ 由一个矩阵表示，其系数在 $t_0$ 正则。由 $\nabla B=-BJ$ 得
$$
 (\nabla^p-\nabla) B=B(J-J^p).
$$
可见 $\ker B(t_0)$ 在 $J-J^p$ 下不变。$J-J^p=J(I-J^{p-1})$，后面因子可逆且与 $J$ 交换。故该幂零算子的核恰为首个坐标轴。若 $\ker B(t_0)$ 非零，反复施加该算子即得首列全零。

但首列 $v$ 满足 $\theta v=Hv$。在 $t_0\ne0,1$ 处若全零，逐次微分即得 $F(t,0)$ 的各阶导数在该点全零。该多项式次数小于 $p$，常数项为一，矛盾。引理得证。此证法不要求 $p>r$，也不要求上参互异。

## 3　初等因子与余项控制

写
$$
 F_k(u)=\sum_{i=0}^{p-1}z^i
   \prod_{j=1}^r\frac{(\alpha_j+u)_i}{(1+u)_i}(u+i)^k
   =\sum_{j\ge0} m_{jk}u^j .
$$
各 $m_{jk}\in\mathbf Z_p$。$0\le j,k<r$ 的矩阵 $M=(m_{jk})$ 模 $p$ 是 $B(\bar z)^t$，所以可逆。对 $k<r$，
$$
 \mathcal T(Y^k)=\Phi(Y)\sum_{j<r}p^j m_{jk}Y^j+p^r U_k,\qquad U_k\in\mathscr B .
 \tag{22}
$$
令 $C$ 的第 $j$ 列是 $\Phi(Y)Y^j$ 在商基中的坐标。$C\equiv I\bmod p$。由 (22)
$$
 \overline{\mathcal T}=C\,{\rm diag}(1,p,\ldots,p^{r-1})\,M+p^r U.
$$
左乘 $C^{-1}$ 再按行除去 $p^j$，余下的矩阵模 $p$ 仍为 $M$，证毕。

对次数 $<r$ 的非零多项式 $P$，令 $P'$ 为 $\mathcal T P$ 在商中的唯一低次代表。由初等因子定理及 (22) 还有
$$
 \nu(P)\le\nu(P')\le\nu(P)+r-1,\qquad
 \nu(\mathcal T P-P')\ge\nu(P')+1 .
 \tag{23}
$$
第二个估计中，$p^r U_k$ 合成的余项已满足精度。除去它后，低次系数列 $\operatorname{diag}(1,p,\ldots,p^{r-1})MP$ 经 $C$ 作用不改变赋值。再用 $\Phi\equiv1\bmod p$ 与 $C\equiv I\bmod p$ 即得。

## 4　中间特征向量的充要条件

**定理三。** 在本篇的假设下取 $r=2c+1$，$1\le c\le3$，$w\in\mathbf Z_p[Y]$ 次数至多 $c$。令 $\eta=\chi p^c$，$\chi\in\mathbf Z_p^\times$，$W_N=M_N(w)$，$D_{a,N}=W_{p^aN}-\eta W_{p^{a-1}N}$。下列三项等价。

1. $\overline{\mathcal T}[w]=\eta[w]$。
2. 对唯一的 $H\in\mathscr B$ 有 $\mathcal T w-\eta w=p^r\mathcal D H$。
3. 对所有 $a\ge1$ 有 $\nu(\mathcal T^a w-\eta\mathcal T^{a-1}w)\ge ra$。

任一项成立时，令 $L=H/\Phi$，则有精确等式
$$
 \boxed{D_{a,N}=p^{ra}N^r b_{p^a N} L(p^{a-1}N)}
 \qquad (a,N\ge1).
 \tag{24}
$$
若 $p\ge r$，上列三项还等价于所有 $a\ge1$、仅 $1\le N\le r$ 的 $D_{a,N}\in p^{ra}\mathbf Z_p$。

**证明。** 记 $g=\mathcal T w-\eta w$。若第一项成立，$g\in\mathcal D\mathscr B$。同时
$$
 \Phi^{-1}g=\sum_{i<p}b_i(0,pY)w(pY+i)-\eta\,\Phi^{-1}w
$$
模 $p^r$ 次数小于 $r$。内和用 [整块转移](block.md) 的次数界，第二项用该篇 (8) 与 $\nu(\eta)=c$。若 $\nu(g)=k<r$，则 $g/p^k$ 的模 $p$ 值和 $\Phi^{-1}g/p^k$ 相同，是非零低次多项式。由 (21) 它又是 $\mathcal D\mathscr B$ 的元素，矛盾。故 $g\in p^r\mathcal D\mathscr B$。这证明第二项。

由 (20) 立得第三项。精确地，
$$
 \mathcal T^{a-1}g=p^{ra}\mathcal D
  \left(H(p^{a-1}Y)\prod_{j=0}^{a-2}\Phi(p^j Y)\right).
$$
取 $M_N$ 再用 (19)、[整块转移](block.md) 的 (2)、(10)，将 $b_N$ 合并进连乘就得 (24)。

反过来，若 $[g]\ne0$，写
$$
 \mathcal T^j g=P_j+\mathcal D h_j,\qquad
 d_j=\nu(P_j),\quad\deg P_j<r .
$$
商转移可逆于分式域上，故各 $d_j$ 有限，且由 (23) 有 $d_j\le d_0+(r-1)j$。这直接排除第三项。对 $p\ge r$ 的附加结论，用 (20)、(21)、(23) 得
$$
 \nu(h_{j+1})-d_{j+1}\ \ge\
 \min\{1,\,\nu(h_j)-d_j+1\}.
$$
故充分大的 $j$ 满足 $\mathcal T^j g/p^{d_j}\equiv P_j/p^{d_j}\bmod p$。右边非零，次数小于 $r$。由 $p\ge r$，在 $n=0,\ldots,r-1$ 中必有一处非零。于是
$$
 v_p(D_{j+1,n+1}-D_{j+1,n})
    =d_j+v_p(b_n)
    \le d_0+(r-1)j+\max_{0\le i<r}v_p(b_i).
$$
约定 $D_{a,0}=0$。上界最终小于 $r(j+1)$，与前 $r$ 个整倍数的全层同余矛盾。定理得证。

**有限精度版。** 若只知 $[g]\equiv0\bmod p^d$，$d\ge r$，则 $g=p^r\mathcal D H+p^d P$，两项参数均整。这由 (21) 与第一步同样的低次论证得到。故 (24) 对所有 $a,N$ 取模 $p^d$ 后仍成立，特别给出所有 $a\le\lfloor d/r\rfloor$、任意 $N$ 的 $p^{ra}$ 同余。

**首位。** 对 $c=1,2$，(8) 可再多用一阶，所以 $\Phi^{-1}g\bmod p^{r+1}$ 次数至多 $r$。若第二项成立，$\mathcal D H\bmod p$ 也至多 $r$ 次。因此 $H\bmod p$ 为常数，$L\bmod p$ 同样为常数。对任意 $u,v\in\mathbf Z_p$ 有
$$
 L(u)-L(v)\in p(u-v)\mathbf Z_p .
 \tag{25}
$$

## 5　对秩五族的解释

在 [定理一](rank5.md) 的两族中，$z-1$ 仅在奇素数 $3,5$ 的子集上不是单位。取 $p\ge7$。(18) 在 $X=0$ 时由 $G(0)=1$ 正是定理三的第三项。因此秩五的商转移精确满足
$$
 \overline{\mathcal T}[w(0,Y)]=p^2 [w(0,Y)].
$$
原始系数向量在商的前 3 个基向量中给出一条本原特征线。其特征值的赋值为二，正居 $0,1,2,3,4$ 五个初等因子赋值的中央。这里没有从初等因子反推特征值，特征线是靠精确终止等式及公共核的收缩证明的。

取 $N=1$，$b_{p^a}=b_1\prod_{j<a}\Phi(p^j)$ 为单位。令 $d_a=D_{a,1}/(p^{5a} b_{p^a})$。由 (24)、(25) 有
$$
 d_a=L(p^{a-1}),\qquad d_a\equiv L(0)\pmod{p^a},\qquad
 D_{a,N}\equiv p^{5a}N^5 b_{p^a N}\,d_a\pmod{p^{6a}} .
$$
这给出全层同余之外的余差控制。$p=5$ 时 [定理一](rank5.md) 仍适用，此处的商分解没有覆盖该素数。

本篇同时适用于 [同轮秩三材料](../jt2/powers.md) 的 $X=0$ 限制。同组并行研究也由三阶 Wronskian 考虑过初等因子，本篇用 $p$ 曲率处理一般秩。全部证明属于知情作者侧，不计作独立核验。
