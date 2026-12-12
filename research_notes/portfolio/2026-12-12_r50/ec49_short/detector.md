# 本原特征族的检测多项式

令 $T$ 充分大，$1\le Q\le T^{1/400}$，$\mathcal X(Q)$ 表示导子至多 $Q$ 的所有本原 Dirichlet 特征，包含导子 1 的平凡特征。记 $\mathcal L=\log T$。以下将它的固定正幂写为 $\mathcal L^C$，不同处 $C$ 可增大，均为绝对常数。记
$$
 N_*(\sigma;Q,T)=\sum_{\chi\in\mathcal X(Q)}
 \#\{\rho=\beta+i\gamma:L(\rho,\chi)=0,\ \beta\ge\sigma,\ |\gamma|\le T\}.
$$
计非平凡零点重数。本页给[密度证明](density.md)所需的检测形式。所有特征的检测系数在去掉 $\chi$ 后相同，包括提升整数次幂之后的系数。这是接近实部 1 时合并不同特征的前提。

## 1. 基本界

由[标准的本原函数方程与 Hadamard 乘积](sources.md)，对导子 $q$ 的本原特征，在任意实高 $v$ 有
$$
 \sum_{\rho}\frac{1}{4+(v-\gamma)^2}
 \ll \log(q(2+|v|)). \tag{1}
$$
具体地，在 $s=2+iv$ 和 $1-\bar s$ 处作完成函数对数导数之差，取实部，利用同一特征内部的 $\rho\mapsto1-\bar\rho$，得到的每项为 $2(2-\beta)/((2-\beta)^2+(v-\gamma)^2)$。右端由 $L'/L(2+iv,\chi)=O(1)$ 及 Stirling 公式控制。导子 1 时完成函数另含 $s(s-1)$，在这两个点的对数导数均有界。因此每单位长度内零点数至多为右端的常数倍。在 $|v|\ge2$、$-1/2\le\Re s\le2$、$\Im s=v$ 时，比较 $s$ 与 $2+iv$ 处的对数导数，距 $v$ 超过 1 的零点用 (1) 控制，故
$$
 \frac{L'}L(s,\chi)=\sum_{|\gamma-v|\le1}\frac1{s-\rho}
                       +O(\log(q(2+|v|))) . \tag{2}
$$

先记两个多项式估计。对 $D(t)=\sum_{n\le N}b_n n^{it}$，任意长 $O(T)$ 的区间 $I$ 上
$$
 \int_I |D(t)|^2dt\ll(T+N\log(2N))\sum|b_n|^2 .
$$
展开平方，非对角积分至多为 $2N/|n-m|$，对系数用 $2|b_nb_m|\le|b_n|^2+|b_m|^2$。在 $I$ 中任取 1 分离点求和时，右端再乘 $\log(2N)$ 即可。因为可用每点附近长 1 的平均与 $2\int |DD'|$ 控制点值，而导数只多一个对数。另对固定正整数 $k$，写 $d_k$ 为有序 $k$ 因子分解数，则
$$
 d_k(n)^2\le d_{k^2}(n),\qquad
 \sum_{n\le N}d_{k^2}(n)\le N(1+\log N)^{k^2-1}.
$$
逐素数看，两组指数分配可作某个非负整数矩阵的行列和，逐次填入剩余行列量的较小者即得。矩阵可恢复两组分配，故给出第一式。第二式固定前 $k^2-1$ 个因子后计数即可。

## 2. 一个有余量的四次矩

对所有 $\chi\in\mathcal X(Q)$，写 $V=qT$。有
$$
 \int_{-2T}^{2T}|L(1/2+it,\chi)|^4dt\ll V^{1.01}\mathcal L^C . \tag{3}
$$
为明确导子一致性，给出证明。取 $s=1/2+it$，考虑
$$
 I(s)=\frac1{2\pi i}\int_{(2)}
 L(s+w,\chi)^2 V^w e^{w^2}\frac{dw}w .
$$
在右边界展开为 $\sum_{n\ge1}d_2(n)\chi(n)n^{-s}W(n/V)$。由积分核定义 $W$，将积分线分别移到 $-1$ 及任意固定的大正数，得 $W(u)=O_A(\min(1,u^{-A}))$。取 $N=V^{1.01}$，截去 $n>N$ 只付 $O(V^{-2})$，例如取 $A=500$。由第 1 节的均方估计及 $\sum_{n\le N}d_2(n)^2/n\ll(\log(2N))^4$，$I(s)$ 的平方积分已满足所需界。

将 $I(s)$ 的积分线左移到 $\Re w=-500$。穿过 $w=0$ 得 $L(s,\chi)^2$。导子 1 时另有 $w=1-s$ 的二阶极点，其留数为 $O(V^{1/2}\mathcal L^C(1+|t|)^2 e^{-t^2})$，平方可积且代价足够。移线可由固定竖条上的多项式增长和高斯衰减保证。写函数方程为 $L(z,\chi)=X_\chi(z)L(1-z,\bar\chi)$。因导子因子及两项伽马比，在 $\Re w=-a$、$0<a\le500$ 上，
$$
 |X_\chi(s+w)|\ll (q(2+|t+\Im w|))^a .
$$
该因子在这里与原点之间没有极点，因分子伽马函数的实部参数为正。于是可把左边界的 $L(1-s-w,\bar\chi)^2$ 展开。其 $n>N$ 部分积分绝对值
$$
 \ll V^{500} \sum_{n>N}d_2(n)n^{-500-1/2}\ll V^{-2}.
$$

对 $n\le N$ 这有限部分，把积分线移回 $\Re w=-1/\log V$。此时 $|V^w X_\chi(s+w)^2 e^{w^2}/w|$ 由 $O((\log V)(2+|\Im w|)^2 e^{-(\Im w)^2})$ 一致控制。固定 $\Im w$，多项式是
$$
 \sum_{n\le N}d_2(n)\bar\chi(n)n^{-1/2-1/\log V+i(t+\Im w)} .
$$
由第 1 节的均方估计和积分三角不等式，平方积分仍为 $O(V^{1.01}\mathcal L^C)$。合并得 (3)。

## 3. 两种检测结果

以下 $\sigma\in[11/20,1]$。记 $U=T^{1/100},\ Y=T^{14/25}$，定义
$$
 M(s,\chi)=\sum_{d\le U}\mu(d)\chi(d)d^{-s},\qquad
 a_n=\sum_{d\mid n,\ d\le U}\mu(d).
$$
$a_1=1$，$1<n\le U$ 时 $a_n=0$，$|a_n|\le d_2(n)$。对 $N$ 为 2 的幂，设
$$
 D_N(s,\chi)=\sum_{N\le n<2N,\ n>1}
                   a_n e^{-n/Y}\chi(n)n^{-s}.
$$

对每个所计零点，至少发生以下一种情形，导子 1 且 $|\gamma|\le(\log T)^2$ 的 $O(\mathcal L^C)$ 个零点另计。

- 存在 $U/2\le N\le Y(\log T)^2$，满足 $|D_N(\rho,\chi)|\ge 1/(20\log T)$。
- 有
$$
 1\ll Y^{1/2-\sigma}
 \int_{|v|\le(\log T)^2}
 |L(1/2+i(\gamma+v),\chi) M(1/2+i(\gamma+v),\chi)|\,dv . \tag{4}
$$

事实上对 $\sum_{n\ge1}a_n e^{-n/Y}\chi(n)n^{-\rho}$ 用 Mellin 反演后，积分核为
$L(\rho+w,\chi)M(\rho+w,\chi)\Gamma(w)Y^w$。从 $\Re w=2$ 移到 $1/2-\beta$ 时，$w=0$ 处的伽马极点由 $L(\rho,\chi)=0$ 抵消，导子 1 时 $w=1-\rho$ 的留数因 $|\gamma|>(\log T)^2$ 而小于任意负幂。新线上 $-1/2\le1/2-\beta\le-1/20$，伽马因子有界且指数衰减，可截至所列范围。另一方面 $n=1$ 项趋于 1，$n>Y(\log T)^2$ 的尾部小于任意负幂，其余至多 $3\log T$ 个二进层，故若首种情形不成立，就得到 (4)。

由 $|M(1/2+it,\chi)|\ll U^{1/2}$ 和 Hölder，将 (4) 四次方后对每个特征的零点求和。固定 $t$ 时相关区间重叠次数由 (1) 至多 $O(\mathcal L^C)$。用 (3) 并对特征计数，第二种情形的总个数至多
$$
 \ll Q^2(QT)^{1.01}U^2 Y^{2-4\sigma}\mathcal L^C
 \ll T^{2.17-2.24\sigma}.
$$
这是由 $Q\le T^{1/400}$ 得到，且 $2.17-2.24\sigma\le (30/13)(1-\sigma)-0.07$。另计的低处 $\zeta$ 零点保留 $O(\mathcal L^C)$ 即可。

## 4. 消除不同实部，保留共同系数

若首种情形成立，展开
$$
 n^{-\beta}=N^{-\beta}
 \sum_{j\ge0}\frac{(-\beta)^j}{j!}\,(\log(n/N))^j.
$$
截到 $j\le\lceil\log T\rceil$，因 $0\le\log(n/N)\le\log2<1$，余项在整个和中小于任意固定负幂。又 $\sum \beta^j/j!\le e$，故存在这样的 $j$ 使
$$
 \left|\sum_{N\le n<2N,\ n>1}
     a_n e^{-n/Y}(\log(n/N))^j \chi(n)n^{-i\gamma}\right|
     \gg N^\sigma/\log T .
$$
这一步没有使频率移动。下一步取最小正整数 $k$ 使 $N^k\ge T^{10/13}$。显然 $k$ 绝对有界，因 $N\ge T^{1/100}/2$。若 $N\le T^{5/13}$，有 $N^k\le T^{15/13}$。否则可取 $k=2$，因 $Y(\log T)^2<T^{15/26}$ 最终成立。令 $X=N^k$。提升至 $k$ 次方给出
$$
 \left|\sum_{X\le m<2^kX} b_m\chi(m)m^{-i\gamma}\right|
 \gg X^\sigma\mathcal L^{-C},\qquad
 T^{10/13}\le X\le T^{15/13},\qquad |b_m|\le d_{2k}(m). \tag{5}
$$
这里 $b_m$ 是去掉特征后的 $k$ 重 Dirichlet 卷积，独立于 $\chi,\rho$。非单位上也有 $\chi(n_1)\cdots\chi(n_k)=\chi(n_1\cdots n_k)$，因此没有额外的互素排除。可能的 $N,j,k$ 组合只有 $O(\mathcal L^C)$ 个。每组内，对每个特征从虚部中贪心选 1 分离子集，由 (1) 只损 $O(\mathcal L^C)$ 的重数因子。不同特征之间不要求虚部分离。
