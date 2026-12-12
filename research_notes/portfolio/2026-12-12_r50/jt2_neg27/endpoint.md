# 在小整数截断上插值求出极限

本页证明[转移式 (13)](transfer.md) 中 $\gamma_\infty=-6H_*$。所用初始数据只有[带参 WZ 等式](rank.md)、[转移式 (12)](transfer.md) 与 [Gauss 两权极限](../jt2_gamma/limit.md)。这里的插值用于证明中取极限，数值计算无需真的取这么多截断。

## 1. 双向差分

记 $P=p^d,\ Q=P/p,\ C_j=(1/3)_j(2/3)_j/(j!)^2$。本页 $C_j$ 与转移乘数 $C(X,Y)$ 用途不同。因 $C_j=\binom{2j}j\binom{3j}j/27^j$，它总是 $p$ 整的。由[伸缩乘数与一步差分的关系 (3)](../jt2_gamma/dual.md)，
$$
 C_P G(Q)=C_Q .
$$
其证明只用到 $R(X)$、$G(X)$ 和终止和的相邻比值，本处这三项与原来相同。

对正整数 $n$ 置
$$
 D_d(n)=\frac{E_{d,n}(0)-C_P E_{d,n}(1)}{P^3 n b_{Pn}} .
$$
用[式 (4)](rank.md) 将 $V_{sn}(0)-C_s V_{sn}(s)$ 对参数从 0 到 $s-1$ 展开，其中 $s=P,Q$。有
$$
 \begin{aligned}
 D_d(n)&=P^{-2}
 \left(J_P(n)-\frac{\varepsilon}{\Phi(0,Qn)}J_Q(n)\right),\\
 J_s(n)&=-\sum_{j=0}^{s-1} C_j\,T_{s,j}(n)
                   \frac{12j+3s n+5}{2j+1+s n},\\
 T_{s,j}(n)&=\frac{b_{sn}(j)}{b_{sn}}
   =\prod_{k=1}^j\left(1+\frac{2s n}{2k-1}\right)
    \prod_{k=1}^j\left(1+\frac{s n}k\right)^{-1}
    \prod_{k=1}^{2j}\left(1+\frac{s n}k\right)^{-1}.
 \end{aligned}
\tag{14}
$$
这里用 $C_jR(j)=C_{j+1}$、$g(j,sn)/(sn)=-(12j+3sn+5)/(2j+1+sn)$，以及[整块式 (7)](transfer.md) 的 $b_{Pn}/b_{Qn}=\Phi(0,Qn)$。$T_{s,j}$ 由上升阶乘换序得到，对 $j=s$ 也适用。

在 (14) 的右侧将 $n$ 改为变量 $y$。因 $s$ 是 $p$ 的幂，$1\le k\le 2s$ 时 $v_p(k)\le v_p(s)$。所以 $T_{s,j}(y)\in\mathbf Z_p[[y]]$（$0\le j\le s$）。$J_s$ 的末分式在展开时只需付出 $v_p(2j+1)\le v_p(s)$ 位。由此
$$
 D_d(y)\in p^{-3d}\mathbf Z_p[[y]] .
\tag{15}
$$
这些普通幂级数在 $y\in p\mathbf Z_p$ 收敛，特别包含下文所有采样点和零。这个论证只插值有限积比，无需将两条未除的 $b_{sn}$ 随 $n$ 插值。

## 2. 逐点分母的损失

由[转移式 (12)](transfer.md) 定义预期主项
$$
 A_d(y)=\gamma_d\big[y^2-C_P(1+y)(2+y)T_{P,P}(y)\big]
       \in\mathbf Z_p[[y]].
$$
我们先估计 $D_d(n)-A_d(n)$ 在 $n=p,2p,\ldots,4dp$ 处的值。令
$$
 L_d=\lfloor\log_p(12dp+3)\rfloor.
$$
对这些 $n$，
$$
 0\le v_p(b_{Pn})=v_p(b_n)\le3 L_d
$$
由 (7) 和三个二项式的阶乘计数成立。对 $0\le j<n$，
$$
 b_j(1)=b_j\,\frac{2(2j+1)}{(j+1)^2(j+2)},
 \qquad v_p(b_j(1))\ge-3L_d .
$$
因此 (12) 中两个 $p^d G_d(X)\mathcal M_{X,n}(f_d)$ 在 $X=0,1$ 时均有赋值至少 $d-3L_d$。再除以 $n b_{Pn}$ 至多损失 $4L_d$ 位。两处主项中的尾积 $P_*(PX,Pn)$ 都等于 1 模 $p^{d+1}$，而 $T_{P,P}(n)$ 在这些点为单位。于是
$$
 D_d(n)-A_d(n)\in p^{d-7L_d}\mathbf Z_p
 \qquad(n=p,2p,\ldots,4dp).
\tag{16}
$$
这里的损失随 $d$ 仅作对数增长。

## 3. 用整系数权恢复零点

记 $F(y)=D_d(y)-A_d(y)$。由 (15)，$F(pt)$ 的 $k$ 次系数赋值至少 $k-3d$。略去 $k\ge4d$ 的尾部时，在任意 $t\in\mathbf Z_p$ 处误差都属于 $p^d\mathbf Z_p$。对次数小于 $4d$ 的多项式 $f$，由 $4d$ 阶前向差分为零，
$$
 f(0)=\sum_{j=1}^{4d}(-1)^{j-1}\binom{4d}{j} f(j).
$$
这些权全整，不会损失额外精度。合并尾界和 (16)，即得
$$
 D_d(0)-A_d(0)\in p^{d-7L_d}\mathbf Z_p .
\tag{17}
$$
$F$ 随 $d$ 变化，故只靠逐点连续性不足以推出该结论。式 (15) 是统一恢复零点所需的系数控制。

## 4. 读出两个 Gauss 权

令 $S_s(f)=\sum_{j<s} C_j f(j)$。由 (14)，
$$
 D_d(0)=-P^{-2}\big[S_P(f)-\varepsilon S_Q(f)\big],\qquad
 f(j)=\frac{12j+5}{2j+1}=6-\frac1{2j+1}.
$$
另有 $A_d(0)=-2C_P\gamma_d$。$C_P$ 是单位，由逐层抽出 $p$ 倍数可化到 $C_1=2/9$，见[单位积比](../jt2_gamma/limit.md)。因 $d-7L_d\to\infty$，(17) 给出
$$
 2\gamma_\infty=
 \lim_{d\to\infty}\frac{S_P(f)-\varepsilon S_Q(f)}{P^2 C_P}.
$$
由[两权极限式 (11)](../jt2_gamma/limit.md)，右侧是
$6(-3H_*)-(-6H_*)=-12H_*$。两权极限也可由[参数分支上的精确余差](../jt2_dash/README.md) 在 $a=1/3$ 取得。故 $\gamma_\infty=-6H_*$。代回[式 (13)](transfer.md) 即得[主文式 (1)](README.md)。零点恢复的损失只在确定真正的极限时出现，回到第 $d$ 层使用的是 (11) 给出的完整 $d$ 位精度。
