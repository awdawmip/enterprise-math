# 整块转移的限制幂级数

本篇给出秩五证明、秩七有限证书及后面商空间定理共用的整性与精度界。全篇 $p$ 为奇素数。$\mathbf Z_p\langle X,Y\rangle$ 表示系数在 $\mathbf Z_p$ 中且随总次数增加趋于零的幂级数环。各处同余都指系数同余，因而比仅比较整数点的函数值强。记系数赋值的下确界为 $\nu$。

## 1　分块

取 $p$ 整有理数参数 $0<\alpha_j<1$ 和 $p$ 整平移量 $\lambda_j,\mu_j$，下标 $1\le j\le r$。$z\in\mathbf Z_p^\times$。对上参定义
$$
 i_\alpha\in\{0,\ldots,p-1\},\qquad
 i_\alpha+\alpha\equiv0\bmod p,\qquad
 \alpha'=(i_\alpha+\alpha)/p.
$$
假定 $(\alpha'_j,\lambda_j)$ 是原来 $(\alpha_j,\lambda_j)$ 的重排。定义
$$
 b_n(X,Y)=z^n\prod_{j=1}^{r}
 \frac{(\alpha_j+\lambda_jX+Y)_n}{(1+\mu_jX+Y)_n},
 \qquad b_n=b_n(0,0).
 \tag{1}
$$
其中 $(u)_n=\prod_{i=0}^{n-1}(u+i)$。一般 $n$ 时按有理函数处理，只有 $0\le i<p$ 时的 $b_i(pX,pY)$ 直接用作限制幂级数。这时分母常数项是单位，且总次数 $d$ 的系数属于 $p^d\mathbf Z_p$。

写
$$
 U_\alpha(t)=\prod_{\substack{0\le i<p\\ p\nmid\alpha+i}}
      (\alpha+i+pt),\qquad
 V(X,Y)=z^{p-1}\prod_{j=1}^{r}
      \frac{U_{\alpha_j}(\lambda_j X+Y)}
           {U_1(\mu_j X+Y)},\qquad K=V(0,0).
$$
每个非零剩余类在每条 $U$ 里恰出现一次，故 $V\in1+p\mathbf Z_p\langle X,Y\rangle$。抽出各条短积中唯一常数项被 $p$ 整除的线性因子，得到有理函数等式
$$
 b_{pq}(pX,0)=b_q(X,0)\prod_{l=0}^{q-1}V(X,l).
 \tag{2}
$$

## 2　变长单位乘积

存在 $\Phi(X,Y)\in1+p\mathbf Z_p\langle X,Y\rangle$ 满足
$$
 \Phi(X,0)=1,\qquad \Phi(X,Y+1)=\Phi(X,Y)V(X,Y).
 \tag{3}
$$
于是 (2) 中的积就是 $\Phi(X,q)$。

先取 $p\ge5$。对 $\log V-\log K$ 按总次数 $\ell\ge1$ 分组。每条短积给出的相应项有形如
$$
 \frac{(-1)^{\ell+1}p^\ell}{\ell}
   (\lambda X+Y)^\ell\sum_{i}'(\alpha+i)^{-\ell}
$$
的表达式，撇号表示跳过 $p$ 倍数。用
$$
 P_j(Y)=\sum_{k=0}^j
 \left\{\begin{smallmatrix}j\\k\end{smallmatrix}\right\}k!\binom Y{k+1}
$$
代替各单项式中的 $Y^j$。花括号是第二类 Stirling 数。$P_j(m)=\sum_{l<m,\ l\ge0}l^j$，其系数赋值至少 $-\lfloor\log_p(j+1)\rfloor$，因为第 $k$ 项只需除以 $k+1$。变换后的总次数至多 $\ell+1$，系数赋值至少
$$
 \ell-v_p(\ell)-\lfloor\log_p(\ell+1)\rfloor .
 \tag{4}
$$
此下界趋于无穷。次数 $\ell=1,2$ 的逆幂和模 $p$ 都为零，故实际下界至少分别为 2 和 3。若 $\ell\ge3$，(4) 至少是 3。对 $3,4,5$ 直接代入，此后可用 $4\lfloor\log_p m\rfloor\le m-1$。

把这些变换后的项加上 $Y\log K$ 后取指数，即得 (3)。离散差分用 $P_j(Y+1)-P_j(Y)=Y^j$。系数限界还给出
$$
 p\ge5\quad\Longrightarrow\quad
 \Phi^{\pm1}\bmod p^3\ \text{总次数至多二}.
 \tag{5}
$$
确实，除 $Y\log K$ 外，可能在该模数下存留的只有 $\ell=1$ 对应的至多二次项，且该项可被 $p^2$ 整除。指数中三次及以上的乘积赋值至少为三。

## 3　一变量的次数界

以下取 $X=0$，略写 $V(Y),\Phi(Y)$。$p=3$ 时只使用本节的一变量论证，且要求上参多重集在 $\alpha\mapsto1-\alpha$ 下保持不变。

上、下参逆幂和相减时，同一剩余类的出现次数相同，对一切 $\ell$ 都能多得一个 $p$。而且当上参多重集关于 $1/2$ 对称且 $\ell$ 为奇数时，还能再多得一个 $p$。这是因为两组单位都在 $u\mapsto p-u$ 下保持不变，配对给
$$
 u^{-\ell}+(p-u)^{-\ell}\equiv-\ell p\,u^{-\ell-1}\pmod{p^2}.
$$
对全体 $u$ 求和再除以二，右边的上、下参之差也消失模 $p^2$。因此在一变量情形，(4) 可提高到
$$
 L_\ell=\ell+1-v_p(\ell)-\lfloor\log_p(\ell+1)\rfloor+\delta_\ell,
 \quad
 \delta_\ell=\begin{cases}
 1 & p=3,\ \ell\ {\rm 奇},\\
 0 & \text{其余}.
 \end{cases}
 \tag{6}
$$
这也证明 $p=3$ 时对数的离散原函数属于 $p\mathbf Z_p\langle Y\rangle$。

若 $p\ge5$ 则 $L_\ell\ge(\ell+1)/2$。若 $p=3$ 则 $L_\ell\ge 2(\ell+1)/3$。后者对 $\ell=1,\ldots,11$ 由 (6) 直接代入，此后用 $2\lfloor\log_3 m\rfloor\le m/3$ 对 $m\ge13$ 成立。由此 $\log\Phi$ 的 $Y^j$ 系数分别有 $j/2$ 和 $2j/3$ 的赋值下界。取指数时，来自第 $k$ 次幂的项有 $k\le j$，损失 $v_p(k!)\le j/(p-1)$，故
$$
 v_p([Y^j]\Phi^{\pm1})\ge
 \begin{cases}
 j/4& p\ge5,\\
 j/6& p=3.
 \end{cases}
 \tag{7}
$$
另外对 $p\ge5$，$\ell\ge3$ 时 (6) 至少为四。对 $\ell=3,4,5,6$ 分别代入，再用 $(\ell+1)/2$。对应 $\ell=1,2$ 的项分别至多二、三次，赋值至少二、三。故
$$
 p\ge5\quad\Longrightarrow\quad
 \deg(\Phi^{\pm1}\bmod p^{c+1})\le c
 \qquad(c=1,2,3).
 \tag{8}
$$
这里指数级数中第 $k\ge4$ 次幂除以 $k!$ 后赋值仍至少为四。

## 4　算子与原始截断

对 $f\in\mathbf Z_p\langle X,Y\rangle$ 置
$$
 \mathcal T f=\Phi(X,Y)\sum_{i=0}^{p-1}
 b_i(pX,pY) f(pX,pY+i).
 \tag{9}
$$
一变量版直接取 $X=0$。内和总次数 $j$ 的系数被 $p^j$ 整除，因为 $f$ 的整数平移仍是整系数限制幂级数。结合 (7)，一变量 $\mathcal T f$ 的 $Y^j$ 系数也满足 (7) 的下界，且该下界对一切整 $f$ 一致。

取 $M_N(f)=\sum_{n=0}^{N-1}b_n f(0,n)$。利用 (2) 及恒等式
$$
 b_{pq}(pX,0)b_i(pX,pq)=b_{pq+i}(pX,0)
$$
得
$$
 M_N(\mathcal T f)=M_{pN}(f).
 \tag{10}
$$
所有应用中的 $b_n$ 均 $p$ 整。这也可从每个 $(\alpha)_n/n!=(-1)^n\binom{-\alpha}{n}\in\mathbf Z_p$ 直接得到，用非负整数逼近 $-\alpha\in\mathbf Z_p$ 即可。所以系数的整除性可以无损传至 (10) 的有限截断。
