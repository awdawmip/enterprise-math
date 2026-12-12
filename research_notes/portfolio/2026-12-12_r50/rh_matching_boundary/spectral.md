# 从移动极点到逐点一致展开

假设 RH，沿用[主文](README.md)。令 $J(y)=\mathcal E_{\bf h}(y)/B$，$p=\prod h_i$。这里 $J$ 随 $U$ 而变。固定 $0<\eta_0<1$。对任一 $\mathbf A\to\mathbf a$ 的子列，本节证明
$$
\boxed{\displaystyle
e^{-Uu/2}J(e^{Uu})
=\sum_\lambda e^{i\lambda Uu}
\frac{v_{m_\lambda,\mathbf a}(u)}{\rho_\lambda(\rho_\lambda-1)}
+o(1)\qquad(\eta_0\le u\le1).
}\tag{5}
$$
误差在该区间一致，级数绝对一致收敛。允许各 $a_i$ 同时或分别为 0、有限正数、无穷大，及任意碰合。未把不同节点来源视为独立。

## 1. 导数尾界

采用[变换 (4)–(7)](../rh_transfer/transform.md)的记号。用 $\mathcal D=(L-\mathrm{ev}_0)/p$，$Z_a(s)=\zeta(s)/\zeta(s+a)$，$g_a(s)=(Z_a(s)-1)/a$。下标 $a=0$ 用极限值。$L$ 精确校准 $d,C$，故两个漂移项在差中全消。由初始 Dirichlet 级数，$\Re s>1$ 上
$$
\widehat J(s)=\int_1^\infty J(y)y^{-s-1}dy
=\frac{\prod_i(h_i+1/U)}{s(s-1)}
\sum_{j=1}^k b_j g_\cdot(s)[0,h_1,\ldots,h_j].
\tag{6}
$$
因为 $p/B=\prod_i(h_i+1/U)$，没有额外阶数。$b_j$ 一致有界且 $b_k\to(-1)^{k+1}$。右边在 $\Re s>1/2$ 解析，$s=1$ 按完整组合取可去值。

以下取 $s=1/2+1/U+it$，$H=2+|t|$，
$$
r=U^{-1}+\min(1,\operatorname{dist}(t,\{\lambda\})).
$$
约定 $U\ge16,\ h_k\le1/16$。对 $0\le a\le h_k$ 有
$$
|Z_a(s)|\ll H^{1/4},\qquad
|\partial_s^e\partial_a^j Z_a(s)|
\ll_k \frac{H^{1/4}(\log(2H))^{j+e}}{r^e(r+a)^j}
\quad(0\le e\le1,\ 0\le j\le k+1).
\tag{7}
$$

细证如下。$\xi(s)=s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)/2$ 的 Hadamard 乘积在 RH 下按 $\pm\lambda$ 配成常数乘 $\prod_{\lambda>0}(1+(s-1/2)^2/\lambda^2)^{m_\lambda}$。偶性去掉一次指数，$\xi(1/2)\ne0$。每对距离的乘积随实部在 $1/2$ 右侧递增，故 $|\xi(s)/\xi(s+a)|\le1$。剩余 Gamma 与多项式之比由 Stirling 公式为 $O(H^{a/2})$，有界高度用紧性。

在 $s_*=2+it$，由 Gamma 导数与 Euler 积有 $\xi'/\xi(s_*)=O(\log(2H))$。其实际实部为各 $\rho_\lambda$ 的 $m_\lambda(3/2)/((3/2)^2+(t-\lambda)^2)$ 之和，因此任意单位区间上按重数计仅 $O(\log(2H))$ 个零点。比较 $s+a$ 与 $s_*$ 处的对数导数，距离 $|t-\lambda|>1$ 的差按每个零点 $O((t-\lambda)^{-2})$ 可求和。近处则 $|s+a-\rho_\lambda|\gg r+a$。更高阶对数导数直接绝对求和。减去基本因子和 Gamma 对数导数可得
$$
|(\partial_s)^j\log\zeta(s+a)|\ll_j
\log(2H)/(r+a)^j\qquad(j\ge1).
$$
这里实部远离 1，有限高度也成立。对 $Z_a$ 反复求导时，所有 $a$ 导数只打在分母上，至多一个 $s$ 导数可能打在分子上，得到 (7)。

注意 $g[0,h_1,\ldots,h_j]=Z[0,0,h_1,\ldots,h_j]$。用 Hermite–Genocchi 单纯形公式，这是 $Z^{(j+1)}$ 在节点凸组合处的积分，体积 $1/(j+1)!$。估计其分母时，把 $h_i>r$ 的坐标缩放为原坐标的 $h_i/r$ 倍，其余坐标的积分长度至多 1。若共 $l\le j$ 个坐标被缩放，可以用
$\int_{\mathbb R_+^l}(1+x_1+\cdots+x_l)^{-j-1}dx<\infty$ 控制。故
$$
|\partial_s^e g_\cdot[0,h_1,\ldots,h_j]|
\ll_k
\frac{H^{1/4}(\log(2H))^{j+1+e}}
{r^{1+e}\prod_{i\le j}(r+h_i)} .
$$
各 $h_i+1/U\le h_i+r$，剩余因子有界。代回 (6)，
$$
|\partial_s^e\widehat J(s)|
\ll_k H^{-7/4}(\log(2H))^{k+2}\, r^{-1-e}
\quad (e=0,1).
\tag{8}
$$
单位区间上 $\int r^{-2}dt\ll U\log(2H)$，因为 $r^{-2}$ 可由 1 和邻近零点的 $(U^{-1}+|t-\lambda|)^{-2}$ 之和控制。特别有
$$
\frac1U\int_{|t|>M}|\widehat J'(s)|dt
\ll_k (1+M)^{-3/4}(\log(4+M))^{k+3}.
\tag{9}
$$
整个估计不含间距常数。

## 2. 固定零点的局部极限

固定 $\rho=\rho_\lambda$，重数 $m$。置 $s=\rho+w,\ w=z/U$，$z$ 在 $\Re z>0$ 的任意固定紧集上。写 $\zeta(\rho+w)=w^m b(w)$，$b$ 局部解析非零。则
$$
g_a(s)=-\sum_{\ell=0}^{m-1}\frac{w^\ell}{(w+a)^{\ell+1}}
+\left(\frac{w}{w+a}\right)^m
\frac{b(w)/b(w+a)-1}{a}.
$$
末分式联合解析且有界。后一项的 $a$ 方向 $j$ 阶导数
$\ll_{\rho,k} U^{-m}(U^{-1}+a)^{-m-j}$，常数也依赖 $z$ 紧集。用 $j$ 维差商单纯形积分和上节同样的缩放，差商
$\ll_{\rho,k}\prod_{i\le j}(h_i+1/U)^{-1}$。乘 (6) 的前因子再除 $U$ 后趋于 0。

前一项中，$(w+a)^{-1}$ 的 $j$ 阶差商为 $(-1)^j/[w\prod_{i\le j}(w+h_i)]$，其余分式对 $w$ 求 $\ell$ 次导数再乘 $(-w)^\ell/\ell!$。代入 $w=z/U$，该部分乘 $\prod_i(h_i+1/U)/U$ 恰给出
$$
(-1)^{j+1}\prod_{i>j}(h_i+1/U)\ V_{m,(A_1,\ldots,A_j)}(z).
$$
$V$ 的定义对任意节点个数一致。每个 $(1+A_i)/(z+A_i)$ 在紧集上一致趋于相应极限，包含 $A_i\to\infty$。故只有 $j=k$ 存活，符号与 $b_k$ 的极限相消。得到局部一致极限
$$
\frac{\widehat J(\rho+z/U)}U\to
\frac{V_{m,\mathbf a}(z)}{\rho(\rho-1)},\qquad
\frac{\widehat J'(\rho+z/U)}{U^2}\to
\frac{V'_{m,\mathbf a}(z)}{\rho(\rho-1)} .
\tag{10}
$$
第二个式子由第一个式子和 Cauchy 导数公式推出。

## 3. 一次分部积分给出一致性

对每个固定 $U$ 和互异厚度，(6) 可由 2 线移到 $1/2+1/U$ 线作逐点逆变换。连续斜坡的初始变换在 2 线上绝对可积。移线时高处的整个闭带由完成因子比和 Stirling 估计有 $Z_a\ll H^{1/4}$，$a=0$ 处 $g_0=-\zeta'/\zeta\ll_U\log(2H)$，可逐个固定权重控制水平边。不需要这些移线中间量对间距统一。落到目标线再用 (8)。对 $u>0$ 分部积分得
$$
e^{-Uu/2}J(e^{Uu})
=-\frac{e^u}{2\pi Uu}\int_{\mathbb R}
\widehat J'(1/2+1/U+it)e^{itUu}\,dt .
\tag{11}
$$
边界项由 (8) 为零。

先截取有限高度，端点避开各零点。离开固定的互不相交的小邻域，(8) 使积分乘 $1/U$ 后趋零。每个零点的邻域内取 $t=\lambda+x/U$，则 (8) 使 $U^{-2}|\widehat J'|\ll_\lambda (1+|x|)^{-2}$。取 (10) 的导数极限，由支配收敛得到 $L^1(dx)$ 收敛。逆变换后对 $\eta_0\le u\le1$ 一致。因 $V'$ 是 $-u v(u)$ 的 Laplace 变换，(11) 中的负号和 $u$ 正好消去。

最后核查极限级数。设 $\Re z=1$，在 $f_{\mathbf a}$ 中列出所有有限节点并另加 0。按 Leibniz 公式，
$(-z)^\ell f^{(\ell)}/\ell!$ 等于 $f$ 乘一个和，求和项为 $\prod_i (z/(z+a_i))^{d_i}$，其中 $\sum_i d_i=\ell$，包括新增 0。每个比值模长至多 1，导数模长至多 $1/|z|$，并有 $|f|\le1/|z|,\ |f'|\le(k+1)/|z|^2$。项数至多 $\binom{\ell+k}k$。故
$$
|V'_{m,\mathbf a}(1+ix)|\ll_k m^{k+2}/(1+x^2).
$$
这也证明 $v_{m,\mathbf a}(u)$ 在 $[\eta_0,1]\times[0,\infty]^k$ 连续且 $\ll_{k,\eta_0} m^{k+2}$。由单位区间零点计数与 $m_\lambda\ll\log(2+|\lambda|)$，(5) 的级数绝对一致收敛。配合 (9) 即完成逐点一致近似的证明。
