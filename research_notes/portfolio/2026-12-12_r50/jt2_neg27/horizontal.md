# 沿参数方向的可整除条件

本篇的证明对 $p>3$ 成立，独立于[精确式 (18)](exact.md)。思路来自同轮[秩五的水平差分](../pi_residue/horizontal.md)。这里必须重算 $P_0,\rho$、权与极点，并将 $p^2$ 主项换成带符号的 $\varepsilon p$。以下的 $\mathcal D,w,R$ 和 $A_0$ 见[终止和](rank.md)，$F,\mathcal T,C$ 见[转移](transfer.md)。

## 1. 两个方向的差分

令
$$
 \begin{aligned}
 r(X,Y)&=A_0(X,Y),&
 r_\ell(X,Y)&=\prod_{j=0}^{\ell-1} r(X+j,Y),\\
 t(X,Y)&=1+2X+Y,& K(X,Y)&=12X+3Y+5,\\
 P_0(X,Y)&=(X+Y)(2X+Y)t(X,Y),&
 \rho(X,Y)&=-4(X+a)(X+b)(X+Y+1/2),\\
 \mathcal J u&=u(X,Y)-r(X,Y)u(X+1,Y).
 \end{aligned}
$$
下列等式涉及的有理分母均先在分式域处理。由 $g=-Y K/t$ 及[单步恒等式 (3)](rank.md)，
$$
 \mathcal Jw=-\mathcal D(K/P_0),\qquad
 \mathcal J(\mathcal D u)=\mathcal D\left(
          \frac{P_0 u+\rho\,u(X+1,Y)}{P_0}\right).
\tag{22}
$$
第二式的下端用 $r(X,Y)B(X+1,Y)/B(X,Y)=-\rho/P_0$。上端用相同的因子在 $Y+1$ 处的值，这是因为
$r(X,Y) b_1(X+1,Y)=b_1(X,Y)r(X,Y+1)$。

定义
$$
 Z(X,Y)=t(X,Y) C(X,Y)\sum_{\ell=0}^{p-1}
   r_\ell(pX,pY)\frac{K(pX+\ell,pY)}{t(pX+\ell,pY)} .
$$
分母中一组是 $pX+pY+j+1$（$0\le j<\ell$），常数都是单位。另一组是 $2pX+pY+j$（$1\le j\le2\ell+1$），唯一可能的非单位常数对应 $j=p$，这个因子正好是 $p\,t(X,Y)$。所以 $Z\in p^{-1}\mathscr A$。

我们断言
$$
 \mathcal J(\mathcal T w/G)=-p\,\mathcal D(Z/P_0).
\tag{23}
$$
清去有理分母后，只需在 $X,n$ 为非负整数、$Y=n$ 时证明，再用解析唯一性。设
$$
 I_n(x)=V_{p(n+1)}(x)-V_{pn}(x),\qquad
 E_u(x)=b_u(x)\,u K(x,u)/t(x,u).
$$
由[双向伸缩式 (3)](../jt2_gamma/dual.md)，
$r_p(pX,0)=R(X)G(X)/G(X+1)$。结合[单步差分式 (4)](rank.md)，
$$
\begin{aligned}
 b_n(X)G(X)\mathcal J(\mathcal T w/G)(X,n)
 &= I_n(pX)-r_p(pX,0) I_n(pX+p)\\
 &=\sum_{\ell=0}^{p-1} r_\ell(pX,0)
       \big(E_{pn}(pX+\ell)-E_{p(n+1)}(pX+\ell)\big).
\end{aligned}
$$
这里 $r_\ell(pX,0)b_{pn}(pX+\ell)=b_{pn}(pX)r_\ell(pX,pn)$。故下端等于
$$
 p\,G(X)b_n(X)\,n\,Z(X,n)/t(X,n)
 =p\,G(X)b_n(X)\, B(X,n)Z(X,n)/P_0(X,n).
$$
上端用 $n+1$ 再用 $b_{n+1}(X) B(X,n+1)=b_n(X)zA(X,n)$，相减得到 (23)。$n=0$ 处用上式左侧的已约分形式。整个证明也可只取 $X,n\ge1$，以避开所有零点。

## 2. 整性与单射性

由 $F=(\mathcal T w/G-\varepsilon p w)/p^3$ 和 (22)、(23)，有
$$
 \boxed{\displaystyle \mathcal J F=-\mathcal D(U/P_0),
 \qquad U=(Z-\varepsilon K)/p^2\in\mathscr A.}
\tag{24}
$$
先知 $U$ 的系数分母有界。为证整性，令 $P_0^+=P_0(X,Y+1)$。对任意分母有界的限制幂级数 $q$，
$$
 P_0 P_0^+ \mathcal D(q/P_0)
 =z A(X,Y) P_0(X,Y) q(X,Y+1)
    -B(X,Y)P_0^+ q(X,Y).
\tag{25}
$$
右侧不改变系数赋值。先除去 $q$ 的公共 $p$ 幂，约化后其最高次齐次项为
$(z A_{\rm top}-B_{\rm top})(P_0)_{\rm top} q_{\rm top}$，在[三次核引理](rank.md)中已知首因子非零。因此映射单射。因 $P_0P_0^+$ 含 $r$ 的全部分母，$P_0P_0^+\mathcal J F$ 整，由 (25) 得 $U$ 也整。
