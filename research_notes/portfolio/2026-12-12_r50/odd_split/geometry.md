# 利用已知起点缩短有理提升与分裂判据

## 1. 参数和约定

设 $F\in\mathbb F_p[X]$ 首一、无重、完全分裂，$N=\deg F$，$q$ 为 $N$ 的奇素因子且 $q\ne p$。设 $K/\mathbb F_p$ 是输入的显式有限域，含指定的 $q$ 阶单位根 $\zeta$。输入还给定 $\omega_K$，阶为 $q^{s_K}$，其中 $s_K=v_q(|K|-1)$。置

$$
 r=v_q(N),\qquad m=1+(q-1)r,\qquad
 k=K[Z]/(Z^{q^r}-\omega_K),\qquad \omega=Z\bmod(Z^{q^r}-\omega_K).
$$

二项式任一根的阶恰为 $q^{s_K+r}$。由奇素数情形的二项式展开，$v_q(|K|^a-1)=s_K+v_q(a)$，因为升到 $q$ 次幂时赋值恰加一，升到与 $q$ 互素的次数时保持不变。因此一个根的最小扩域次数为 $q^r$，商为域，$\omega$ 生成 $k^*$ 的完整 $q$ 主部。$m\le q^r\le N$。

曲线 $C$ 为 $Y^q=F(X)$ 的光滑射影模型。在任一简单根处 Eisenstein，故几何整。仿射部分光滑，分支点恰为 $P_i=(x_i,0)$，$x_i$ 遍历 $F$ 的根，它们只作证明索引。每点全分歧，参数为 $Y$。写 $z=1/X$，$(Yz^{N/q})^q=z^NF(1/z)$ 在 $z=0$ 具有 $q$ 个简单根 $\zeta^j$，给 $q$ 个非分支点 $\infty_j$。自同构 $\sigma$ 在点上乘 $Y$ 以 $\zeta$，在函数上代入 $\zeta^{-1}Y$。令 $\rho=\sigma^{-1}$，$\lambda=1-\sigma$，则 $\sigma\infty_j=\infty_{j+1}$，$\rho(Y)=\zeta Y$。

以下 $J$ 只表示代数闭包上的零次除子模主除子的群。用 $\Lambda$ 表示支撑在无穷远的整数零次除子格，$e=(\sigma-1)\infty_0$。轨道和 $1+\cdots+\sigma^{q-1}$ 在 $J$ 和 $\Lambda$ 上都为零，因在除子上它等于 $X^*X_*$，底曲线上的零次除子为主除子。因此 $J,\Lambda$ 为 $\mathbb Z[\xi]$ 模，抽象原始 $q$ 次单位根 $\xi$ 作用为 $\sigma$。有

$$
 \Lambda=\mathbb Z[\xi]e,\qquad
 q=\text{单位}\cdot(1-\xi)^{q-1},\qquad
 \mathbb Z[\xi]/(1-\xi)=\mathbb F_q .
 \tag{1}
$$

第一式是自由秩一，因为相邻差生成且两边整数秩同为 $q-1$。第二式由 $\prod_{a=1}^{q-1}(1-\xi^a)=q$ 和每个 $(1-\xi^a)/(1-\xi)$ 的范数为一给出。最后在圆分多项式中代入 $1$。

## 2. 有理性只需研究起点类

先列出三条代数事实及其证明。

**循环范数为一。** 对域的循环自同构 $\tau$，阶 $h$，若 $\prod_{a<h}\tau^a f=1$，则 $f=b/(\tau b)$。取
$b=\sum_{j=0}^{h-1}(\prod_{a<j}\tau^a f)\tau^j u$ 即可满足等式，某个 $u$ 使 $b\ne0$，因为互异自同构线性无关。后者可从最短非平凡关系得到，将其用于 $cu$ 和 $u$ 再相减，选 $c$ 使两自同构在其上不同，就能消掉一项又保留一项。

**有理代表。** 若一个几何类在有限域 $k$ 的 Frobenius $\phi$ 下不变，则有 $k$ 上有理代表。取包含代表 $D$ 及满足 $\phi D-D=\operatorname{div}f$ 的函数的有限常数扩域 $k'/k$。$f$ 的所有共轭乘积是 $k^*$ 的常数，因为除子望远镜相消。有限域范数满射，缩放 $f$ 令范数为一，写 $f=b/(\phi b)$，则 $D+\operatorname{div}b$ 不变。若已知的 $k$ 上有理除子几何上为主，取其定义函数 $u$，则 $\phi u/u$ 为范数一常数。同理调整常数即有 $k$ 上的定义函数。这里所有常数扩域均只用于存在证明。

**$\lambda$ 在 $J$ 上满射。** 可用几何 Jacobian 的乘 $q$ 映射满射及 (1)。也有如下直接证明。令 $D$ 为任一几何零次除子，取 $G=A/B$ 使 $\operatorname{div}G=X_*D$。在代数闭域上求

$$
 B\,\operatorname{Norm}\left(\sum_{j<q}a_j(X)Y^j\right)-A b(X)^q=0
$$

的非零解，其中 $a_j,b$ 次数都不超过 $t$。系数比较给齐次方程组，未知数 $(q+1)(t+1)$ 个，方程数至多 $qt+(q-1)N+\max(\deg A,\deg B)+1$。这是因为相乘后 $Y$ 最高次数为 $q(q-1)$。取 $t$ 足够大，未知数多于方程，由代数闭域齐次方程维数定理有非零解（Krull 高度定理和零点定理的直接推论）。$b$ 不会为零，否则域范数为零迫使全部 $a_j=0$。于是得到某个 $h$ 使 $\operatorname{Norm}h=G$。取 $D-\operatorname{div}h$ 的轨道部分和的逐点最大值，再以固定分支点调到零次，按[范数第 5 节](norm.md)即得前像。算法不在代数闭域中求解齐次方程。

记 $\Pi$ 为 $|K|$ 次 Frobenius。它与 $\sigma$ 交换。**$\Pi$ 在 $J[\lambda]$ 上恒等。** 若 $\lambda D=\operatorname{div}f$ 则范数为常数，在代数闭域上缩放为一，写 $f=b/(\sigma b)$。于是 $D-\operatorname{div}b$ 为不变除子。每一自由轨道都是底曲线上一点的拉回，模主除子可换成 $qP_1$。其余项支持在分支点上。故零次类由 $[P_i-P_1]$ 生成于这个核中，均在 $K$ 上有理。

现在取任意 $1\le t\le m$ 和任意满足

$$
 \lambda^{t-1}d=[P_i-\infty_0]
$$

的几何类。写 $\Delta=\Pi-1$。因起点有理，$\Delta d\in J[\lambda^{t-1}]$。又因 $\Pi$ 在首层核上恒等，$\Delta$ 把 $J[\lambda^a]$ 送进 $J[\lambda^{a-1}]$。故 $\Delta^j d$ 在 $1\le j<t$ 时被 $\lambda^{t-j}$ 消掉，$j\ge t$ 时直接为零。

在 $\Pi^{q^r}-1$ 的二项式展开中，$\binom{q^r}j$ 的 $q$ 赋值至少 $r-v_q(j)$，由 $j\binom{q^r}j=q^r\binom{q^r-1}{j-1}$ 可见。又 $j\ge q^{v_q(j)}\ge1+(q-1)v_q(j)$，故对 $1\le j<t$ 有

$$
 (q-1)(r-v_q(j))\ \ge\ t-j .
$$

由 (1) 每项都消掉。于是 $\Pi^{q^r}d=d$，**每一次任选前像都在 $k$ 上有理**，无需预选相容的除法链。这条论证只对起点链提出要求，未假设所有几何类都在该域上有理。

## 3. 提升、求和与检测

在 $A=k[T]/F(T)$ 同时针对各 $P_i$ 运算。任一零测试发生分歧便可分裂，见[算术第 1 节](arithmetic.md)。未分歧时按下列步骤继续。

1. 由 $P_i-\infty_0$ 出发，做 $m-1$ 次[范数第 1 至 5 节](norm.md)的类除法。上节保证每次承诺成立。各分量最终类 $d_{i,m}$ 满足 $\lambda^{m-1}d_{i,m}=[P_i-\infty_0]$。
2. 用[算术第 4 节](arithmetic.md)求和，$d_m=\sum_i d_{i,m}$。逐层取 $\lambda$ 并约化，得到 $d_t=\lambda^{m-t}d_m$ 的有理零次代表 $D_t$，其中 $\lambda d_1=[Ne]$。
3. 在**整数除子格**内计算 $W_t=\lambda^{-(t-1)}Ne$，$1\le t\le m$。由 (1)，$\lambda$ 在 $\Lambda$ 上单射，$Ne$ 恰含 $m-1$ 个 $\lambda$ 因子，故各解存在唯一且 $W_m\notin\lambda\Lambda$。按循环坐标取部分和，再减均值，就是解 $\lambda W_{t+1}=W_t$。每次最大绝对系数至多乘 $2q$，位长为 $O(\log N+m\log q)$。
4. 依次检验 $t=1,\ldots,m$。到达时满足 $\lambda d_t=[W_t]$。用[算术第 5 节](arithmetic.md)求
   $\operatorname{div}h=\lambda D_t-W_t$
   的函数在所有 $P_i$ 的值。它们均为单位，且轨道求和表明 $\operatorname{Norm}h$ 是常数。因此 $h(P_i)^q$ 在 $A$ 中就是同一标量，可由常数项读出。按[算术第 1 节](arithmetic.md)取任一 $\gamma\in k^*$ 使 $\gamma^q=h(P_i)^q$。比较
   $$
   \zeta^{v_{P_i}(D_t)}\gamma/h(P_i)
   \quad\text{与}\quad
   1,\zeta,\ldots,\zeta^{q-1}.
   \tag{2}
   $$
   若各分量不全同，按其中一个非空真子集求 gcd 并返回，否则继续。

**为何必然分裂。** 起点关系已证。若某层 (2) 全同，写 $h/\gamma=b/(\sigma b)$，则 $D'=D_t-\operatorname{div}b$ 满足 $\lambda D'=W_t$。在 $P_i$ 处以 $Y$ 为参数，$b/(\sigma b)$ 的值为 $\zeta^{v_{P_i}(b)}$。所以 (2) 等于 $\zeta^{v_{P_i}(D')}$，即这些系数模 $q$ 全同。

减去 $\operatorname{div}Y=\sum_iP_i-(N/q)\sum_j\infty_j$ 的一个整数倍，使所有分支系数都被 $q$ 整除。这一主除子 $\sigma$ 不变，不影响 $\lambda D'=W_t$。有限部分在其余点按自由轨道等系数，因而整个有限部分来自底曲线的拉回。在几何点上取一个仅依赖 $X$ 的有理函数，用它的主除子消掉这些有限项。余下的是零次无穷远整数除子 $W'$，满足

$$
 [W']=d_t,\qquad \lambda W'=W_t .
$$

若 $t<m$，唯一性给 $W'=W_{t+1}$，于是 $\lambda d_{t+1}=d_t=[W_{t+1}]$，下一层合法。若 $t=m$，就与 $W_m\notin\lambda\Lambda$ 矛盾。故最迟第 $m$ 次可获真因子。这里没有把 $\Lambda$ 当作嵌入 $J$ 的子群，最后的整除障碍是除子本身的等式，不能在除子类中取代。
