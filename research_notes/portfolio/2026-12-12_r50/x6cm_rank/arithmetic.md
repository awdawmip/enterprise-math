# 固定列关系时，哪些乘数交产生对数

接[列生成格](lattices.md)的 $Z=VA$，设 $M\le X^{1/100}$，两个大素数上均不降秩。$A$ 的所有列非零，否则某个见证为零。先固定 $A$ 及一个有序乘数元组 $b_1,\ldots,b_r$，令
$$
\Lambda_A=\{V\in\Lambda^s: (VA)_i\in M(db_i)\text{ 对每个 }i\},\quad
J=[\Lambda^s:\Lambda_A],\quad L=\operatorname{lcm}_i b_i .
$$
$\Lambda^s$ 的每一项是一列。对所有 $s$ 列构成的非奇异子矩阵，写 $D_I=|\det A_I|$，$1\le D_I\le M$。

## 一、体积中的行列式节省

将 $V$ 映到 $VA_I$，一个线性可逆的坐标变换。$\Lambda_A$ 的像格行列式为 $d^s J D_I^6$。原格 $\Lambda_A$ 含 $dL\mathbb Z^{6s}$，故像格含 $dL D_I\mathbb Z^{6s}$，由伴随矩阵可见。因
$$
dL D_I\ll X^{0.12}B^r=o\left(\min_i R_{b_i}\right),
$$
对选出的 $s$ 个开球之积作格点上界，可能的 $V$ 数为
$$
\ll \left(\frac{Xu}{d}\right)^s\frac1J
\min_I \frac{\prod_{i\in I} b_i}{D_I^6}.
\tag{1}
$$
取像格各点的 Voronoi 胞腔，每个分量的球半径至多放大有界倍数，故此估计不需要各半径相同。

取 $D_I=M$ 的一个基，权重 $11/12$。另对每个非零列选一个包含它的基，各给权重 $1/(12r)$。允许这些基重复。用加权几何平均放大最小值，得到
$$
\min_I \frac{\prod_{i\in I} b_i}{D_I^6}
\le M^{-11/2}\prod_i b_i^{\alpha_i},\qquad
1/(12r)\le\alpha_i\le1,\qquad \sum_i\alpha_i=s .
\tag{2}
$$

## 二、指数中的有理秩

对各非空子集 $S\subseteq[r]$，记 $\rho(S)$ 为相应列的有理秩。将 $L$ 的每一层素因子 $\ell$ 按集合 $S=\{i:v_\ell(b_i)\ge j\}$ 分给 $c_S$，其中 $1\le j\le v_\ell(L)$。则 $b_i=\prod_{S\ni i}c_S$。令
$$
P=\prod_{S\ne\varnothing} c_S^{\rho(S)},\qquad
\Delta=\prod_{I:\,D_I\ne0}D_I^6 .
$$
有
$$
\frac{P}{(P,\Delta)}\ \big|\ J.
\tag{3}
$$
先仅保留一个基 $I$ 中的要求。映射 $V\mapsto VA_I$ 从 $\Lambda^s$ 到 $\Lambda^s$ 的像指数为 $D_I^6$。再投影到 $\prod_{i\in I}\Lambda/M(db_i)$，目标阶为 $\prod_{i\in I}b_i$，像的余指数整除 $D_I^6$。全部要求的指数 $J$ 是此像阶的倍数。故
$$
v_\ell(J)\ge\max_I\sum_{i\in I}v_\ell(b_i)-v_\ell(\Delta).
$$
将各列依 $v_\ell(b_i)$ 从大到小扫描，能增加有理秩时就取入。每个阈值处已经取入的列数等于阈值以上列集的秩，任何其他基都不能取更多。因此此基达到最大权重，且该最大值恰为 $v_\ell(P)$。逐素数即得式 (3)。

## 三、对乘数求和

由式 (3) 及乘积的最大公因数上界，
$$
\sum_{b_i\le B}\frac{\prod_i b_i^{\alpha_i}}J
\le \sum_{\prod_{S\ni i}c_S\le B}
\prod_i\left(\prod_{S\ni i} c_S\right)^{\alpha_i}
\prod_S\frac{(c_S^{\rho(S)},\Delta)}{c_S^{\rho(S)}}.
\tag{4}
$$
右边放宽成任意满足各大小条件的分解，左边的每个乘数元组都有其唯一指定分解。先固定 $|S|\ge2$ 的全部因子，对单元因子用
$$
\sum_{c\le Y} c^{\alpha_i-1}(c,\Delta)
\le\sum_{a\mid\Delta}a\sum_{n\le Y/a}(an)^{\alpha_i-1}
\ll_r Y^{\alpha_i}\tau(\Delta).
$$
$Y=B/\prod_{S\ni i,\,|S|\ge2}c_S$，故所有分子里的共享因子幂次消去，只余 $B^s\tau(\Delta)^r$。再对剩余各因子独立求上界。

- 若 $\rho(S)=1$，则 $\sum_{c\le B}(c,\Delta)/c\le L_B\tau(\Delta)$。
- 若 $\rho(S)=a\ge2$，则
$$
\sum_{c\ge1}\frac{(c^a,\Delta)}{c^a}
=\prod_\ell \sum_{j\ge0}\ell^{-\max(aj-v_\ell(\Delta),0)}
\ll\tau(\Delta)^2 .
$$
  对 $\ell\nmid\Delta$ 用 $\zeta(2)$。其余每个因子至多 $v_\ell(\Delta)+2\le(v_\ell(\Delta)+1)^2$。

有理平行类的大小为 $m_1,\ldots,m_t$ 时，秩一且含至少两列的子集数恰为
$$
\sum_{\nu=1}^t h(m_\nu)\le h(r-s+1).
$$
确实 $t\ge s$，$\sum m_\nu=r$，$h(1)=0$，且 $h$ 离散凸、递增。因此式 (4) 上界为
$$
\ll_r B^s L_B^{h(r-s+1)} \tau(\Delta)^{C_r}.
\tag{5}
$$
这里 $C_r$ 取 $2^{r+1}$ 即足够。

## 四、对全部关系求和

每个 $Z$ 所给的 $A$ 只须计到左乘幺模矩阵。因 $A\mathbb Z^r=\mathbb Z^s$，$A$ 的行格是 $\mathbb Z^r$ 的饱和子格。可用整数右逆或 Smith 标准形验证。因此其有理行空间决定行格，任选一组行格基便给出一个代表，其他基的变化可吸收进 $V$。由 Cauchy–Binet，行格的余体积为 $(\sum_I D_I^2)^{1/2}\asymp_r M$。

对 $M\le Y$，这样的行格数至多 $O_r(Y^r(1+\log Y)^s)$。由 Minkowski 第二定理，可取 $s$ 个线性独立的整数行向量，长度之积 $\ll_r Y$，其有理包唯一确定饱和格。按各长度作二次幂分箱，每组以整数点数的乘积计至多 $O_r(Y^r)$ 种，分箱数为 $O_r((1+\log Y)^s)$。

因 $\Delta\le M^{6\binom rs}$，通常的约数界给 $\tau(\Delta)^{C_r}\ll_r M^{1/4}$。把式 (1)、(2)、(5) 和同时通过率 $O((pq)^{-s})$ 相乘，再按 $2^j\le M<2^{j+1}$ 求和，得到
$$
\ll_H x^s L_B^{h(r-s+1)}
\sum_{j\ge0}(1+j)^s 2^{j(r-11/2+1/4)}
\ll_H x^s L_B^{h(r-s+1)}.
$$
最后一步用了 $r\le5$。对低高度关系的估计由此完成。加回[降秩与高关系系数的两个界](lattices.md)，即证[式 (4)](README.md)。
