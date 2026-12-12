# 高轴向分量时用一条边，低轴向分量时用二维面

在[二倍坐标](README.md)内写条带为 $|n_i\cdot x|\le1$。假设 $Nv=0$，$\|N\|_{2\to2}\le1$，其中 $n_i$ 是矩阵 $N$ 的各行。以下暂取

$$
             q=1.064,\qquad t=0.173,\qquad S=q/\sqrt3 .
$$

**先固定** $y=tv$，再取此处任一胜出标记 $e$，记 $\sigma=e\cdot v$。翻转各条带的法向，使 $a_i=n_i\cdot e\ge0$。取 $s$ 待定，考虑 $W=e^\perp\cap v^\perp$ 中的多面体

$$
 P=\{w\in W:\ |e_j\cdot w|\le s\quad(e_j\perp e),\qquad
                 |n_i\cdot w|\le 1-sa_i\quad(\text{所有 }i)\}.       \tag{6}
$$

当 $0<s<1$，它有界，零为相对内点。只要求 $P$ 含有范数 $q$ 的点，且

$$
 q^2+s^2+t^2+2ts\sigma\le R^2,\qquad
 q^2+s^2+(R-t)^2-2(R-t)s\sigma\le4.                               \tag{7}
$$

事实上这时 $y+se\pm w$ 均在两球和条带内，标记 $e$ 在两端同时弱胜。将两端同时向 $y+\epsilon e$ 位似收缩一点，便得到严格同标的任意逼近长度 $2q$ 的点对，因为该中心在充分小的 $\epsilon>0$ 下在区域内部且以 $e$ 严格胜出。因此原尺度直径至少 $q$，平局处理不限。

## 一、当 $s=S$ 满足两球条件

本段只用四个或更少条带。反设 (6) 中所有点范数均小于 $q$。因 $3s^2=q^2$，至多两个盒等式同时成立。条带正等式 $n_i\cdot w=1-sa_i$ 也至多一个，否则 $\|N(w+se)\|^2\ge2>\|w\|^2+s^2$。负等式同理。维数至少四，故每个顶点恰有两个盒等式、一正一负两个条带等式，全都独立，且 $\dim W=4$。

沿用 [R50 二维面论证](../cube_lens/cones.md) 式 (8) 和 [相邻面论证](../cube_lens/incidence.md) 式 (10)–(11)。这里 $h=s=c=S$ 可直接取等，因反设中范数严格小于 $q$，三个盒等式仍不可能。为便于核对，重列四条带使用的步骤。

固定同一顶点的两个带符号盒等式 $C,D$，得二维面 $F$，其边全是条带，正负交替。面上 $w=s(C+D)+z,\ z\perp C,D,e,\ \|z\|<s$。若一条带的两种符号都出现，比较两点得 $1\le sa_i+s\sqrt{1-a_i^2}\le\sqrt2s<1$。故条带指标互异。边数至少四，必须是恰四条带，且全部这样的面共用同一四元集 $K$。

记正边集为 $T$，令

$$
 u_F=\frac{C+D}{\sqrt2},\qquad d_F=\frac{\mathbf1_T-\mathbf1_{K\setminus T}}2,
 \qquad b_F=\frac{\mathbf1_K}2,\qquad
 A_F=\langle Nu_F,d_F\rangle,\quad B_F=\langle Ne,b_F\rangle .
$$

四个顶点上正负等式相减后取平均，得

$$
 2\le s\left(\sqrt2 A_F+B_F+\sqrt{2-A_F^2}\right).                  \tag{8}
$$

最后一项来自 $n_i-n_j$ 在 $u_F^\perp$ 上的投影，见前引式 (10)。因右端随 $A_F\in[-1,1]$ 非降，$B_F\le1$ 且 $s(2+\sqrt{3/2})<2$，有 $A_F>1/\sqrt2$。

固定 $C$，对每个正边集 $T$ 记相应面数为 $r_T$。每个有序对 $i\ne j$ 使 $i\in T,j\notin T$ 的正边集有两种，它们的面数之和是零或二，因固定 $C$ 和这两个条带等式得到空集或一条边。若有面数为一，经单元素交换六种面数全为一，必有正边集互补的两面。这时 $d_F=-d_{F'}$，故 $A_F+A_{F'}\le\|u_F-u_{F'}\|\le\sqrt2$，矛盾。因此所有面数均为偶数。沿任一边，若保持两个盒等式，正边集不变。若只保持一个，则保持一个有序对，由偶性仍不变。顶点边图连通，而中心对称将正边集取补，矛盾。

## 二、当 $s=S$ 不满足两球条件

以下允许任意有限多个条带。选择 $s$ 恰好使更紧的那个球不等式取等号。此时 $\sigma\ne0$，并令

$$
 (u,V)=\begin{cases}
 (t,R^2),&\sigma>0,\\
 (R-t,4),&\sigma<0,
 \end{cases}\quad
 D=V-q^2-u^2,\qquad
 s^2+2us|\sigma|=D .                                                 \tag{9}
$$

两种情形都有 $D>S^2$。另一球在 $s\le S$ 自动满足。所取正根满足

$$
 q/2 < L=\sqrt{V-q^2}-u\le s<S,\qquad
 H^2=s^2(1-\sigma^2)=s^2-\frac{(D-s^2)^2}{4u^2}.
$$

这里 $\|Ne\|\le\sqrt{1-\sigma^2}$，因为 $Nv=0$。下文将用

$$
 \sqrt3s+\sqrt{q^2-3s^2+H^2}<\sqrt2 .                                \tag{10}
$$

先说明为何 (10) 足够。反设 $P$ 内范数均小于 $q$，于是至多有三个盒等式同时活跃。两个不同条带等式亦不可能同时活跃，因为若活跃，则

$$
 \sqrt2\le\|Nw\|+s\|Ne\|<q+H
       \le\sqrt3s+\sqrt{q^2-3s^2+H^2}.
$$

最后一步可由函数 $x\mapsto\sqrt{q^2-x}+\sqrt{x+H^2}$ 在 $0\le x\le q^2-3s^2$ 非降看出，因 $H^2\le s^2$ 且 $5s^2>q^2$。这就和 (10) 矛盾。

因此每个顶点恰有三个盒等式、一个条带等式，四式独立。固定三个盒等式得到一条边。其端点写成 $p\pm z$，记 $d=\|z\|$。三个固定坐标给出

$$
 \|p\|^2\ge3s^2,\qquad
 \|p\|^2+d^2<q^2,\qquad d^2<q^2-3s^2 .
$$

两端使用的条带指标 $i,j$ 不同。若同一条带同号，则该等式在整条边上成立，违背独立性。若同一条带异号，则
$1\le sa_i+d\sqrt{1-a_i^2}\le\sqrt{s^2+d^2}<1$，其中 $s^2+d^2<q^2-2s^2<1$。

令两端条带的符号为 $\varepsilon_i,\varepsilon_j$，写 $m_i=\varepsilon_i n_i,\ m_j=\varepsilon_j n_j$。将两个等式相加。若异号，得到

$$
 \begin{aligned}
 2&=(m_i+m_j)\cdot p+(m_i-m_j)\cdot(z+\varepsilon_i s e)\\
  &\le\sqrt2\,(\|p\|+\sqrt{d^2+H^2}).
 \end{aligned}
$$

这里 $m_i\pm m_j$ 范数至多 $\sqrt2$，它们均垂直于 $v$，且 $z\in W$，故 $z+\varepsilon_i s e$ 的水平投影范数恰为 $\sqrt{d^2+H^2}$。若同号，$se$ 项移到 $p$ 一侧，得到
$2\le\sqrt2(\sqrt{\|p\|^2+H^2}+d)$，上界不大于异号式，因为 $\|p\|\ge d$。再用上面的单调性得

$$
 2<\sqrt2\left(\sqrt{q^2-d^2}+\sqrt{d^2+H^2}\right)
   \le\sqrt2\left(\sqrt3s+\sqrt{q^2-3s^2+H^2}\right)<2 .
$$

所以这条边不可能存在。

最后验证 (10)。因 $\sqrt3s<\sqrt2$，移项平方后等价于

$$
 P_0(s)=2-q^2-2\sqrt6 s+5s^2+\frac{(D-s^2)^2}{4u^2}>0.
$$

在 $[L,S]$ 上，

$$
 P_0'(s)=-2\sqrt6+10s-\frac{s(D-s^2)}{u^2},\qquad
 P_0''(s)=10+\frac{3s^2-D}{u^2}>0.
$$

当 $u=t$，$P_0'(S)<0$ 且 $P_0(S)>0$。当 $u=R-t$，$P_0'(L)>0$ 且 $P_0(L)>0$。两个最小值均大于 $0.00079$。这些严格比较都由[有理区间程序](verify.py)复算。

两种情形合在一起，证明水平收缩矩阵至多四行时的 $1.064$ 下界。第二种情形利用了横向投影与三盒等式的共存，避免在轴向标记几乎平行于 $v$ 时继续要求四个盒坐标都大。
