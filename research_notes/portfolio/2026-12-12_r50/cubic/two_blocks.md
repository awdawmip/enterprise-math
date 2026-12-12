# 两个正幂长度的任意系数块

沿用 [本轮记号和输入](README.md)。这里的 $p,q$ 可为合数，均取主生成元，平方自由且互素，分别在范数长 $P,Q$ 的固定比例区间。$1$ 也允许作一个模数。记

$$
 \psi_{pq}(b)=\chi_b(pq^2)=\chi_p(b)\overline{\chi_q(b)}.
$$

此等式在不互素时两边同为零。令 $Y$ 趋于无穷，$0<c\le1/2$ 固定，取

$$
 t=c/10^6,\qquad
 (\log_Y P,\log_Y Q)
 \ \text{到}\ \{(1,0),(1/3,1/3)\}
 \ \text{的最大坐标距离}\le t .
$$

取两列任意复系数 $\alpha,\nu$，各在固定比例区间，范数长度 $U,V$，$UV\asymp Y$，$\min(U,V)\gg Y^c$，且分别受固定次的除数函数和 $\log Y$ 控制。则

$$
 \sum_{p,q}\left|
 \sum_b \mu^2(b)(\alpha * \nu)(b)\psi_{pq}(b)
 \right|^2 \ll Y^{7/3-5t}.
 \tag{1}
$$

常数可依赖 $c$、区间比例和系数界。两列可随 $Y$ 改变，不依赖行 $(p,q)$。任意共同的完全积性扭转（绝对值至多一，含互素排除、任意高度的范数扭转和附加的固定三次符号）都可放进两列。下文也证明去掉 $\mu^2(b)$ 的版本。

## 来源与所用界

方法来自冻结稿 [dual.tex 的不同长度矩和近正交](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dual.tex#L373-L480)。本轮提前从素元分解中抽出双块情形，给出固定邻域与节省，并处理平方自由限制产生的全范围公因子尾部。没有使用素元分布。

对范数长 $Z$ 的多项式，使用 [普通大筛与内变量扩张](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L156-L257)。前者对 $\psi_{pq}$ 行的平方和界为 $(Z+(PQ)^2)\sum_n |a_n|^2$ 的常数倍。后者对固定 $q$、平方自由 $p$ 行和除数有界系数给出

$$
 \ll_\epsilon Y^\epsilon Z\{P+Z+(PZ)^{2/3}\}.
$$

内变量均不必平方自由。固定重数的卷积仍受固定次除数函数和对数幂控制。下列指数不等式先固定重数，令 $Y\to\infty$，再令可选的 $\epsilon$ 趋零。也允许系数界多一个一致的 $Y^{o(1)}$。

另用 [非对角 Gram 引理](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dual.tex#L149-L166)。任取固定光滑非负范数权 $W$，支撑在正半轴紧区间。对所有平方自由 $p'$ 取子集也有

$$
 \sum_{p'\ne p}\left|
 \sum_n W(Nn/Z)\chi_p(n)\overline{\chi_{p'}(n)}
 \right|^2
 \ll_\epsilon (PZ)^\epsilon Z\{P+(P^3/Z)^{2/3}\}.
 \tag{2}
$$

## 去掉平方自由限制后的定量界

用更一般的参数 $0<\sigma\le1/2$ 代替长度下界指数 $c$，邻域取 $\lambda=\sigma/1000$。证明去掉 $\mu^2(b)$ 后平方和 $\ll Y^{7/3-\lambda}$。反设有趋于无穷的违例序列。过子列令较短块、较长块的长度指数分别趋于 $a,b$，其中 $\sigma\le a\le1/2$、$b=1-a$。两块的和在每行相乘。丢弃任一块绝对值低于 $Y^{-10}$ 的行，按二进区间同时分层。平凡界和行数界保证丢弃量可忽略，分层损失仅为对数幂。再过子列使选出的行数为 $Y^{r+o(1)}$，两块绝对值为 $Y^{v_1+o(1)},Y^{v_2+o(1)}$。记 $v=v_1+v_2$。

### 第一邻域

分层前先固定一个贡献最大的 $q$，最多损失 $\lambda$ 个指数点。故 $r+2v\ge 7/3-2\lambda$。令 $p_0=\lim\log_Y P$，有 $|p_0-1|\le\lambda$。对任何固定非负整数 $k_1,k_2$，若 $z=k_1a+k_2b\in[1/2,2]$，内变量扩张给出

$$
 r+2(k_1v_1+k_2v_2)
 \le z+\max\{p_0,z,2(p_0+z)/3\}
 \le 2/3+5z/3+\lambda .
$$

令 $d_1=v_1-5a/6,\ d_2=v_2-5b/6$。取 $(0,1),(2,1),(1,2)$，分别与违例下界相减，依次得 $-2d_1,2d_1,2d_2\le 3\lambda$。于是 $r\ge2/3-8\lambda$。

取最接近 $5/(3a)$ 的整数 $m$。则 $m\le 2/\sigma$，$z=ma\in[17/12,23/12]$。把短块取 $m$ 次幂，固定 $q$ 的符号并入系数，在 $Z=Y^{z+o(1)}$ 的支撑上取 $W\ge1$。系数除以 $\sqrt W$ 后的平方和 $\le Y^{z+o(1)}$。以 $\sqrt W\chi_p$ 为行，Gram 矩阵的绝对行和控制算子范数的平方。对角元为 $O(Z)$，非对角行和用 Cauchy 和 (2)。在选出的行上除去行数和系数平方和的尺度后得

$$
 \frac{2z}{3}-3m\lambda\ \le\ 2mv_1-z\
 \le\max\left\{z-r,\frac{z+\max(p_0,2p_0-2z/3)-r}{2}\right\}.
$$

在 $p_0=1,r=2/3$ 时，右侧两项距 $2z/3$ 分别为 $(2-z)/3$ 及 $\min\{(3z-4)/6,(z-1)/6\}$，均至少 $1/36$。允许的 $p_0,r$ 使右侧最多增加 $8\lambda$，且 $(3m+8)\lambda\le1/100$，矛盾。

### 第二邻域

这里保留所有 $q$。有 $r+2v\ge7/3-\lambda$、$r\le2/3+2\lambda$。把完整乘积平方后用普通大筛，长度指数为 $2$，导子平方指数 $\le 4/3+4\lambda<2$，故 $r+4v\le4$。于是

$$
 v\ge5/6-3\lambda/2,\qquad r\ge2/3-2\lambda.
$$

取 $a_i\in\{a,b\}$ 使对应的 $v_i\ge a_i v$。再乘一次该块，此时 $z=1+a_i\in[1+\sigma,2-\sigma]$，所选行上的值指数至少 $zv$。普通大筛给出

$$
 r\le\max\{4/3+4\lambda,z\}-2z/3+3z\lambda
   \le2/3-\sigma/3+10\lambda,
$$

仍然矛盾。

## 恢复平方自由限制

先分别把两块限制为平方自由，改记系数为 $\alpha,\nu$。两块互素条件按共同因子 $d$ 反演，内和恰为

$$
 \sum_d\mu(d)\psi_{pq}(d)^2
 \left(\sum_x\alpha(dx)\psi_{pq}(x)\right)
 \left(\sum_y\nu(dy)\psi_{pq}(y)\right).
 \tag{3}
$$

写 $\xi=c/10^5=10t$。当 $Nd\le Y^\xi$，改用 $Y'=Y/(Nd)^2$。两块相对 $Y'$ 的指数下界可取 $\sigma=c/2$，两类导子中心各坐标绝对值至多一，偏移至多

$$
 (t+2\xi)/(1-2\xi)<\sigma/1000.
$$

$\tau(d)^{O(1)}$ 至多 $Y^{o(1)}$。逐个 $d$ 使用无平方自由限制的界，再在行的 $\ell^2$ 范数中用三角不等式，平方和至多 $Y^{7/3-\sigma/1000+2\xi+o(1)}$。

余下按 $Nd\asymp D\gg Y^\xi$ 分层。非空项 $D\ll\min(U,V)$，置 $Z=Y/D^2$，有界长度可放大到一。对每个 $d$ 的乘积多项式单独估计。$O(D)$ 个 $d$ 通过三角不等式在平方和中至多付 $O(D^2)$。

* 第一邻域先固定 $q$，用内变量扩张。该层平方和至多
$$
 \ll_\epsilon Y^\epsilon D^2 Q Z(P+Z+(PZ)^{2/3})
 \ll_\epsilon Y^\epsilon
 (Y^{2+2t}+Y^{7/3+5t/3}D^{-4/3}).
$$
* 第二邻域对多项式的平方用普通大筛，再用行数 $O(PQ)$ 和 Cauchy 降到二次矩。该层平方和至多
$$
 \ll_\epsilon Y^\epsilon D^2(PQ)^{1/2}Z(Z+PQ)
 \ll_\epsilon Y^\epsilon
 (Y^{7/3+t}D^{-2}+Y^{2+3t}).
$$

两式都留出超过 $5t$ 的节省。固定充分小的 $\epsilon$，吸收所有分层损失即得 (1)。

## 加入精确比较条件

若内和按原变量 $u,v$ 另外乘固定个数的条件 $1_{f(u)\le g(v)}$ 或严格不等式，也有同样结论。将各比较两侧的有限实值共同排序，等值同秩，秩为 $1,\ldots,h$。取 $D=2h+1$，在 $\mathbb Z/D$ 上对区间 $[0,h-1]$ 的指标作有限 Fourier 展开，代入右秩减左秩。负差不会绕回此区间。严格不等式删去频率展开前区间的零点。每项都分成两侧的单位相位，系数绝对值由等比级数给出 $\ll(1+\min(j,D-j))^{-1}$，故总变差 $O(\log(2h))$。支撑大小为多项式量级，对数损失由上述余量吸收。这个处理也适用于等号和空区间，不需要平滑边界。
