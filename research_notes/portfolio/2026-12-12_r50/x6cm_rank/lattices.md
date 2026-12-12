# 用列生成格估计大素数降秩和高关系系数

沿用[正文记号](README.md)。写 $\Gamma=Z\mathbb Z^r\subseteq\Lambda$，它的秩为 $s$。取 $\Gamma$ 的整数基矩阵 $V$，写
$$
Z=VA,\qquad A\in\mathbb Z^{s\times r},\qquad A\mathbb Z^r=\mathbb Z^s,\qquad
M=\max_{|I|=s}|\det A_I|.
$$
$A_I$ 取第 $I$ 组列。$M$ 与所取基无关，换基只在左边乘幺模矩阵。列生成条件也保证 $Z,V$ 模任一素数有相同的秩。任取一组 $s$ 列，其平行多面体体积为 $|\det A_I|\det\Gamma$，行列式指相应线性包内的余体积。因此
$$
M\det\Gamma\le R^s.
\tag{1}
$$

## 一、基向量分箱

令 $\lambda_i$ 是 $\Gamma$ 在自身线性包内的逐次极小值，取二次幂 $S_i\le\lambda_i<2S_i$。则
$$
1\le S_1\le\cdots\le S_s\le R,\qquad
\det\Gamma\asymp_s \prod_i S_i.
$$
后一式为 Minkowski 第二定理。可取一组基 $v_i$ 满足 $\|v_i\|\ll_s S_i$。具体地，逐个选达到极小值的独立向量，得到递增的实线性包。每一级用该包与 $\Gamma$ 的交格。它除以上一级交格是秩一自由群，生成元在新正交方向的分量至多 $\lambda_i$。将其余分量按旧基舍入，长度至多增加旧基长度和的一半，归纳即得。

选定这些基后，一个长度至多 $R$ 的列有 $O_s(R^s/\prod_i S_i)$ 种选择。由上述基所给的基本平行多面体直径 $O_s(R)$，直接比较体积即可。另一方面 $\Lambda=M(d)$ 行列式为 $d$，且 $\Lambda\subseteq\mathbb Z^6$。其中长度 $O(S_i)$ 的点数至多
$$
\ll S_i^6/d+S_i^5 .
\tag{2}
$$
若这些短点张成六维，格的覆盖半径为 $O(S_i)$，由体积界得第一项。否则在至多五维的包内以最小间距 1 装球得第二项。

固定各 $S_i$，对基的每一列用式 (2)，再对 $Z$ 的 $r$ 列用前述计数。即使完全放弃所有 $M(db_j)$ 中超出 $M(d)$ 的要求，矩阵数仍至多
$$
\ll \left(\frac{R^6}{d}\right)^s
\prod_{i=1}^s
\left(\frac{S_i}R\right)^{6-r}\left(1+\frac d{S_i}\right).
\tag{3}
$$
因 $r\le5$，乘积中每项至多 $S_i/R+d/R$，而
$$
d/R\le X^{0.11-1/6+o(1)} .
$$

## 二、模大素数降秩

$Z$ 的一个非零 $s$ 阶子式绝对值至多 $R^s$，它可被 $p^{s-s_p}q^{s-s_q}$ 整除。后一点可由整数 Smith 标准形或模素数行变换提升得出。因 $s\le5$，
$$
R^s\le X^{5/6+o(1)}<X^{0.89}\le \min(p,q)^2 .
$$
故至多在一个素数上降秩，且只能下降一。

设在 $\ell=p$ 或 $q$ 上降秩。令 $j$ 是基 $v_i$ 中第一次模 $\ell$ 线性相关的位置。给定前 $j-1$ 列，$v_j$ 必在格
$$
K=\{z\in\mathbb Z^6:z\bmod\ell\in
\operatorname{span}_{\mathbb F_\ell}(\bar v_1,\ldots,\bar v_{j-1})\}
$$
中，且有理线性独立于前面的列。取固定足够大的 $C$，考虑 $K$ 内半径 $C S_j$ 的点。若有可取的 $v_j$，这些点的实线性包维数 $h\ge j$，因为还包含前 $j-1$ 列。该包与 $K$ 的交格行列式至少为 $\ell^{h-j+1}$。确实，任何基的所有 $h$ 阶子式都被 $\ell^{h-j+1}$ 整除，其中至少一个非零。交格的覆盖半径为 $O(S_j)$，遂得
$$
\#\{v_j\}\ll S_j^h/\ell^{h-j+1}\ll S_j^j/\ell .
$$
最后一步用 $R<\ell$。这一步对 $\Lambda$ 的额外要求作放宽。

用此界替换式 (2) 的第 $j$ 项，式 (3) 乘积中相应因子变为
$$
\frac{d S_j^{j-r}}{\ell R^{6-r}}\le\frac{d}{\ell R}.
$$
同时通过率至多 $O(\ell/(pq)^s)$。降秩多付的 $\ell$ 恰被消去，并保留 $d/R$ 的节省。计入 $B^r$ 种乘数元组以及 $O((1+\log R)^s)$ 种分箱，所有降秩项的总条件期望
$$
\ll x^s B^r (1+\log R)^s d/R = O_H(x^s X^{-1/25}).
$$
这里 $R^6/(dpq)\asymp x$，$B\le k^H$。实际筛去的法线已由[正文式 (3)](README.md)控制。

## 三、排除高关系系数

对不降秩的项，同时通过率 $\ll(pq)^{-s}$。若 $M>X^{1/100}$，由式 (1) 及第一节行列式估计，
$$
\prod_i(S_i/R)\ll X^{-1/100}.
$$
至少一项 $S_i/R\ll X^{-1/(100s)}$。式 (3) 中对应因子也有相同量级的上界，其他因子为 $O(1)$。仍计入全部乘数和分箱，总条件期望为 $O_H(x^s X^{-1/1000})$。这样仅需在 $M\le X^{1/100}$ 且不降秩时计算[完整小素数要求](arithmetic.md)。
