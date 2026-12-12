# 分支端窗口与统一误差

采用[附录的定义](README.md)。固定 $L<\infty$，让 $d\to\infty$，$k\ge1$ 任意，$0<\Lambda=d(k+d)w\le L$。本节证明该附录的式 (2)。它描述 $z$ 从左边逼近 1 的辅助极限，不在 $z=1$ 求尾证书。

## 系数和的统一极限

记 $D_j=(3/2)_j/j!$，$s_j=j(k+j)/[d(k+d)]$。式 (3) 给出正系数形式

$$
 \frac{A_j(z)}{D_j}
 =\sum_{r=0}^j\frac{\Lambda^r}{(3/2)_r r!}
 \prod_{i=0}^{r-1}
 \frac{j-i}{d}\frac{k+j-1-i}{k+d}.
$$

将乘积中每个负因子截为零，就可以把和延长到无穷。各因子和目标值 $j/d,(k+j)/(k+d)$ 均在 $[0,1]$。故逐因子作差，乘积与 $s_j^r$ 之差绝对值不超过 $\sum_{i<r}(2i+1)/d=r^2/d$。因此在全部 $0\le j\le d$ 上一致地

$$
 A_j(z)/D_j=E(\Lambda s_j)+O_L(1/d),\qquad
 z^{2(d-j)}=1+O_L(1/d),\qquad
 E(v)=\sum_{r=0}^\infty \frac{v^r}{(3/2)_r r!}.
$$

定义正权 $U_j=B_K D_j^2/h_j$。有精确累积式

$$
 S_j=\sum_{i=0}^j U_i=
 \frac{(5/2)_j}{j!}\frac{B_K}{B_{k+j}},\qquad
 S_d=\frac{(5/2)_d}{d!}\frac{(k+d)_d}{(k+d+3/2)_d}.
 \tag{10}
$$

右式在 $j=0$ 与 $U_0$ 一致，对连续两项相减，代入 (3) 即得 $U_j$。对 $1\le j\le d$，

$$
 \frac{S_j}{S_d}
 =\prod_{i=j+1}^d\left(1+\frac{3}{2i}\right)^{-1}
 \prod_{i=j}^{d-1}\left(1+\frac{3}{2(k+i)}\right)^{-1}
 =s_j^{3/2}(1+O(1/j)).
$$

由 $\log(1+a)=a+O(a^2)$ 及调和和与积分的误差界即可，常数不依赖 $k$。因 $s_j\le j/d$，绝对误差一致为 $O(1/d)$。$j=0$ 时第一乘积已是 $O(d^{-3/2})$，第二乘积至多一。网格步长至多 $2/d$，故在 $s_j$ 处质量为 $U_j/S_d$ 的概率分布，其分布函数与 $s^{3/2}$ 在 $[0,1]$ 上一致相差 $O(1/d)$。

令
$$
 T_m=B_K\sum_{j=0}^m z^{2(d-j)} A_j(z)^2/h_j,
 \qquad m=d-1,d.
$$

用上述一致误差，再对 $E(\Lambda s)^2$ 分部积分，该函数与导数在本窗内均有界。由于 $U_d/S_d=O(1/d)$，两种 $m$ 都满足

$$
 \frac{T_m}{S_d}
 =\frac32\int_0^1 s^{1/2}E(\Lambda s)^2\,ds+O_L(1/d).
 \tag{11}
$$

## 用一次降阶把真权夹回去

在 $0<x\le1$ 有 $1\le\phi(x)\le x^{-1/2}$，故 $x^2\phi(x)\le1$。把 $\nu_k$ 的 $d-1$ 阶极小多项式乘 $zx$，在 $A=1/z$ 仍取一，于是

$$
 \lambda_d(\nu_k,A)\le\lambda_d(\mu_k,A)
 \le z^2\lambda_{d-1}(\nu_k,A).
$$

正交基的 Gram 公式把它改写为

$$
 \frac{B_K}{M_K}\frac1{T_d}
 \le G\le
 \frac{B_K}{M_K}\frac1{T_{d-1}}.
$$

因 $B_K/M_K=(1+1/(2K))^{-1}=1+O(1/d)$，(11) 的积分又至少为一，这就证明了式 (2)。当 $\Lambda\to0$ 时，$G S_d\to1$。特别在 $d=o(k)$ 时，$G\sim d!/(5/2)_d$，衔接前作先固定次数再取分支端的常数。在 $k/d\to0$ 时，$S_d$ 的第二个乘积趋于 $2^{-3/2}$，直接套固定次数的公式会漏掉该因子。
