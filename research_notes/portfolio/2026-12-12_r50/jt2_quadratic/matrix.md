# 两个含参转移矩阵的精确二次变换

记 $z=1/2$，$x_\tau=(1-\tau)/2$，$\tau=t,-t$。采用[整块转移](../pi_power/block.md)和[低次商](../pi_power/quotient.md)。这里先把所用的行列约定写清楚。

## 1　正分支在中央参数的交换

设 $A=(1/6,1/3)$，$G=(1/2,1/3,2/3)$。取 $1,Y$ 或 $1,Y,Y^2$ 作基，以下暂用列坐标表示**权**。令 $M_e$ 为基数 $z$ 下的权转移，定义与 [Clausen 的形式解第 1、2 节](../clausen/symmetric.md)一致。在本篇每个上参经 $i_\alpha+\alpha=p\alpha'$ 的变换都满足 $\alpha'=\alpha$，因为 $p\equiv1\bmod6$。原来的固定变元 $s=2^{p-1}x^p$ 在 $x=1/2$ 时又等于 $1/2$。

有两个恒等式
$$
 \det M_A=-p,\qquad
 M_G\mathcal S_z(f\cdot g)=
            \mathcal S_z((M_A f)\cdot(M_A g)).
 \tag{5}
$$
说明对应于本分支的改动。沿用该篇的形式解矩阵 $J_A(x)$，其行列式为 $(1-x)^{-1/2}$，平方根取常数项一。分块式 (4) 现在两侧均为 $A$，因此
$$
 \det M_A(x)=p\,\frac{(1-s)^{1/2}}{(1-x)^{1/2}}
  =p(1-x)^{(p-1)/2}
   \left(\frac{1-s}{(1-x)^p}\right)^{1/2}.
$$
右边最后一个根号按 $1+p$ 的二项展开，整个表达式属于该篇第 1 节的完备系数环。在 $x=z$ 处除以 $p$ 后平方为一，模 $p$ 的值为 $(\frac2p)=-1$，得到负号。对称平方仍用该篇的 $\odot$ 及一次、二次的单位积归一化 (5)。这些只依赖参数的反射和二倍公式，对这里的素数同样成立。在该篇第 4 节用分块式后，右边两项直接就是 $A$ 型形式解，无须 Euler 对偶和 $1/(1-s)$ 因子。由相同的单射性得到 (5) 第二式。

取 $v=1+12Y$。$\mathcal S_z(1\cdot v)=1+6Y$，且 $\mathcal S_z$ 是对称二次张量到二次权的同构。[JT2 精确余差的 (1)](../jt2_exact/README.md) 取参数零，在差分商上给出 $M_G(1+6Y)=p(1+6Y)$。故
$$
 (M_A1)\cdot(M_Av)=p\,1\cdot v .
$$
由二元齐次式唯一分解，矩阵保持或交换这两条线。保持会给出行列式 $p$，故只能交换。于是
$$
 M_A1=\kappa v,\qquad M_Av=\lambda,\qquad
 \kappa\lambda=p,\qquad
 k=\kappa/p\in\mathbf Z_p^\times,\quad \lambda=k^{-1}.
 \tag{6}
$$
权基 $1,v$ 的变换行列式为 12，是单位。两个系数均整。转移后模 $p$ 的权为常数，故 $\kappa$ 被 $p$ 整除。以上给出 (6)，没有对 $p$ 进值选不确定的平方根。

## 2　两种基数和含参行矩阵

现在改用**值**的列向量。对 $A$ 型与 $C_\tau$ 型分别规定
$$
\begin{array}{c|c|c|c|c}
 e&(\alpha,\beta)&x&x'& v_e(Y)\\ \hline
 A &(1/6,1/3)&1/2&1/2&1+12Y\\
 C_\tau &(1/3,2/3)&x_\tau&x_{-\tau}&1+3Y/(2\tau x_\tau).
\end{array} \tag{7}
$$
记 $e'$ 为使用 $x'$ 的对应型，$A'=A,\ C_\tau'=C_{-\tau}$。各基数及其与 1 的差都是单位，$x^p/x'\in1+p\mathcal O$。定义
$$
 b_{e,n}(X,Y)=x^n\frac{(\alpha+X+Y)_n(\beta-X+Y)_n}{(1+Y)_n^2},
 \qquad
 \mathbf S_{e,m}(X)=\sum_{0\le n<m} b_{e,n}(X,0)
                   \binom{1}{v_e(n)} .
$$
转移与差分取
$$
 \mathcal T_e f=\Phi_e(X,Y)\sum_{i=0}^{p-1} b_{e,i}(pX,pY) f(pY+i),
 \qquad
 \mathcal D_e h=x(\alpha+X+Y)(\beta-X+Y)h(X,Y+1)-Y^2h(X,Y).
$$
在[整块公式 (2)、(3)](../pi_power/block.md)中把基数比 $z^{p-1}$ 换成 $x^p/x'$，其余照用。该证明只要求此比在 $1+p\mathcal O$ 内，并只用 $p>3$ 的整数系数估计。故
$$
 b_{e,pm}(pX,0)=b_{e',m}(X,0)\Phi_e(X,m),\qquad
 \Phi_e\in1+p\mathcal O\langle X,Y\rangle,\quad \Phi_e(X,0)=1.
 \tag{8}
$$

按 $Y$ 的最高项除以 $\mathcal D_{e'}$，采用 $1,v_{e'}(Y)$ 作为余式基，唯一地得到
$$
 \mathcal T_e\binom1{v_e}
   =R_e(X)\binom1{v_{e'}}+p^2\mathcal D_{e'}\mathbf H_e(X,Y),
 \qquad
 R_e\in M_2(\mathcal O\langle X\rangle),\quad
 \mathbf H_e\in\mathcal O\langle X,Y\rangle^2 .
 \tag{9}
$$
这里 $\mathcal T_e$ 对向量分量分别作用，第一行是常数权的转移。整除时最高项系数为单位 $x'-1$，基变换也只除单位，故不降系数赋值。为说明 $p^2$，由[整块估计](../pi_power/block.md)第 2 节直接得到
$\Phi_e(X,Y)\equiv1+p cY\bmod p^2$，$c\in\mathcal O$ 与参数无关。内和在同一精度下至多是 $X,Y$ 的仿射式，非恒定部分均带 $p$。因此 (9) 中的高次部分可除以 $p^2$，同时有
$$
 R_e(X)-R_e(0)\in
 \begin{pmatrix}pX&p^2 X\\ pX&p^2 X\end{pmatrix}
 \mathcal O\langle X\rangle
 \quad\text{逐项理解}.
 \tag{10}
$$
事实上模 $p^2$ 的变动只在常数权列，并且是 $pX$ 的倍数。对 $A$ 型，由 (6) 和现在的行列约定，
$$
 R_A(0)=\begin{pmatrix}0&\kappa\\\lambda&0\end{pmatrix}.
 \tag{11}
$$

对 (9) 用 $e'$ 的前 $m$ 项求和，差分只留末端，故有精确等式
$$
 \mathbf S_{e,pm}(pX)=R_e(X)\mathbf S_{e',m}(X)
      +(pm)^2 b_{e',m}(X,0)\mathbf H_e(X,m).
 \tag{12}
$$
这在含参有理多项式系数上成立。各 $m$ 的分母可能带 $p$ 因子，(12) 并未把 $b_{e',m}$ 当成单位。

## 3　用终止列识别整个矩阵

**定理。** 两个位置满足同一个限制幂级数恒等式
$$
 \boxed{R_{C_\tau}(2X)=R_A(X).} \tag{13}
$$
先只用一列实际 Legendre 多项式证明。令 $u=-1/6$，
$$
 \mathbf L_a=\binom{P_{n_a}(t)}{P_{n_a}(t)-3P'_{n_a}(t)/t},
 \qquad n_0=0.
$$
$n_a$ 偶。由经典 Legendre 公式，$n=2m$ 时
$$
 P_n(T)={}_2F_1(-n,n+1;1;(1-T)/2)
       ={}_2F_1(-m,m+1/2;1;1-T^2).
 \tag{14}
$$
第二式可由第一式的微分方程换元后在 $T=1$ 处取常数项 1 得到。因 $z=1-T^2$，权 $1+12z\partial_z$ 在 $T=\tau$ 为 $1-(3/\tau)\partial_T$。对 $x=(1-T)/2$，同样的权为 (7) 的 $v_{C_\tau}$。由偶性，两个位置的 $\mathbf L_a$ 完全一致。因 $n_a<p^a$，(14) 给出
$$
 \mathbf S_{A,p^a}(p^a u)
 =\mathbf S_{C_\tau,p^a}(2p^a u)=\mathbf L_a.
$$
这两种参数在每一层的端项都严格为零。于是 (12) 给出
$$
 \mathbf L_a=R_A(p^{a-1}u)\mathbf L_{a-1}
             =R_{C_\tau}(2p^{a-1}u)\mathbf L_{a-1}.
 \tag{15}
$$

为判别这两矩阵，先只看第一种递推。由 (10)、(11)，
$$
 R_A(p^{a-1}u)=
 \begin{pmatrix}O(p^a)&\kappa+O(p^{a+1})\\
 \lambda+O(p^a)&O(p^{a+1})\end{pmatrix},
$$
$O(p^d)$ 在全文指 $p^d\mathcal O$。从 $\mathbf L_0=(1,1)^t$ 归纳，
$$
 p^{-j}\mathbf L_{2j}\equiv\binom{1}{*},\qquad
 p^{-j}\mathbf L_{2j+1}\equiv\binom{0}{\lambda}\pmod p .
 \tag{16}
$$
具体地，偶到奇的第二分量为 $\lambda$ 乘前一首分量模 $p$。奇到偶再除以一个 $p$，首分量为 $k$ 乘前一第二分量模 $p$，而第二分量仍整。因为 $k\lambda=1$，得到 (16)。

若 $R_A(X)-R_{C_\tau}(2X)$ 有非零行，按该行的最低 $X$ 次提出 $X^d$，再把常数行向量乘一个标量使它整且模 $p$ 非零。这样在 $X=p^{a-1}u$ 处，充分大的 $a$ 使其余项全被 $p$ 整除。(15) 说明该行模 $p$ 须同时杀掉 (16) 的两种向量。先取奇数下标，得到第二个系数为零，再取偶数下标得第一个系数也为零，矛盾。因此 (13) 成立。这一论证同时保留了位置交换和真正的终止多项式，不需对单位基数代入无穷超几何级数。
