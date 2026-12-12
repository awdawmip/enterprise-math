# P11 有理秩的统一指数尾

母题 55，`OBJ-P000-SIX-AXIS-ARITHMETIC-TROPICAL-INTEGRATION`。2026-12-13（北京时间），`EM-DVR-3EFD0A` 可移植知情作者推导，待独立复核。沿用[联合正态稿](../core98_normal/README.md)的全部文献与历史归属，本文只做外部经典算术。没有查询点搜索工具、处理两个保留输入、执行审查或修改正式任务。

## 1　结果

从全部 $1\le s<r\le X$、$(r,s)=1$、$r-s$ 奇的有序对中删去 $(9,8),(11,8)$，等概率抽样。取 $X\ge2$，令
$$
 a=r^2-s^2,\quad b=2rs,\quad P=a+b,\quad Q=|a-b|,\quad D=4ab,
 \qquad E:\ y^2=x(x-P^2)(x-Q^2).
$$
记 $W$ 为完整二 Selmer 群，$V$ 为其中按三根 $0,P^2,Q^2$ 的顺序写成 $(1,c,c)$ 的竖直空间。令 $n,v$ 为二者的维数，$t,h$ 为第一 Cassels 配对在这两个空间上的秩，$R$ 为有理秩，$s_2=\dim\operatorname{Sha}(E/\mathbf Q)[2]$。所有维数和配对秩在 $\mathbf F_2$ 上。

**定理。** 有绝对常数 $\lambda>0$ 使
$$
       \sup_{X\ge2}\ \mathbf E_X \exp\big(\lambda(n-h)\big)<\infty.       \tag{1}
$$
特别有理秩所有固定阶矩一致有界。没有据此指定平均有理秩的极限值。

事实上，沿用[非退化直和分解](../core98_sha/README.md)得
$$
 \operatorname{Sha}(E/\mathbf Q)\simeq(\mathbf Z/2)^h\oplus G,\qquad
        n-h=2+R+\dim G[2].
$$
所以 (1) 同时控制其余二挠部分，未要求整个群有限。因 $h\le v\le n,\ h\le t\le s_2\le n$，五个量之间的任意差也有统一指数尾。

令 $L=\log\log X$，$Z_*=\#\{p\mid ab:p\ \text{奇}\}-\#\{p\mid PQ:p\equiv1\bmod8\}$。下证对 $N_i\in\{n,v,h,t,s_2\}$，$|N_i-Z_*|$ 也满足 (1)。于是
$$
 \mathbf E N_i=3L+O(1),\qquad
 \operatorname{Cov}(N_i,N_j)=5L+O(\sqrt L).                          \tag{2}
$$
这将[前篇](../core98_normal/README.md)的平均有理秩上界 $O(\log L)$ 推至 $O(1)$，并收小其均值与协方差的余项。前篇联合分布函数的误差阶在这里保留。

## 2　方法与依赖

[前篇的确定性结论](../core98_normal/arithmetic.md)适用于任意奇素数窗口。记
$$
 \mathcal A=\{p\mid a\},\quad\mathcal B=\{p\mid b\},\quad
 \mathcal C=\{p\mid PQ:p\equiv1\bmod8\},\quad
 \mathcal F=\{p\mid PQ:p\equiv7\bmod8\}
$$
均只取窗口内素数，基数分别为 $A,B,C,F$。四类不交，记 $\mathcal D=\mathcal A\sqcup\mathcal B,\ Z=A+B-C$。用 $\eta_p(q)$ 表示 Legendre 符号的负号位，依次取
$$
 U=(\eta_p(q))_{\mathcal A\times\mathcal B},\quad
 J=(\eta_p(q))_{\mathcal C\times\mathcal D},\quad
 Y=(\eta_p(q))_{\mathcal F\times\mathcal D}.
$$
$e$ 在 $\mathcal A$ 上为 $\eta_p(-1)$，在 $\mathcal B$ 上为零。定义
$$
 K=\ker J,\quad H=\begin{pmatrix}0&U\\U^t&0\end{pmatrix}+ee^t+Y^tY,\quad
 \alpha=C-\operatorname{rank}J,\quad
 \beta=\dim\operatorname{rad}(H|_{K\times K}).
$$
$T$ 是 $PQD$ 的窗口外不同奇素因子数加上窗口内 $\mathcal F$ 中满足 $p^2\mid PQ$ 的素数个数。引用前篇式 (5)，
$$
 Z+\alpha-\beta-3T\le h\le n\le Z+2+2\alpha+3T,\qquad |Z-Z_*|\le T.    \tag{3}
$$
这里用的是完整二 Selmer 上的第一配对以及其竖直限制的确切算术公式。

困难在于窗口两端。若丢弃 $\log\log p$ 在两端各长 $O(\log L)$ 的区间，通常已经丢掉无界多个方向。为此取固定常数 $\varepsilon=10^{-4}$，对充分大的整数 $u_0\le u\le L$ 取
$$
 z=X^{1/u},\qquad y=\exp\big(\exp(\varepsilon L)\big),\qquad
                   \mathcal I=(17,z]\cap\{\text{素数}\}.
$$
称窗口内 $p\le y$ 为小素数，其余为大素数。下文 $c,C_0$ 等正的绝对常数可逐处不同。

1. [可变截点的筛](sieve.md)在全变差 $O(e^{-cu})$ 内把各个窗口素数的标记换成独立标记。证明对每一个小乘积图样用分段容斥，再将全部余项求和。另证除去同阶概率有 $T=O(u)$。
2. [交叉项与秩](rank.md)保留所有小素数的实际取值、涉及它们的全部矩阵位，仅对两端都是大素数的矩阵位用二元 Fourier 比较。关键是小素数列支撑的非零向量，以指数高的概率不可能在 $K$ 中。只需大 $\mathcal C$ 行的单边字符和上界。取模 8 的第一剩余类，投影的四个系数全正，因而无需任何靠近 1 的零点排除。对小 $\mathcal C$ 行的关系另用大 $\mathcal A,\mathcal B$ 列排除。
3. 随机部分只需大素数的交叉矩阵。保留的低位可以确定性地参与对称形式。得到
$$
 \Pr\{\alpha\ne0\ \text{或}\ \beta>w\}
     \ll e^{-cu}+e^{-cL}+2^{-w}\qquad (w\ge0).                       \tag{4}
$$
该式已经回到真实样本。这里没有独立化整个 Selmer 矩阵，也没有把已知两个精确素数之间的符号当成随机量。

## 3　闭合尾界与矩估计

对每个整数 $u_0\le u\le L$ 在 (4) 取 $w=u$，再用[式 (5)](sieve.md)。除去 $O(e^{-cu})$ 概率，有 $\alpha=0,\ \beta\le u,\ T\le40u$。由 (3)，对五个量同时有
$$
     0\le n-h\le2+\beta+6T\le243u,\qquad
             |N_i-Z_*|\le2+\beta+4T\le163u .
$$
对任意整数 $u\ge L$，用[筛页式 (9)](sieve.md)和逐核界
$$
 |Z_*|\le\omega(PQD),\qquad n\le2+\omega(PQD).
$$
后者来自[完整矩阵](../core98_normal/arithmetic.md)的 $v\le2+d_*$ 及 $n-v\le m_*$，其中 $d_*,m_*$ 为完整的两组基数。于是以 $M=\max(n-h,\max_i|N_i-Z_*|)$ 计，对充分大的 $X$ 和所有整数 $u\ge u_0$，有
$$
                \Pr_X(M>5000u)\ll e^{-cu}.
$$
对有界范围的 $X\ge2$ 可扩大隐常数，因为只有有限个样本集合。分段求和，取 $0<5000\lambda<c$ 即得 $\sup_X\mathbf E e^{\lambda M}<\infty$。

最后将 $Z_*$ 截至奇素数 $p\le X^{1/8}$，得 $Z_\circ$。用[前篇式 (9)–(11)](../core98_normal/labels.md)逐个比较一阶和二阶原点矩。每一对不同素数有 $d\le X^{1/4}$，这样的对至多 $X^{1/4}$，每对标记数有绝对上界。故两个原点矩与独立模型之差均为 $O(X^{-1+6/8}\log X)$，方差之差为 $o(1)$。在独立模型中均值和方差分别为 $3L+O(1)$ 与 $5L+O(1)$。余下素因子逐核至多 72 个。因此各 $N_i-Z_\circ$ 的二阶矩均有界。两次使用协方差的 Cauchy 不等式得 (2)。对任意固定正整数 $j$，还得到
$$
             \mathbf E_X R^j\le \mathbf E_X M^j\ll j!\lambda^{-j}
$$
且隐常数与 $j$ 无关。

上面只依赖样本的原始性与同一参数截断。全部尾常数均为存在性估计，未给出可用于小样本的数值上界。没有将此抽样换成按曲线同构类或通常高度的抽样。

## 4　有限复算与出处

依赖的算术结论、筛的计数和双字符估计见[前篇及其原始引用](../core98_normal/examples.md)，前篇版本 `78ec6921da141e6e1c4d59662f29bdf6fe95e77d`。[程序](check.py)记录其中四份论证的 SHA-256。Python 3.11 以上标准库即可，在本目录运行。

```sh
python3 -BI -S check.py | cmp - checks.json
```

[结果](checks.json)检查 1000 个分段容斥计数图样、五个奇平方自由模数对应的四种字符扭曲。矩阵部分的 $a'=b'=C=2$。在小列、小行数分别为 $(1,1)$ 和 $(2,0)$ 时，枚举 $2^{10}+2^{12}$ 个 $J$，混合条件和两侧满秩后分别余 72 及 216 个。逐个加入四种对称偏移和全部十六种交叉块，检查每个核向量的命中计数及根基阶，共 18432 次。两组内各固定 $J$ 和偏移后，对交叉块平均的最大根基阶分别为 $11/4$ 和 $29/8$。有限测试检查局部恒等式、线性代数和符号约定。解析证明覆盖任意规模，不从有限数值推出尾界。
