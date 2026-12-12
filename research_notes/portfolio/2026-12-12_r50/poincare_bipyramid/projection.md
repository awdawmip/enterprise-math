# 双锥上的有符号匹配及 Euler 保持

## 一、约定与主要公式

旧双锥有两个四面体 $Uabc,Dabc$，定向分别取正、负。新双锥有三个四面体，块 $i$ 为 $UDjk$，其中 $(i,j,k)$ 循环取 $(a,b,c),(b,c,a),(c,a,b)$，各取正向。下文公式只要同时交换 $j,k$ 后不变，就对其任意顺序适用。新块 $i$ 的三种四边形数依次为
$$
x_i\text{ 避开 }UD|jk,\qquad
y_{ij}\text{ 避开 }Uj|Dk,\qquad
y_{ik}\text{ 避开 }Uk|Dj.
$$
旧块 $Vabc$ 的 $Q_i^V$ 避开 $Vi|jk$，$V=U,D$。记新侧块 $i$ 位于顶点 $v$ 的三角数为 $T_{iv}$。所有公式可在交换含幺环上按整系数计算，仅讨论标准有符号匹配。非负及片型互斥性不随此投影自动保持。

沿用[前案的定向行符号](../../../portable_direct/20261118_fair_queue_6b0fba/ninth/pachner.md)，新中心棱 $UD$ 的 Q 匹配方程为
$$
y_{ab}+y_{bc}+y_{ca}=y_{ac}+y_{cb}+y_{ba}.
\tag{1}
$$
取 $a$ 为锚。式 (1) 恰好保证存在唯一的 $r_i,H_i$ 使得
$$
r_a=0,\qquad y_{ij}=H_k-r_i.
\tag{2}
$$
具体取 $r_i=y_{ai}-y_{ia}$（$i\ne a$）。式 (1) 使 $r_i+y_{ij}=r_j+y_{ji}$，两边共同定义 $H_k$。令
$$
S_i=x_i+r_i,\qquad \gamma=\sum_i r_i-H_a.
$$
定义压回 $C$ 为外侧恒等加上下列两个局部块。
$$
\boxed{\quad Q_i^U=S_i-\gamma,\qquad Q_i^D=S_i+H_i-H_a.\quad}
\tag{3}
$$
第一式中的共同位移 $-\gamma$ 不改变 Q 边行，却是保持标准 Euler 读数所需的一项。下面分别证明匹配、Euler 和修根结论。

## 二、边匹配与核的自由量

在四面体次序 $pqst$ 中，边乘子取相对边和 $X=\lambda_{pq}+\lambda_{st}$、$Y=\lambda_{ps}+\lambda_{qt}$、$Z=\lambda_{pt}+\lambda_{qs}$，行组合在三列为 $(Y-Z,Z-X,X-Y)$ 乘定向号。记旧、新边矩阵为 $B_2,B_3$。对已满足式 (1) 的新列向量 $q$，
$$
(B_3 q)_{\mathrm{旧边}}=B_2 C q.
\tag{4}
$$
只须检验九条边的局部项，外部项原样保留。对 $Ua$、$Da$、$ab$ 分别为
$$
\begin{aligned}
x_c-x_b+y_{bc}-y_{cb}&=Q_c^U-Q_b^U,\\
x_b-x_c+y_{ca}-y_{ba}&=Q_b^D-Q_c^D,\\
y_{cb}-y_{ca}&=Q_b^U-Q_a^U+Q_a^D-Q_b^D .
\end{aligned}
$$
其余由腰上循环换标得到。以上只用 $Q^U,Q^D$ 在各旧块内的差，即使锚保持为 $a$ 也成立。

给定任意六项 $Q$，令 $\Delta_i=Q_i^U-Q_i^D$。逆参数化可以任取 $r_b,r_c$，置
$$
H_i=2\Delta_a+\sum_j r_j-\Delta_i,\qquad
x_i=Q_i^U-r_i-\Delta_a,\qquad y_{ij}=H_k-r_i .
\tag{5}
$$
此时 $H_a=\Delta_a+\sum r_j$，故 $\gamma=-\Delta_a$，代入式 (3) 得原六项。反向从任意中心匹配的输入读出 $Q,r_b,r_c$ 后，式 (5) 恰好复原原输入。因此完整核有整系数分裂
$$
\ker B_3\simeq\ker B_2\oplus R^2.
$$
行码由前案已知多一个中心棱行。本节额外确定了与标准 Euler 兼容的对偶列映射。

## 三、标准三角与面弧

对新侧已匹配的标准坐标，取 $u=T_{aU}$、$d=T_{aD}$。面 $UDk$ 切下 $U$ 的等式是 $T_{iU}+y_{ij}=T_{jU}+y_{ji}$。切下 $D$ 的等式把 $y_{ij},y_{ji}$ 换成 $y_{ik},y_{jk}$。切下 $k$ 的等式为 $T_{ik}+x_i=T_{jk}+x_j$，共同值记作 $Z_k$。式 (2) 因而给出
$$
T_{iU}=u+r_i,\qquad
T_{iD}=d+r_i+H_i-H_a,\qquad
T_{ij}=Z_j-x_i .
\tag{6}
$$
反过来，这些式子确保内面弧完整匹配。

在旧侧取两尖的三角数 $t_U=u+\gamma,\ t_D=d$，取两侧腰角数
$$
t_{U,j}=Z_j+H_j+\gamma-S_i-S_k,\qquad
t_{D,j}=Z_j+H_a-S_i-S_k .
\tag{7}
$$
面 $Ujk$ 切下 $U$ 的新旧弧数均为 $u+S_i$，切下 $j$ 的均为 $Z_j+H_j-S_i$。面 $Djk$ 切下 $D$ 的新旧弧数均为 $d+S_i+H_i-H_a$，切下 $j$ 的均为 $Z_j+H_k-S_i$。以 $k$ 替代 $j$ 同理。旧侧的公共腰面上切下 $j$ 的弧数
$$
t_{U,j}+Q_j^U=t_{D,j}+Q_j^D=Z_j+H_j+S_j-S_i-S_k .
$$
所以旧侧是标准匹配，六个外面的弧数逐项保持，与相同外部可直接拼合。

## 四、为何要用 $\gamma$

设 $P=u+d+H_b+H_c$。内棱 $UD$ 的交点数为 $T_{iU}+T_{iD}+y_{ij}+y_{ik}=P$。新块 $i$ 盘数为 $P+Z_j+Z_k-x_i$。新内面 $UDk$ 的弧数为 $P+Z_k$。故三块的盘数减内面弧数加内棱交点数为
$$
P+\sum_i Z_i-\sum_i x_i .
$$
旧侧腰面弧数为 $W=\sum Z_i+\sum H_i-\sum S_i$。旧两块每块除对应尖处的三角外，每张盘恰有一条弧在腰面上。故旧侧的盘数减内面弧数为
$$
t_U+t_D+W=u+\gamma+d+\sum Z_i+\sum H_i-\sum S_i
=P+\sum_i Z_i-\sum_i x_i.
$$
六个外面的弧数不变，九条外棱的交点数也不变，所以整个闭剖分上的 Euler 值保持。若把式 (3)、式 (7) 与 $t_U$ 中的 $\gamma$ 全部去掉，相当于给旧 $U$ 块的四个三角各减 $\gamma$、三个四边形各加 $\gamma$。这个局部向量对外面弧和边交点的贡献全为零，却使 Euler 值改变 $-\gamma$。这项差异在[闭合球面见证](README.md)中会把正确的模三判定翻转。
