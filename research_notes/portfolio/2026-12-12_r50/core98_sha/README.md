# P11 原始核中无界的二挠直和因子和一致有界的有理秩

母题 55，`OBJ-P000-SIX-AXIS-ARITHMETIC-TROPICAL-INTEGRATION`。`EM-DVR-3EFD0A` 知情作者研究，候选证明和复算，未经独立审查。全文只用经典外部数学，不改变原生六条离散 Cell 空间轴和独立时间，不写正式任务、工具、审查或真值记录。

[前篇](../core98_growth/README.md)证明了非竖直余块的**大小**无界。这里另造一批核，直接证明**第一配对秩**无界。在这批核中，有理秩与余块维数同时有界，Tate–Shafarevich 群却含有任意大的二挠直和因子。证明不要求整个群有限。方法是用二次互反律将一组素数对半分成可逆的交叉矩阵，再用有限组合筛限制额外素因子的影响。

## 1. 主定理

取 \(1\le s<r,\ (r,s)=1,\ r-s\) 奇，始终排除 \((9,8),(11,8)\)。记
\[
  a=r^2-s^2,\qquad b=2rs,\qquad P=a+b,\quad Q=|a-b|,\quad D=P^2-Q^2=4ab,
\]
\[
  E=E_{r,s}:\quad y^2=x(x-P^2)(x-Q^2).
\]
以 \(\operatorname{Sha}\) 记 \(\operatorname{Sha}(E/\mathbf Q)\)，\(W\) 记完整二 Selmer 群，\(V\) 记其中按根 \(0,P^2,Q^2\) 排序的竖直类 \((1,c,c)\) 组成的子空间。令 \(h\) 为第一 Cassels 配对在 \(V\) 上限制的秩。

**定理一。** 固定 \(0<\theta<1\)，令
\[
        m=\left\lfloor\theta\frac{\log X}{\log\log X}\right\rfloor .
\]
对所有充分大的 \(X\)，在 \(X/2<r\le X\) 中至少有 \(X^{2-2\theta-o(1)}\) 个允许核，同时满足
\[
 \begin{aligned}
    \dim W &= 2m+O_\theta(1),&
    h &=2m+O_\theta(1),&  \dim(W/V)&=O_\theta(1),\\
    \operatorname{Sha}&\simeq(\mathbf Z/2)^h\oplus G,&
    \operatorname{rank} E(\mathbf Q)+\dim G[2]&=O_\theta(1).
 \end{aligned}                                                     \tag{1}
\]
所有维数在 \(\mathbf F_2\) 上。这里 \(h\) 是偶数，\(G\) 可以随核变化。所给直和因子在 Cassels–Tate 配对下非退化。该批核对应的椭圆曲线两两在 \(\mathbf Q\) 上不同构。

特别，对任意固定 \(\theta\)，可在**某个固定有理秩**的无穷子族上取得无界二挠直和因子，因为有理秩的选择只有有限种。这没有指定那个秩是零。令 \(\theta\uparrow1\) 还得到
\[
 \liminf_{X\to\infty}
   \frac{\log\log X}{\log X}\max_{X/2<r\le X}\dim\operatorname{Sha}[2]\ \ge 2.
                                                                    \tag{2}
\]
此极限没有要求 (1) 的有理秩界对 \(\theta\) 一致。反向，由[完整群矩阵](../core98_full/odd.md)有 \(\dim W\le2+\omega(PQD)\)。因 \(PQD\ll X^8\)，一个有 \(k\) 个不同素因子的数至少为 \(k!\)，故 (2) 相同表达式的上极限至多 8。这里确定了最大值的数量级，常数仍有差距。

## 2. 任意 \(2m\) 个素数的交叉分割

对奇素数 \(p\)，记 \(\eta_p(u)=\mathbf1_{(\frac up)=-1}\)，只用于 \(p\) 进单位。

**引理二。** 给出 \(2m\) 个互异的 \(3\bmod4\) 素数，可分成两组 \(\mathcal A_0,\mathcal B_0\)，各有 \(m\) 个，使
\[
           X_0=(\eta_p(q))_{p\in\mathcal A_0,\ q\in\mathcal B_0}
\]
可逆。

**证明。** 在全部指标上定义 \(L_{ij}=\eta_{p_i}(p_j)\)，对角规定为零。二次互反律说 \(i\ne j\) 时 \(L_{ij}+L_{ji}=1\)，即每条无向边只有一个方向。所有 \(m\) 元子集 \(S\) 上求和，有
\[
             \sum_{|S|=m}\det L_{S,S^c}= (2m-1)!!=1
                          \quad\text{在 }\mathbf F_2\text{ 中}.    \tag{3}
\]
因为左边的非零展开项是完美匹配连同它的边方向，起点集为 \(S\)。每组无向完美匹配具有唯一的这种方向标记，故得到第一个等号。于是至少有一个可逆分割。

不用枚举所有子集。指定一些顶点只能做起点，另一些只能做终点。删除不合条件的有向边，将剩余边忘掉方向，取其对称零对角邻接矩阵。在模 2 的行列式展开中，把含有长度至少三的循环的项配对，反转这类循环中含最小顶点的一个。只留下完美匹配，故行列式恰为剩余分割的奇偶计数。初始为奇，每次把下一个顶点在两种身份中分配到仍为奇的那一侧，最后必得可逆分割。[split.py](split.py) 逐步验证该构造。用常规消元时只需 \(O(m^4)\) 次二元域运算。

## 3. 从交叉秩到第一配对秩

只考虑 \(a>b>0,\ r\equiv2\bmod4,\ s\) 奇的原始核。于是 \(a\equiv3\bmod8,\ b\equiv4\bmod8\)，\(P,Q\equiv7\bmod8\) 且 \(v_2(D)=4\)。令 \(\mathcal A,\mathcal B\) 为 \(a,b\) 的奇素因子集合，\(d=|\mathcal A|+|\mathcal B|\)。写 \(m_1,m_3\) 为 \(PQ\) 的不同素因子中分别同余于 \(1,3\bmod4\) 的个数。

假设引理二的 \(\mathcal A_0\subset\mathcal A,\ \mathcal B_0\subset\mathcal B\)。先取这 \(2m\) 个素数所张成的正平方类空间，记为 \(U\)。由[完整群局部条件](../core98_full/odd.md)第 1 节，竖直类 \((1,c,c)\)，\(c\in U\)，只需在 \(p\mid PQ,\ p\equiv1\bmod4\) 处检查 \(c\) 为平方。故进入 \(V\) 只需限制到余维至多 \(m_1\) 的子空间。

由[竖直矩形公式 (7)](../core98/README.md)，在这些合格类上用负号记为 1 的 Hilbert 位 \([\, ,\,]_p\)，有
\[
 \langle U_c,U_f\rangle =
   \underbrace{\sum_{p\in\mathcal A}[c,f]_p}_{H_0(c,f)}
       +\sum_{\substack{p\mid PQ\\p\equiv3\bmod4}}
                      v_p(PQ)\eta_p(c)\eta_p(f),\qquad U_c=(1,c,c).
                                                                  \tag{4}
\]
这里 \(P+Q=2a\) 的二进赋值为一，所以 2 处没有项。最后一组四次剩余符号的指数全零，因为 \(f\) 在 \(PQ\) 上是单位。

在整个 \(U\) 上先按右侧定义双线性型。按 \(\mathcal A_0,\mathcal B_0\) 排序，\(H_0\) 的矩阵是
\[
                 \begin{pmatrix} *&X_0\\ X_0^t&0\end{pmatrix}.
\]
因为在 \(\mathcal A\) 的各处，两个 \(\mathcal B_0\) 素数全是单位，一个 \(\mathcal A_0\) 素数与一个 \(\mathcal B_0\) 素数只有在前者所在地方才可能贡献非零。引理二使该矩阵可逆。这里不要求 \(H_0\) 本身交替。第二个和的秩至多 \(m_3\)，限制到余维 \(m_1\) 以内的子空间又至多损失 \(2m_1\) 秩，故
\[
       h\ \ge\ 2m-2m_1-m_3,\qquad
       \dim W\le1+d+m_1,\qquad \dim(W/V)\le m_1.                \tag{5}
\]
后两式来自[完整兼容矩阵](../core98_full/odd.md)第 3 节。特别是即使还没有计算任何非竖直配对，(5) 也给出真正的配对秩下界。[更精确的矩阵消元](matrix.md)还将 \(P,Q\) 都为素数时的 \(h\) 化为一个较小矩形的秩。

## 4. 乘积和剩余因子

取大于 17 的前 \(2m\) 个 \(3\bmod4\) 素数，由引理二分成 \(\mathcal A_0,\mathcal B_0\)，置
\[
                 M=\prod_{p\in\mathcal B_0}p,\qquad
                 N=\prod_{p\in\mathcal A_0}p.
\]
这列素数的第 \(j\) 项为 \(j^{1+o(1)}\)。可直接用[前篇素数权证明](../core98_growth/upper.md)第 1 节，把模 8 主类的字符平均改成模 4 主字符减去非主字符再除 2。后者 \(L(1)\) 按 \(1,3\bmod4\) 两项分组严格正。于是该文式 (4) 的倒数权区间极限常数由 \(1/4\) 换为 \(1/2\)，同一计数得所需素数大小。因 \(M,N\) 均至少为 \(m!\)，不论引理二给出哪个分割，都有 \(M,N=X^{\theta+o(1)}\)。

写 \(r=M i,\ u=r-s=N j\)。在盒中要求
\[
    4X/5< r\le9X/10,\qquad 13X/20<u\le 3X/4.                   \tag{6}
\]
这给 \(X/20<s<X/4,\ s/r<5/16\)，从而 \(a>b>0\)。令
\[
  F=i j(r-u)(2r-u)(2r^2-u^2)(-2r^2+4ru-u^2).
\]
末两个因子恰为 \(P,Q\)，另两项为 \(s,r+s\)。记
\[
  B_\theta=7+\left\lceil\frac{46620}{1-\theta}\right\rceil .
\]
[筛法证明](sieve.md)给出 \(\gg X^2/(MN)(1+\log X)^{-6}\) 个满足 (6)、\(\gcd(r,s)=1,\ r\equiv2\bmod4,\ s\) 奇且 \(\omega(F)\le B_\theta\) 的核。常数选得宽，目的在于完全写出筛余项。因 \(b=2M i s,\ a=N j(r+s)\)，引理二指定的素数都在正确的一侧。又 \(d\ge2m,\ d+m_1+m_3\le2m+\omega(F)\)。代入 (5) 得
\[
             2m-2B_\theta\le h\le \dim W\le 1+2m+B_\theta.
\]

## 5. 为什么得到整个群中的直和因子

从 \(V\) 分出一个维数 \(h\) 的非退化子空间。二 Selmer 群到 \(\operatorname{Sha}[2]\) 的映射将它同构到某个子群 \(H\)。因为有理 Kummer 像在第一配对根基中，且诱导配对等于 Cassels–Tate 配对。对任一 \(x\in\operatorname{Sha}\)，限制 \(y\mapsto\langle x,y\rangle_{\rm CT}\) 到 \(H\)，得到取值于 \((\frac12\mathbf Z)/\mathbf Z\) 的字符。\(H\) 上配对非退化，有限且与其字符群同阶，故存在唯一的 \(x_H\in H\) 给出相同字符。于是 \(x\mapsto x_H\) 是群同态且限制到 \(H\) 为恒等。取其核为 \(G\)，就有
\[
     \operatorname{Sha}=H\oplus G,\qquad H\simeq(\mathbf Z/2)^h .
\]
由二 Kummer 正合列和 \(\dim E(\mathbf Q)[2]=2\)，
\[
       \operatorname{rank}E(\mathbf Q)+\dim G[2]
          =\dim W-2-h\le 3B_\theta-1.
\]
不要求 \(\operatorname{Sha}\) 有限，也没有从 \(\dim G[2]\) 有界推出 \(G\) 的阶有界。

最后，若两核曲线在有理域上同构，则原点保持的模型同构在 \(x\) 坐标上形如正有理平方倍加平移，按大小依次对应三根。最小根均为零，故平移消失。因 \((P,Q)=1\)，两正整数对相同。这里 \(a>b\)，故 \(a,b\) 由和差唯一恢复，\(r,s\) 作为正数也由 \(r^2+s^2=\sqrt{a^2+b^2},\ r^2-s^2=a\) 唯一确定。若同构起初未保持原点，可先在目标上平移到原点。结合筛出的核数，这就证完 (1)。

## 6. 两个可以完全判定的核

[有限复算](examples.md)另选两组小分割参数，使用[矩形判别](matrix.md)直接检查第一配对界。两组均有 \(P,Q\) 为 \(7\bmod8\) 素数，\(a,b\) 的奇素因子数分别为 19、18。完整二 Selmer 群和竖直空间相等，维数为 38。增广方阵的秩为 19，故第一配对秩为 36。两组原始核如下。

| \(r\) | \(s\) |
|---:|---:|
| 271158297700721158832768028894 | 32555071050173612345375147321 |
| 441719999720430231782776160034 | 92149846652085968112057267245 |

各自有理秩为零，且
\[
            \operatorname{Sha}[2^\infty]\simeq(\mathbf Z/2)^{36}.
\]
事实上第 5 节的 \(G\) 此时没有二挠，所以也没有任何二幂阶非零元素。由[原始核严格纤维定理](../../../../research_notes/owner_goal_20261016/p11_uniform_torsion/P11_UNIFORM_TORSION_AND_EMPTY_OR_INFINITE_STRICT_FIBER_PAPER.md)第 4 节，两个严格原始纤维都为空。有限例子没有给出无穷多个秩零核。定理一的证明也不依赖有限探索。

全部成果仅是作者候选。没有操作 `RS-P11-CORE98-EXISTING-MAGMA-MIXED-BIT`，没有对保留核进行配对或点搜索，没有查询 Magma 或求高阶位。这里不主张历史首创、独立审查通过或母题关闭。
