# 一个五点块和若干四点块的常数项严格分离

沿用[主稿](README.md)的 (1) 和[系数恒等式](coefficients.md) (7)。本节证明剩下的符号结论，尤其包含只在五边圈上选一条边的情形。

**命题。** $N=4m+1$，$m\ge1$。块长为一个五和 $m-1$ 个四，$Y$ 严格递增、和为零、跨度小于 $2N$。设 $h$ 在每块端点为零，满足 (1) 和 $\Lambda=n=N+1$。则对 $t>0$，
$$
 \mathscr D=\frac{\Phi(Y+th)-\Phi(Y-th)}{2t}<0.
\tag{8}
$$
这里使用两个有限多项式值之差。不需要 $t$ 趋向零。

## 1　分解成内部相邻点之间的转移

将每个块内的 $h$ 写成相邻内部点上的转移之和。位置 $j$ 的转移向量在顶点 $j-1,j$ 取 $(-\eta_j/2,\eta_j/2)$，其他坐标为零。因为块内 $h$ 之和为零，且端点无扰动，该分解唯一。四点块有一个转移，五点块有两个，允许负号。以下 $i$ 总在顶点上求和，$j$ 只在这些内部转移上求和。置
$$
 v_j=2j-N,\qquad y_j=(Y_{j-1}+Y_j)/2,\qquad b_j=(Y_j-Y_{j-1})/2,
$$
$$
 z_j=y_j-v_j,\qquad \omega_j=(1+b_j)\eta_j,
 \qquad s_i=Y_i-r_i,\qquad Z_j=\sum_{i<j}s_i .
$$
$v_j$ 是相邻两个 $r_i$ 的均值，$b_j>0$。每块 $B$ 的 (1) 后两式及总归一化成为
$$
 \sum_{j\in B}\omega_j=g,\qquad
 \sum_{j\in B}(\omega_j v_j+\eta_j z_j)=\sum_{i\in B}Y_i,\qquad
 \sum_j\eta_j=n.
\tag{9}
$$
故 $\sum_j\eta_j b_j=-1$。四点块内 $\eta=4/(1+b)>0$。记
$$
 B_* =1+\sum_{\text{四点块}}\frac{4b}{1+b}.
$$
五点块两个转移的 $\eta$ 和为 $5+B_*$，$\eta b$ 和为 $-B_*$。

置 $U_j=\sum_{i<j}Y_i$，$H_i=\sum_{k<i}h_k$，$\kappa=2n/N$。由 (7)、$\sum_iY_i h_i=-1,\ \sum_i r_iY_i h_i=0$，得到 $\mathscr D=A+t^2 D_2$，
$$
\begin{aligned}
 A={}&-2N(n+1)-\frac{2n}{N^2}\sum_iY_i^2+4\sum_i r_iY_i\\
 &+\sum_j\eta_j\left[
 \kappa(y_j^2+b_j^2+4b_jU_j)-4v_jy_j-2v_j^2b_j+8U_j\right],\\
 D_2={}&\kappa\sum_i(2H_i+h_i)h_i^2-\frac{2n}{N^2}\sum_i h_i^2 .
\end{aligned}
\tag{10}
$$
核对 $A$ 的转移项时，只需把线性表达式
$$
 \sum_i\{\kappa[(2H_i+h_i)Y_i^2+2(2U_i+Y_i)Y_i h_i]
          -2(r_i^2-1)Y_i h_i-16 U_i H_i\}
$$
在单个转移上计算，只有两个相邻坐标参与。四点块内部 $h=(-d,d)$ 时，$\sum(2H+h)h^2=-2d^3<0$。五点块内部写成 $(-\xi,\xi-\zeta,\zeta)$，则该和为
$-(\xi+\zeta)(2\xi^2-3\xi\zeta+2\zeta^2)<0$，因为 $2(\xi+\zeta)=5+B_*>0$。故 $D_2<0$。以下只需证明 $A<0$。

## 2　重新收集 $A$ 中的前缀和

记 $G=\sum_i(r_i^2-s_i^2)$。对每个块以 $c$ 表示其 $r_i$ 的平均，写
$$
 \alpha_i=r_i-c,\quad \nu_j=v_j-c,\quad
 S_B=\sum_{i\in B}s_i,\quad
 \pi_j=\sum_{\substack{i\in B\\i<j}}s_i.
$$
本节 $S_B$ 是偏移量的和。首先有
$$
\begin{aligned}
 A={}&-2N^2-\frac{16N}3+\frac4{3N}
     -2(1-N^{-2})G-\frac4{N^2}\sum_i r_i s_i
     +\frac8N\sum_j\eta_j b_j Z_j+\sum_B L_B^{(0)},\\
 L_B^{(0)}={}&\kappa\left[\sum_{j\in B}\eta_j(z_j^2+b_j^2)-\sum_{i\in B}s_i^2\right]
   +(4-4/N)\sum_{i\in B}\alpha_i s_i\\
 &+8\sum_{j\in B}\omega_j(\pi_j-S_B/2)
   +\frac4N\sum_{j\in B}\eta_j\nu_j z_j
   +\frac2N\left(\sum_{j\in B}\omega_j\nu_j^2-\sum_{i\in B}\alpha_i^2\right).
\end{aligned}
\tag{11}
$$
给出三步核算。先用 $U_j=(v_j^2-N^2)/4+Z_j$，(10) 求和中的每个转移贡献化成
$$
 \kappa\eta_j(z_j^2+b_j^2)-2N^2\omega_j-2N\eta_j b_j
 +8\omega_j Z_j+\frac8N\eta_j b_j Z_j
 +\frac4N\eta_j v_j z_j+\frac2N\omega_j v_j^2 .
$$
其次按块使用 (9)，有
$$
 \sum_{j\in B}\eta_j z_j=S_B-\sum_{j\in B}\omega_j\nu_j,\qquad
 \sum_{i}r_i s_i+2\sum_j\omega_j Z_j
 =\sum_B\left(\sum_{i\in B}\alpha_i s_i+2\sum_{j\in B}\omega_j(\pi_j-S_B/2)\right).
$$
第二个恒等式来自按顺序求和。块 $B=[a,b)$ 有 $c=a+b-N$，而 $2\sum_B g Z_a=\sum_B 2(N-b)S_B$ 且 $\sum_B S_B=0$。最后代入 $\sum_i r_i^2=N(N^2-1)/3$ 与 $Y_i=r_i+s_i$ 得 (11)。

### 2.1　四点块

记 $\Delta=S_B/4$，端点 $Y$ 的半间距为 $d$，两内部点的半间距为 $b$。由 (9)，相对 $c$ 的两内部点中点为 $(1+b)\Delta$，端点中点为 $(1-b)\Delta$。因而
$$
 d>b+2b|\Delta|,\qquad
 (s_i)_{i\in B}=\big((1-b)\Delta-d+3,\ (1+b)\Delta-b+1,\
 (1+b)\Delta+b-1,\ (1-b)\Delta+d-3\big).
$$
代入 (11)，其中 $\nu_j=0,\ \pi_j-S_B/2=4-d-b$，得
$$
 L_B=L_B^{(0)}
 =8+16d-16b+\kappa
 \left[4b(1-b)\Delta^2-2d^2+\frac{2b^2(1-b)}{1+b}\right].
\tag{12}
$$

### 2.2　五点块

在本块内用下标 $1,2$ 记两个转移。记相对 $c$ 的五个 $Y$ 坐标为
$$
 y+q-d,\quad y-2a,\quad y,\quad y+2b,\quad y+q+d ,
$$
故 $b_1=a,\ b_2=b$，$a,b,d>0$。置
$$
 R=\eta_1+\eta_2=5+B_*,\quad J=\eta_2-\eta_1,\quad
 T=\eta_2 b-\eta_1 a,\qquad Z_*=(Z_1+Z_2)/2,
$$
这里 $Z_1,Z_2$ 均为相应转移处的**全圈**前缀和。由 (9)
$$
 2q=B_* y+2T+2(a-b).
\tag{13}
$$
由于 $Z_2-Z_1=y$，(11) 的全圈前缀项可写作
$$
 \frac8N\sum_j\eta_j b_j Z_j
 =\frac8N\left[\sum_{\text{四点块}}\frac{4b}{1+b}(Z_j-Z_*)-Z_*\right]
 +\frac4N T y .
\tag{14}
$$
把末项归到五点块，得到
$$
\begin{aligned}
 L_B&=L_B^{(0)}+4T y/N\\
 &=10+(6-2/N)B_*+24d-8(a+b)\\
 &\hspace{5mm}-\kappa\left[B_* y^2+2q^2+2d^2+
                   2B_*(a+b)+2R ab+4(a^2+b^2)\right].
\end{aligned}
\tag{15}
$$
这里有两个消去关系值得单列。$z_1=y+1-a,\ z_2=y-1+b$，所以
$$
 \sum\eta_j(z_j^2+b_j^2)= R y^2+2y(-J+T)+R+2B_*
          -2B_*(a+b)-2R ab .
$$
又 $\omega_2-\omega_1=J+T$，
$$
 \sum\omega_j(\pi_j-S_B/2)=5(6-d-a-b)+(J+T)y/2,\qquad
 \sum\eta_j\nu_j z_j=J y-R-B_* .
$$
代回后 $Jy$ 消失，$Ty$ 总系数是 $4\kappa$。结合 $\sum s_i^2$ 中的项，留下的含 $y,q$ 部分除以 $\kappa$ 为
$$
 (B_*+2)y^2-2(y+q)^2+4y(a-b+T)=-B_* y^2-2q^2
$$
即 (13)。其余用 $\sum\alpha_i s_i=8d+4(a+b)-40$ 展开即得 (15)。

## 3　利用正电阻的顺序预算

任意长 $k$ 的循环连续段，其 $s_i$ 之和绝对值至多 $k(N-k)$。先看从零开始的一段，$Y$ 严格递增且和为零，故该段之和不大于零。由跨度小于 $2N$，该段与其余顶点的两两差求和又给出下界 $-2k(N-k)$。同段的 $r$ 和正好是 $-k(N-k)$。循环重取起点时 $Y$ 与 $r$ 的同一顶点都加相同的跨周期补偿并平移同一常数，故 $s$ 只作循环置换。于是
$$
 |s_i|\le N-1,\qquad |Z_*|,\ |Z_j-Z_*|\le N^2/4 .
$$
因 $\sum r_iY_i=\sum_{i<j}(Y_j-Y_i)\ge0$，(11) 中前三个常数与 $-4\sum r_i s_i/N^2$ 的和至多 $-2N^2-4N$。式 (14) 方括号乘 $8/N$ 后至多 $2N B_*$。

还有一个全圈不等式。置 $f(u)=u(2N-u)$，取周期 $2N$，则
$$
 G=\frac1N\sum_{i<j} f(Y_j-Y_i)\ge 2\sum_B d_B(N-d_B).
\tag{16}
$$
等式由 $\sum Y_i=0$ 和上面的差和恒等式得出。$f$ 给出满足三角不等式的圈距离。两段有向长度之和不超过 $2N$ 时，差 $f(u)+f(v)-f(u+v)$ 为 $2uv$，超过时取周期代表，差为 $2(2N-u)(2N-v)$。故每个顶点到一块两个端点的 $f$ 距离和至少为 $f(2d_B)$。遍历所有顶点和所有块，块的端点互异，左边至多是全部无序点对和的两倍，得到 (16)。

以下把 $-2(1-N^{-2})G$ 按 (16) 分到各块。写 $D=N-1/N$。

* 对四点块，$|(1+b)\Delta|=|z_j|\le N-1$，且 $2b|\Delta|\le d-b$。因此 $4b(1-b)\Delta^2\le2(N-1)(d-b)$，即使 $b\ge1$ 也成立。另外 $2\kappa b^2(1-b)/(1+b)\le16b$。由 (12)，
$$
 L_B-4(1-N^{-2})d(N-d)\le
 8+16d-4D b-\frac{4n}{N^2}d^2 .
\tag{17}
$$
* 对五点块，(15) 给出
$$
 L_B-4(1-N^{-2})d(N-d)
 \le 10+6B_*+(24-4D)d-\frac{4n}{N^2}d^2 .
$$
  $N\ge9$ 时后两项非正。$N=5$ 时无四点块，直接用 (15) 和 $\max_{d\ge0}(24d-2\kappa d^2)=30$ 得 $L_B\le46$，故 $A\le-70+10+46<0$。

余下 $N\ge9$。合并这些界，四点块个数为 $(N-5)/4$。用 $B_*$ 的定义，得
$$
 A\le-2N^2+6+\sum_{\text{四点块}}
 \left(16d-\frac{4n}{N^2}d^2+
          4\left[(2N+6)\frac b{1+b}-D b\right]\right).
$$
每项中方括号乘四后小于 $2N$。事实上由算术几何平均不等式，至多为 $4(\sqrt{2N+6}-\sqrt D)^2$。除根号内的量以 $N$ 后，两个平方根分别小于 $5/3$ 和大于 $29/30$，差小于 $7/10$。四点块端点区间互不相交，所以 $\sum d\le N$。若 $N\ge13$，
$$
 A\le -2N^2+6+16N+\frac{N-5}4\,2N<0 .
$$
若 $N=9$，只有一个四点块，$16d-4n d^2/N^2$ 在 $[0,N]$ 上递增，故 $A\le-162+6+144-40+18<0$。所有情况均得 (8)。
