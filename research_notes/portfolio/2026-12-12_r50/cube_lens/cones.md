# 一个仿射最大值分区中的长弦

这是独立的欧氏几何引理。下文长度采用原坐标的两倍，以便原题的直径门槛对应 $2$。设
$$
 R=\sqrt{12/7},\quad \|v\|=1,\qquad
 \mathcal L=B_R(0)\cap B_2(Rv)\subset\mathbf R^6 .
$$
给任意正交标架 $e_1,\ldots,e_6$，取十二个标记 $\gamma\in\{\pm e_1,\ldots,\pm e_6\}$，每个标记有独立常数 $b_\gamma$。在点 $x$ 处按
$$
                        \max_\gamma(\gamma\cdot x+b_\gamma)          \tag{1}
$$
分区，平局任意指派。普通平移旋转立方体面锥的情形是 $b_\gamma=-\gamma\cdot a$，锥顶 $a$ 无位置限制。

## 固定一个胜出的标记

取 $y=\lambda v,\ 0<\lambda<R$，令 $e$ 是 $y$ 处任意一个胜出标记。设
$$
 W=e^\perp\cap v^\perp,\qquad d=\dim W\ge4.
$$
其余五条坐标轴各取一个单位方向 $f_i$。如果 $w\in W$ 满足
$$
 \|w\|=q,\qquad |f_i\cdot w|\le h<s,                                \tag{2}
$$
则
$$
                 x_\pm=y+se\pm w
$$
都以 $e$ **严格**胜出。因在 $y$ 的原有优势不负，此次 $e$ 的增量为 $s$，其对面为 $-s$，其余增量至多 $h$。这一步不要求 $y$ 属于指定标记的内部，也不假定 $a$ 在透镜内。两个点距离恰 $2q$。两球的充分条件为
$$
 q^2+(\lambda+s)^2<R^2,\qquad
 q^2+(R-\lambda+s)^2<4.                                             \tag{3}
$$
这里 $w$ 同时垂直于 $e,v$。实际端点可在任一轴向位置，故只需用三角不等式控制中点。

设还有 $m$ 个居中条带，写为
$$
 |n_i\cdot(x-y)|\le\eta,\quad 1\le i\le m,\qquad
 \sum_i (n_i\cdot z)^2\le\|z\|^2\quad\text{对所有 }z .               \tag{4}
$$
这个假设允许任意收缩线性映射的各行。水平正交条带可取正交单位法向且 $n_i\perp v$，这时 (4) 中的中心项自动消去。逐行反号使 $a_i=n_i\cdot e\ge0$。两端同时满足条带等价于
$$
                   |n_i\cdot w|\le\eta-sa_i .                        \tag{5}
$$

## 不加条带

在 $W$ 上只取五个盒约束 $|f_i\cdot w|\le h$。所得有界多面体有相对内点 $0$。任一顶点至少有 $d$ 个独立等式，否则可沿所有活跃等式共同的零方向双向微动。因此顶点范数至少 $\sqrt d\,h$。若 $h>q/2$，沿连到原点的线段取得 (2)。

## 加条带后的截面

设 $q,h,s,\eta>0$ 满足
$$
 \frac{q}{\sqrt3}<h<s<\eta,\quad
 q^2+s^2<2\eta^2,\qquad
 c=\sqrt{q^2-2h^2}>0,\quad s^2+c^2<\eta^2 .                         \tag{6}
$$
在五个盒约束上再加 (5)，得 $W$ 内的有界多面体 $P$，仍有相对内点 $0$。以下证明，只要
$$
        m\le3\qquad\text{或}\qquad
        \sqrt2\,h+s+c<2\eta,                                        \tag{7}
$$
就存在满足 (2)、(5) 的 $w$。

反设没有。沿原点缩放可知 $P$ 内任意 $w$ 均有 $\|w\|<q$。于是每点至多有两个盒约束取等号，因为 $3h^2>q^2$。称 $n_i\cdot w=\eta-sa_i$ 为正等式，$n_i\cdot w=-(\eta-sa_i)$ 为负等式。正等式至多出现一次，否则 $w+se$ 的两个输出坐标等于 $\eta$，由 (4)
$$
               2\eta^2\le\|w+se\|^2<q^2+s^2,
$$
矛盾。同理负等式至多出现一次。

每个顶点至少有 $d\ge4$ 个独立等式，故只能 $d=4$，且每个顶点恰有两个盒等式、一个正等式和一个负等式。四个等式独立。固定某顶点的两个盒等式得到二维面 $F$。局部沿其余两个等式向内微动可见它确有二维。写
$$
 w=u+z,\qquad u=\pm h f_i\pm h f_j,\quad
 z\perp u,\quad \|u\|=\sqrt2\,h,\quad \|z\|<c                         \tag{8}
$$
用于该面所有点。$u$ 不要求属于 $W$，只用它在两条坐标轴上固定。该面不可能再有第三个盒等式，故其边都来自条带。每个顶点正负等式各一，因而边的正负交替。

同一条带的正负边不可能在这个面上同时出现。否则两点差给出
$$
 2(\eta-sa_i)\le2c\sqrt{1-a_i^2},
$$
因两点的 $z$ 都垂直于 $e$，且 $\|n_i\|\le1$。这与
$s a_i+c\sqrt{1-a_i^2}\le\sqrt{s^2+c^2}<\eta$ 矛盾。一个线性不等式也至多给这个凸多边形一条边。因此有 $2p$ 个互异条带，$p\ge2$。当 $m\le3$ 已经矛盾。

## 沿多边形顶点平均

把每条正边标成 $m_i=n_i$，每条负边标成 $m_i=-n_i$。以下平均均对 $2p$ 个顶点等权，每个顶点用它邻接的正边 $i$、负边 $j$ 表示。两等式相加得
$$
 2\eta=(m_i+m_j)\cdot u+s(m_i-m_j)\cdot e+(m_i+m_j)\cdot z .
$$
条带互异且 (4) 的转置也是收缩，故 $\|m_i+m_j\|^2\le2$。每条边出现两次，因而
$$
 \left\|\mathbf E(m_i+m_j)\right\|,
 \ \left\|\mathbf E(m_i-m_j)\right\|\le\sqrt{2/p}\le1 .
$$
确实，这两个平均分别是 $2p$ 个不同有符号行的线性组合，每个系数绝对值恰 $1/p$。令 $\hat u=u/\|u\|$，$A=\mathbf E(m_i+m_j)\cdot\hat u\in[-1,1]$。由 (8) 和 Cauchy 不等式，
$$
 \begin{aligned}
 \mathbf E\big[(m_i+m_j)\cdot z\big]
 &\le c\sqrt{\mathbf E\|m_i+m_j\|^2-
                  \mathbf E\big[((m_i+m_j)\cdot\hat u)^2\big]}\\
 &\le c\sqrt{2-A^2}.
 \end{aligned}
$$
因此
$$
 2\eta\le\sqrt2\,h A+s+c\sqrt{2-A^2}\le\sqrt2\,h+s+c .
$$
第二个不等式用右端作为 $A$ 的函数在 $[-1,1]$ 上非降，因为 $\sqrt2\,h\ge c$。这与 (7) 的第二种情形矛盾。至此证明任意多条带下的引理。每个应用中只需验证 (3)、(6)、(7)，没有假定任何方向为一般位置。
