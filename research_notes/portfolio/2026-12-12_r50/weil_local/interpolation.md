# 对一簇非实频点同时插值

沿用[主文](README.md)记号，特别是 $\mathcal S_T,d,B$ 与下半平面的目标点 $\xi_*=-i\sigma$。

## 1. 允许的测试空间

在全轴用 $F(z)=\int f(x)e^{izx}dx$，$F^\#(z)=\overline{F(\bar z)}$。采用[原显式公式 (1)](../weil/README.md)。若 $U=\widehat u$，则
$$
 \sum_\rho U(z_\rho)=
 U(i/2)+U(-i/2)+\int_{\mathbb R}D_\Gamma(t)U(t)\frac{dt}{2\pi}
 -\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
 \big(u(\log n)+u(-\log n)\big),
$$
其中 $D_\Gamma(t)=\Re\psi(1/4+it/2)-\log\pi$。令 $U=FF^\#$ 时即得
$$
 Q(f)=\sum_\rho F(z_\rho)\overline{F(\bar z_\rho)}.
$$
这里保留了两个极点的全部取值，没有使用极项非负的假设。对 $|\Im \rho-T|\le8$ 中可能偏离临界线的点，实际使用的反射是 $\rho\mapsto1-\bar\rho$，即 $z_\rho\mapsto\bar z_\rho$，故 $\mathcal S_T$ 共轭对称。

以下还使用支撑在闭窗里的 $L^2$ 函数，其变换在 $|\Im z|\le1/2$ 内为 $O((1+|\Re z|)^{-1})$。对这类函数上述公式仍成立，$\mathsf P(L)$ 也蕴涵 $Q(f)\ge0$。先用 $r^{-1/2}f(x/r)$、$r\uparrow1$ 把支撑缩入窗内，再卷以支撑趋零的非负光滑近似恒等元，支撑保持在开窗内。变换 $\sqrt r F(rz)$ 再乘近似恒等元的变换，在带内一致满足同一阶界。零点和由[加权计数 (1)](count.md)支配收敛，极点逐点收敛。伽马积分由 $D_\Gamma(t)=O(\log(2+|t|))$ 支配收敛，有限平移由 $L^2$ 连续性收敛。这里的加权计数只用 $\xi$ 函数的 Hadamard 乘积。

## 2. 不用最小间距的圆周选择

写
$$
 \omega(w)=\prod_{\xi\in\mathcal S_T}(w-\xi).
$$
下面选择 $r\in[\sigma/4,\sigma/2]$，使整个圆 $|w-\xi_*|=r$ 上均有
$$
 |\omega(w)|^{-1}\le22^d e^{\Lambda_*}. \tag{1}
$$

对任意 $\xi$ 写 $s=|\xi-\xi_*|$。圆上 $|w-\xi|\ge|r-s|$。若 $s\ge\sigma$，则 $|r-s|\ge s/2$。若 $s<\sigma$，把 $r$ 在所给区间上均匀平均，$\log|r-s|$ 的平均值至少为 $\log(\sigma/8)-1$。事实上，任意长度为 $\sigma/4$ 的区间上，该平均在 $s$ 位于中点时最小，分段积分 $\log|r-s|$ 即得。故
$$
 \mathbb E_r\sum_{\xi\in\mathcal S_T}\log|r-|\xi-\xi_*||
 \ge \sum_{\xi\in\mathcal S_T}\log\max(\sigma,|\xi-\xi_*|)-d\log(8e)
 \ge-\Lambda_*-d\log(8e).
$$
因 $8e<22$，可取一个不经过任何点的圆使 (1) 成立。它完全在下半平面内。

## 3. 插值与紧支撑

令 $n=\lfloor2L\rfloor$。设主文 (2) 失效，即
$$
 n\log 3>7d+\Lambda_*+\tfrac12\log(68B). \tag{2}
$$
则 $n\ge d+1$。取
$$
 q(w)=\frac{\sin(w/2)}{w/2},\qquad h(w)=q(w)^n .
$$
零点处按连续性补值。对 $|w|\le3/4$，幂级数与 $(2j+1)!\ge6^j$ 给
$$
 |q(w)-1|\le\frac{(3/8)^2}{6-(3/8)^2}<0.03.
$$
故 $h^{-1}$ 在所选闭圆盘上解析，模长至多为 $0.97^{-n}$。定义
$$
 P(z)=\frac1{2\pi i}\int_{|w-\xi_*|=r}
 \frac{\omega(w)-\omega(z)}{(w-z)\omega(w)h(w)}\,dw ,
 \qquad
 F(T+z)=h(z)\big(P(z)-P^\#(z)\big).
$$
按正向积分。差商是次数至多 $d-1$ 的多项式，所以 $P$ 也是。对 $\xi\in\mathcal S_T$，$\omega(\xi)=0$，柯西公式给出 $P(\xi)=h(\xi)^{-1}$ 在圆内成立，圆外则取零。因 $h^\#=h$，在原圆内的所有样点 $F(T+\xi)=1$，在共轭圆内取 $-1$，其余样点取零。这一步不需要在相邻的点之间逐点分离。

$h$ 是 $n$ 个 $[-1/2,1/2]$ 均匀概率卷积的变换。乘多项式相当于取有限次分布导数，平移实频率相当于调制，均不增大支撑。因此 $F$ 来自 $[-n/2,n/2]$ 的分布。由 $n\ge d+1$，在固定复带上 $F(z)=O((1+|\Re z|)^{-2})$，由 Plancherel 该分布由 $L^2$ 函数给出，满足第 1 节的延拓条件。

## 4. 远处零点尾部

设 $t=|\Re z|>8$，$|\Im z|\le1/2$。圆上 $|w|\le3/4$。在 $\omega$ 的乘积中，每个 $|w-\xi|$、$|z-\xi|$ 都不超过 $3t$。逐因子作差并除以 $w-z$，可得差商模长至多为 $d(3t)^{d-1}$。又 $|q(z)|\le2 e^{1/4}/t$。由 (1) 及同样的共轭界，
$$
 \begin{aligned}
 |F(T+z)|&\le 2r\,d(3t)^{d-1}22^d e^{\Lambda_*}
             \left(\frac{2e^{1/4}}{0.97t}\right)^n\\
 &\le \exp(7d+\Lambda_*)\,3^{-n}(8/t)^{n-d+1}.
 \end{aligned}
$$
第二步用 $2r\le1$、$d\le2^d$、$\log(2\cdot24\cdot22)<7$ 及 $2 e^{1/4}/(0.97\cdot8)<1/3$。因 $t>8$ 时 $(8/t)^2\le68/(4+t^2)$，[加权计数](count.md)给
$$
 \sum_{|\Im\rho-T|>8}
 |F(z_\rho)\overline{F(\bar z_\rho)}|
 \le 68B\,e^{14d+2\Lambda_*}3^{-2n}<1.
$$
最后一步即 (2)。而 $|\Im\rho-T|\le8$ 内的零点项全为 $-1$ 或 0，至少有目标点和其共轭频点两个 $-1$，重数只会增大负贡献。故 $Q(f)<-1$。按第 1 节，光滑紧支撑函数中也必有严格负值，证成主文 (2) 的逆否命题。
