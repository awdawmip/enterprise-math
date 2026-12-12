# 用有限二重对数消去带 $H_{4i}$ 的和

本页证明[主文式 (5)](README.md)。为防止把只在某几个素数上的等式当成全称式，本页将所需代数计算压成一个固定的分圆域线性组合，给出全部系数及校验步骤。

## 1. 环、系数和 Frobenius

令 $\zeta$ 为十二次本原单位根，$\zeta^4-\zeta^2+1=0$。用
$$
\mathcal O=\mathbb Z[1/6,\zeta],\qquad \overline{\mathcal O}=\mathcal O/p\mathcal O .
$$
这是秩四的自由模约化，$\mathbb F_p$ 的标量自然嵌入。不要求后者的分圆环为域。因 $p>3$，$\sigma(\zeta)=\zeta^p$ 定义 $\mathcal O$ 的自同构，对任意 $a\in\mathcal O$ 有 $\sigma(a)\equiv a^p\bmod p$。本文对模 $p$ 值常省略约化横线。

对单位 $u\in\mathcal O^\times$ 写
$$
 q_\sigma(u)=\frac{u^p-\sigma(u)}{p\sigma(u)}\bmod p.
$$
其定义先在 $\mathcal O$ 除以 $p$ 再约化。乘法转成加法，且 $q_\sigma(\zeta)=0$。取
$$
 g_1=1-\zeta,\quad g_2=1-\zeta^3,\quad g_3=1-\zeta^4 .
$$
其绝对范数分别为 $1,4,9$，故均为单位。证书中的四元组 $[a,b,c,j]$ 代表 $v=g_1^a g_2^b g_3^c\zeta^j$，相应地 $q_\sigma(v)=aQ_1+bQ_2+cQ_3$，其中 $Q_i=q_\sigma(g_i)$。

定义有限对数和有限二重对数
$$
 L(x)=\sum_{i=1}^{p-1}\frac{x^i}i,\qquad
 D(x)=\sum_{i=1}^{p-1}\frac{x^i}{i^2}.
$$
$D(0)=D(1)=L(0)=L(1)=0$。二项式展开给
$$
L(v)=\frac{1-v^p-(1-v)^p}{p}
=-\sigma(v) q_\sigma(v)-\sigma(1-v)q_\sigma(1-v)\quad\bmod p
\tag{7}
$$
（末式用于 $v,1-v$ 均为单位）。前一个商用多项式整除，因而 $L(1-v)=L(v)$。式 (7) 解释了为何下文可将所有对数乘积统一改写为至多六个 $Q_i Q_j$。程序对每次所用的非零 $v,1-v$ 都以四元组核对。

## 2. 五种允许的等式

对 $x,y\in\overline{\mathcal O}$ 写
$$
F(x,y)=\sum_{1\le i<j<p}\frac{x^iy^j}{ij}.
$$
先证一个便于复算的显式式子。若 $1-y$ 是单位，置
$$
F(x,y)=-D(xy)+y^p D(1-x)
 +(1-y)^p\left[D\left(\frac{y(x-1)}{1-y}\right)
                 -D\left(\frac{y}{y-1}\right)\right].
\tag{8}
$$
这里等号是要证明的恒等式。若 $y=1$，另用
$$
F(x,1)=-D(x)+D(1-x).
\tag{9}
$$
对原有限和按 $x$ 求导，结果为
$$
-\frac{L(xy)}x+\frac{L(y)-L(xy)}{1-x}.
$$
由 (7) 的二项式表达直接相减有
$$
 L(xy)-L(y)=y^pL(x)+(1-y)^p L\left(\frac{y(x-1)}{1-y}\right).
$$
后式使用齐次二项式多项式展开，可在约化前验证。再用 $zD'(z)=L(z)$，可知 (8) 的导数与原和相等。$y=1$ 时直接用 $L(1)=0,L(1-x)=L(x)$ 得 (9) 的导数。所有多项式关于 $x$ 的次数至多 $p-1$，且在 $x=0$ 都是零。故等式成立。在证明中出现的 $1/x,1/(1-x)$ 只表示多项式约去相应因子，并未排除 $x=0,1$。

证书各行使用以下五种恒等式的左端，右端均为零。

| 标识 | 行 |
|---|---|
| `root` | $D(1)$ |
| `inv` | $D(x)-x^pD(1/x)$ |
| `ref` | $2x^pD(x)+2(1-x)^pD(1-x)+L(x)^2$ |
| `dist` | $D(x^m)-m\sum_{\nu^m=1}\sum_{j=0}^{m-1}(\nu x)^{jp} D(\nu x)$ |
| `five` | $F(x,y)+F(y,x)+D(xy)-L(x)L(y)$，$F$ 按 (8) 或 (9) 展开 |

其中 `inv` 由 $i\mapsto p-i$ 得到。`ref` 关于 $x$ 的导数为零，因为 $L'(x)=(1-x)^{p-1}-x^{p-1}$。次数至多 $2p-1$，只能是 $a+b x^p$，代 $0,1$ 均为零。`dist` 仅使用 $m=2,3$，取 $\nu=\zeta^{12k/m}$。筛出 $i+jp$ 为 $m$ 倍数的项，每个 $m t,\ 1\le t<p$ 恰一次，且 $m^2/i^2=1/t^2$ 在模 $p$ 下成立。`five` 是按两个求和下标的小于、大于、相等分解乘积。这里每一步都是有限等式，未用复数二重对数的函数方程。

## 3. 所求和的单位根展开

令 $X_3=\{\zeta^{4i}:0\le i<3\}$，$X_{12}=\{\zeta^j:0\le j<12\}$，$X_6=\{\zeta^{2j}:0\le j<6\}$。正整除条件的筛在 $\mathcal O$ 中成立，故其约化在每个 $p>3$ 都可用。由筛
$$
 H_r=\sum_{x\in X_3}L(x),\qquad H_h=L(-1),\qquad
 S_s=6\sum_{x\in X_6}D(x).
$$
关键是
$$
\begin{aligned}
 B={}&\sum_{x\in X_3,\ y\in X_{12}}\big[(1+(xy)^p)F(x,y)+y^pL(x)L(y)\big]\\
 &+3\sum_{y\in X_{12}}(1+y^p)D(y).
\end{aligned}
\tag{10}
$$
为证此式，在 $B=\sum_{i\le s}\sum_{j\le4i}1/(ij)$ 取 $v=12i,\ u=3j$。则 $0<u\le v<2p,\ 3\mid u,\ 12\mid v$，权为 $36/(uv)$。没有 $p$ 的倍数，换元双射。若 $u,v<p$，严格部分给 $F$ 的第一项。若 $u,v>p$，两者各减 $p$ 再筛，严格部分多出 $(xy)^p$。若 $u<p<v$，只须筛 $u$ 与 $v-p$，产生 $y^pL(x)L(y)$。两个同段的 $u=v$ 只保留十二次筛，因子为 $36/12=3$。这就是 (10)。

## 4. 可独立逐列加总的证书

[证书](certificate.json)有 76 个单位编码和 64 行，校验规则如下。仿照 (7)–(10)，在 $\mathbb Q(\zeta)$ 的自由向量空间中，给每个不同的**非零参数** $v$ 一列 $[v]$ 代表 $D(v)$，另给每个 $Q_iQ_j,\ i\le j$ 一列。在这一步，列的编号和系数要区别处理。

- 参数标签按 $v$ 的原值保留。形式列 $[0]$ 省略，$[1]$ 保留，由 `root` 一行消去。
- 所有显式出现的系数 $a^p$ 用 $a$ 编码。所有 $L(v)$ 按 (7) 编码为 $-v\,q_\sigma(v)-(1-v)\,q_\sigma(1-v)$，右边的 $q_\sigma$ 用三个形式变量线性表示，$v=0,1$ 时直接取 0。编码的理由是最终一次性对**全部系数**作用 $\sigma$ 再约化，就恢复每个实际系数，而各列送到各自原参数约化后的 $D(v)$ 及实际 $Q_iQ_j$。
- 每一行格式为 `[factor,description]`。`factor` 是按 $1,\zeta,\zeta^2,\zeta^3$ 排列的四个有理系数，`description` 给上表标识和参数编码。`dist` 的两个整数 $j,m$ 表示 $x=\zeta^j$ 和分配次数 $m$。向量按表中顺序取符号。
- 目标向量是 $8$ 倍 (10) 右端，减去 $4H_r^2+H_h^2+S_s$ 的单位根展开。[校验程序](certificate.py)只做分数运算及 $\zeta^4=\zeta^2-1$ 的降幂。检查各行向量乘 `factor` 后的和减去目标向量。其 73 个 $D$ 列和 6 个乘积列全部为零，具体计数见[复算输出](cancellation.json)。

为核对最主要的九条 `five` 行，以下抄列证书中的系数。$g=g_1,\ b=g_2$。

| $x$ | $y$ | 乘数 |
|---|---|---|
| $\zeta^5/g^2$ | $g^2\zeta^3$ | $8\zeta^2$ |
| $\zeta^6/(gb)$ | $gb\zeta^2$ | $-8$ |
| $\zeta^6/(gb)$ | $gb\zeta^3$ | $12-12\zeta^3$ |
| $\zeta^7/(gb)$ | $gb\zeta^3$ | $-16+8\zeta^2$ |
| $1/g$ | $g\zeta^3$ | $4-4\zeta+4\zeta^2+8\zeta^3$ |
| $\zeta^2/g$ | $g\zeta^2$ | $-8\zeta^2$ |
| $\zeta^5/g$ | $g\zeta^3$ | $-8+8\zeta^2$ |
| $\zeta^7/g$ | $g\zeta^2$ | $8-4\zeta-4\zeta^2-4\zeta^3$ |
| $\zeta^2$ | $\zeta^4$ | $4+4\zeta^2$ |

其余为 28 条反演、23 条反射、3 条分配和 1 条 $D(1)=0$。所有乘数的有理系数分母仅含 3，行内反演、商与对数只涉及上列单位或它们的积。故整个等式在 $\mathcal O$ 内成立，可以对系数同时作用 $\sigma$ 再约化。不同参数若在某个素数处约化后碰合，仍是把两个形式列送到同一个值，不影响零向量。由此对所有 $p>3$ 得到 (5)。
