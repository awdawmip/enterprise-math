# WZ 的第二个方向给出的精确端点

设 $p>3$ 为素数，$\varepsilon=(\frac p3)$。全文记
$$
 a=1/3,\qquad b=2/3,\qquad
 C_k=\frac{(a)_k(b)_k}{(k!)^2},\qquad
 f(X)=\frac{3X+2}{2X+1}=\frac32+\frac1{2(2X+1)} ,
 \quad S_m(f)=\sum_{k=0}^{m-1} C_k f(k).
$$
采用 [精确两变量余差定理](../jt2_exact/README.md) 的 $L(X,Y)$，特别是 $L(0,0)=c_\infty$。

**命题。** 对任意整数 $M\ge1$，置 $P=pM$，有
$$
 \boxed{S_P(f)-\varepsilon S_M(f)=9P^2 C_P L(M,0).}
 \tag{1}
$$
本篇中 $M$ 不限于 $p$ 的幂。取 $M=p^{d-1}$ 并让 $d$ 趋于无穷，就能从右侧的极限得到 $9c_\infty$，其中两侧先同时除去 $P^2 C_P$。

## 1　一步差分

令
$$
 b_n(X)=2^{-n}\frac{(1/2+X)_n(a)_n(b)_n}
 {(1)_n(1+X)_n(1+2X)_n},\qquad
 W_n(X)=\sum_{i=0}^{n-1} (1+6X+6i)b_i(X).
$$
写
$$
 R(X)=\frac{(X+a)(X+b)}{(X+1)^2},\quad
 R_i(X)=\prod_{k=0}^{i-1}R(pX+k),\qquad
 g(X,Y)=-\frac{4Y(3X+3Y+2)}{2X+Y+1}.
$$
由 [终止和证明中的 WZ 式 (3)](../jt2/proof.md) 得到有理函数等式
$$
 W_n(X)-R(X)W_n(X+1)=b_n(X)g(X,n).
 \tag{2}
$$
确实，令 $X=-H-1/2$，则 $R(X)$ 和 $g(X,Y)$ 分别等于该式的 $C_H$ 和 $g_H(Y)$。固定 $n$ 后取所有充分大的正整数 $H$，对该差分从 0 加到 $n-1$。因两边都是有理函数，等式对一般 $X$ 也成立。以下只在非负整数处使用 (2)。

记 $G$ 为 [终止和伸缩乘数](../jt2/powers.md) 的式 (26)。它满足
$$
 R_p(X)G(X+1)=R(X)G(X),\qquad C_{pk}G(k)=C_k\quad(k\ge0).
 \tag{3}
$$
验证时令 $x_H=-H-1/2$，用 $Z_H$ 表示 [精确终止和式 (2)](../jt2/proof.md) 的右边。对 $H\ge1$，$Z_H=R(x_H)Z_{H-1}$。又对 $h=(p-1)/2$，
$$
 Z_{pH+h}=R_p(x_H) Z_{p(H-1)+h},\qquad
 Z_{pH+h}=\varepsilon p\,G(x_H)Z_H .
$$
各 $Z_H$ 均非零。两式给出 (3) 的第一个等式在 $x_H$ 成立。先清去有理分母，再利用这些点在 $\mathbf Z_p$ 中稠密和连续性，即得所有所需点的等式。对非负整数 $k$，$R_p(k)=C_{p(k+1)}/C_{pk}$ 且 $G(0)=1$，累乘即得第二式。

## 2　从截断长度提取一阶

对非负整数 $X$、正整数 $n$，记
$$
 B(X,n)=n(X+n)(2X+n),\qquad
 E_n(X)=W_{pn}(pX)-\varepsilon p\,G(X)W_n(X).
$$
[两变量精确式 (2)](../jt2_exact/README.md) 给出
$$
 E_n(X)=18p^3 B(X,n)b_{pn}(pX)L(X,n).
 \tag{4}
$$
将 (2) 在 $pX,\ldots,pX+p-1$ 处迭代，并用 (3)，有
$$
 \begin{aligned}
 E_n(X)-R_p(X)E_n(X+1)
 &=\sum_{i=0}^{p-1}R_i(X)b_{pn}(pX+i)g(pX+i,pn)\\
 &\quad-\varepsilon p\,G(X)b_n(X)g(X,n).
 \end{aligned}
 \tag{5}
$$

两侧先同除 $n b_{pn}(pX)$，再沿 $n=p^l,\ l\to\infty$ 取 $p$ 进极限。这里不需要 $b_n(X)$ 本身有任何极限。由 [整块单位积式 (23)](../jt2/powers.md)，
$$
 \frac{b_n(X)}{b_{pn}(pX)}=\Phi(X,n)^{-1}\longrightarrow1 .
$$
对 $0\le i\le p$，另一组比值为
$$
 \frac{b_{pn}(pX+i)}{b_{pn}(pX)}
 =\frac{(1/2+pX+pn)_i}{(1/2+pX)_i}
  \frac{(1+pX)_i}{(1+pX+pn)_i}
  \frac{(1+2pX)_{2i}}{(1+2pX+pn)_{2i}}
 \longrightarrow1.
$$
这些有理式在 $n=0$ 处分母非零。即使某项分母不是 $p$ 单位，也可对固定 $X,i$ 在 $\mathbf Q_p$ 内取极限。

由 $g(X,n)/n\to-4 f(X)$，将 (4) 代入 (5) 并按上法取极限，再除以 $4p$ 后改写为
$$
 \begin{aligned}
 9p^2\big[R_p(X)(X+1)^2 L(X+1,0)-X^2 L(X,0)\big]\\
 =\sum_{i=0}^{p-1}R_i(X) f(pX+i)-\varepsilon G(X)f(X).
 \end{aligned}
$$
乘 $C_{pX}$ 并从 $X=0$ 加到 $M-1$。左边只余最后一个端点，右边利用 $C_{pX}R_i(X)=C_{pX+i}$ 及 (3)，得到 (1)。
