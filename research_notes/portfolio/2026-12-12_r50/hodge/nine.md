# 同一个完美对象的九个一阶障碍同时为零

**命题。** 在冻结的 $q=3$ 模型中，存在 $P\in\operatorname{Perf}(A)$，满足
$$
 \operatorname{ch}(P)=16(U+V),\qquad
 \Omega_P:M_3(\mathbf C)\longrightarrow\operatorname{Ext}^2_A(P,P),\qquad
 Z\longmapsto(\operatorname{id}_P\otimes\kappa_Z)\circ\operatorname{At}(P)
 \quad\text{恒为零} .
 \tag{1}
$$
这里 Chern 特征取有理上同调，$U,V$ 是两个共轭 Weil 行列式向量。下面还会在 $K_0(A)$ 中指定 $[P]$。**对象本身由整个九维一阶族上先取完美代表、再限制回中央纤维得到**。没有预先指定中央纤维的同构类，没有限定它的支撑。证明给出存在性及九向映射的值，未给出丛的具体转移矩阵或最小秩。

## 1　保留自同态的九维平方零族

取 $K=\mathbf Q(i)$，$E=\mathbf C/\mathbf Z[i]$，
$$
 A=E_x^3\times E_y^3,\qquad
 \sigma(x,y)=(ix,-iy),\qquad f=[2]+\sigma .
$$
极化权重为 $(1,1,1,1,1,q)$，$D=\operatorname{diag}(1,1,1/q)$。记 $a_j=dx_j,\ b_j=dy_j$。允许的一阶方向正是
$$
 a'=a+Z\bar b,\qquad b'=b+DZ^t\bar a .
$$
事实上与 $\sigma$ 相容只允许两个非对角块，极化交叉配对为零再把第二个块定为 $DZ^t$。

令
$$
 R=\mathbf C[t_{ij}:1\le i,j\le3]/(t_{ij})^2,\qquad
 \mathfrak m=(t_{ij}),\qquad T=(t_{ij}) .
$$
这里对整个极大理想取平方，任意两参数的积均为零。用以下格平移给出 $A$ 的一阶解析变形
$$
 (x,y)\longmapsto
 (x+\lambda+T\bar\mu,\ y+\mu+DT^t\bar\lambda),\qquad
 (\lambda,\mu)\in\mathbf Z[i]^3\oplus\mathbf Z[i]^3 .
 \tag{2}
$$
在复向量空间的局部坐标中按平方零 Taylor 公式拉回全纯函数，平移的相加性给出粘合。沿 $t_{ij}\mapsto\epsilon Z_{ij}$ 即得到上述周期变化。$\sigma$ 作用把格标签送到 $(i\lambda,-i\mu)$，故 $f$ 也提升为这个族上的自态射。

我们将在代数概形上使用该族。说明代数化所需的有限阶事实。光滑簇在平方零底上的标记一阶变形由 $H^1(A,T_A)\otimes\mathfrak m$ 分类，这是把局部平凡化的差写成导子的 Čech 描述。由原有射影簇上的 GAGA，(2) 对应某个代数变形。原极化线丛的提升障碍为 Kodaira–Spencer 类与一阶 Chern 类的收缩，落在 $H^2(A,\mathcal O_A)\otimes\mathfrak m$。此式也可把线丛过渡函数用原局部平凡化提升，计算三重交上的乘积得到。极化形式与 $\sum a_j\wedge\bar a_j+\sum D_{jj}^{-1}b_j\wedge\bar b_j$ 成比例。代入一阶变化，两个 $(0,2)$ 交叉项分别与 $\sum t_{ij}\bar b_j\wedge\bar a_i$ 及 $\sum t_{ij}\bar a_i\wedge\bar b_j$ 成同一比例，和为零。于是有提升线丛，其在幂零厚化上仍丰沛。该变形光滑于 $R$ 且射影，记为 $\widetilde A$。射影概形的 GAGA 又给出 (2) 上 $f$ 的代数提升 $\tilde f$。下文用到的是它在底上恒等、限制到 $A$ 为 $f$。

## 2　需要提升的整数 $K$ 类和二次消去式

写 $\zeta=i$。在第 $j$ 个椭圆面 $E_{x_j}\times E_{y_j}$ 上，$\Gamma_m$ 为 $y_j=m x_j$，$m\in\{1,i,-1,-i\}$。三个图的外积记为 $Y_{m_1,m_2,m_3}$。取先前十六项图组合对应的类
$$
 \xi=\sum_{r,s=0}^3(-1)^{r+s}
 [\mathcal O_{Y_{\zeta^r,\zeta^s,\zeta^{r+s}}}]
 \ \in K_0(A).
 \tag{3}
$$

令
$$
 C_j=\tfrac i2(a_j\wedge\bar a_j+b_j\wedge\bar b_j),\quad
 U_j=-\tfrac i2 a_j\wedge\bar b_j,\quad
 V_j=-\tfrac i2 b_j\wedge\bar a_j .
$$
每个 $\mathcal O_{\Gamma_m}$ 的上同调 Chern 特征恰为 $C_j+mU_j+\bar m V_j$，因为它是点沿 $y_j-mx_j$ 的逆像，且法丛平凡。对 $e_j\in\{-1,0,1\}$，外积展开中指数 $e$ 的系数为
$$
 \sum_{r,s=0}^3 i^{(e_1+e_3+2)r+(e_2+e_3+2)s},
$$
只在 $e=\pm(1,1,1)$ 时非零，均为 16。因此 $\operatorname{ch}(\xi)=16(U+V)$，其中 $U=U_1U_2U_3,\ V=V_1V_2V_3$。它们分别张成 $H^1(A)$ 上 $\sigma^*$ 的两个六维特征空间的顶外幂，非零且线性独立。

要用的是下列 **$K_0$ 内部** 的结论。写 $\alpha=2+i,\ \bar\alpha=2-i$，
$$
 L(z)=(z-\alpha^6)(z-\bar\alpha^6)=z^2+234z+15625 .
$$
则
$$
 L(f^*)\xi=0\quad\text{于 } K_0(A)\otimes\mathbf Q .
 \tag{4}
$$
证明如下。在每个椭圆面上，光滑射影簇的有理 Chern 特征给出 $K_0\otimes\mathbf Q\simeq\operatorname{CH}^*\otimes\mathbf Q$。图的自交在 Chow 群中也为零，因法线丛平凡，故其结构层的 Chow Chern 特征只有除子项。所有这些图的除子线丛及其 $f$ 拉回均对称。在对称除子类张成的有理空间内，上同调实现是单射。事实上一个上同调平凡的线丛属于 $\operatorname{Pic}^0$，对称性再迫使它等于其逆，因而有理化后为零。此单射可扩标量到 $\mathbf C$。

所以在每一面上，可把 $C_j,U_j,V_j$ 用四张图的线性组合表示并提升到 $K_0\otimes\mathbf C$。上列图的三项分解在这里成立，$f^*$ 在三项上的特征值分别为 $5,\alpha^2,\bar\alpha^2$，由 $f^*a_j=\alpha a_j$ 与 $f^*b_j=\bar\alpha b_j$ 即得。再按 (3) 在 $K_0$ 中作外积与求和，仍只余两项，特征值为 $\alpha^6$ 及 $\bar\alpha^6$。这证明 (4)，全程没有使用六维簇的一般 Chow 类到上同调的单射。

## 3　负次 Hochschild 同调中没有这两个特征值

记 $W=\widetilde A$ 或 $A$，相应底环 $B=R$ 或 $\mathbf C$，相应自态射为 $g=\tilde f$ 或 $f$。以下 $HH,HC$ 都取**绝对底域 $\mathbf Q$**。概形上的群取 Zariski 超上同调，按同调次数编号。记
$$
 \mathcal S=\{\alpha^u\bar\alpha^v:\ 0\le u,v\le6\}
       \setminus\{\alpha^6,\bar\alpha^6\},
 \qquad H(z)=\prod_{\beta\in\mathcal S}(z-\beta).
$$
$\alpha,\bar\alpha$ 是不相伴的两个高斯素元，故指数对唯一。集合在复共轭下封闭，所以 $H\in\mathbf Z[z]$ 且 $\gcd(H,L)=1$。下文中“受 $H$ 控制”意指在该群上 $H(g^*)$ 的某个正整数次幂为零。子商和有限次扩张保留这一性质，不要求群有限维。

**局部滤过。** 对光滑 $B$ 概形 $W$，Hochschild 同调层 $\mathscr H\!H_q(W/\mathbf Q)$，$q\ge0$，有对底上态射自然的有限滤过，滤商为
$$
 \Omega^c_{W/B}\otimes_B HH_{q-c}(B/\mathbf Q),
 \qquad 0\le c\le\min(q,6).
 \tag{5}
$$
在仿射坐标环 $A'$ 上，以来自 $HH_{q-j}(B/\mathbf Q)$ 的类与至多 $j\le c$ 个一次微分的 shuffle 积生成第 $c$ 层，允许 $A'$ 系数。这里 $HH_1(A'/\mathbf Q)=\Omega^1_{A'/\mathbf Q}$。若提升一条相对微分时改变了一个来自基底的微分，只影响较低层，所以有从 (5) 到滤商的自然映射。对 $A'=B[x_1,\ldots,x_6]$，由域 $\mathbf Q$ 上的 Hochschild Künneth 公式及多项式环的 Koszul 计算，该映射是同构。这里只在多项式环上使用光滑计算，底环 $B$ 不必光滑。

再用 étale 局部化。若 $S\to S'$ 为 étale 且 $S^e=S\otimes_{\mathbf Q} S$，由平坦换基有
$$
 S'\otimes_S HH_q(S/\mathbf Q)
 \simeq\operatorname{Tor}^{S^e}_q(S,S')
 \simeq\operatorname{Tor}^{(S')^e}_q(S'\otimes_S S',S')
 \simeq HH_q(S'/\mathbf Q).
$$
末步用 étale 对角在仿射纤维积内开闭，互补直和项与对角的 Tor 为零。此映射兼容乘积和微分，且一次微分也按 étale 换基。因而上述滤商的同构适用于所有光滑局部坐标，得到 (5)。

**底环滤过。** 把 $HH_{q-c}(B/\mathbf Q)$ 再按底环极大理想滤过。因平方零，至多两层，每层为复向量空间 $V$，$g$ 在其上作用恒等。$\Omega^c_{W/B}$ 对 $B$ 平坦，故 (5) 的新滤商为中央纤维上的 $\Omega^c_{A/\mathbf C}\otimes_\mathbf C V$。这里允许 $V$ 无限维，准紧分离概形上用有限仿射覆盖计算即可让上同调与直和交换。

**特征值。** 在中央纤维，
$$
 H^p(A,\Omega^c_A)
 =
 \bigwedge^c H^0(A,\Omega^1_A)\otimes
 \bigwedge^p H^1(A,\mathcal O_A).
$$
两个一次空间上 $f^*$ 的特征值均为 $\alpha,\bar\alpha$ 各三次。在左侧的任一特征值 $\alpha^u\bar\alpha^v$ 中，若 $u=6,v=0$ 或 $u=0,v=6$，必有 $c=p=3$。所以当 $c<p$ 时，每个新滤商的 $p$ 次上同调都被 $H(f^*)$ 消去。长正合列给出 $q<p$ 时，$H^p(W,\mathscr H\!H_q)$ 受 $H$ 控制。

局部到整体谱序列为
$$
 E_2^{p,q}=H^p(W,\mathscr H\!H_q)\ \Longrightarrow\ HH_{q-p}(W).
$$
各对角线只有 $0\le p\le6$ 的有限项，故在 $n<0$ 时 $HH_n(W)$ 受 $H$ 控制。这个论证计入了奇异底环贡献的所有 $HH_{q-c}(B/\mathbf Q)$，没有把厚化上的 Hochschild 同调当作普通微分形式。

## 4　把平方零的 $K$ 理论障碍消去

普通循环同调在 $n<-6$ 时为零。确切地，仿射上的普通循环同调无负次，Zariski 上同调维数至多六。由自然的 Connes 正合列
$$
 HH_n(W)\longrightarrow HC_n(W)\longrightarrow HC_{n-2}(W)
$$
自下归纳，得所有 $n<0$ 的 $HC_n(W)$ 也受 $H$ 控制。写相对群为 $\widetilde A\to A$ 的限制映射在谱层面取同伦纤维后的群。由
$$
 HC_{-1}(A)\longrightarrow HC_{-2}(\widetilde A,A)
 \longrightarrow HC_{-2}(\widetilde A)
$$
知中间项受 $H$ 控制。

现在使用一个外部定理。[Cortiñas、Haesemeyer、Weibel，§§5–6，特别是定理 6.1](https://arxiv.org/pdf/math/0703133v2)给出特征零幂零理想的相对 Chern 特征等价
$$
 K(\widetilde A,A)\ \simeq\ HC(\widetilde A,A)[1]\ \simeq\ HN(\widetilde A,A).
$$
这里 $K$ 是满足 Zariski 下降的概形代数 $K$ 理论，$K_0$ 对应完美复形。该比较是谱的自然等价，来自仿射 Goodwillie 比较及 Zariski 下降，§6 明确对概形上的幂零理想陈述。文中 $\pi_n(|C|)=H^{-n}(C)$，故这里
$$
 K_{-1}(\widetilde A,A)\simeq HC_{-2}(\widetilde A,A).
 \tag{6}
$$
特别相对群为有理向量空间。使用绝对底域 $\mathbf Q$ 正是为了适用这一比较。本证明不需要比较 Adams 权重。

取限制映射的正合列
$$
 K_0(\widetilde A)\longrightarrow K_0(A)
 \xrightarrow{\partial} K_{-1}(\widetilde A,A).
$$
边界与上述自态射拉回交换。由 (4) 和目标群的唯一可除性，$\partial\xi$ 被 $L(\tilde f^*)$ 消去。由 (6)，它又被 $H(\tilde f^*)$ 的某个幂消去。两多项式互素，Bézout 恒等式给出 $\partial\xi=0$。因此
$$
 \exists\,\tilde\xi\in K_0(\widetilde A),\qquad
 \tilde\xi|_A=\xi .
 \tag{7}
$$
若只取有理比较，相同论证至少给出 $\xi$ 的某个正整数倍提升。这里 (6) 的特征零相对等价和相对群唯一可除性见上述文献 Definition 5.1 及 Theorem 6.1，因而 (7) 不需另乘整数。

## 5　先取整个族上的对象，再定中央纤维

任一完美复形 Grothendieck 群的元素均可由单个对象表示。把有限个正项作直和，负项先平移 $[1]$ 再作直和即可。取代表 $\tilde P$ 使 $[\tilde P]=\tilde\xi$，令
$$
 P=L\iota^*\tilde P,\qquad\iota:A\hookrightarrow\widetilde A.
$$
于是 $[P]=\xi$，由第 2 节有 (1) 中的非零纯 Weil 类。对每个 $Z$ 由环映射 $R\to\mathbf C[\epsilon]/(\epsilon^2)$，$t_{ij}\mapsto\epsilon Z_{ij}$，导出拉回同一个 $\tilde P$。拉回保持完美性，且由复合拉回的自然同构，这九维空间中每个方向的中央纤维都是同一个 $P$。

由 [Huybrechts–Thomas，Corollary 3.4](https://arxiv.org/pdf/0805.3527v2) 的完美对象一阶提升判据，$\Omega_P$ 在每个方向为零。这里各平方零变形均射影，可嵌入光滑环境，满足该判据的假设。也可一次在 $\widetilde A$ 上读出落在 $\operatorname{Ext}^2_A(P,P)\otimes\mathfrak m$ 的障碍为零，比较九个独立系数即可。写成矩阵，九个矩阵单位 $E_{ij}$ 的像均为零，故完整映射的秩为零。

射影概形有向量丛解消性质，故 $\tilde\xi$ 还可写成两个向量丛的差。取这两个丛之一及另一个的移位直和即可作为 $\tilde P$。至少有一个丛的中央纤维的 $\operatorname{ch}_3$ 有非零 Weil 投影。单个丛的其他次数可以非零，(1) 中的纯性针对上述差所代表的完美对象。

(7) 只在类的层面约束中央纤维。本文**没有**把 (3) 中图结构层的带移位直和指定为 $P$，也没有从一条虚类等式倒推预先给定的对象可变形。若先为每个一维切向分别选择一个 $K_0$ 提升，所选中央纤维的同构类可能随方向改变。九参数同时平方零这一点在这里不可省略。结论止于一阶，不给出高阶对象、一般纤维的代数化或霍奇猜想的证明。
