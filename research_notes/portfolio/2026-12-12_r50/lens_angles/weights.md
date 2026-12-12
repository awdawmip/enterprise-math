# 任意标架的统一下界

沿用[区域和尺度](README.md)。先写 $n$ 维通用步骤。定义
$$
 a=R-\sqrt{4-\rho^2},\qquad b=\sqrt{R^2-\rho^2},\qquad
 c=(a+b)/2,\quad U=(b-a)/2,\quad A=\sqrt{\rho^2+U^2}.
$$
在 $[a,b]$ 上，$C_\rho$ 的每个水平截面恰为半径 $\rho$ 的球。基点为 $y=cv$。以下使用的参数均有 $U>0.60,\ \rho\ge1$。

## 1　用一组参考偏置比较所有实际偏置

在标架第 $j$ 轴的两个标记上取同一数 $q_j$，$0\le q_j<0.1$。在
$$
              \gamma\cdot y+b_\gamma-q_{j(\gamma)}
$$
最大处选标记 $f$，记 $i=j(f)$，$\sigma=f\cdot v,\ x=|\sigma|$。相对轴 $j$ 上任一标记，$f$ 在 $y$ 的**实际**分数差至少为 $q_i-q_j$。因此若 $z\perp f$ 且 $|z_j|\le d_j$ 对 $j\ne i$ 成立，对一端或两端
$$
                         y_\pm=y+\lambda_\pm(f\pm z)
$$
只需检验
$$
              q_i-q_j+\lambda_\pm(1-d_j)\ge0\qquad(j\ne i).          \tag{1}
$$
对面标记 $-f$ 自动被超过。在 $y+0.1f$，$f$ 一定严格胜出，且该点在区域内。由凸性，可将两端略向此点收缩后取极限。因此下界只需弱胜出，与平局选择无关。

## 2　把待证不等式化成单变量

设 $\|z\|^2=\tau>1,\ g=\sqrt{1+\tau},\ v\cdot z=s\ge0$。取
$$
 K=gU/A,\qquad x+s\le K,\qquad
 \lambda_\pm=\frac{\rho}{\sqrt{g^2-(\sigma\pm s)^2}} .
$$
两端水平范数为 $\rho$，轴向高度与 $c$ 之差至多 $U$，且 $\rho/g\le\lambda_\pm\le A/g$。故 (1) 可用下列盒子保证
$$
 d_j=1+g
 \begin{cases}
 (q_i-q_j)/A,&q_i\ge q_j,\\
 (q_i-q_j)/\rho,&q_i<q_j .
 \end{cases}                                                         \tag{2}
$$
也可取更小的盒子。记两条射线段长度 $X_\pm=g\lambda_\pm$。其单位方向内积为 $2/g^2-1$。设
$$
 \Phi(X,Y,w)=\tfrac12\sqrt{X^2+Y^2+2wXY}.
$$
于是
$$
              D\ge\Phi(X_+,X_-,1-2/g^2).                              \tag{3}
$$
有两种可复用的下界。

* 对任意 $s$，两个分母 $g^2-(\sigma\pm s)^2$ 的均值是 $g^2-x^2-s^2$。用调和平均与几何平均都不大于算术平均，得
$$
              D^2\ge\frac{\rho^2\tau}{1+\tau-x^2-s^2}.                \tag{4}
$$
若 $xs>0$，这一步严格。
* 当 $s=K-x$，一条射线长 $A$，另一条长
$$
              \rho/\sqrt{1-(U/A-2x/g)^2}.                             \tag{5}
$$

## 3　六维的盒截面

置 $P(t)=\min(t^2,H)$，$q_j=\alpha P(v_j)$。两组参数如下。

| $\rho$ | $\alpha$ | $H$ | 目标严格下界 |
| --- | --- | --- | --- |
| 1 | $0.11$ | $0.27$ | $0.983$ |
| $1.030$ | $0.135$ | $0.225$ | $1.0001$ |

简记 $P=P(x)$。定义
$$
\begin{aligned}
 E&=\tfrac45(1-x^2),\\
 F&=\alpha\left(\frac{4P-E}{A}
       -\left(\frac1\rho-\frac1A\right)E(1-P/H)\right),\\
 g&=\min\left(\sqrt{5.4},\, F+\sqrt{5+F^2}\right),\\
 \beta&=1-g\alpha(H-P)/\rho,\qquad
 s=\min\left(K-x,\,\beta\sqrt{1-x^2}\right).
\end{aligned}                                                         \tag{6}
$$
$F,g$ 随 $x$ 不减。两组均有 $g(0)>2,\ K(0)>1,\ 0<\beta\le1$。取 (2) 的盒子，则所有 $d_j\ge\beta$。

现在证明在此盒子内确实可以实现 $v\cdot z=s$ 和 $\|z\|^2=g^2-1$。沿 $v-\sigma f$ 取投影恰为 $s$ 的短向量，其范数至多 $\beta$。若 $x=1$，直接取零向量。另一端要找一个长向量，关键是能指定哪个坐标不取边界值。

在五个余下的坐标中，取 $v_k$ 最大的下标 $k$。则 $d_k v_k$ 也最大。事实上将 (2) 中的 $v_j$ 作为变量 $t$，$t d_j$ 是连续分段可微函数，各段的导数都不小于 $1-3g\alpha H/\rho>0$。由短向量的存在，$s\le\sum_{j\ne i} d_j v_j$。让 $j\ne i,k$ 的四个坐标逐个取值 $\pm d_j$，每次选择使剩余目标的绝对值最小的符号。只要该绝对值大于 $d_kv_k$，这一步就恰好将它减去 $d_jv_j$。一旦不大于 $d_kv_k$，之后都不会超过。因此四步后可由第 $k$ 个坐标补足投影。若 $v_k=0$，投影已经为零。

在这四个饱和坐标上，$\sum v_j^2\le E$，因为留出了最大的一个。又
$$
 P(v_j)\le v_j^2,\qquad (P(v_j)-P)_+\le(1-P/H)v_j^2 .
$$
用 $(1+t)^2\ge1+2t$ 和 (2)，长向量的范数平方至少
$$
                \sum_{j\ne i,k}d_j^2\ge4+2gF\ge g^2-1 .
$$
最后一步由 $g\le F+\sqrt{5+F^2}$。在长短两向量的线段上取范数达到目标的点，投影和盒约束都保留。这证明了 (6) 的可行性。

## 4　连续区间证明

对闭区间 $[l,h]\subset[0,1]$，记
$$
 g_0=g(l),\quad g_1=g(h),\quad
 T=g_0^2-1,\quad B=1-g_1\alpha(H-P(l))/\rho,\quad
 p=\max(0,U/A-2h/g_0).
$$
若 (6) 的 $s$ 取第二项，则 $x^2+s^2\ge B^2$。由 (4) 得第一行下界。若 $s$ 取第一项，则由 (3)、(5) 得第二行下界
$$
 \begin{array}{l}
 \rho\sqrt{T/(T+1-B^2)},\\[2mm]
 \Phi(A,\rho/\sqrt{1-p^2},1-2/g_0^2).
 \end{array}
$$
[程序](verify.py)从 $[0,1]$ 开始，每个子区间必须两行同时超过目标才停止，否则等分再证。单位宽共 63 个叶区间，宽 $1.030$ 共 66 个，最大深度均为 10。每个下界的有理数外包见[结果](results.json)。对更宽条带，固定分区在较小区域的限制仍是同一形式，故下界保留。
