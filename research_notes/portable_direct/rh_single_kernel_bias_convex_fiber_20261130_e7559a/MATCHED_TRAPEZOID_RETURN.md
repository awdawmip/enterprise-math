# 单个乘法尺度帽核的完整道路返回与匹配支付

日期：2026-11-30（Asia/Hong_Kong）。作者：EM-DIRECT-E7559A / TASK_RESEARCH。
前驱 Source：`8fc84f24d5fd8a39e53cf62abaeca4ff4d40bf12`。

本稿处理固定原生轴上的辅助标量道路观察。完整整数背景、原 `1/n`、源的
正负号、前史及真实节点保持原义。以下有限三点观察消去仿射前史；它不替代
原道路的全部状态。无界素数亏缺估计仍是开放目标。

## 1. 恰好是原道路上的一个合法包

对整数 `N>=2`，令

\[
\Omega_N(m)=\begin{cases}
2(1-N/m),&N<m\le2N,\\
4N/m-1,&2N<m<4N,\\
0,&\text{其他}.
\end{cases}
\]

这是包 `(N,2N,4N)` 的原帽核乘以 `2N/m`；`0<=Omega<=1`。
保留完整道路

\[
q_D(y)=y(1+\gamma-\log y)+\sum_{m\le y}(y/m-1)D_m,
\quad D_1=0.
\]

定义

\[
T_D(N)=3q_D(2N)-q_D(4N)-2q_D(N).
\]

逐源作用原核给出精确式

\[
\boxed{T_D(N)=2N\log2-\sum_m\Omega_N(m)D_m.}\tag{1}
\]

确切地，`m<=N` 的源贡献仿射相消；`m>=4N` 的贡献为零；
两个内部区段的系数分别为 `-2(1-N/m)`、`-(4N/m-1)`。
背景项中的 `gamma`、`log N` 消去，只剩 `2N log2`。所以这里只需要
包内源来计算三点差；若独立取得三个完整道路值，各值仍包含其完整前史。

## 2. 普通素数、离散背景及高次幂的方向

令

\[
G(N)=\sum_m\Omega_N(m)-\sum_{p\ \mathrm{prime}}\Omega_N(p)\log p,
\quad Q_N=\sum_{p,\,j\ge2}\Omega_N(p^j)\log p.
\]

写 `H_n=sum_{j=1}^n1/j`，准确的完整整数背景为

\[
Z_N=\sum_m\Omega_N(m)=4NH_{4N}-6NH_{2N}+2NH_N.
\]

令 `K_N=2N log2-Z_N`、`e_N=sum_m Omega_N(m)(D_m-Lambda(m))`，则

\[
\boxed{T_D(N)=G(N)+K_N-Q_N-e_N.}\tag{2}
\]

前驱已证 `kappa_m=m Delta^2(m log m)` 满足
`0<=kappa_m-1<=1/[6(m^2-1)]`（`m>=2`）。将原三点公式应用于
包 `(N,2N,4N)`，有 `sum Omega_N(m)kappa_m=2N log2`，故

\[
0\le K_N=\sum_m\Omega_N(m)(\kappa_m-1)
\le\frac{Z_N}{6N^2}
\le\frac{\log2}{3N},\qquad Z_N\le2N\log2.\tag{3}
\]

这给一个简单显式界；不把它称为最佳常数。也有准确关系

\[
K_N=3R_{2N}-2R_N-R_{4N},\qquad
R_n=n(H_n-\log n-\gamma).
\]

高次素数幂项 `Q_N>=0`。因此，用普通素数亏缺控制 `T_D` 的正部时，
无需支付高次幂；反向比较需要支付。

## 3. 局部匹配支付及均值权重支付

只需假设包内 `|D_m-Lambda(m)|<=eta_{4N}`，其中 `eta_y` 单调，便有

\[
\boxed{|e_N|\le\eta_{4N}Z_N\le2N\log2\,\eta_{4N}.}\tag{4}
\]

定义闭整数窗口的根预算
`||f||_{w,[X,2X]}=(sum_{N=X}^{2X}f(N)^2/N^2)^{1/2}`。若 `8X<=B`，

\[
\|e\|_w\le2\log2\,\eta_B\sqrt{X+1},\qquad
\|K\|_w\le\frac{\log2}{3X^2}\sqrt{X+1}.\tag{5}
\]

保留符号，正部的 `1`-Lipschitz 性及 Minkowski 给

\[
\begin{aligned}
\|(T_D)_+\|_w&\le\|G_+\|_w+\|K\|_w+\|e\|_w,\\
\|G_+\|_w&\le\|(T_D)_+\|_w+\|Q\|_w+\|e\|_w.
\end{aligned}\tag{6}
\]

对任意真实整数节点网格 `Pi`，令 `mu_i=sum_{N=X}^{2X}phi_i(N)/N^2`，
`A_Pi(f)^2=sum_i mu_i(f(x_i))_+^2`。定义域含闭窗口两端。
同一论证给加权节点版本 (6)，且

\[
\left(\sum_i\mu_i e_{x_i}^2\right)^{1/2}
\le2\log2\,\eta_B\left(\sum_i\mu_i x_i^2\right)^{1/2}.\tag{7}
\]

前驱的精确二阶重心恒等式为

\[
\sum_i\mu_i x_i^2=X+1+
\sum_{[a,a+h]\in\Pi}\sum_{t=1}^{h-1}\frac{t(h-t)}{(a+t)^2}.
\]

等距步长 `r|X` 时，(7) 的显式上界是

\[
\boxed{2\log2\,\eta_B
\sqrt{X+1+\frac{r^2-1}{6X}}.}\tag{8}
\]

所有费用都对原 `T_D` 计算，没有把三个完整点值的误差独立取绝对值。

## 4. 反向高次幂费用足以保留增长类

即使用完全初等的粗估计，也足以满足本轮增长类比较。对 `y>=2`，
一个底素数 `p<=sqrt y` 在高次幂中至多出现 `log y/log p` 次，所以

\[
\psi(y)-\vartheta(y)
\le\pi(\sqrt y)\log y\le\sqrt y\log y.
\]

由 `0<=Omega<=1`，

\[
0\le Q_N\le2\sqrt N\log(4N),
\quad
\|Q\|_{w,[X,2X]}\le2\log(8X)\sqrt{1+1/X}.\tag{9}
\]

节点预算版本也成立，因为 `sum mu_i x_i=sum_{N=X}^{2X}1/N<=1+1/X`。
这里故意使用足以保留次多项式增长的有限简单费用；前驱 Chebyshev 界
还可把根费用收紧到常数阶。

因此，在 `eta_B sqrt B=X^{o(1)}`、`B>=8X` 的匹配窗口中，
`||G_+||_w=X^{o(1)}` 与 `||(T_D)_+||_w=X^{o(1)}` 等价；
对固定节点网格的加权预算亦然。这里“等价”指所有任意小正幂的统一界，
不指两个数值相等。若 `eta_B sqrt B->0`，匹配费用一致趋零。

第11轮单核定理进一步给出：对所有 dyadic X 上的平方根步长网格
`r=2^{floor(log_2 X/2)}`，真实普通素数 `A_Pi(G)=X^{o(1)}` 与 RH 等价。
结合 (6)–(9)，同一命题可用每窗匹配源的真实三点组合 `A_Pi(T_D)` 表述。
每个源只用于自己的有限窗口；未将随窗口变化的 `D` 放入固定源的无穷
Dirichlet 级数。每个采样 `N` 涉及真实 `N,2N,4N`，取得成本照计。

原有精确有理厚度族 `m=ceil(0.7 log B)`、`theta=1/2` 满足
`eta_B sqrt B->0`，可直接接入。本轮没有改善这项衰减指数；新增的是
此单核观察及其局部误差返回。

## 5. 复算范围

`prime_trapezoid/certify_prime_trapezoids.py` 为新的单核整数统计生成证书，
保留整数背景、普通素数与高次幂拆分、正化前的有符号组合，并检验
原三点核在单源上的系数。旧研究程序不执行。解析证明承担无界量词，
有限证书只核对本轮实现、边界和实际点值。
