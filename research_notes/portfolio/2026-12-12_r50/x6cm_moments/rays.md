# 实际方向、最小标量和局部包含

## 一、候选的乘数支持

沿用[原模型、理想与格点估计](../x6cm_global/model.md)，$M(n)$ 为 $\mathcal O=\mathbb Z[\zeta_7]$ 的指数 $n$ 加性子格，$M(a)\cap M(b)=M(\operatorname{lcm}(a,b))$。$Q$ 是冻结幂基的六坐标平方和。$U$ 是乘 $\zeta_7$ 的额外作用。每个局部块在同时通过全部中间层门槛的对偶直线中均匀选择，四项已有锁定保持不变。以下固定[正密度族](../x6cm_global/lower.md)的 $N=dpq$。$X^{0.07}\le d\le2X^{0.11}$，已知所有 $\ell\le X^{1/5}$ 的种子，$M(db)$ 对 $1\le b\le B$ 随之确定。余下只有 $(p,0),(q,0)$ 两个独立好种子。

在每条有理方向 $\omega$ 上，取 $M(d)\cap\omega$ 的生成元 $v$，首非零坐标为正。它不必是 $\mathbb Z^6$ 的本原向量。记
$$
g_b(v)=\min\{g\ge1:gv\in M(db)\}.
$$
这就是 $v$ 在 $M(d)/M(db)$ 中的阶，故整除 $b$。该方向在两大素数检验前的实际乘数支持为
$$
S_\omega=\{1\le b\le B:g_b(v)^6 Q(v)^3<Xub\},\qquad
w_\omega=|S_\omega|.
$$
只需考虑 $w_\omega>0$ 的有限多条方向。给定 $(b,\omega)$ 能恢复全部原向量，它们恰为 $\pm j g_b(v)v$，$j\ge1$，满足 $(j g_b(v))^6 Q(v)^3<Xub$。给定原向量和 $db$，按各个素数幂恢复 $P_\ell^a/P_\ell^{a+1}$ 的剩余向量和 Krylov 约束即可。没有把高层的部分消去条件搬到低层。

记 $I_\omega$ 表示两大素数的法线都消去 $v$。因 $\|j g_b(v)v\|<(XuB)^{1/6}<\min(p,q)$，所有相关标量都模 $p,q$ 可逆，局部约束完全相同。不同方向在两块上各自的射影标签都不同，因为任一二阶子式绝对值至多 $(XuB)^{1/3}<\min(p,q)$。标签决定秩一消去空间，同块两个不同标签合并为秩二。在实际好集中是否有相同事件仍须检查两块的真实法线支持。对 $T_N$ 和 $U_{N,r}$ 都按布尔并计取，因此可以合并相同非空支持，但要保留每条方向的 $S_\omega$，计算 $U_{N,r}$ 时合并各 $S_\omega^r$ 的并。直接先并单乘数支持再作笛卡儿幂可能增添虚假的同向元组。

## 二、要估计的几何量

令
$$
D_r=\sum_\omega w_\omega^r=
\sum_{\boldsymbol b\in[1,B]^r} m(\boldsymbol b),
\qquad
m(\boldsymbol b)=\#\{\omega:b_i\in S_\omega\ (1\le i\le r)\}.
$$
求和只取整数。$D_r$ 在大素数选择之前计数实际标签及元组，一条方向的同一元组只计一次。每个元组均满足
$$
m(\boldsymbol b)\ll Xu/d\asymp pq\,u.
\tag{1}
$$
取其中任一 $b$，其格点在 $M(db)$，含 $db\mathcal O$ 的格可用半径 $(Xub)^{1/6}\gg db$ 的体积估计，故方向数不超过相应的 $O(Xub/(db))$ 个非零点。

对每个素数 $\ell$ 定义
$$
a_\ell(d)=
\max\{0\le a\le5:\ell M(d)\subseteq M(d\ell^{1+a})\},
\qquad
P_d(B)=\prod_{\ell\le B}(1+a_\ell(d)/\ell).
$$
$a=0$ 总成立，指数比较排除 $a>5$。此数按实际格决定。定义
$$
\Psi_r(B,d)=
\begin{cases}
B L_B^{\,2^r-r-1},&1\le r\le5,\\
B L_B^{58}P_d(B)^6,&r=6,\\
B^{r-5},&r\ge7 ,
\end{cases}\qquad L_B=1+\log B .
$$

**几何命题。** 对每种上述给定的小素数选择，均有
$$
D_r\asymp_{r,H} pq\,u\,\Psi_r(B,d).
\tag{2}
$$
[上界](upper.md)适用于全部元组。[下界](lower.md)只用满足 $m(\boldsymbol b)\gg_{r,H} pq\,u\, B^{-r-5}$ 的元组，已足以达到此量级。这一附加条件使实际好集合上的射影误差一致可控。

## 三、消去格

固定整数 $1\le b_i,g_i\le B$ 且 $g_i\mid b_i$，令
$$
\Lambda=\{v\in M(d):g_i v\in M(db_i)\ (1\le i\le r)\},\quad
L=\operatorname{lcm}_i b_i,\qquad J=[M(d):\Lambda].
$$
则
$$
\operatorname{lcm}_i\!\left(\frac{b_i}{(b_i,g_i^6)}\right)\ \big|\ J,\qquad
\frac{L}{(L,\prod_i g_i^6)}\ \big|\ J .
\tag{3}
$$
因为 $M(d)/M(db_i)$ 阶为 $b_i$，至多六个生成元。其被 $g_i$ 消去的子群阶整除 $(b_i,g_i^6)$，可由有限阿贝尔群分解直接看出。每个单条件原像的指数都整除 $J$。第二式对每个素数取 $b_i$ 赋值最大的一项即得。

再写 $h_i=b_i/g_i$，在素数 $\ell$ 处置 $e_i=v_\ell(h_i)$、$t_i=v_\ell(g_i)$。于是
$$
v_\ell(J)\ge A=\max_i(e_i-5t_i)_+.
\tag{4}
$$
若仅一个 $e_i>0$ 且对应 $t_i=1$，还可在 $e_i>a_\ell(d)$ 时用 $v_\ell(J)\ge1$。确实，只保留该条件的 $\ell$ 部分，乘 $g_i/\ell$ 在 $\ell$ 群 $M(d)/M(d\ell^{e_i+1})$ 可逆，乘 $\ell$ 后能否自动通过正由 $a_\ell(d)$ 决定。

$\Lambda$ 含 $M(dL)$，因而含 $dL\mathcal O$。由于 $r,H$ 固定，$L\le B^r$，
$$
(Xu)^{1/6}\min_i\frac{b_i^{1/6}}{g_i}\ge (Xu)^{1/6}/B\gg dL .
$$
对这些标量可能的生成元计数，用所有满足条件的非零点作上界，得
$$
\ll \frac{Xu}d\,\frac1J\min_i\frac{b_i}{g_i^6}.
\tag{5}
$$
此处使用[六维格点式](../x6cm_global/model.md)中的开球，式 (5) 的半径与所用覆盖半径之比在 $k\to\infty$ 时一致趋于无穷。
