# 从三条格到全体实例的锐下界

沿用[几何引理](reduction.md)的符号。记实际缺口 $\varepsilon=7/3-E/R$，$d=3\varepsilon$。最大单坐标容量记为 $K$，总容量记为 $N$。证明

$$
\varepsilon^2 K\ge \frac{16000}{729}-O(\varepsilon),\qquad
\varepsilon^2 N\ge \frac{8200}{189}-O(\varepsilon). \tag{3}
$$

只须考虑 $K\varepsilon^2\le100$ 的实例。下面误差界对这类实例一致。

## 1. 粗容量只能相差有限个整数

先在局部半径为 $3$ 的尺度上工作。所选三条格的容量为 $m_1,m_2,m_3$，步长 $s_i=b_i-a_i=\lambda/m_i=8+O(d)$。三容量各异，否则同源同周期的格点不能相差 $1+O(d)$ 或 $2+O(d)$。由 $1\le |m_i-m_j|=\lambda|1/s_i-1/s_j|$ 得 $\lambda\gg 1/d$。核宽 $w_i=O(d)$，几何引理 (2) 又给 $\lambda\le K w_i\ll 1/d$。于是所有 $m_i\asymp1/d$ 且两两差有界。由 (2) 也得 $w_i\asymp d$。

必要时反射坐标并交换 $1,3$，使 $m_3>m_1$。反射使低、高倒换，路径可反向读取，几何引理 (1) 也直接按 $a_i\leftrightarrow-b_{4-i}$ 变换。设

$$
m=m_1,\quad p=m_2-m,\quad q=m_3-m,\quad
H=md,\quad W_i=m w_i .
$$

$H,W_i$ 均在正数的固定紧区间内。格点 $a_1,a_2,a_3$ 在原始坐标中对应分子 $k,k_2,k_3$。由 $a_2-a_1=-1+O(1/m)$、$a_3-a_1=-2+O(1/m)$ 及 $\lambda=8m+O(1)$，得

$$
8p\, k/m=8(k_2-k)+1+O(1/m),\qquad
8q\, k/m=8(k_3-k)+2+O(1/m).
$$

交叉相减，整数误差趋零，故充分小的 $d$ 下

$$
q-2p\equiv 0\pmod{8\gcd(p,q)} . \tag{4}
$$

特别地 $q$ 为正偶数。

## 2. 排除大间隔

记

$$
(X,Y)=(a_1+1,b_1-7),\quad
(A,B)=(a_2+2,b_2-6),\quad
(V,Z)=(a_3+3,b_3-5).
$$

在几何引理 (1) 代 $P=3,\ T=7-d-d^2$，令 $\delta=d+d^2$。以下每行取任意一项减任意一项都是核宽上界。

$$
\begin{aligned}
w_1 &\le \min(A,Z+\delta)-\max(Y,V-\delta),\\
w_2 &\le \min(X,B+\delta)-\max(Z,A-\delta),\\
w_3 &\le \min(V,Y+\delta)-\max(B,X-\delta).
\end{aligned}
$$

例如相加 $w_1\le Z+\delta-Y$、$w_1\le Z+2\delta-V$、$w_2\le X-Z$，得到 $2w_1+w_2+s_1-s_3\le 3\delta$。另两式分别由第一、第三项加 $w_2\le B+2\delta-A$，以及第二项加 $w_1\le A-Y$ 和 $w_3\le Y+\delta-B$ 得到。乘以 $m$，用 $m(s_i-s_j)=8(m_j-m_i)+O(1/m)$，即

$$
\begin{aligned}
2W_1+W_2+8q &\le 3H+O(1/m),\\
W_1+2W_2+8p &\le 3H+O(1/m),\\
2W_1+W_3+8(q-p) &\le 3H+O(1/m).
\end{aligned} \tag{5}
$$

令 $Q=\max(q,p,q-p)$，取对应的一行 $2W_i+W_j+8Q\le3H+O(1/m)$。几何引理 (2) 和 $\varepsilon=H/(3m)$ 给出

$$
\begin{aligned}
\varepsilon^2 K &\ge \frac{8H^2}{9\min(W_i,W_j)}-O(1/m)
                  \ge \frac{256Q}{27}-O(1/m),\\
\varepsilon^2 N &\ge \frac{8H^2}{9}\left(\frac1{W_i}+\frac1{W_j}\right)-O(1/m)
                  \ge \frac{256Q(1+\sqrt2)^2}{81}-O(1/m).
\end{aligned}
$$

这里用了 $\min(W_i,W_j)\le(2W_i+W_j)/3$、$(1/W_i+1/W_j)(2W_i+W_j)\ge(1+\sqrt2)^2$ 和 $(3H)^2\ge4(8Q)(3H-8Q)$。若 $Q\ge4$，两式都严强于所需首项。因此只余 $q=2$，再由 (4) 得 $p\equiv1\pmod4$，从而 $p=1$。

## 3. 整数相位与线性上界

现在取坐标 $y^*=8m(x-k/m)-1$，在此尺度用星号标识各量。由第 1 节的两式及整数性，$8k=m(8(k_2-k)+1)+h$，其中 $h$ 是有界整数，且 $k_3-k=2(k_2-k)$。令 $z=h+3$，它可以是正或负整数，也可以为零。直接代回得到

$$
\begin{array}{c|cc}
j & a_j^* & b_j^*\\ \hline
1 & -1 & 7\\
2 & -2+(4-z)/(m+1) & 6-(4+z)/(m+1)\\
3 & -3+(10-2z)/(m+2) & 5-(6+2z)/(m+2).
\end{array}
$$

写 $P^*=8mR=3+r/m,\ 8mE=7-f/m,\ S=7r+3f$。则 $r,f$ 有界，

$$
T^*=7-f/m+O(m^{-2}),\qquad
\varepsilon=\frac{S}{9m+3r}.
$$

因此 $S$ 有正的统一下界。记 $D_i=m w_i^*$。由几何引理 (1)，忽略每行右端统一的 $O(1/m)$ 余项，得到

$$
\begin{aligned}
D_1 &\le \min(3r+4-z,\ 3r+f-6-2z,\ 2r+f-6+z,\ 2r+2f-16),\\
D_2 &\le \min(2r+6+2z,\ 2r+f-4+z),\\
D_3 &\le \min(3r+14-z,\ 2r+f+4+z).
\end{aligned} \tag{6}
$$

后两行只保留需要的上界。取首行第 1、3 项按 $1:9$ 加权，首行第 2、4 项按 $4:1$ 加权。后两行依次按 $1:6$、$1:9$ 加权。仍省略 $O(1/m)$，得

$$
\begin{aligned}
D_1&\le \min\left(\frac{3S}{10}-5+\frac{4z}5,\ \frac{2S}5-8-\frac{8z}5\right),\\
D_2&\le \frac{2S-18+8z}7,\qquad
D_3\le\frac{3S}{10}+5+\frac{4z}5.
\end{aligned} \tag{7}
$$

由几何引理 (2)，三个不同顶点各有容量至少 $8m^2/D_i$ 的坐标，且 $D_i\asymp1$。所以

$$
\varepsilon^2 K\ge\frac{8 S^2}{81D_1}-O(1/m),\qquad
\varepsilon^2 N\ge\frac{8S^2}{81}\sum_{i=1}^3\frac1{D_i}-O(1/m).
$$

## 4. 最大容量与总容量

以下反复使用同一个估计。若 $D\asymp 1$ 且 $D\le aS-b+O(1/m)$，$a,b$ 为固定正数，则由 $(aS-2b)^2\ge0$ 有

$$
S^2/D\ge 4b/a^2-O(1/m).
$$

对最大容量，$z\le0$ 时取 (7) 中 $D_1$ 第一项，得 $a=3/10,\ b=5$，给出 $16000/729$。若 $z\ge1$，用第二项 $a=2/5,\ b=48/5$，得更大的 $640/27$。

对总容量，在 $(4,6,14)$ 处取 Cauchy–Schwarz 权。令

$$
A_0=\frac14+\frac16+\frac1{14}=\frac{41}{84},\qquad
B_0=\frac{D_1}{16}+\frac{D_2}{36}+\frac{D_3}{196}.
$$

则 $\sum 1/D_i\ge A_0^2/B_0$。对 $D_1$ 在 (7) 中给第二项权重 $t\in[0,1]$，给第一项权重 $1-t$，可得

$$
B_0\le \frac{1991}{70560}S-\frac{281}{784}
+\frac{757}{8820}z+t\left(\frac{S-30}{160}-\frac{3z}{20}\right)+O(1/m).
$$

若 $z\ge0$，取 $t=305/441$，右端化为

$$
A_0(S/15-1)-\frac{79}{4410}z+O(1/m).
$$

因此总容量的首项下界为 $(8/81)\cdot 900 A_0=8200/189$。若 $z\le-1$，取 $t=0$，得 $a=1991/70560,\ b=2239/5040$，首项下界为 $(8/81)A_0^2\cdot4b/a^2>52$。两项最优都强制 $z=0$，即适当反射后的 $m\equiv3\pmod8$。

由 $m\asymp1/\varepsilon$，这证明了 (3)。若 $\varepsilon\le\eta$，则容量乘 $\eta^2$ 仍至少为相应常数减 $O(\eta)$。最大组总容量不小于最大单坐标容量，故同样满足第一条下界。[九坐标的上界构造](README.md)同时说明这些首项常数均可逼近。
