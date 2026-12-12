# 真三因子源的二阶公式

沿用[共同输入](../README.md)和[冻结来源](../sources.json)。令 $X=2^k,\ L=\log X,\ H=1+\log L,\ z=L/60,\ \rho=e^{-c\sqrt{\log z}}$，其中 $c>0$ 可按需减小。取 $R=\lfloor e^\xi\sqrt X\rfloor$，$|\xi|\le C$，在一个窗口内不变。写 $Z=\zeta(2),\ k_\xi(u)=c_S+\xi-\tfrac12\log u$。对支撑于固定正紧区间 $[a,b]$、有统一有界变差范数的 $f$，有

$$
 \boxed{
 \sum_{\substack{(n,W)=1\\\nu(n)=3}}L_R(n)f(n/X)
 =
 X\int_a^b f(u)
 \left[
 -\frac{Z k_\xi(u)}{L}
 +\frac{60+(4\log z+Z\log u)k_\xi(u)}{L^2}
 \right]du
 +O\left(\frac{X\rho}{L^2}\right).}
\tag{1}
$$

所有估计均匀于上述参数和权族。证明分三步。重复幂给出 60，互异素因子的平方根壳在有符号积分中消去到更低阶，中心域的小因子面给出 $4\log z$。以下各处对 $p,q,r$ 的求和只取普通素数。普通素数定理及 $\mu^2/\varphi$ 的余项采用[第 22 轮的明确输入](https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/SOURCE_NOTES.md)。

## 1. 重复幂的计数与真实权

对 $d$ 平方自由，记 $H_d(y)=d h_y^{(d)}/\varphi(d)$，$y<1$ 时为零。沿用[真实互素反演的 (5)–(7)](https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/critical/TRUE_LOCAL_INVERSION.md)，对本题活跃的 $d$ 和 $y\ge1$，

$$
 H_d(y)=\log y+c_S+u_d+O(y^{-1/4}),\qquad
 u_d=\sum_{p\mid d}\frac{\log p}{p}.
\tag{2}
$$

重因子源写成 $n=p^2q$，允许 $q=p$。**每个源恰好一次**，因为三因子整数只有一个素数可以达到二重。若 $p>X^{1/8}$，以 $O(L)$ 的绝对权估计所有相应的 $p^2$ 倍数，费用 $\ll X^{7/8} L$，包含全部 $p^3$。若 $z<p\le X^{1/8}$，支撑条件强制 $q\ge aX^{3/4}>R$，且 $p<R$。只有平方自由除数 $1,p$ 活跃。由 (2)，

$$
 L_R(p^2q)=h_R-H_p(R/p)
 =\log p\,(1-1/p)+O(X^{-3/32}).
\tag{3}
$$

内层互素条件可作另一核对。$h_R=h_R^{(p)}+h_{R/p}^{(p)}/(p-1)$，故准确权也等于 $h_R^{(p)}-h_{R/p}^{(p)}$。将 (2) 用于后者，主项仍为 $(1-1/p)\log p$，重复次数不额外乘二或除二。

用普通素数定理对 $q$ 部分求和，得到该部分主积分

$$
 X\int_a^b f(u)\sum_{z<p\le X^{1/8}}
 \frac{\log p\,(1-1/p)}{p^2(L+\log u-2\log p)}\,du .
$$

(3) 的误差至多 $O(X^{1-3/32})$，普通素数定理误差为 $O(Xe^{-c'\sqrt L})$。由 $\vartheta(y)=y+O(y e^{-c'\sqrt{\log y}})$ 部分求和，

$$
 \sum_{p>z}\frac{\log p}{p^2}=\frac{1+O(\rho)}{z},\quad
 \sum_{p>z}\frac{(\log p)^2}{p^2}\ll\frac{H}{z},\quad
 \sum_{p>z}\frac{\log p}{p^3}\ll z^{-2}.
$$

先将分母中的对数因子倒数换为 $L^{-1}+O((1+\log p)/L^2)$，再延长主和上限。总贡献为

$$
 \frac{X}{Lz}\int_a^b f(u)\,du+O(X\rho/L^2)
 =\frac{60X}{L^2}\int_a^b f(u)\,du+O(X\rho/L^2).
\tag{4}
$$

## 2. 互异源的局部互素修正

下文均假设 $n=pqr\in[aX,bX],\ z<p<q<r$。记 $Y=\log n,\ \eta=\log R-Y/2$，因而 $|\eta|\ll1$。在有限除数和中先作

$$
 L_R(n)=L_R^\circ(n)+
 \sum_{\substack{d\mid n\\d\le R}}\mu(d)u_d+\epsilon_n,
 \qquad L_R^\circ(n)=\sum_{d\mid n}\mu(d) h_{R/d}.
\tag{5}
$$

这里仍须支付 $\epsilon_n$ 和中间的带符号局部修正。若 $R/d\ge e^{16H}$，用 (2) 和 $d=1$ 的同式可将误差压到 $O(L^{-4})$。若 $1\le R/d<e^{16H}$，则 $h_{R/d}\ll H$，$d/\varphi(d)=1+O(1/z)$，并有
$$
 0\le h_y-h_y^{(d)}
 \le\sum_{p'\mid d}\frac{h_{y/p'}}{p'-1}\ll H/z,\qquad y=R/d .
$$
因此近壳每个误差为 $O(H/z)$，包含 $u_d\ll H/z$ 的费用。

**壳层计数。** 对任何固定 $C_1$，若某个真除数满足 $|\log d-Y/2|\le C_1 H$，则该除数或其补除数是素数 $p'$，位于 $\sqrt X\,e^{[-C_2 H,C_2 H]}$，其中 $C_2$ 固定。壳中素数倒数和为 $O(H/L)$。另两素数的乘积尺度为 $X/p'$，其较大素数至少为 $X^{1/5}$。计较大者再求较小者的倒数和，给出至多 $O(XH/(p'L))$ 个源。故壳层总数 $\ll XH^2/L^2$。于是

$$
 \sum_n|\epsilon_n|\ll X/L^4+XH^3/L^3 .
$$

同样的壳层计数允许将 (5) 的中项截断改为 $d<\sqrt n$，费用 $\ll XH^3/L^3$。若 $r>\sqrt n$，活跃除数为 $1,p,q,pq$，中项为零。若 $r<\sqrt n$，活跃除数为 $1,p,q,r$，中项为 $-(u_p+u_q+u_r)$，绝对值 $\ll(\log p)/p$。在这个中心域内

$$
 \sqrt n/p<q<\sqrt{n/p},\qquad q\ge n^{1/6}.
$$

给定 $p$ 后，$q$ 的素数倒数和 $\ll(1+\log p)/L$，再计 $r$，中项总绝对质量 $\ll (X/L^2)\sum_{p>z}(1+\log p)\log p/p^2\ll XH/L^3$。所以 (5) 归约为

$$
 \sum_n|L_R(n)-L_R^\circ(n)|\ll XH^3/L^3 .
\tag{6}
$$

此处求绝对值的对象是一个整数源内全部局部修正相加后的结果。

## 3. 真截断壳的有符号误差

写 $\Phi(t)=h_{e^t}$，$\delta_i=\log p_i-Y/2$，其中 $(p_1,p_2,p_3)=(p,q,r)$。定义

$$
 K_\eta(\delta)=\Phi(\eta+\delta)-\Phi(\eta-\delta)
       -\delta-(\eta+c_S)\operatorname{sgn}(\delta).
\tag{7}
$$

其对 $\delta$ 是奇函数，取 $\operatorname{sgn}(0)=0$。从 (2) 的 $d=1$ 情形以及负参数时 $\Phi=0$，一致有 $K_\eta(\delta)\ll e^{-|\delta|/4}$。这一步允许 $\Phi$ 在所有整数截断处的真实跳跃。

每个二素数除数与其补素数配对，$n>R$，故
$$
 L_R^\circ(n)=h_R+\sum_{i=1}^3
        \{\Phi(\eta+\delta_i)-\Phi(\eta-\delta_i)\}.
$$
由于 $\sum_i \delta_i=-Y/2$，$\sum_i\operatorname{sgn}(\delta_i)$ 在中心域为 $-3$，在外域为 $-1$。用 $h_R=\log R+c_S+O(X^{-1/8})$ 和 $\eta+c_S=k_\xi(n/X)+O(X^{-1/2})$，得到

$$
 L_R^\circ(n)=-2k_\xi(n/X)\,\mathbf1_{r^2<n}
 +\sum_{i=1}^3 K_\eta(\delta_i)+O(X^{-1/8}).
\tag{8}
$$

**缩小到最大的一个素数。** 先去掉所有 $|\delta_i|>16H$ 的项，按指数衰减总费用 $\ll X/L^4$。再将保留区间缩小到 $|\delta_i|\le T=\tfrac14\log z$。按第二节的壳层计数，新增绝对误差 $\ll XH^2 z^{-1/16}/L^2$。因 $q<\sqrt{n/p}$，$\delta_2<-\tfrac12\log p<-T$，故只剩 $\delta=\delta_3$。

若 $|\delta|\le T$ 且 $p<q$，则 $p^2<\sqrt n\,e^{-\delta}$，所以 $p\ll X^{1/4} e^{T/2}$。在 $p>X^{1/4}L^{-2}$ 的剩余范围，$p$ 的倒数和 $\ll H/L$。$r$ 的倒数和也 $\ll H/L$，而 $q=\sqrt n\,e^{-\delta}/p\ge X^{1/5}$。计 $q$ 给出这部分绝对费用 $\ll XH^2/L^3$。

**对称积分。** 现在 $z<p\le X^{1/4}L^{-2}$，$|\delta|\le T$。在整个 $u=n/X\in[a,b]$ 上，变换

$$
 q=\frac{\sqrt{Xu}}p e^{-\delta},\qquad r=\sqrt{Xu}\,e^\delta
$$

自动保证 $p<q<r$。因为 $q/p\ge\sqrt a\,L^4 e^{-T}$，$r/q=p e^{2\delta}\ge\sqrt z$。两变量均至少为 $X^{1/5}$。对每个固定 $p$，将 $q,r$ 的素数测度依次替换为 $dy/\log y$。该步的权是 $f(u)K_\eta(\delta)$ 以及壳层指示函数。每个单变量截面有界变差范数 $\ll H$，因为
$$
 \eta+\delta=\log(R/(pq)),\qquad
 \eta-\delta=\log(R/r)
$$
在任一变量上恒定或单调，壳内的 $\Phi$ 最大值 $O(H)$，符号函数最多一次跳跃，支撑条件和壳截断给出区间。故两次普通素数定理部分求和的总误差 $\ll XH^3 e^{-c'\sqrt L}$，其余变量按倒数和支付。这也包含真实等号端点。

雅可比为 $X/p$，所以主积分为

$$
 X\sum_{z<p\le X^{1/4}L^{-2}}\frac1p
 \int_a^b f(u)\int_{-T}^T
 \frac{K_\eta(\delta)}
 {(Y/2-\log p-\delta)(Y/2+\delta)}\,d\delta\,du,
 \qquad Y=L+\log u .
$$

固定 $u$ 后 $\eta$ 不依赖于 $\delta$。分母倒数减去其在 $\delta=0$ 时的值只改变被积权，常数部分积分因奇性严格为零。差值 $\ll |\delta|/L^3$，且 $\int|\delta K_\eta(\delta)|d\delta\ll1$，故整个主积分 $\ll XH/L^3$。综上，

$$
 \left|\sum_n f(n/X)\sum_i K_\eta(\delta_i)\right|
 \ll X\left(L^{-4}+\frac{H^2 z^{-1/16}}{L^2}+\frac{H^2}{L^3}\right)
 \ll X\rho/L^2 .
\tag{9}
$$

(9) 是有符号估计。若逐点取绝对值，最后的对称积分不再消去。

## 4. 合并

[中心域密度公式 (1)](center.md) 给任意上述权 $g$ 以

$$
 C_X[g]=X\int g(u)\left[\frac{J}{L}
 -\frac{J\log u+2\log z}{L^2}\right]du+O(X\rho/L^2),
 \qquad J=\frac Z2 .
$$

取 $g=-2 k_\xi f$，乘权后仍是统一有界变差族。代入 (8)，连同 (6)、(9) 得互异部分。再加 (4)，这就证明了 (1)。整个推导对单窗内固定的 $\xi$ 一致，未调用随层数增长的极限交换。
