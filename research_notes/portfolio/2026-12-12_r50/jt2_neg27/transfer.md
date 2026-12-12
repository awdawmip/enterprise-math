# 原差的归一化与对两个参数同时有效的近似

沿用[终止和与公共核](rank.md)的记号。$p>3$，$z=-4$，$h=(p-1)/2$。本篇只用三次核的一维性，$p=5$ 包含在内。

## 1. 两个单位插值

使用 [W216 整块与终止乘数](../jt2/powers.md) 的 $\Phi_{\rm pos},G$。在这里取
$$
 \Phi(X,Y)=\Phi_{\rm pos}(X,Y)\big((-8)^{p-1}\big)^Y,
 \qquad C(X,Y)=\Phi(X,Y)/G(X).
$$
第二个因子的底数为 $1\bmod p$，指数用 $p$ 进对数和指数定义。由 $z/(1/2)=-8$，每项正好多一个 $(-8)^n$，故[整块式 (23)](../jt2/powers.md) 变为
$$
 b_{pn}(pX)=b_n(X)\Phi(X,n)\quad(n\ge0).
\tag{7}
$$
由[终止乘积 (5)](rank.md)，两种终止和差一个固定非零倍数，因此[终止伸缩式 (26)](../jt2/powers.md) 给出
$$
 Z_{pr+h}=\varepsilon p\,G(x_r)Z_r .
\tag{8}
$$
$\Phi,G,C$ 及其倒数均在 $1+p\mathscr A$ 内，$\Phi(X,0)=G(0)=C(0,0)=1$。由该稿 (24)、(26)，这些函数和倒数模 $p^3$ 总次数至多二。额外指数因子也满足此界，因为 $k\ge3$ 时 $k-v_p(k!)\ge3$。

定义
$$
 (\mathcal T f)(X,Y)=\Phi(X,Y)\sum_{i=0}^{p-1} b_i(pX,pY)f(pX,pY+i),
 \qquad
 \mathcal L=\varepsilon\,\mathcal T/G(X).
$$
$G$ 的除法在输出端进行。对非负整数 $X$，直接按长 $p$ 分块得到
$$
 \mathcal M_{X,n}(\mathcal T f)=\mathcal M_{pX,pn}(f).
$$
另有 $\Lambda_r(\mathcal T f)=\Lambda_{pr+h}(f)$，因为 $p x_r=x_{pr+h}$。最后一块过 $h$ 即由分子变零，且全部使用的下标不超过 $pr+p-1\le 2(pr+h)$，故分母不为零。结合 (8) 与 $\Lambda_r(w)=Z_r$，
$$
 \mathcal L\mathscr K\subseteq \mathscr K,\qquad
 \mathcal Lw-pw\in\mathscr K .
\tag{9}
$$

## 2. 提取三次核

内和每个总次数 $j$ 的系数被 $p^j$ 整除。这可先对 $Y$ 平移整数 $i$ 再代入 $pX,pY$，各 $b_i$ 的分母常数都是单位。因此 $\mathcal L f\bmod p^3$ 的总次数至多二。由 (9) 与[公共核引理](rank.md)，$\mathcal L\mathscr K\subseteq p^3\mathscr K$ 且 $\mathcal Lw-pw\in p^3\mathscr K$。

记
$$
 \mathcal P=\varepsilon\mathcal L/p^3\ \text{在 }\mathscr K\text{ 上},\qquad
 F_d=\frac{\varepsilon^d}{p^{3d}}
        \left(\mathcal L^d w-p\mathcal L^{d-1}w\right)
      =\mathcal P^{d-1} F_1.
$$
因此 $F_d\in\mathscr K$。对 $f\in\mathscr K$，$\mathcal P f$ 和 $F_1$ 模 $p$ 都是 $\mathcal D1$ 的常数倍。确实，把 $\mathcal P f$ 乘以 $C^{-1}$，得到内和除以 $p^3$，模 $p$ 至多三次。对 $F_1$ 还有 $-\varepsilon p C^{-1}w$ 这一附加分子，模 $p^4$ 至多三次。又 $C\equiv1\bmod p$，所以可直接用[公共核引理](rank.md)。

与[正基数的差分交换式](../jt2/limit.md) 相同，有
$$
 \mathcal P(\mathcal D f)=
 \mathcal D\big(C(X,Y) f(pX,pY)\big).
\tag{10}
$$
对内和应用差分，除去 $p^3$ 后下端为 $-B(X,Y)f(pX,pY)$，上端含
$B(X,Y+1)b_p(pX,pY)$。从三个上、下阶乘各抽出一个常数为 $p$ 倍数的线性因子，得到
$$
 B(X,Y+1)b_p(pX,pY)=zA(X,Y)\,\Phi(X,Y+1)/\Phi(X,Y).
$$
抽出的两个三分数在 $p\equiv2\bmod3$ 时互换，不影响乘积。$(-8)$ 的变化也已由 $\Phi$ 和 $z$ 完整计入。乘回 $C(X,Y)$ 即证 (10)。

## 3. 极限与参数举例

取
$$
 P_*(X,Y)=\prod_{\ell=0}^\infty C(p^\ell X,p^\ell Y),\qquad
 R_*=\mathcal D P_* .
$$
由 $C(0,0)=1$，第 $\ell$ 个因子与 1 之差属于 $p^{\ell+1}\mathscr A$。所以 $P_*\equiv1\bmod p$，$R_*\equiv\mathcal D1\bmod p$，且
$R_*(0,0)=(-4/9)P_*(0,1)$ 是单位。由 (10) 有 $\mathcal P R_*=R_*$。

令 $\gamma_d=F_d(0,0)/R_*(0,0)$。归纳得
$$
 F_d=\gamma_d R_*+p^d f_d,\qquad f_d\in\mathscr K,\qquad
 \gamma_{d+1}\equiv\gamma_d\bmod p^d .
\tag{11}
$$
起步由 $F_1\bmod p$ 所在的一维空间成立。若第 $d$ 步成立，作用 $\mathcal P$，再用 $\mathcal P f_d\bmod p$ 在同一条直线上，原点值决定其倍数，因此下一步多出一个 $p$。可令 $\gamma_\infty=\lim_d\gamma_d$。

写 $P=p^d,\ Q=P/p$，
$$
 G_d(X)=\prod_{\ell=0}^{d-1}G(p^\ell X),\qquad
 E_{d,n}(X)=V_{Pn}(PX)-\varepsilon p\,G(QX)V_{Qn}(QX).
$$
对非负整数 $X$ 和正整数 $n$，反复分块并在 (11) 上用[式 (6)](rank.md)，得
$$
\begin{aligned}
 \frac{E_{d,n}(X)}{P^3}
 &=G_d(X)\,\mathcal M_{X,n}(F_d)\\
 &=\gamma_d B(X,n)b_{Pn}(PX)\,P_*(PX,Pn)
       +p^d G_d(X)\,\mathcal M_{X,n}(f_d).
\end{aligned}
\tag{12}
$$
确实，$G_d(X)b_n(X)P_*(X,n)=b_{Pn}(PX)P_*(PX,Pn)$，由 (7) 和前 $d$ 个 $C$ 因子的定义得到。

当 $X=0$ 时各 $b_j(0)$ 都是 $p$ 整数。又 $P_*(0,Pn)\equiv1\bmod p^{d+1}$，故
$$
 V_{Pn}-\varepsilon p V_{Qn}
 \equiv P^3 n^3 b_{Pn}\gamma_\infty\pmod{p^{4d}}.
\tag{13}
$$
当 $X=1$ 时短积有可能带分母。[端点插值](endpoint.md) 在 (12) 上保留这些分母并控制精度，进而算出 $\gamma_\infty$。
