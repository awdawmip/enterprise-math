# 秩二转移、Euler 对偶与对称平方

本篇取 $p=6m+5$ 为素数。目标是识别两类秩二转移在基数 $t_0=1/2$ 处的精确乘积。记
$$
 A=(1/6,1/3),\qquad B=(5/6,2/3),\qquad
 G=(1/2,1/3,2/3), \qquad r_e=\#e.
$$
[整块转移](../pi_power/block.md) 的上参变换将 $A,B$ 互换，将 $G$ 保持。记变换后为 $e'$。令 $\delta=(\frac2p)$。下文用 [秩三精确余差](../jt2_exact/README.md) 或等价地 [秩三的公共核收缩](../jt2/powers.md) 加 [商空间定理](../pi_power/quotient.md) 的特征向量结论。

**定理。** 取 $t_0=1/2$。在一变量差分商上，以 $1,Y$ 的类为基，$M_e$ 表示从 $e$ 到 $e'$ 的整块转移。若 $\delta=1$，即 $p\equiv17,23\bmod24$，则
$$
 M_A M_B=M_B M_A=-p I_2 .
 \tag{1}
$$
更确切地，记
$$
 P=\begin{pmatrix}1&-1/2\\0&1\end{pmatrix},
 \qquad K=P^{-1}M_A,\quad v=1+12Y.
$$
则 $M_B=2\delta K P^{-1}$。$K$ 在两条线 $1,v$ 上的行为由 $\delta$ 决定。$\delta=1$ 时
$$
 K1=\kappa v,\qquad Kv=\lambda,\qquad
 \kappa\lambda=-p/2,\quad v_p(\kappa)=1,\quad v_p(\lambda)=0 .
 \tag{2}
$$
$\delta=-1$ 时两线分别不变。这里所有等式都在 $\mathbf Z_p$ 中严格成立。

## 1　带变量的转移

令 $\gamma=2^{p-1}$，$s=\gamma t^p$，所以 $s(t_0)=t_0$。使用环
$$
 \mathcal R=\varprojlim_d
   (\mathbf Z/p^d)[t,(1-t)^{-1}].
$$
它在 $t=0$ 的展开嵌入 $\mathbf Z_p[[t]]$，因为每一层乘去 $1-t$ 的幂即可检测零元。$1-s$ 是单位，因为它模 $p$ 为 $(1-t)^p$。$t=t_0$ 的代入定义在 $\mathcal R$ 上。后面只代入已证明来自 $\mathcal R$ 的等式，不对原始超几何形式解在单位点求和。

令
$$
 c_{e,n}(u)=\prod_{\alpha\in e}\frac{(\alpha+u)_n}{(1+u)_n},\qquad
 U_a(Y)=\prod_{\substack{0\le i<p\\p\nmid a+i}}(a+i+pY).
$$
依 [单位积插值](../pi_power/block.md)，取唯一的 $\Psi_a\in1+p\mathbf Z_p\langle Y\rangle$ 满足
$$
 \Psi_a(0)=1,\qquad \Psi_a(Y+1)/\Psi_a(Y)=U_a(Y)/U_1(Y).
$$
唯一性由非负整数点及限制幂级数的恒等定理得到。置
$$
 \Phi_e(Y)=\gamma^{-Y}\prod_{\alpha\in e}\Psi_\alpha(Y).
$$
对 $\mathcal R\langle Y\rangle$ 上的差分
$$
 \mathcal D_{e,t} h=t\prod_{\alpha\in e}(Y+\alpha)h(Y+1)-Y^{r_e}h(Y)
$$
及转移
$$
 \mathcal T_{e,t}f=\Phi_e(Y)\sum_{i<p}
           t^i c_{e,i}(pY) f(pY+i)
$$
有
$$
 \mathcal T_{e,t}\mathcal D_{e,t}h
   =p^{r_e}\mathcal D_{e',s}\big(\Phi_e(Y)h(pY)\big).
 \tag{3}
$$
确实，内和望远镜相消，末项中 $t^p$ 与单位积比值合成 $s\Phi_e(Y+1)/\Phi_e(Y)$。这一步用 $s=\gamma t^p$ 及 $e$ 的上参变换。与 [商空间定理二](../pi_power/quotient.md) 相同，$\mathcal D_{e,t}$ 与 $\mathcal D_{e',s}$ 的最高次系数 $t-1,s-1$ 都是单位，所以商有唯一的次数 $<r_e$ 代表。由 (3) 得到商转移矩阵 $M_e(t)$，列向量约定。$t=t_0$ 时它就是定理所用的 $M_e$。

## 2　形式解上的归一化

取 $u^{r_e}=0$，记
$$
 \mathcal F_e(t,u;f)=\sum_{n\ge0} t^n c_{e,n}(u)f(n+u).
$$
这是 $\mathbf Q_p[[t]][u]/(u^{r_e})$ 的元素。若 $f\in\mathcal R\langle Y\rangle$，每个固定 $n$ 的代入按 $p$ 进收敛，固定的 $t$ 次数只涉及有限个 $n$。望远镜给出每个 $\mathcal D_{e,t}h$ 的像为零，因下端是 $-u^{r_e}h(u)$。

对次数 $<r_e$ 的权 $f$ 有分块恒等式
$$
 \Phi_e(u)\mathcal F_e(t,pu;f)
   =\mathcal F_{e'}(s,u;M_e(t)f).
 \tag{4}
$$
右边 $t$ 仍是系数变量，$s$ 只用作级数基数。将 $n=pq+i$ 代入，整块部分正是
$$
 t^{pq}c_{e,pq}(pu)=s^q c_{e',q}(u)\frac{\Phi_e(u+q)}{\Phi_e(u)}.
$$
剩下的 $i$ 项给出 $\mathcal T_{e,t}f$，再取商即可。注意 (4) 右边作为 $M_e(t)f$ 的线性函数是单射。以 $u$ 的各次系数为坐标，其矩阵常数项为单位矩阵。

归一化的关键是
$$
 \Phi_A(u)\equiv\Phi_B(u)\equiv 1+\ell u\bmod u^2,
 \qquad
 \Phi_G(u)\equiv1+\ell u+\ell^2u^2/2\bmod u^3 .
 \tag{5}
$$
证明仅用单位积反射与二倍公式。因为 $U_{1-a}(Y)=U_a(-Y-1)$ 且 $U_1(Y)=U_1(-Y-1)$，
$$
 \Psi_{1-a}(Y)=1/\Psi_a(-Y).
$$
又有
$$
 \Psi_{1/6}(Y)\Psi_{2/3}(Y)
       =\Psi_{1/2}(Y)\Psi_{1/3}(2Y).
$$
后式取一步比值就是
$$
 \frac{U_{1/6}(Y)U_{2/3}(Y)}{U_{1/2}(Y)U_1(Y)}
 =
 \frac{U_{1/3}(2Y)U_{1/3}(2Y+1)}
      {U_1(2Y)U_1(2Y+1)} ,
$$
两组 $2p$ 长积分别按下标奇偶拆开即可。故若 $l_a=\Psi'_a(0)$，就有 $l_{1-a}=l_a$ 和 $l_{1/6}=l_{1/2}+l_{1/3}$。三个 $\Phi$ 的一次系数都为 $\ell=-\log\gamma+l_{1/2}+2l_{1/3}$，而且 $\Phi_G(Y)\Phi_G(-Y)=1$。这证明 (5)。

## 3　Euler 对偶及行列式

置 $\theta=t\,d/dt$，$\Delta=\theta+u$，$H(t)=(1-t)^{1/2}$ 取常数项一。在形式级数中，
$$
 \mathcal F_A(t,u;f)=H(t)\mathcal F_B(t,u;P(t)f),\qquad
 P(t)=\begin{pmatrix}1&-t/(2(1-t))\\0&1\end{pmatrix}.
$$
因为 $F_e=\mathcal F_e(t,u;1)$ 对 $e=A,B$ 满足
$$
 \left[\Delta^2-t\prod_{\alpha\in e}(\Delta+\alpha)\right]F_e=0
$$
且常数项一。共轭 $\Delta$ 到 $\Delta-t/(2(1-t))$ 即得 $F_A=H F_B$。对两边求 $\Delta$ 给出第二列，权 $Y$ 对应 $\Delta F_e$。

将 Euler 对偶用于 (4) 的左边并用 (5)，得到
$$
 M_A(t)=H(t)H(s)\,P(s)M_B(t)P(t).
 \tag{6}
$$
这里 $H(t)H(s)\in\mathcal R$。事实上其表达式为
$$
 (1-t)^{(p+1)/2}
 \left(\frac{1-s}{(1-t)^p}\right)^{1/2},
$$
括号中元素模 $p$ 为一，平方根在 $\mathcal R$ 中用二项式级数定义。$t=t_0$ 时平方为 $1/4$，约化模 $p$ 为 $\delta/2$，故乘积准确等于 $\delta/2$。因而 $M_B=2\delta K P^{-1}$。

对 $e=A,B$，令 $J_e(t)$ 为 $\mathcal F_e(t,u;1),\mathcal F_e(t,u;Y)$ 在 $1,u$ 基中的列矩阵。它的行列式为
$$
 \det J_e(t)=(1-t)^{-\sum_{\alpha\in e}\alpha}.
$$
这是二阶方程的 Wronskian。具体地，若 $F_e=f_0+u f_1$，则行列式为 $f_0(f_0+\theta f_1)-f_1\theta f_0$，其 $\theta$ 导数等于 $t(\sum_{\alpha\in e}\alpha)/(1-t)$ 乘以自身，常数项为一。

(4) 中替换 $u\mapsto pu$ 使行列式乘 $p$，乘以 $\Phi_A(u)$ 则不改变行列式。因此
$$
 \det M_A(t)=p\frac{(1-s)^{3/2}}{(1-t)^{1/2}}
             =p\frac{(1-s)^2}{H(t)H(s)}.
$$
最后一式属于 $\mathcal R$，在 $t_0$ 代入后得到
$$
 \boxed{\det K=\delta p/2.}
 \tag{7}
$$

## 4　对称平方中的精确系数

为避免二阶归一化的差别，定义双线性积
$$
 (a+ub)\odot(c+ud)=ac+\tfrac u2(ad+bc)+\tfrac{u^2}2 bd\bmod u^3
$$
从两个模 $u^2$ 的向量到模 $u^3$ 的向量。直接比较三阶截断系数有
$$
 \Delta(x\odot y)=(\Delta x)\odot y+x\odot(\Delta y).
$$
若两边输入均乘 $1+\ell u$，输出就乘 $1+\ell u+\ell^2u^2/2$。因此 (5) 恰能使 (4) 与 $\odot$ 相容。

对 $x=F_A$，记
$$
 a(t)=\frac{t}{2(1-t)},\qquad b(t)=\frac{t}{18(1-t)},\qquad
 \Delta^2x=a(t)\Delta x+b(t)x.
$$
连续求导可得
$$
 [\Delta^3-3a\Delta^2-(4b+\theta a-2a^2)\Delta
              -(2\theta b-4ab)]\,(x\odot x)=0 .
$$
乘 $1-t$ 后左侧算子即为 $\Delta^3-t\prod_{\alpha\in G}(\Delta+\alpha)$。常数项一唯一确定这个形式解，故 $F_A\odot F_A=F_G$。再用前两次导数，得线性同构 $\mathcal S_t$，从以 $1,Y$ 为基的二次对称张量空间到次数至多二的权空间，给定为
$$
 1\cdot1\longmapsto 1,\qquad
 1\cdot Y\longmapsto Y/2,\qquad
 Y\cdot Y\longmapsto Y^2/2-a(t)Y/2-b(t).
$$

这里输入端的点乘表示对称张量积。对次数至多一的 $f,g$，由双线性得到
$$
 \mathcal F_G(t,u;\mathcal S_t(f\cdot g))
       =\mathcal F_A(t,u;f)\odot\mathcal F_A(t,u;g).
$$
将 $u$ 换成 $pu$，再乘 $\Phi_G(u)$。用 (4)、(5) 后，右边变为两个 $B$ 型形式解的积。由 Euler 对偶将它们改回 $A$ 型，得到
$$
 M_G(t)\mathcal S_t(f\cdot g)
 =\frac{1}{1-s}\mathcal S_s\left(
 (P(s)^{-1}M_A(t)f)\cdot(P(s)^{-1}M_A(t)g)\right).
 \tag{8}
$$
这一步对 $G$ 用了 (4) 的单射性。两个 $H(s)^{-1}$ 的乘积为 $(1-s)^{-1}$。因此 (8) 两边都在 $\mathcal R$ 内，允许代入 $t_0$。

## 5　由秩三特征线判别秩二上的交换

$\mathcal S_t(1\cdot v)=1+6Y$，其中 $v=1+12Y$。[精确余差式 (1)](../jt2_exact/README.md) 在 $X=0$ 给出
$$
 M_G(1+6Y)=-p(1+6Y).
$$
这里 $G$ 型的 $z=1/2$，$\varepsilon=(\frac p3)=-1$。代入 (8) 并消去 $\mathcal S_{t_0}$，得到
$$
 (K1)\cdot(Kv)=(-p/2)\,1\cdot v .
$$
因 $1,v$ 是两条不同直线，且 $K$ 可逆于分式域上，二次齐次式的因式分解说明 $K$ 保持或交换这两条线。第一种情形行列式为 $-p/2$，第二种为 $p/2$。由 (7)，$\delta=1$ 时必交换，$\delta=-1$ 时分别保持。

当 $\delta=1$，写 $K1=\kappa v,\ Kv=\lambda$。因为基变换行列式为 12，是单位，故 $\kappa,\lambda\in\mathbf Z_p$。模 $p$ 时，$\mathcal T_{A,t_0}$ 把一切整输入送到常数，因 $\Phi_A\equiv1\bmod p$ 且内和的变元是 $pY$。取商及再作用 $P^{-1}$ 后仍为常数。因此 $\kappa\equiv0\bmod p$，再由 $\kappa\lambda=-p/2$ 得 (2)。最后 $K^2=(-p/2)I$，由 $M_A=P K$ 与 $M_B=2 K P^{-1}$ 得 (1)。这同时解释了基数 $1/2$ 的平方根符号为何必须保留。
