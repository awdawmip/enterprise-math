# 水平差分给出的中央参数和

采用 [两变量差分](transfer.md) 的全部记号。本篇第 1、2 节只使用该篇的 (1)、(2)、(7) 与 WZ 恒等式，故可在证明 (3) 之前使用。

## 1　一步与 $p$ 步

置
$$
 \begin{array}{c|ccc}
  &t(X,Y)&\rho(X,Y)&\kappa\\\hline
 {\rm A}&2Y-X-1/2&(X+1/2)^3&256\\
 {\rm B}&Y-X-1/2&(X+1/2)^2(Y+X+1/2)&16
 \end{array}
$$
并写
$$
 \begin{aligned}
 P(X,Y)&=(X+Y)^2 t(X,Y),\\
 r(X,Y)&=-\rho(X,Y)/(t(X,Y)(X+Y+1)^2),\\
 r_\ell(X,Y)&=\prod_{0\le j<\ell}r(X+j,Y),\\
 \mathcal J f&=f(X,Y)-r(X,Y) f(X+1,Y).
 \end{aligned}
$$
空积为一。直接约分得 $r(X,0)=R(X)$ 以及
$$
 r(X,n)=R(X)b_n(X+1)/b_n(X)\qquad(n\ge0).
$$
以下凡有分母都先在分式域运算。用 [WZ 恒等式 (13)](../pi_power/rank5.md)，得到
$$
 \mathcal J w=-\mathcal D(\kappa/P),\qquad
 \mathcal J(\mathcal D h)
    =\mathcal D\left(\frac{P h+\rho h(X+1,Y)}{P}\right).
 \tag{10}
$$
第二式中下端的系数来自
$r(X,Y)B(X+1,Y)/B(X,Y)=-\rho/P$，上端来自相邻项比的同一恒等式平移一格。

定义
$$
 Z(X,Y)=t(X,Y) C(X,Y)
       \sum_{\ell=0}^{p-1}\frac{r_\ell(pX,pY)}{t(pX+\ell,pY)} .
 \tag{11}
$$
在每个求和项中，分母的 $t(pX+j,pY)$ 按 $0\le j\le\ell$ 各出现一次。只有 $j=(p-1)/2$ 时常数项非单位，该因子恰为 $p t(X,Y)$。而分母中 $(pX+pY+j+1)^2$ 只在 $j<\ell$ 出现，$j+1$ 总为单位。因此 $Z\in p^{-1}\mathscr A$。

**整块等式。** 有
$$
 \mathcal J(\mathcal L w)=-p^3\mathcal D(\kappa Z/P).
 \tag{12}
$$
只需先证 $Y=n\ge0$，清掉共同分母后由连续性得一般情形。记
$$
 I_n(x)=\sum_{u=pn}^{p(n+1)-1} b_u(x)w(x,u),\qquad
 E_u(x)=b_u(x)\kappa u^3/t(x,u).
$$
由 (1) 及 $b_{pn}(pX)=b_n(X)\Phi(X,n)$，有
$$
 \begin{aligned}
 & b_n(X)G(X)\,\mathcal J(\mathcal L w)(X,n)\\
 &=I_n(pX)-r_p(pX,0) I_n(pX+p)\\
 &=\sum_{\ell=0}^{p-1} r_\ell(pX,0)
       \big(E_{pn}(pX+\ell)-E_{p(n+1)}(pX+\ell)\big).
 \end{aligned}
$$
第一步用了 (7) 的 $r_p(pX,0)=R(X)G(X)/G(X+1)$。第二步将 WZ 等式先对 $u$ 求和，再对水平平移求和。对下端有
$$
 \begin{aligned}
 r_\ell(pX,0)b_{pn}(pX+\ell)
   &=r_\ell(pX,pn)b_{pn}(pX),\\
 \sum_{\ell<p}r_\ell(pX,0)E_{pn}(pX+\ell)
   &=p^3\kappa G(X)b_n(X)B(X,n)\frac{Z(X,n)}{P(X,n)}.
 \end{aligned}
$$
上端将 $n$ 换成 $n+1$，再用 $b_{n+1}(X)B(X,n+1)=b_n(X)A(X,n)$ 即得 (12)。

## 2　水平条件

由 (10)、(12) 及 $F=(\mathcal L w-p^2 w)/p^5$，
$$
 \boxed{\mathcal J F=-\mathcal D(U/P),\qquad
               U=\frac{\kappa}{p^2}(Z-p^{-1})\in\mathscr A.}
 \tag{13}
$$
尚需证明最后的整性。对 $q\in\mathscr A$，
$$
 P(X,Y)P(X,Y+1)\mathcal D(q/P)
   =A(X,Y) P(X,Y) q(X,Y+1)
    -B(X,Y)P(X,Y+1)q(X,Y).
 \tag{14}
$$
模 $p$ 后若 $q\ne0$，右边最高次齐次部分为
$(A_{\rm top}-B_{\rm top})P_{\rm top}q_{\rm top}\ne0$，见 [总次数论证](transfer.md)。所以 (14) 保持系数赋值。又 $P(X,Y)P(X,Y+1)\mathcal J F$ 中分母完全被消去，系数整，由此 $U$ 也整。

这一步给出 $p=5$ 在 [参数提升](lifting.md) 末尾所需的额外条件。

## 3　另一条坐标轴上的精确值

现在使用 (3)，令 $h=C L$。由 (10)、(13) 和 (14) 的单射性，
$$
 P(X,Y)h(X,Y)+\rho(X,Y)h(X+1,Y)=-U(X,Y).
 \tag{15}
$$
设
$$
 c_k=(1/2)_k^2/(k!)^2,\qquad
 B_m^*=\sum_{k=0}^{m-1}\frac{c_k}{2k+1}.
$$
上标星用于区分该和与下端多项式 $B(X,Y)$。令 $X=q\ge0$ 为整数，$Y=0$。由 (7)、(11)，
$$
 C(q,0)=\frac{c_{pq}}{c_q},\qquad
 Z(q,0)=\frac{2q+1}{c_q}\big(B_{p(q+1)}^*-B_{pq}^*\big).
$$
在 (15) 同乘 $c_q/(q+1/2)$，并用 $(q+1/2)^2 c_q=(q+1)^2 c_{q+1}$，得
$$
 \begin{aligned}
 &(q+1)^2 c_{p(q+1)}L(q+1,0)-q^2 c_{pq}L(q,0)\\
 &\quad=-\frac{2\kappa}{p^2}\left(
 B_{p(q+1)}^*-B_{pq}^*-\frac{c_q}{p(2q+1)}\right).
 \end{aligned}
$$
从 $q=0$ 累加至 $q=m-1$，得到
$$
 \boxed{\displaystyle
   L(m,0)=-2\kappa\,
      \frac{B_{pm}^*-p^{-1}B_m^*}{(pm)^2 c_{pm}}.}
 \tag{16}
$$
特别，即使 $c_{pm}$ 含任意高的 $p$ 幂，该商仍属于 $\mathbf Z_p$。两种族的 $L(X,0)/\kappa$ 在正整数上一致，因而在限制幂级数环内相等。

取 $m=p^{a-1}$ 并令 $a\to\infty$。由 [中央参数定理 (1b)](../gauss_dual/central.md)，
$$
 \boxed{L(0,0)=-14\kappa\, \mathcal H_p,\qquad
 \mathcal H_p=H''(0).}
 \tag{17}
$$
$H$ 是单位倒数和的离散原函数。由 (5)，$L(X,Y)-L(0,0)$ 的所有系数均属于 $p\mathbf Z_p$，且常数项严格为零。故 (9) 在 $X=0$ 的归一化右侧 $L(0,p^{a-1}N)$ 与 (17) 之差属于 $p^{a+v_p(N)}\mathbf Z_p$。式 (16) 的右侧与 (17) 之差也属于 $p^{1+v_p(m)}\mathbf Z_p$。
