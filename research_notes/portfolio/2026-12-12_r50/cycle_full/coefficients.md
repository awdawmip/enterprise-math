# 从一次插点的完整响应读出区间恒等式

符号、范围及来源见[主稿](README.md)。以下用 $x$ 表示任一原圈的中心化坐标，$n=N+1$。位置的排序已知，所有展开都是有限的形式多项式运算。

## 1　响应多项式

对任意 $n$ 点圈，设归一化有效电阻矩阵为 $K$，即两点电气距离 $d$ 给出 $K_{ij}=d(1-d)$。以 $\mathcal H=I-\mathbf1\mathbf1^T/n$ 双中心，逆谱矩为 $\beta_2=8\operatorname{tr}((-\mathcal H K\mathcal H/2)^2)/n^2$。故
$$
 \frac{n^4}2\beta_2
 =n^2\sum_{ij}K_{ij}^2-2n\sum_i\left(\sum_j K_{ij}\right)^2+
     \left(\sum_{ij} K_{ij}\right)^2 .
\tag{2}
$$
下文对原来的 $N$ 个顶点，仍记其矩阵为 $K$，行和 $R_i$，总和 $C$。插点落在第 $i$ 个缝隙，即前面有 $i$ 个原顶点，$0\le i\le N$。对每个 $j$ 置
$$
 d_j=|y-x_j|-(y-x_j)^2,\qquad D=\sum_j d_j.
$$
这里 $|y-x_j|$ 在 $j<i$ 时取 $y-x_j$，否则取 $x_j-y$。记 $P_i(y)$ 为 (2) 的分割后多项式。沿末边在左侧提升时用 $P_0$，右侧提升时用 $P_N$，故 $P_N(y+1)=P_0(y)$。按每个旧行增加 $d_j$、新行总和为 $D$，得
$$
 P_i(y)=n^2\sum_{a,b}K_{ab}^2-2n\sum_jR_j^2+C^2
   +2nN\sum_j d_j^2-4n\sum_jR_jd_j-2(N-1)D^2+4CD .
\tag{3}
$$

令
$$
 p_i=\sum_{j<i}x_j,\quad r_i=2i+1-N,\quad
 T=\sum_j x_j^2,\quad L=\sum_j r_j x_j,\quad M=\sum_j r_j x_j^2 .
$$
$W_i=\sum_j|x_i-x_j|=r_i x_i-(2p_i+x_i)$，故 $R_i=W_i-Nx_i^2-T,\ C=2L-2NT$。直接展开 $P_0$ 和相邻多项式差，得
$$
 P_0(y)=4N^2 y^2(1+y)^2+8(nNT+L)y(1+y)-8n M y+P_0(0),
\tag{4}
$$
$$
 \frac{P_{i+1}(y)-P_i(y)}8
 =(C-2N R_i)(y-x_i)
 -(N-1)(r_i-2N x_i)(y-x_i)^2-2N(y-x_i)^3 .
\tag{5}
$$
为核对 (5)，置 $z=y-x_i$。只有 $d_i$ 从 $-z-z^2$ 改为 $z-z^2$，其余项不变。$D$ 在改变前后两式的平均为 $R_i+(r_i-2Nx_i)z-Nz^2$。代入 (3) 即得。

## 2　连续块的低阶系数

记 $B=[a,b)$，$g=b-a,\ S_B=\sum_{i\in B}x_i$。对 (5) 求和并收集 $y$ 的次数，得到
$$
\begin{aligned}
 [y^3]\,(P_b-P_a)/8&=-2Ng,\\
 [y^2]\,(P_b-P_a)/8&=-(N-1)\sum_{i\in B} r_i+2N(N+2)S_B,\\
 [y]\,(P_b-P_a)/8&=2gL+4Ng p_a+2N(2b-N)S_B
       -2n\sum_{i\in B}(Nx_i^2+r_i x_i),\\
 [1]\,(P_b-P_a)/8&=-2L S_B-4N p_a S_B-2N S_B^2
          +n\sum_{i\in B}r_i x_i^2 .
\end{aligned}
\tag{6}
$$
例如一次项逐点为 $2L+4N p_i+2(N-r_i)x_i-2nN x_i^2$，利用 $\sum_B p_i=g p_a+\sum_B(b-1-i)x_i$ 即得。常数项用 $2\sum_B p_i x_i=2p_a S_B+S_B^2-\sum_B x_i^2$。$[1]$ 表示常数项。

各块端点同坐标时，比较两圈 $2N x_i^\pm=Y_i\pm t h_i$。若响应相同，(6) 的二次项给出每块 $\sum_B h_i=0$。于是所有 $p_a$ 相同。一次项、常数项的差除以 $2t$，正好给出主稿 (1) 的另两式。

反过来，(1) 使每个块的四行 (6) 全部相同。对其后两式对应的 (1) 求和，有
$$
 \sum Y_i h_i=-\Lambda/n,\qquad \sum r_i Y_i h_i=0,\qquad \Lambda=\sum r_i h_i.
$$
所以 $nNT+L$ 与 $M$ 在两圈相同，(4) 仅可能相差一个常数。这意味着整组入选边的响应在 (1) 之外只剩 $P_0(0)$ 一个条件。$y=0$ 即使不属于末边的实际缝隙，也只用于表示由内点值插出的形式系数。

## 3　共同常数项

为便于比较，给任意放大坐标 $X_i=2N x_i$ 记
$$
 \mathcal T=\sum X_i^2,\quad \mathcal L=\sum r_i X_i,\quad
 \mathcal M=\sum r_i X_i^2,\quad U_i=\sum_{j<i}X_j,\quad \kappa=2n/N .
$$
所需的常数是
$$
\begin{aligned}
 \Phi(X)&=\frac{2N^2}{n}P_0(0)\\
 &=N(n+1)\mathcal T+\frac{n}{2N^2}\mathcal T^2
     +\frac2n\mathcal L^2-2\mathcal M\\
 &\quad+\sum_i\left[\kappa(2U_i+X_i)X_i^2
             -(r_i^2-1)X_i^2-8U_i^2\right].
\end{aligned}
\tag{7}
$$
给出化简细节。先使用原坐标 $x$，置 $V=\sum x_i^4,\ E=\sum_{ij}|x_i-x_j|x_i x_j$。由排序和 $\sum x=0$，
$$
 E=2\sum_i(2p_i+x_i)x_i^2,\qquad
 \sum W_i^2=\sum (r_i^2-1)x_i^2+8\sum p_i^2 .
$$
前式按每个 $x_i^2$ 的系数分组。后式用 $x_i(2p_i+x_i)=p_{i+1}^2-p_i^2$ 求和。又
$$
 \sum |x_i-x_j|^3=2\sum W_i x_i^2-2E,\qquad
 \sum W_i x_i=M ,
$$
故
$$
\begin{aligned}
 \sum K_{ij}^2&=2NT-4\sum W_i x_i^2+4E+2NV+6T^2,\\
 \sum R_i^2&=\sum W_i^2-2N\sum W_i x_i^2-4TL+N^2 V+3NT^2 .
\end{aligned}
$$
在 (3) 的第零个缝隙形式地代入 $y=0$，此时 $d_j=x_j-x_j^2,\ D=-T$。用这些恒等式合并，得
$$
 P_0(0)=2nN(n+1)T+4n^2T^2+4L^2-4n M
          +4n^2 E-2n\sum W_i^2 .
$$
再代入 $X_i=2N x_i$ 得 (7)。由同一个 (3) 展开其余次幂即为 (4)。所有计算只用原来的有限圈模型。
