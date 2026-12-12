# 完整透镜内的两种基点

沿用[记号](README.md)，在二倍坐标内找一段长于 $2q$、两端同标的弦。取

$$
 q=\frac{569}{500},\quad s=\frac q2,\qquad
 m=0.813,\quad t=0.161,\quad b=0.37,\quad \lambda=0.3089 .
$$

下文小数都是精确有理数。所有在透镜内部、两端以同一标记弱胜且长度 $2q$ 的构造都允许严格化。具体地，先把两点一起沿该标记的方向平移任意充分小的正距离。它的分数增量严格大于其余标记的，两点仍在内部。再沿弦的方向将两端稍微拉开，即得所需。另有一处构造使用球面上的点，会单独处理。

用 $M=\max_i|v\cdot e_i|$ 区分两类标架。以下用到符号选择的事实。给若干绝对值不超过 $H$ 的实数，可逐个选择正负号，使每步部分和的绝对值均不超过 $H$。只需使新项与原部分和异号，遇零任取。

## 一、$M\le m$ 时沿透镜轴选点

取 $y=tv$，令 $e$ 是此处任一胜出标记，写 $\sigma=e\cdot v$。

若 $\sigma\le b$，考虑 $W=e^\perp\cap v^\perp$ 上以 $s$ 为半边长的坐标盒截面。它是维数至少四的有界多面体，零为相对内点。任一顶点至少有四个独立坐标等式，故其范数至少 $2s=q$。沿到零的线段取范数恰 $q$ 的点 $w$。点对 $y+se\pm w$ 中，标记 $e$ 的分数从基点增长 $s$，其余标记增长至多 $s$。两球条件来自

$$
 q^2+s^2+t^2+2tsb<R^2,\qquad
 q^2+s^2+(R-t)^2+2(R-t)sm<4 .                              \tag{1}
$$

若 $\sigma>b$，改用两条射线。将其余五个坐标单位向量选定符号后求和得 $z$，使得 $|\delta|=|z\cdot v|\le m$。取

$$
 u_\pm=\frac{e\pm z}{\sqrt6},\qquad
 \beta_\pm=u_\pm\cdot v=\frac{\sigma\pm\delta}{\sqrt6},\qquad
 f(\beta)=-t\beta+\sqrt{R^2-t^2+t^2\beta^2}.
$$

沿射线抵达第一球球面的点正是 $x_\pm=y+f(\beta_\pm)u_\pm$。标记 $e$ 到两个点均保持弱胜。因为 $0<f(\beta_\pm)\le R+t$，

$$
 x_\pm\cdot v\ge t-(R+t)\frac{m-b}{\sqrt6}>
                    \frac{R^2-2}{R}.                         \tag{2}
$$

故两点均严格落在第二球内。函数 $f$ 递减且凸，直接求导即可。用 $\|z\|=\sqrt5$ 在 $z$ 方向投影，再用凸性，得

$$
 \frac{\|x_+-x_-\|}{2}
 \ge\sqrt{\frac56}\,\frac{f(\beta_+)+f(\beta_-)}2
 \ge\sqrt{\frac56}\,f(m/\sqrt6)>q .
$$

末步等价于

$$
 \frac65 q^2+t^2+\frac{2tqm}{\sqrt5}<R^2.                  \tag{3}
$$

取充分小的 $\epsilon>0$，则 $y+\epsilon e$ 在两球内部，且 $e$ 严格胜出。将两端向该点同作一次比例充分靠近 $1$ 的位似，由凸性得到内部严格同标点对，长度仍大于 $2q$。

## 二、$M\ge m$ 时改沿一条标架轴选点

取 $e$ 使 $e\cdot v=M$，取 $y=\lambda e$。比较 $y$ 处标记 $\pm e$ 的最高分 $B$ 与其余十个标记的最高分 $C$。这里不强求使用基点胜出的标记。

若 $B-C>s$，取其余五个坐标均为 $\pm q/\sqrt5$ 的向量 $w\perp e$，选择符号使 $|w\cdot v|\le q/\sqrt5$。在 $y\pm w$ 处，达到 $B$ 的同一轴向标记仍弱胜，因为 $q/\sqrt5<s$。两球条件为

$$
 \lambda^2+q^2<R^2,\qquad
 \lambda^2+q^2+R^2-2R\lambda m+2Rq/\sqrt5<4.             \tag{4}
$$

若 $B-C\le s$，取达到 $C$ 的标记 $g$。在剩余四轴上取坐标 $\pm s$ 得 $w\perp e,g$，使

$$
 |w\cdot v|\le s\max_{e_i\perp e,g}|e_i\cdot v| .
$$

此时 $\|w\|=q$。在 $y+sg\pm w$ 处，$g$ 增分 $s$，轴向两标记不增分，其他标记至多增分 $s$，故 $g$ 弱胜。由两个互异非轴向坐标的绝对值之和不超过 $\sqrt{2(1-M^2)}$，两球条件为

$$
 \lambda^2+\frac54 q^2<R^2,\qquad
 \lambda^2+\frac54 q^2+R^2-2R\lambda m+Rq\sqrt{2(1-m^2)}<4.    \tag{5}
$$

这就给出原尺度下严格超过 $1.138$ 的见证。这里所有比较都允许原偏置任意，含第二种基点处的分数平局。
