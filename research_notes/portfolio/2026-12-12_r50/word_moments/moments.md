# 一个位置多项式给出平方根维数上界

以下的 $N$ 是词长。对两条不同的等长二元词 $P,Q$，位置从左端零开始。记
$$
 L(X)=\sum_{i=0}^{N-1} c_i X^i,\qquad
 c_i=\mathbf1_{P_i=B}-\mathbf1_{Q_i=B},\qquad
 r=\operatorname{ord}_{X=1}L.
$$
$L$ 非零且系数只取 $0,\pm1$。这项系数约束是以下结论对正词成立的关键条件。

## 1. 所有位置矩都能在齐次正规系数中读出

沿用[正规展开](symbols.md)。称一个算子的阶至少 $k$ 是指第 $k$ 层以前的正规系数都为零。若两个正阶算子的首项分别为 $fD^{-i}$ 与 $gD^{-j}$，按 (3) 相减，交换子至少为 $i+j+1$ 阶，该层系数为
$$
 jg\,f'-if\,g'.
 \tag{1}
$$
撇号表示对 $z$ 求导。只取前两项即可，因为来自各自下一层的无导数乘积相消。

取 $U=U_A$，$V=\partial_A U_A$，$\mathcal D(W)=U W U^{-1}-W$。当把 $B$ 取成 $A$ 时，对词积的 $B$ 参数求导，按该次 $B$ 左边的字母数展开，恰有
$$
 \left.\partial_B(U_P-U_Q)\right|_{B=A}
    =\sum_i c_i U^i V U^{N-1-i}
    = L(1+\mathcal D)(V)\,U^{N-1}.
 \tag{2}
$$
这里右端先作用，左边前缀是 $U^i$。$V$ 的首项是 $(1+Az)^{-2}D^{-1}=x^2 A^{-2}D^{-1}$，$x=A/(1+Az)$。若 $W$ 的首项为 $x^{k+1}A^{-2}D^{-k}$，则 $\mathcal D(W)=[U-1,W]U^{-1}$，由 (1) 和 $x'=-x^2$ 得首项
$$
 \left(-k+(k+1)\right)x^{k+3} A^{-2}D^{-k-2}.
$$
归纳可知 $\mathcal D^i(V)$ 的阶恰为 $2i+1$。把 $L(1+T)$ 的首个非零项代入 (2)，再令 $z=0$，得到

$$
 \left.\partial_B\Delta P_j(A,B)\right|_{B=A}
 =\begin{cases}
 0,&j<2r+1,\\
 A^{2r}\displaystyle\sum_i c_i\binom ir,&j=2r+1 .
 \end{cases}
 \tag{3}
$$

特别地，形式首差层 $k$ 总存在，且 $k\le2r+1$。这里对参数求导只用于推导形式层。[固定字母转移](symbols.md)不要求可以改变实际观测的字母。各位置矩相同并不推出较早的全部正规系数都相同，故只主张这一方向。

## 2. 对 $0,\pm1$ 系数的离散平方和证书

去掉 $L$ 的末端零系数和 $X$ 的公共幂，保留次数 $n$，常数项绝对值为一，零阶 $r$ 不变。定义
$$
 R_m(n)=\prod_{i=0}^{m}\frac{n-i}{n+1+i},\qquad 0\le m\le n.
$$

**引理。** 若 $R_m(n)<1/2$，则 $r\le2m$。

证明用 $0,\ldots,n$ 上的离散正交。对 $0\le i\le n$ 令
$$
 F_i(j)=\binom ji\binom{j-n-1}i,\qquad
 Q_i(j)=\Delta^i F_i(j),\quad \Delta f(j)=f(j+1)-f(j).
$$
$F_i$ 在 $0,\ldots,i-1$ 和 $n+1,\ldots,n+i$ 都为零，故对任一多项式 $f$，
$$
 \sum_{j=0}^n Q_i(j)f(j)
 =(-1)^i\sum_{j=i}^n F_i(j)\nabla^i f(j),\qquad
 \nabla f(j)=f(j)-f(j-1).
$$
于是 $Q_i$ 与低于 $i$ 次的多项式正交。其最高系数为 $(2i)!/(i!)^3$，$Q_i(0)=(-1)^i\binom ni$。取 $f=Q_i$，再用
$(-1)^iF_i(j)=\binom ji\binom{n+i-j}i$ 和 Vandermonde 求和，得
$$
 \|Q_i\|_2^2=\binom{2i}i\binom{n+i+1}{2i+1}.
$$

取 $K(j)=\sum_{i=0}^{m}Q_i(0)Q_i(j)/\|Q_i\|_2^2$。正交给 $\|K\|_2^2=K(0)$，且
$$
 K(0)=\sum_{i=0}^{m}\frac{(2i+1)(n!)^2}{(n-i)!(n+i+1)!}
      =1-R_m(n).
$$
最后一步是相邻乘积之差。故 $Z=K/K(0)$ 满足 $Z(0)=1$ 且
$$
 \sum_{j=1}^n Z(j)^2=\frac{R_m(n)}{1-R_m(n)}<1.
$$
若 $r>2m$，则去除公共幂后的系数对每个次数不超过 $2m$ 的多项式的加权和都为零，因为二项式多项式是一组基。代入 $Z(j)^2$，常数项贡献的绝对值为一，其余项总绝对值严格小于一，矛盾。

## 3. 全长界

设
$$
 m_N=\min\{m:0\le m\le N-1,\ R_m(N-1)<1/2\}.
$$
$R_m(n)$ 对固定 $m$ 随 $n\ge m$ 增大而增大。若 $n<m_N$ 直接用 $r\le n$，否则引理给 $r\le2m_N$。又
$$
 m_N\le\left\lceil\sqrt{(N-1/2)\log 2}\right\rceil-1
$$
因取右端时若 $m<N-1$，用
$\log((1-t)/(1+t))<-2t$，$t=(i+1/2)/(N-1/2)$，逐项求和即得 $\log R_m(N-1)<-(m+1)^2/(N-1/2)$。若乘积已含零因子则直接成立。

由 (3) 和[固定转移式 (8)](symbols.md)，
$$
 \boxed{\ D_{\rm pol}(N)\le4m_N+2,\qquad
 D_{a,b}(N)\le \max(2,10m_N-1)\ }.
$$
$n=0$、组成不同和只有一次字母的边界都由 $r=0$ 或直接用第一条次对角处理。对一般不同的非零有理参数也成立。此处的上界是全矩阵分离，不能用它替换一般非交换公式的命中维数。
