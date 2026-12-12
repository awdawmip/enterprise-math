# 让除子的部分轨道和决定范数方程的矩阵格

下文给[几何分裂](geometry.md)中的一次类除法。直接利用已知除子，避开一般范数输入中的有限处分类。即使推出的分母很大、某些闭点不在常数域中，也不用在那里开根。运行时只在分支点开常数域中的根。

## 1. 先把常数定准

$k$ 为显式有限域，含奇素数 $q$ 阶单位根 $\zeta$ 及乘法群整个 $q$ 主部的生成元 $\omega$。设 $q\ne\operatorname{char}k$，$q\mid N$，$F\in k[X]$ 首一、无重、完全分裂且次数 $N$。曲线 $C:Y^q=F(X)$ 取光滑射影模型。记

$$
 L=k(C),\quad K_0=k(X),\quad
 \sigma(X,Y)=(X,\zeta Y)\ \text{（作用于点）},\quad
 \rho=\sigma^{-1},\quad \rho(Y)=\zeta Y\ \text{（作用于函数）}.
$$

点和函数按逆拉回配对。$\lambda=1-\sigma$，给定有理零次除子 $D$，已知一个分支点 $P=(x,0)$，承诺有 $k$ 上有理零次除子 $D'$ 使 $\lambda[D']=[D]$。这里“有理”指整个除子在 $k$ 上定义，允许高次闭点。算法要找一个这样的类代表。

用[算术第 2 节](arithmetic.md)取 $j\in K_0^*$ 使 $\operatorname{div}(j)=X_*D$ 在底曲线上成立。设 $w=v_x(j)$，取

$$
 G=cj,\qquad c=\left(\left.(j/F^w)\right|_{X=x}\right)^{-1}.
$$

确有 $a_0\in L^*$ 满足 $\operatorname{Norm}_{L/K_0}a_0=G$。先取 $\operatorname{div}u=D-\lambda D'$，函数的有理性见[几何第 2 节](geometry.md)。轨道求和给 $\operatorname{Norm}u=c_0j$，其中 $c_0\in k^*$。$v_P(u)=w$，又因 $q$ 奇有 $\operatorname{Norm}Y=F$。在全分歧点取单位 $u/Y^w$ 的剩余给 $c_0/c=(u/Y^w)(P)^q$，缩放 $u$ 即可。这里只证存在，后续算法不接收 $D',u,a_0$。

## 2. 建立只在分支点需要修正的格

在循环代数

$$
 E=\bigoplus_{b=0}^{q-1}LV^b,\quad Va=\rho(a)V,\quad V^q=G,\qquad
 D_b=\sum_{t=0}^{b-1}\rho^tD,\quad D_0=0
$$

中工作。$D_q=X^*X_*D=\operatorname{div}_C G$。令 $L$ 以乘法作用在自己上，$V$ 作用为 $a_0\rho$，即得抽象同构 $E\simeq M_q(K_0)$。确实 $\rho^b$ 在 $L$ 上线性无关，把关系施于 $1,Y,\ldots,Y^{q-1}$ 就给可逆 Fourier 矩阵。两侧维数相同。该同构供证明使用。

在底曲线每个点 $v$ 上令 $R_v$ 是完备离散赋值环，$O_v$ 是其在上方的整闭包（可能是积）。先定义格

$$
 S_v=\bigoplus_{b<q}
 \{c\in L\otimes_{K_0}\operatorname{Frac}R_v:
       v_Q(c)\ge-v_Q(D_b)\ \text{对所有 }Q\mid v\}\, V^b .
 \tag{1}
$$

$D_{b+b'}=D_b+\rho^bD_{b'}$，越过 $q$ 时多出的部分恰由 $V^q=G$ 抵消，所以这是含幺代数。下面把它放进具体的矩阵整环 $A_v$，同时给出所需精度。

**非分支点，含所有无穷远情形。** 任选局部元 $u$ 使 $v_Q(u)=v_Q(D)$，例如分别取均匀化元的对应幂。令 $U=u^{-1}V$。则 $U^q=G/\operatorname{Norm}u\in R_v^*$，且 $S_v$ 正好是 $Y^aU^b$ 的 $R_v$ 张成，$0\le a,b<q$。无穷远处应将 $Y$ 换成 $\widetilde Y=X^{-N/q}Y$。这是因为 $O_v$ 有该幂基，$U^b$ 的系数是 $\prod_{t<b}\rho^t(u^{-1})$。这两种生成元的 $q$ 次幂均为单位。

取 $A_v=S_v$。它已经是极大整环。对任一基元 $M$，矩阵迹给元素 $a$ 沿 $M$ 的坐标为 $q^{-1}\operatorname{tr}(aM^{-1})$，因为非恒等基元可共轭为自身乘非平凡 $q$ 次单位根。任何包含 $S_v$ 的整环中 $aM^{-1}$ 都有整迹，验证时可用左正则作用的迹等于矩阵迹的 $q$ 倍。故所有坐标已整。这一步只用存在性，完全不用计算 $u$，也无需知道 $v$ 上方各闭点。

**分支点。** 记 $v=(X-x_i)$，$P_i=(x_i,0)$，$w_i=v_{P_i}(D)=v_{x_i}(G)$，$U=Y^{-w_i}V$。于是

$$
 U^q=G/F^{w_i},\qquad S_v=\bigoplus_{b<q}O_vU^b,\qquad
 O_v=R_v[Y]/(Y^q-F).
$$

右边单位 $G/F^{w_i}$ 的剩余是 $q$ 次幂，因为 $a_0/Y^{w_i}$ 是单位。按[算术第 1 节](arithmetic.md)选一个剩余根 $\bar r_i$，用简单根提升保证存在 $r_i\in R_v^*$ 使 $r_i^q=G/F^{w_i}$。令 $V$ 在局部域上作用为 $Y^{w_i}r_i\rho$，$A_v$ 取 $\operatorname{End}_{R_v}(O_v)$ 的原像。与第 2 节开头相同，这是矩阵模型。矩阵整环极大，包含关系满足

$$
 S_v\ \subseteq\ A_v\ \subseteq\ F^{-1}S_v.
 \tag{2}
$$

第一处由 $U=r_i\rho$ 保格。第二处再用基 $M=Y^aU^b$ 的迹坐标，$F M^{-1}$ 保格，因为 $Y^q=F$。在矩阵中与所有矩阵单位配对也立即给出矩阵整环的极大性。

## 3. 所有矩阵条件只需曲线上的小线性空间

记底曲线无穷远的逆像为 $I=\sum_j\infty_j$，且 $R=q\sum_iP_i$ 为 $F$ 在仿射部分的零除子。取整数 $-N\le s\le0$。令 $\Gamma_s$ 为在一切有限处属于 $A_v$、无穷远处属于 $z^{-s}A_\infty$ 的有理元素，$z=1/X$。按 (1)(2)，先取

$$
 \theta=\sum_{b=0}^{q-1}c_b V^b,\qquad
 c_b\in L(D_b+R+sI).
 \tag{3}
$$

这里 $L(H)=\{f:\operatorname{div}f+H\ge0\}\cup\{0\}$。所以 (3) 已经精确处理全部非分支点。$R$ 的理想就是 $FO$。由 $D_b$ 的大小至多 $b\|D\|$，所有空间都能按[算术第 3 节](arithmetic.md)求出。$\deg(D_b+R+sI)=q(N+s)$，故若再往左取 $s<-N$，必无非零解。

仅剩的约束为 **$F\theta$ 在每个 $O_v/FO_v$ 上的作用为零**。逐个作用于 $Y^l$，等价于

$$
 \sum_{b<q}
 F c_b Y^{bw_i}
 \zeta^{bl+w_i b(b-1)/2}\bar r_i^{\,b}Y^l
      =0\pmod {Y^q}
 \qquad (0\le l<q).
 \tag{4}
$$

确实，$(Y^{w_i}r_i\rho)^b$ 中每一次 $\rho$ 经过 $Y^{w_i}$ 产生因子 $\zeta^{w_i}$。由 (3)，各 $F c_bY^{bw_i}$ 在 $P_i$ 均整。系数在 $R_v$ 中可直接模 $F$，于是只需要 $\bar r_i$。式 (4) 等价于 $\theta(O_v)\subseteq O_v$，没有丢失高阶消去。逐个基向量代入并取 $Y^0,\ldots,Y^{q-1}$ 的坐标即得线性方程。全部 $P_i$ 以 $k[T]/F$ 的元素表示，$w_i$ 如有不同可按数值经 gcd 分组，见[算术第 1 节](arithmetic.md)。将等式展开成该代数上的基坐标后仍是 $k$ 线性方程。

还要在无穷远计算

$$
 \operatorname{ev}_s(\theta)=(z^s\theta)\bmod z\in M_q(k).
 \tag{5}
$$

按 $\infty_j$ 的顺序用局部直积坐标，$\rho$ 把列向量 $(f_j)$ 变为 $(f_{j+1})$。令 $d_j=v_{\infty_j}D$，取 $u_j=z^{d_j}$，再把 $u_0$ 乘以单位 $Gz^{-\sum d_j}$。于是 $\prod u_j=G$。让 $V$ 作用为 $\operatorname{diag}(u_j)\rho$，这是局部矩阵模型，$S_\infty$ 的各整系数给任意整对角线乘循环移位，恰为所有整矩阵。式 (5) 的 $(j,j+b)$ 元为

$$
 \left.z^s c_b|_{\infty_j}\prod_{a<b}u_{j+a}\right|_{z=0}
$$

（下标模 $q$）。由 (3) 无负次项。已知各 $u_j$ 的首项即可算出该常数项。

## 4. 最小扭转使得纤维上的秩就是一般点的秩

以下用多项式格的初等消元证明所需结构，算法不必找出这些格的基。固定抽象分裂 $E=M_q(K_0)$。每个 $A_v$ 都是某个格 $M_v$ 的自同态环，取 $A_vR_v^q$ 即为满格，极大性给出等号。除有限多点外可取标准格，因为固定有理基的换基矩阵及其逆仅有有限多极点。

记 $M\subset K_0^q$ 为满足所有有限处格条件的有理向量。可取首一 $H\in k[X]$ 使
$Hk[X]^q\subseteq M\subseteq H^{-1}k[X]^q$，只需在各例外点乘上足够高的局部参数幂。在两界之间局部条件只涉及有限阶同余，故中国剩余定理保证 $M$ 在每个有限处的完备化恰是 $M_v$。$k[X]$ 为主理想整环，所以 $M$ 有自由基。一个有理矩阵属于所有有限处 $A_v$ 等价于它保 $M$，故在这种基下它是任意多项式矩阵。

对任意基 $b_1,\ldots,b_q$ 令 $d_i$ 为最小整数使 $z^{d_i}b_i\in M_\infty$。可使归一化向量 $z^{d_i}b_i$ 模 $z$ 后线性无关。若有非零关系 $\sum c_i\overline{z^{d_i}b_i}=0$，$c_i\in k$，在 $c_i\ne0$ 的项中取 $d_i$ 最大者，替换
$$
 b_i\ \longleftarrow\
 b_i+\sum_{j\ne i,\ c_j\ne0}(c_j/c_i)X^{d_i-d_j}b_j .
$$
这保持多项式格的基，且严格降低 $d_i$。次数和有下界，因为用 $M_\infty$ 的固定基计算时
$\sum d_i\ge-v_z(\det(b_1,\ldots,b_q))$，右端不变。消元因而终止，归一化向量成为无穷远格的基。

在 $-N,\ldots,0$ 内找 $\Gamma_s\ne0$ 的最小 $s=s_*$。存在性由 $\Gamma_0$ 含恒等元和 (3) 的次数界保证，实际可二分。以刚才的基表示 $\theta$ 为多项式矩阵 $(a_{ij})$，则 $z^s\theta$ 在无穷远归一化基中的矩阵元为 $z^{s+d_j-d_i}a_{ij}$。整性恰给

$$
 \deg a_{ij}\le s+d_j-d_i,\qquad s_*=\min_i d_i-\max_i d_i.
$$

在此层，所有非零位置都来自最小次数行和最大次数列形成的**完整矩形**，且每格是一个任意常数。所有次数相同时矩形为整方阵。故 (5) 在 $\Gamma_{s_*}$ 上单射，并且每个元素的像与一般点的秩相同。局部矩阵模型的其它识别只差共轭，因为任一矩阵代数同构将矩阵单位系送到另一矩阵单位系。具体地，两种 $A_\infty$ 识别模 $z$ 都给 $A_\infty/z A_\infty\simeq M_q(k)$，相差一个 $k$ 代数自同构。因此实际求得的像形如 $U\otimes W$，其中 $U$ 为列空间、$W$ 为行空间，二者都无需预先知道。

取像的任意非零矩阵，从中各取一条非零列 $v$ 和一条非零行 $w$。则 $vw\in U\otimes W$，秩为一。线性求回对应的 $\theta$ 即得 $E$ 中一般点的秩一元素。即使 $s_*<0$ 导致秩一元素平方为零，本法仍适用。

## 5. 一次函数相除完成取解

$E\theta$ 作为 $K_0$ 空间维数为 $q$，且 $L\theta$ 也为 $q$ 维，因为 $L$ 的每个非零元可逆。两者相同，故 $V\theta=h\theta$ 对某个 $h\in L^*$ 成立。比较各次 $V$ 给

$$
 h c_b=\rho(c_{b-1})\quad(1\le b<q),\qquad
 h c_0=G\rho(c_{q-1}).
$$

一个 $c_b=0$ 就会全为零，所以直接返回 $h=\rho(c_0)/c_1$。迭代 $q$ 次得 $\operatorname{Norm}_{L/K_0}h=G$。此处只需一次小次数函数的除法。

最后令 $B=D-\operatorname{div}h$。其轨道和为零。取

$$
 S_l'=\sum_{a=0}^{l-1}\sigma^a B,\qquad
 V'=\max_{0\le l<q} S_l'
$$

为逐点最大除子。因 $\sigma S'_l=S'_{l+1}-B$ 且 $S'_q=S'_0=0$，有 $(1-\sigma)V'=B$。返回 $V'-(\deg V')P$ 的约化代表。$P$ 固定，故新类在 $\lambda$ 下恰映到 $[D]$。注意这里用的是点自同构 $\sigma$，与 (1) 中构造有向移位的 $\rho$ 互逆。

## 6. 代价和依赖

若输入 $D$ 已约化，$\|D\|\le2g$，则 (3) 每个除子绝对次数至多 $2qg+2qN$。每个函数的系数和公共分母可取次数 $O(qg+qN)$，见[算术第 3 节](arithmetic.md)。式 (4) 总行数至多 $Nq^2$，(5) 有 $q^2$ 个坐标。二分至多 $O(\log(2+N))$ 次。函数相除降到秩 $q$、多项式次数 $O(qg+qN+N)$ 的线性系，故 $h$ 的公共分母和分子次数为 $O(q^2(g+N))$。由极点界 $\|\operatorname{div}h\|=O(q^3(g+N))$，求最大时各部分和绝对次数的总和至多 $q^2\|B\|$。下一次类除法前重新约化，消除了跨层递增。

这个子程序利用 $X_*D$ 和 $F$ 完全分裂的承诺。它没有给出对任意 $G$ 从零构造 $D$ 的过程，也不判定任意范数方程的可解性。外部稿 [03 的一般输入和局部模型](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/03-norms.tex)覆盖更广。这里利用特定输入改写，构造局部整环时无需在一般剩余扩域开根，也无需计算提升根的高阶系数或提升纤维幂等元。函数和除子的有限精度局部展开仍计入代价。
