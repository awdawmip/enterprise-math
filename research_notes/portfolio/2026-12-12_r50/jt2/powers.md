# 任意素数幂与任意整倍截断的模 $p^{3a}$ 同余

令
$$
 b_n=\frac{\binom{2n}{n}^2\binom{3n}{n}}{216^n},\qquad
 W_N=\sum_{n=0}^{N-1}(6n+1)b_n .
$$
**定理。** 对任意素数 $p>3$、正整数 $a,N$，
$$
 \boxed{\displaystyle W_{p^a N}\equiv
   \varepsilon p\,W_{p^{a-1}N}\pmod{p^{3a}}.}
 \tag{21}
$$
这里 $\varepsilon=(\frac{-3}p)=(\frac p3)$。特别，$W_{p^a}/p^a$ 总是 $p$ 整且
$$
 \frac{W_{p^a}}{p^a}\equiv \varepsilon^a
   =\left(\frac{p^a}{3}\right)\pmod{p^2}.
 \tag{22}
$$
这涵盖 [Sun，Conjecture A14(ii)](https://arxiv.org/pdf/0911.5665v41) 中分母为 $6^{3n}$、权为 $6n+1$ 的那一条素数幂同余。本文对该猜想的其他求和式不作结论。

本篇需要 [初等证明](proof.md) 中的有限终止恒等式 (2)、(5)、(6) 和两个六阶行列式，不需要预先假定模 $p^3$ 的目标。关键是把无限多个终止等式的公共核保留下来。在这个核中，一次分块会使全部系数同时多出三个 $p$ 因子。

## 1　两变量限制幂级数

在 $\mathscr A=\mathbf Z_p\langle X,Y\rangle$ 中工作。这是系数属于 $\mathbf Z_p$、随总次数增大趋于零的限制幂级数环。模 $p^d$ 时各元素都是多项式。本文中的同余均对**系数**成立。代入 $pX,pY+i$ 对任意整数 $i$ 都有定义，所得总次数 $j$ 的系数均被 $p^j$ 整除。因为可以先对 $Y$ 平移再缩放，平移也保持整系数和收敛。

下文两个单位积都用有限和插值。记 $P_\ell(T)$ 为在非负整数处等于 $\sum_{j=0}^{T-1} j^\ell$ 的有理多项式。由
$$
 j^\ell=\sum_{d=0}^{\ell}\left\{\begin{smallmatrix}\ell\\d\end{smallmatrix}\right\}
 d!\binom jd,\qquad
 \sum_{j<T}\binom jd=\binom T{d+1},
$$
这些多项式的系数赋值都至少是 $-\lfloor\log_p(\ell+1)\rfloor$，因为 $d!\binom T{d+1}$ 只要除以 $d+1$。$P_0(T)=T$。这给出以下求和中所需的分母控制。对 $p\mathscr A$ 上的对数、指数运算按通常幂级数计算，$p\ge5$ 时在这里收敛。

## 2　整块因子的精确插值

记
$$
 b_i(X,Y)=2^{-i}
 \frac{(1/2+X+Y)_i(1/3+Y)_i(2/3+Y)_i}
 {(1+Y)_i(1+X+Y)_i(1+2X+Y)_i},
 \qquad w(X,Y)=1+6X+6Y.
$$
这是 [初等证明](proof.md) 的 $b_i(X)$ 逐个参数平移 $Y$ 后的写法，$b_i=b_i(0,0)$。一般下标时按有理函数解读，只有 $i<p$ 的 $b_i(pX,pY)$ 需要直接作为 $\mathscr A$ 元素。

对 $c\in\{1,1/2,1/3,2/3\}$，令
$$
 U_c(Z)=\prod_{\substack{0\le i<p\\ c+i\not\equiv0\pmod p}}(c+i+pZ).
$$
设
$$
 V(X,Y)=2^{1-p}
 \frac{U_{1/2}(X+Y) U_{1/3}(Y) U_{2/3}(Y)}
 {U_1(Y) U_1(X+Y) U_1(2X+Y)},\qquad K=V(0,0).
$$
则 $V\in1+p\mathscr A$。对整数 $q\ge0$ 抽走每块中的 $p$ 倍数，如初等证明 (11)，得到精确有理函数等式
$$
 b_{pq}(pX,0)= b_q(X,0)\prod_{j=0}^{q-1}V(X,j).
 \tag{23}
$$
当 $p\equiv2\bmod3$ 时，两条短积的 $1/3,2/3$ 互换，乘积不变。

**引理一。** 存在 $\Phi\in1+p\mathscr A$，使
$$
 \Phi(X,q)=\prod_{j=0}^{q-1}V(X,j),\qquad
 \Phi(X,Y)\equiv K^Y\pmod{p^3}.
 \tag{24}
$$
这里的 $\Phi$ 只表示整块因子，与历史 JT2 中的参数多项式分开。

证明如下。展开 $\log V-\log K$。一次齐次项的系数被 $p^3$ 整除。事实上对 $L_c=\sum'(c+i)^{-1}$，有
$$
 L_1\equiv L_{1/2}\equiv L_{1/3}+L_{2/3}\equiv0\bmod p^2 .
$$
撇号表示跳过 $p$ 倍数。把 $u$ 与 $p-u$ 配对，倒数和为 $-p/u^2\bmod p^2$，再用非零剩余类逆平方和为零即可。$1/3,2/3$ 在 $V$ 中的平移相同。二次项的系数也被 $p^3$ 整除，因为每个 $c$ 的非零剩余类逆平方和为零。次数 $\ell\ge3$ 时直接有系数赋值下界 $\ell-v_p(\ell)$。

对每个单项式 $X^i Y^j$ 作 $X^i P_j(Y)$ 替换，得到 $\log V$ 对第二变量从零到 $Y-1$ 的离散原函数。在一、二次项上没有分母损失。次数 $\ell\ge3$ 的下界为
$$
 \ell-v_p(\ell)-\lfloor\log_p(\ell+1)\rfloor\ \ge\ 3,
$$
且趋于无穷。$p\ge5$ 时 $\ell=3,4,5$ 直接检查，其余用 $v_p(\ell)\le\lfloor\log_p(\ell+1)\rfloor$ 即可。因此该原函数属于 $Y\log K+p^3\mathscr A$。取指数即得 (24)。特别
$$
 \Phi(X,0)=1,\qquad \Phi(X,Y+1)=\Phi(X,Y)V(X,Y).
$$
后式也可逐项由 $P_j(Y+1)-P_j(Y)=Y^j$ 得到。

## 3　终止和乘数的精确插值

记 $h=(p-1)/2,\ x_r=-r-1/2,\ U=\varepsilon(-1)^h3^{-3h}\equiv1\bmod p$。对 $k=2r+1$，按 [精确反射](proof.md) (5)、(6) 有
$$
 S_{rp+h}=\varepsilon p\, S_r U^k
 \prod_{\substack{1\le u<kp,\ u\ {\rm odd}\\p\nmid u}}
 (1-4k^2p^2/u^2).
 \tag{25}
$$
这是有理数等式，允许任何 $r\ge0$，不要求 $S_r$ 为 $p$ 整。

**引理二。** 有 $G(X)\in1+p\mathbf Z_p\langle X\rangle$ 满足
$$
 G(0)=1,\quad G(X)\equiv U^{-2X}\bmod p^3,\quad
 S_{rp+h}=\varepsilon p\, G(x_r)S_r\quad(r\ge0).
 \tag{26}
$$

构造时先对 $k$ 插值，置 $r=(k-1)/2$，并取
$$
 A=\{1\le u<2p:\ u\ {\rm odd},\ u\ne p\},\qquad
 B=\{1\le u<p:\ u\ {\rm odd}\}.
$$
对 $d\ge1$，在 $k$ 为正奇整数时，(25) 中所有 $u^{-2d}$ 的和是
$$
 H_d(k)=\sum_{u\in A}\sum_{j=0}^{r-1}(u+2pj)^{-2d}
          +\sum_{u\in B}(u+2pr)^{-2d}.
$$
对第一项中每个 $u$，用
$$
 \sum_{\ell\ge0}\binom{-2d}{\ell}
  (2p)^\ell u^{-2d-\ell}P_\ell(r)
$$
插值。系数赋值至少 $\ell-\lfloor\log_p(\ell+1)\rfloor$，趋于无穷，第二项直接展开。故 $H_d(k)$ 为整系数限制幂级数。尤其 $H_1(k)$ 的系数都被 $p$ 整除，因为 $\ell\ge1$ 的项自动满足，而 $A,B$ 的逆平方和都为零模 $p$。

由此
$$
 J(k)=\exp\left(-\sum_{d\ge1}\frac{(4p^2 k^2)^d}{d} H_d(k)\right)
 \in1+p^3\mathbf Z_p\langle k\rangle .
$$
$d=1$ 用 $H_1$，$d\ge2$ 有 $2d-v_p(d)\ge4$。这在正奇整数处就是 (25) 的乘积，且 $J(0)=1$。取 $G(X)=U^{-2X}J(-2X)$ 即可。

## 4　对终止泛函的相容作用

对 $f\in\mathscr A$，定义
$$
 \begin{aligned}
 (\mathcal T f)(X,Y)
 &=\Phi(X,Y)\sum_{i=0}^{p-1} b_i(pX,pY) f(pX,pY+i),\\
 \mathcal L f&=\varepsilon G(X)^{-1}\mathcal T f,\qquad
 \Lambda_r(f)=\sum_{q=0}^r b_q(x_r,0) f(x_r,q).
 \end{aligned}
 \tag{27}
$$
前两个是 $\mathscr A$ 上的 $\mathbf Z_p$ 线性算子，后一个取值在 $\mathbf Q_p$ 中。$\Lambda_r(w)=S_r$。对所有非负整数 $r$，
$$
 \boxed{\displaystyle\Lambda_r(\mathcal T f)=\Lambda_{rp+h}(f).}
 \tag{28}
$$
确实，(23) 及 $b_{pq}(pX,0)b_i(pX,pq)=b_{pq+i}(pX,0)$ 把各对 $(q,i)$ 变成连续下标。$X=x_r$ 时 $px_r=x_{rp+h}$。最末 $q=r$ 的块里，$i>h$ 时分子为零。被使用的全部下标不超过 $rp+p-1\le2(rp+h)$，故 $(-2(rp+h))_{pq+i}$ 不会引入零分母。这里允许短积有 $p$ 分母，等式在 $\mathbf Q_p$ 内成立。

记公共核
$$
 \mathscr K=\{f\in\mathscr A:\ \Lambda_r(f)=0\ \text{对每个整数 }r\ge0\}.
$$
由 (26)、(28) 得
$$
 \mathcal L(\mathscr K)\subset\mathscr K,\qquad
 \mathcal Lw-pw\in\mathscr K .
 \tag{29}
$$
特别，(29) 保留了每个终止和的**精确**值。只用某个固定模数下的 (28) 不足以无限次迭代。

## 5　公共核里的三个因子

对任意 $f\in\mathscr A$，$\mathcal Lf$ 模 $p^3$ 可以由总次数至多二的多项式表示。事实上 $b_i(pX,pY)$ 及 $f(pX,pY+i)$ 的总次数 $j$ 项系数均被 $p^j$ 整除，而 (24)、(26) 使外部乘数模 $p^3$ 等于 $\varepsilon K^Y U^{2X}$。这两个指数各用二项式到二次即可，三次以上乘积均消失模 $p^3$。

**引理三。** 若 $g\in\mathscr K$ 且模 $p^3$ 可由总次数至多二的多项式表示，则 $g\in p^3\mathscr K$。

对 $p\ge13$，直接用 [六阶行列式](proof.md) 及 $r=0,\ldots,6$ 的 $p$ 整短积，知二次多项式全部系数都被 $p^3$ 整除。剩下的小素数可用同一行列式 $d_5$。先将每个泛函整体乘以 $p^{e_r}$，其中
$$
 e_r=\max_{0\le q\le r}\max\{0,-v_p(b_q(x_r,0))\}.
$$
这样才能将 $g$ 换成其模 $p^3$ 的多项式。直接按有限短积算得

| $p$ | $(e_0,e_1,e_2,e_3,e_4,e_5)$ | $v_p(d_5)$ |
|---|---|---:|
| 5 | $(0,0,0,1,0,0)$ | $-1$ |
| 7 | $(0,0,0,0,2,1)$ | $-3$ |
| 11 | $(0,0,0,0,0,0)$ | $0$ |

消去分母后的行列式也为单位，故同样得到 $g\in p^3\mathscr A$。因为 $\Lambda_r(g)=0$ 是精确等式，$g/p^3$ 仍在公共核内。引理得证。

由引理和 (29)，
$$
 \mathcal L(\mathscr K)\subset p^3\mathscr K,\qquad
 \mathcal Lw-pw\in p^3\mathscr K .
$$
归纳立即给出
$$
 \mathcal L^a w-p\mathcal L^{a-1}w
 =\mathcal L^{a-1}(\mathcal Lw-pw)\in p^{3a}\mathscr K .
 \tag{30}
$$

## 6　回到原始截断

记 $\mathcal M_N(f)=\sum_{q=0}^{N-1} b_q f(0,q)$。由二项式表示，所有 $b_q$ 都是 $p$ 整，包括 $q\ge p$ 的情形。$G(0)=1$，所以和 (28) 完全相同的分块给出
$$
 \mathcal M_N(\mathcal L f)=\varepsilon\mathcal M_{pN}(f),
 \qquad \mathcal M_N(w)=W_N .
$$
这里每个块都完整保留，系数在 (23) 中按有理数先合成。对 (30) 施加 $\mathcal M_N$，由 $\varepsilon^2=1$ 即得 (21)。$W_1=1$，将 (21) 逐层除以 $p^a$，每步余差至少有 $2a$ 个 $p$，遂得 (22)。

[下一节](limit.md) 进一步计算每步余差的首个可能非零位，并证明归一化后的余差以明确精度收敛。
