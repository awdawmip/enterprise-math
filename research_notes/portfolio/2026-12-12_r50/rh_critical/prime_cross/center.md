# 有最小粗素因子限制的中心域密度

本篇既为[三因子二阶展开](arithmetic.md)提供输入，也处理[12 月 8 日自适应研究的式 (3.5)、附录 A.2](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/rh_x_dependent_cutoff_profile_cancellation_20261208/REPORT.md)中单列的互异中心和。在同一给定尺度 $X$ 使用同一 $z=(\log X)/60$。写 $L=\log X,\ H=1+\log L,\ \ell=\log u$。对支撑在 $[a,b]\subset(0,\infty)$ 且有统一有界变差范数的 $g$，定义

$$
 C_X[g]=\sum_{\substack{z<p<q<r\\r^2<pqr}}g(pqr/X).
$$

字母 $p,q,r$ 均指普通素数。令 $J=\pi^2/12$。下文证明存在与 $u$ 无关的实数 $e_1(z),e_2(z)\ll e^{-c\sqrt{\log z}}$，使

$$
\begin{aligned}
 C_X[g]&=X\int_a^b g(u)\,\mathcal D_z(L+\ell)\,du+O(Xe^{-c\sqrt L}),\\
 \mathcal D_z(Y)&=\frac{J}{Y}
  +\frac{-2\log z+2e_1(z)}{Y^2}
  +\frac{-2(\log z)^2+4e_2(z)}{Y^3}
  +O\left(\frac{H^3}{L^4}\right).
\end{aligned}
\tag{1}
$$

常数对固定窗和有界变差范数类一致，$c>0$ 可逐式减小。这里 $Y=L+O(1)$。

## 1. 只对两个大素数先积分

中心条件与次序强制 $p\le n^{1/3}$，$q>\sqrt n/p\ge n^{1/6}$，其中 $n=pqr$。固定 $p$，用[前驱列出的普通素数定理](https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/SOURCE_NOTES.md)和一维部分求和，依次将 $q,r$ 的素数计数测度换为 $dy/\log y$。对单个变量，支撑条件、排序与中心条件都是区间截断。固定其余变量积为 $m_0$ 时，误差为 $O((X/m_0)e^{-c\sqrt L})$。其余两变量各至多付 $O(H)$ 的倒数和，减小 $c$ 即吸收。此处没有要求 $p$ 是固定正幂大小。

在所得二重积分中，换元 $n=Xu,\ Y=\log n,\ \alpha=\log p/Y,\ \beta=\log q/Y$。则 $r=Xu/(pq)$，并且

$$
 \frac{dq\,dr}{\log q\log r}
 =\frac{X}{pY}\frac{du\,d\beta}{\beta(1-\alpha-\beta)} .
$$

所以 (1) 第一行成立，密度为

$$
 \mathcal D_z(Y)=\frac1Y\sum_{p>z}\frac{G_0(\log p/Y)}p,\qquad
 G_0(v)=\int_{\max(v,1/2-v)}^{(1-v)/2}
              \frac{d\beta}{\beta(1-v-\beta)}
 \quad(0\le v\le1/3),
\tag{2}
$$

对 $v>1/3$ 置 $G_0(v)=0$。这里 $G_0$ 是积分函数，与原观察 $G$ 区分。按照最小坐标位置和剩余两坐标次序分解单纯形，$\int_0^\infty G_0(v)dv/v=J$，恰为[前驱中心域积分 (5.2)](https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/critical/CRITICAL_HALF_COMPLETE_TRIPRIMES.md)。也可直接把一个指定坐标从 0 积到 $1/2$，其余两坐标不排序后除以 $3!$，得到
$$
 \frac13\int_0^{1/2}\frac{-\log(1-2v)}{v(1-v)}\,dv
 =\frac13\left(\zeta(2)+\frac{\zeta(2)}2\right).
$$

## 2. 对最小素数作有权部分求和

由 (2)，

$$
 G_0(v)=
 \begin{cases}
 -\log(1-2v)/(1-v),&0\le v\le1/4,\\
 \log((1-2v)/v)/(1-v),&1/4\le v\le1/3,\\
 0,&v\ge1/3.
 \end{cases}
$$

这是连续、分段光滑的函数。在 $v=0$ 附近，$G_0(v)=2v+4v^2+O(v^3)$。对所有 $v\ge0$，余函数 $J_0(v)=G_0(v)-2v-4v^2$ 满足 $|J_0(v)|\ll v^3,\ |J_0'(v)|\ll v^2$，在折点取单侧导数。远离零由分段式直接得到这些界。

令 $E(y)=\pi(y)-\operatorname{li}(y)$。将 (2) 的素数测度写为 $dy/\log y+dE(y)$。第一项贡献

$$
 \frac1Y\int_{\log z/Y}^{1/3}\frac{G_0(v)}{v}dv
 =\frac JY-\frac{2\log z}{Y^2}-\frac{2(\log z)^2}{Y^3}
 +O(H^3/L^4).
$$

定义 $e_i(z)=\int_{(z,\infty)}(\log y)^i\,dE(y)/y$，$i=1,2$，取有限上限的极限。用 $E(y)\ll y e^{-c\sqrt{\log y}}$ 部分求和，上端趋零，下端和导数项均为 $O(e^{-c'\sqrt{\log z}})$，其中 $c'>0$。定义的开下端保留了严格 $p>z$ 的约定。

$2v+4v^2$ 对 $dE$ 的贡献因此为 $2 e_1(z)/Y^2+4 e_2(z)/Y^3$。对余函数有

$$
 \left|\frac{d}{dy}\left(\frac{J_0(\log y/Y)}{y}\right)\right|
 \ll\frac{(1+\log y)^3}{Y^3 y^2}.
$$

再作同样的部分求和，包含开下端，并计入 (2) 外侧的 $1/Y$，误差为 $O(e^{-c'\sqrt{\log z}}/Y^4)$。这就得到 (1)。该额外的 $1/Y$ 精度来自 $G_0(0)=0$，不能用任意无权素数误差代替。

## 3. 零均值时的下一阶

若 $\int g=0$，记 $K_i=\int g(u)(\log u)^i\,du$。把 (1) 中 $Y=L+\log u$ 按 $1/L$ 展开，因所有 $e_i(z)$ 在同一窗内固定，得到

$$
 \boxed{
 C_X[g]=-\frac{J K_1 X}{L^2}
 +\frac X{L^3}\{4 K_1\log z+J K_2\}
 +o(X/L^3).}
\tag{3}
$$

更具体地，余项为 $O(XH^3/L^4+X e^{-c\sqrt{\log z}}/L^3)$。取
$$
 s=\log 2,\quad m=\tfrac52s-1,\qquad
 g(u)=\Omega_1(u)(\log u-m).
$$
这就是前述自适应笔记式 (3.5) 在中心 $x=X$ 的准确权，$K_1=2s(1-23s^2/12)>0$。故该笔记 (A.4) 预测的首系数 $-J K_1=-0.0902245199\ldots$ 成立。其模型余项 $O(X/L^3)$ 对真实 $S(X)=C_X[g]$ 过小，实际含有 $4 K_1 X\log z/L^3$。当 $z=L/60$ 时，$\log z$ 无界。上述判定只使用这一个中心的和。完整 $A_3$ 还须计入重复因子、真实互素修正和平方根壳。
