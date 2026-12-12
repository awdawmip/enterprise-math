# 真实好集合上的重叠与永久表

## 一、对单个混合指数求均值

沿用[方向定义](rays.md)，仍给定所有 $\ell\le X^{1/5}$ 的种子。令 $\mathbb E_*$、$\Pr_*$ 表示对两个惰性大素数 $p,q$ 的实际好集合求平均。对任意一组 $m$ 条候选方向 $\Omega$ 写 $Y=\sum_{\omega\in\Omega}I_\omega$。

在 $\ell=p,q$ 处，设 $a_\ell^*=(\ell^5-1)/(\ell^6-1)$，$\theta_\ell$ 是实际好法线比例，$g_\ell(x)$ 是点 $x$ 在好法线下的命中概率。沿用[第 57 轮的射影关联恒等式](../../../portable_direct/20261118_fair_queue_6b0fba/fiftyseventh/balls.md)及[同轮下界式 (7) 至 (9)](../x6cm_global/lower.md)，
$$
\sum_x (g_\ell(x)-a_\ell^*)^2
=\frac{\ell^4(1-\theta_\ell)}{\theta_\ell (\ell^6-1)/(\ell-1)}
\ll1/\ell .
$$
这里 $\theta_\ell\ge123/128$。在两个射影空间中各自限制到 $m$ 个不同点，对常量和误差的交叉项及两个误差的乘积用 Cauchy–Schwarz。不同方向在每处的合并秩为二，故
$$
\begin{aligned}
\mathbb E_*Y&=m a_p^*a_q^*
\left(1+O\left(\sqrt{p/m}+\sqrt{q/m}+\sqrt{pq}/m\right)\right),\quad m>0,\\
\Pr_*(I_\omega=1)&\le \frac{(128/123)^2}{pq},\\
\Pr_*(I_\omega=I_{\omega'}=1)&\le
\frac{(128/123)^2}{p^2q^2}\quad(\omega\ne\omega').
\end{aligned}
\tag{1}
$$
未筛选时秩二通过概率为 $(\ell^4-1)/(\ell^6-1)<1/\ell^2$，限制好集合只在每块付一次比例倒数。这里对不同方向没有作独立假设。

对任一有序元组 $\boldsymbol b$，令 $\Omega$ 为通过全部乘数的小素数条件和半径的共同方向，$m=m(\boldsymbol b)$。它对 $U_{N,r}$ 的贡献为 $1_{\{Y>0\}}$。总有 $\Pr_*(Y>0)\ll m/(pq)$。对[下界构造](lower.md)所用元组，$m\gg pq\,u B^{-r-5}$，故式 (1) 中三项相对误差均一致趋零。又由[方向数上界](rays.md)有 $m\ll pq\,u$。因 $u\le1$，
$$
\Pr_*(Y>0)\ge\frac{(\mathbb E_* Y)^2}{\mathbb E_*Y^2}
\gg\frac{m/(pq)}{1+m/(pq)}
\gg\frac{m}{pq}.
$$
故[几何命题](rays.md)给出
$$
\mathbb E_* U_{N,r}
\asymp_{r,H}\mathbb E_* \sum_\omega w_\omega^r I_\omega
\asymp_{r,H} u\,\Psi_r(B,d).
\tag{2}
$$
中间量计数每个命中的不同方向，即使某些标签筛后对应同一事件，也由式 (1) 的交界控制。最左量已经对每个元组去重。

## 二、允许多个方向时的上界

每个已命中乘数选一条命中方向。若一个被 $T_N^r$ 计入的元组未被 $U_{N,r}$ 计入，必有一对位置所选方向不同。故对 $r\ge2$ 逐表有
$$
0\le T_N^r-U_{N,r}
\le\binom r2 B^{r-2}\sum_{\omega\ne\omega'}
w_\omega w_{\omega'} I_\omega I_{\omega'}.
$$
右端对方向取有序对。由式 (1) 和 $D_1=\sum_\omega w_\omega\ll pq\,u B$，右端条件均值 $\ll_r u^2 B^r$。下界另可用 Jensen 不等式 $\mathbb E_* T_N^r\ge (\mathbb E_* T_N)^r\gg (uB)^r$。因此
$$
u\Psi_r(B,d)+(uB)^r
\ll_{r,H}\mathbb E_* T_N^r
\ll_{r,H}u\Psi_r(B,d)+u^2 B^r .
\tag{3}
$$
$r=2$ 时进一步有 $\mathbb E_*[T_N(T_N-1)]\asymp_H uB L_B+(uB)^2$，只要求 $B$ 趋于无穷。因为此时 $\mathbb E_*T_N\asymp uB$ 相对二阶量为低阶。小窗口不能随意作该扣除，例如 $B=1$ 的阶乘二阶矩恒为零。

## 三、六阶的局部乘积对余因子求平均

对 $\ell\nmid 7d$，$a_\ell(d)=f_\ell-1$。确实，$\ell M(d)$ 总满足 $M(d\ell^{f_\ell})$，因为新要求是 $P_\ell$。若 $f_\ell>1$，下一层在 $P_\ell/P_\ell^2$ 还需消去一个非零线性泛函，而 $\ell M(d)$ 满射到整个商。后者由 $\ell$ 在该素理想处不分歧，乘 $\ell$ 诱导 $\mathcal O/P_\ell\to P_\ell/P_\ell^2$ 的同构，且 $M(d)$ 含 $d\mathcal O$ 得到。若 $f_\ell=1$，下一层要求落在 $P_\ell^2$，同样不能自动成立。$f_\ell=6$ 时也可直接用指数比较。

模七六个可逆类的 $f_\ell$ 分别取 $1,2,3,3,6,6$，故由[模七 Mertens 估计](../x6cm_global/model.md)
$$
P_0(B):=\prod_{\substack{\ell\le B\\\ell\ne7}}
(1+(f_\ell-1)/\ell)\asymp L_B^{5/2}.
$$
此处 $P_0$ 为比较乘积，未使用指数零的格。由 $0\le a_\ell(d)\le5$，
$$
\prod_{\ell\mid d}(1+5/\ell)^{-1}
\le \frac{P_d(B)}{P_0(B)}
\le 2\prod_{\ell\mid d}(1+5/\ell).
$$

给定 $p,q$，令 $Z=X/(pq)$，平方自由的 $Z\le d<2Z$ 有 $\asymp Z$ 个。上界所需的六次幂平均有界，因为
$$
\sum_{d<2Z}\prod_{\ell\mid d}(1+5/\ell)^6
\le 2Z\prod_\ell\left(1+\frac{(1+5/\ell)^6-1}{\ell}\right)\ll Z .
$$
展开成平方自由约数的非负和即可。由同一上界，至少一半可选 $d$ 上此乘积六次幂为 $O(1)$，此时下界也与 $P_0(B)$ 可比。故对每种给定小种子选择，
$$
\sum_{\substack{Z\le d<2Z\\ d\ \text{平方自由}}} P_d(B)^6
\asymp Z L_B^{15}.
$$
由此产生总指数 $58+15=73$。对 $p,q$ 求和用[混合族的正密度证明](../x6cm_global/lower.md)，即得[定理一](README.md)的条件均值结论。

## 四、同一张永久表

在 $\mathcal A_k$ 上，对 $U_{N,r}$ 或 $T_N^r$ 的和，给定所有 $\ell\le X^{1/5}$ 后，任两个不共享大素数的不同起点条件独立。各项在 $[0,B^r]$，因此任一总和的条件方差至多
$$
B^{2r}\sum_{\ell>X^{1/5}}(2X/\ell)^2
\ll B^{2r} X^{2-1/5}.
$$
每个起点都含这样的大素数，故对角项已包含。取偏差 $X k^{-H-2}$，Chebyshev 上界为 $O(k^{2rH+2H+4}X^{-1/5})$。对 $B,u$ 取二次幂网格，$u\le1$，允许将 $H$ 加一以便夹住两端。每个 $k$ 网格点数 $O_H((1+\log k)^2)$，故概率可求和。各量随 $B,u$ 单调，理论尺度在相邻点上可比。由 Borel–Cantelli 及对所有 $r,H$ 的可数交，得到几乎处处的同时结论。对固定 $r$ 的条件均值还可随给定的表变化，但上述比较常数可取一致。
