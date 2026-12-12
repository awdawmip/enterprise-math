# 对交替方向的解析参数化

## 一、精确递推和目标

只考虑周期 $2s$ 的基段，$s\ge3$ 为奇数。以下在均值为零的复向量空间上作局部解析证明。取 $(SU)_i=U_{i-1}$，$D=S-I$，$\pi$ 表示减去所有 $2s$ 项的平均。在临界值 $\lambda\mu=1/2$，细场 $u=\mu+DU$ 所对应的原像递推为
$$
\mathcal F(U)=P U+N(U),\qquad
P=(I+S)/2,\qquad N(U)=h\,\pi((DU)^2),\quad h=\lambda/2 .
$$
这是[原像更新](../rf_rigidity/local.md)在临界值处的形式。用 $\Pi=(I+S^s)/2$、$J=I-\Pi$ 分别投到 $s$ 周期部分 $\mathcal K$ 和反周期部分 $\mathcal H$。令
$$
e_i=(-1)^i,\qquad [U]_e=(2s)^{-1}\sum_i e_i U_i .
$$
$s$ 奇，故 $e\in\mathcal H$。$Pe=0$。写 $\mathcal H_1=\mathcal H\cap\ker[\,\cdot\,]_e$，$\mathcal B=\mathcal K\oplus\mathcal H_1$，$\pi_{\mathcal B}U=U-[U]_e e$。$P$ 在 $\mathcal B$ 上可逆，记此限制为 $P_{\mathcal B}$。整个零均值空间上 $P$ 的欧氏算子范数严格小于一，因为循环移位可酉对角化，去掉常数方向后 $|(1+\xi)/2|<1$。

记 $T=\mathcal F|_{\mathcal K}$，它在原点的导数是 $P|_{\mathcal K}$。下证存在解析映射
$$
\Psi(p,a)=p+a(e+V(p,a)),\qquad V(p,a)\in\mathcal B,\quad V(0,0)=0,
$$
其中 $p\in\mathcal K$，$a$ 为标量，满足
$$
\mathcal F\Psi(p,a)=\Psi(Tp,G(p,a)),\qquad G(p,a)=[N(\Psi(p,a))]_e .
\tag{1}
$$
要点是 $p$ 的递推与 $a$ 无关。图上的 $p$ 一般不能替换成 $\Pi\Psi$。

## 二、用收缩构造

在 $\|p\|<r,\ |a|<r$ 上取有界全纯的 $\mathcal B$ 值映射，以一致范数取闭单位球。对任一候选 $V$ 令 $\Psi_V$、$G_V$ 如上。定义
$$
\mathscr T V=P_{\mathcal B}^{-1}
\left(
\frac{N(p)-\pi_{\mathcal B}N(\Psi_V(p,a))}{a}
+\frac{G_V(p,a)}{a}\,V(Tp,G_V(p,a))
\right).
\tag{2}
$$
两处分子在 $a=0$ 时均消失。因为 $N$ 二次且 $N(p)\in\mathcal K$，两个商均全纯延拓，范数均为 $O(r)$。对同球内的 $V,W$，两商的差各为 $O(r)\|V-W\|_\infty$。这是展开 $N(p+a(e+V))-N(p)$ 的一次交叉项和二次项直接得到的，常数可依赖固定的 $s,\lambda$。

对充分小的 $r$，$\|Tp\|<r$ 且 $|G_V|\le Cr|a|<r/2$。由单变量 Cauchy 估计，在后一个范围内 $\|\partial_a W\|\le C'/r$。因此
$$
\begin{aligned}
\|V(Tp,G_V)-W(Tp,G_W)\|
&\le\|V-W\|_\infty+(C'/r)|G_V-G_W|\\
&\le(1+O(r))\|V-W\|_\infty .
\end{aligned}
$$
代回式 (2)，得到映射的值为 $O(r)$，且 Lipschitz 常数为 $O(r)$。缩小 $r$，它将闭单位球收缩到自身，因而有唯一不动点 $V$。在 $(0,0)$ 处右侧为零。式 (2) 乘回 $aP_{\mathcal B}$ 就是式 (1) 的 $\mathcal B$ 分量，$e$ 分量由 $G$ 的定义自动保证。唯一性还保证系数在实子空间上取实值。

## 三、对称性与第一项

$S$ 保范、$S e=-e$，且更新与 $S$ 交换。把 $V$ 换成 $-S^{-1}V(Sp,-a)$，得到同一单位球内满足式 (1) 的解，故由唯一性
$$
\Psi(Sp,-a)=S\Psi(p,a),\qquad G(Sp,-a)=-G(p,a).
$$
迭代 $s$ 次，用 $S^s p=p$ 得 $G(p,-a)=-G(p,a)$ 和 $\Psi(p,-a)=S^s\Psi(p,a)$。于是
$$
G(p,a)=a\sum_{m\ge0}R_m(p)a^{2m},\qquad R_m(Sp)=R_m(p),
$$
$$
(J\Psi(p,a))_0=a H(p,a),\qquad H(p,a)=1+(JV(p,a))_0,\qquad H(p,-a)=H(p,a).
\tag{3}
$$

记 $V_1(p)$ 是 $V(p,0)$ 对 $p$ 的线性项。在式 (2) 的 $a=0$ 截面取这一项。最后乘积的两个因子在原点均消失，交叉项给出
$$
P V_1(p)=-2h (Dp)(De)=4h e\,Dp .
$$
这里逐项乘积 $e\,Dp$ 反周期，且其交替系数是 $Dp$ 的平均，故已经在 $\mathcal H_1$。由 $P(ep)=-e\,Dp/2$、$ep\in\mathcal H_1$ 得 $V_1(p)=-8h ep$。因此
$$
H_0(p):=H(p,0)=1-4\lambda p_0+O(\|p\|^2).
\tag{4}
$$

## 四、所有反周期分量衰减足够快的轨道最终都在图上

设 $U_{t+1}=\mathcal F(U_t)$ 趋向零，且对每个 $0<r<1$ 有 $\|J U_t\|=o(r^t)$。原点附近用
$$
U=\Psi(p,a)+R,\qquad R\in\mathcal H_1
$$
作坐标。导数 $(p,a,R)\mapsto p+ae+R$ 可逆，解析逆函数定理适用。$a=[U]_e$，且
$$
R=JU-a(e+JV(p,a)),\qquad \|R\|\le C\|JU\|.
$$
在这些坐标下，下一层的横向分量 $R'=B(p,a,R)$ 满足 $B(p,a,0)=0$，依据是式 (1)。另一方面，$\partial_R B(0,0,0)=P|_{\mathcal H_1}$ 可逆。缩小邻域，将 $\partial_R B$ 与该固定算子的距离控制在其最小奇异值的一半以内。沿直段从零到 $R$ 积分可得
$$
\|R'\|\ge c_0\|R\|\quad(c_0>0).
$$
在充分晚的任一时刻若 $R\ne0$，往后便不可能比任意几何级数都衰减得快。故最终 $R=0$，从此整条轨道服从式 (1)。
