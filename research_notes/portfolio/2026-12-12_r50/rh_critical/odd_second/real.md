# 固定奇层的实变量二阶定理

保持[共同定义](../README.md)，$X=2^k,\ L=\log X,\ H=1+\log L,\ z=L/60$，$W=\prod_{p\le z}p$，$R=\lfloor e^\xi\sqrt X\rfloor$，$|\xi|\le C$。$f$ 的支撑在固定 $[a,b]\subset(0,\infty)$，具有统一有界变差范数。写

$$
 k_\xi(u)=c_S+\xi-\tfrac12\log u,\qquad
 d_m=[w^m]\frac{\sin\pi w}{\pi},\qquad
 \rho=e^{-c\sqrt{\log z}}
$$

其中 $c>0$ 可按需减小。对每个**固定**奇数 $j\ge3$，证明

$$
\begin{aligned}
 \sum_{\substack{(n,W)=1\\\nu(n)=j}}L_R(n)f(n/X)
 = X\int_a^b f(u)\left[
 \frac{d_j k_\xi(u)}L+
 \frac{60d_{j-2}+(4d_{j-2}\log z-d_j\log u) k_\xi(u)}{L^2}
 \right]du
 +O_j(X\rho/L^2).
\end{aligned}
\tag{1}
$$

常数还允许依赖 $a,b,C$ 和权族范数上界。此实变量证明使用[固定层的导数与壳计数](../fixed_odd.md)、[三因子互素反演和奇函数](../prime_cross/arithmetic.md)及[冻结输入](../sources.json)，不调用全层复标记展开。下面的 $O_j$ 只用于固定 $j$。特别地，任意固定的 $A$ 都有 $H^A/L\ll_A\rho$。

## 1. 截去小坐标后的导数积分

在正坐标和为 1 的单纯形上，令 $\alpha_S=\sum_{i\in S}\alpha_i$，
$$
 D_m(r,\alpha)=\sum_{S\subseteq[m]}(-1)^{|S|}\mathbf1_{\alpha_S<r},\qquad
 b_m(r,y)=\frac1{m!}\int_{\min\alpha_i>y}
          \frac{D_m(r,\alpha)}{\prod_i\alpha_i}\,d\alpha .
$$
消去一个坐标取测度。$m=1$ 时按点质量，在 $0<r<1,\ y<1$ 有 $b_1=1$。[小因子面估计及连续求导](../fixed_odd.md)给 $b_m(r,0)=c'_m(r)$，其中
$$
 c'_m(r)=[w^m]\frac{\sin\pi w}{\pi}
             \exp\left(w\log\frac{1-r}r\right).
$$
$m=2$ 时也成立，在 $r$ 接近 $1/2$ 且最小坐标足够小时 $D_2$ 恒为零。尤其 $c'_m(1/2)=d_m,\ c''_m(1/2)=-4d_{m-1}$。

令 $a_i>0,\ A=\sum_{i=1}^k a_i$，以
$$
 \Delta_{\mathbf a} b(r)=
 \sum_{S\subseteq[k]}(-1)^{|S|}
 b\left(\frac{r-\sum_{i\in S}a_i}{1-A}\right)
$$
表示固定这 $k$ 个坐标后子集求和产生的有限差分。$k=0$ 时取原函数。对光滑 $b$，在 $r$ 的固定小邻域及 $A$ 充分小时，$|\Delta_{\mathbf a} b|\ll_{k,b}\prod_i a_i$。因为这是在 $r/(1-A)$ 处以步长 $a_i/(1-A)$ 取 $k$ 次后向差分，可用 $k$ 次导数在相应小盒上的积分表示。对任意固定阶的 $r$ 导数同样成立。

对截去的面作容斥，固定 $k$ 个小坐标后将其余坐标按总和 $1-A$ 归一，得到
$$
 b_m(r,y)=\sum_{k=0}^{m-1}\frac{(-1)^k}{k!}
 \int_{(0,y]^k}\frac{\Delta_{\mathbf a} c'_{m-k}(r)}{1-A}
                 \prod_{i=1}^k\frac{da_i}{a_i}.
\tag{2}
$$
这里 $y<1/m$，$k=m$ 无贡献，测度与分母之比给出 $1/(1-A)$。组合系数由 $\binom mk(m-k)!/m!=1/k!$ 给出。原积分绝对收敛，逐个小坐标截面的子集和也由 $c'_{m-k}$ 的绝对可积公式计算，故容斥合法。有限差分界保证每个 $k\ge1$ 的积分及固定阶导数为 $O_m(y^k)$，常数允许依赖导数阶数。展开 $k=1$ 的项，在 $1/2$ 邻域有
$$
 b_m(r,y)=c'_m(r)-y\,c''_{m-1}(r)+O_m(y^2)\qquad(m\ge2),
\tag{3}
$$
并对任意固定阶 $r$ 导数保持相同的误差量级。这也计入了两个或更多小坐标同时出现的各个面，未按无符号体积将它们误作低阶。

## 2. 互异粗素数上的带符号计数

置 $U=\exp(H^4)$。本节允许辅助尺度 $X/U^2\le N\le X$，仍用原 $z,U$。设 $Y=\log(Nu)$，$u\in[a,b]$。对固定 $m\ge2$ 及同样的有界变差权 $g$，有
$$
\begin{aligned}
 &\sum_{\substack{n=\prod_{i=1}^m p_i\\z<p_1<\cdots<p_m}}
 g(n/N)\,
 D_m\left(\tfrac12,\left(\frac{\log p_i}{\log n}\right)_i\right)\\
 &\quad=N\int_a^b\frac{g(u)}Y
 \left[d_m+\frac{4d_{m-2}\log z}{Y}\right]du
 +O_m(N\rho/L^2).
\end{aligned}
\tag{4}
$$
这里 $d_0=0$。$m=1$ 时只留 $d_1=1$，由普通素数定理直接成立。

**固定小素数。** 分出 $k$ 个不超过 $U$ 的素因子，保留它们互异，按有序变量除以 $k!$。全为小素数不可能。对 $m-k$ 个大素因子，先允许重合再除以 $(m-k)!$，重复的额外费用至多 $O_m(N/U)$，因为源含某个 $p>U$ 的平方。对所有大变量依次用普通素数定理及一维部分求和。$D_m$ 的每个截面对单变量都是有限个区间指示函数的线性组合。大变量上的相对误差 $\ll e^{-c_0 H^2}$，其余变量的倒数和或积分各 $\ll H$。故总费用 $\ll_m N H^{m-1}e^{-c_0 H^2}$，小于任意固定次逆对数的尺度。

**固定 $u$ 后的积分。** 设 $p_i$ 是小素数，$a_i=\log p_i/Y,\ A=\sum_i a_i,\ y=\log U/Y$。大素数的坐标归一到和为 1。作乘积换元，$k$ 个小素数确定后相应贡献为
$$
 \frac{N}{k!\prod_i p_i}\int_a^b
 \frac{g(u)}{Y(1-A)}
 \Delta_{\mathbf a}\left[b_{m-k}\left(\,\cdot\,,\frac y{1-A}\right)\right](1/2)\,du.
\tag{5}
$$
这一步的 $1/(Y(1-A))$ 是大素数乘积对数的倒数。对 $\Delta$ 的所有项，$A$ 和下限 $y/(1-A)$ 相同。

由 (2)–(3) 对 $r$ 导数的一致界，$k\ge2$ 的有限差分为 $O_m(\prod a_i)$。利用 $\sum_{p\le U}(\log p)/p\ll\log U$，全部这些项在 (5) 的 $N g(u)/Y$ 因子内合计 $O_m(y^2)$。当 $k=1$ 时，有限差分连同 $1/(1-A)$ 为 $a_1 c''_{m-1}(1/2)+O_m(a_1 y)$。当 $k=0$ 时直接用 (3)。合计得到
$$
 d_m+\frac{c''_{m-1}(1/2)}Y
 \left(\sum_{z<p\le U}\frac{\log p}{p}-\log U\right)+O_m(y^2).
$$
普通素数定理在 $(z,U]$ 上部分求和给括号为 $-\log z+O(\rho)$。代入 $c''_{m-1}(1/2)=-4 d_{m-2}$，即得 (4)。$m=2$ 时 $c'_1$ 是常数，没有边界修正。

## 3. 平方自由源和互补除数壳

令 $n=p_1\cdots p_j$ 为互异源，$Y=\log n$，$\eta=\log R-Y/2$，$\delta_S=\sum_{i\in S}\log p_i-Y/2$。当 $\eta$ 有界时，以 $\Phi(v)=h_{e^v}$ 写
$$
 K_\eta(\delta)=\Phi(\eta+\delta)-\Phi(\eta-\delta)
         -\delta-(c_S+\eta)\operatorname{sgn}\delta .
$$
它是奇函数且 $\ll e^{-|\delta|/4}$。下面证明在有符号求和后
$$
 \sum_{\rm 互异源} f(n/X)L_R(n)
 =
 \sum_{\rm 互异源} f(n/X) k_\xi(n/X)D_j(1/2,\alpha)
 +O_j(XH^{j+2}/L^3).
\tag{6}
$$

**真实互素修正。** 与[三因子证明第二节](../prime_cross/arithmetic.md)同样，在 $R/d\ge e^{16H}$ 时以 $\log(R/d)+c_S+\sum_{p\mid d}\log p/p$ 的真实局部式比较 $h_{R/d}$，余项 $O_j(L^{-4})$。当 $1\le R/d<e^{16H}$，两者之差及局部项各 $\ll_j H/z$，因为 $d$ 至多有 $j$ 个粗素因子。由[两最大素因子计数](../fixed_odd.md)，$|\log d-Y/2|\le C_1 H$ 的源数至多 $O_j(XH^{j-1}/L^2)$。故此费用计入 (6)。同样可将局部项的截断换成 $d<\sqrt n$。

固定 $p\mid n$，它的局部系数是
$$
 -\frac{\log p}{p}\,
 D_{j-1}\left(\frac{Y/2-\log p}{Y-\log p},\beta\right)
$$
其中 $\beta$ 为 $n/p$ 的归一化对数坐标。若 $p>U$ 则权 $\ll_j L/U$。否则，$j-1$ 为偶数，且 $n/p$ 非平方，补集配对使 $D_{j-1}(1/2,\beta)=0$。有贡献必须有 $n/p$ 的子积 $d'$ 满足 $|\log d'-\tfrac12\log(n/p)|\le\tfrac12\log p$。这时两侧各有一个固定正幂大小的素因子。与上述壳计数相同，固定 $p$ 下源数
$$
 \ll_j \frac{X(1+\log p)H^{j-3}}{pL^2}.
$$
计入 $\log p/p$ 并用 $\sum_{p>z}(1+\log p)\log p/p^2\ll H/z$，就已支付全部局部项。这里只对源内已合并的局部系数取绝对值。

**互补除数。** 记 $p_S=\prod_{i\in S}p_i$。由于 $j$ 为奇数，
$$
\begin{aligned}
 \sum_S(-1)^{|S|}h_{R/p_S}
 &=\tfrac12\sum_S(-1)^{|S|}\{\Phi(\eta-\delta_S)-\Phi(\eta+\delta_S)\}\\
 &=(c_S+\eta)D_j(1/2,\alpha)
       -\tfrac12\sum_S(-1)^{|S|}K_\eta(\delta_S).
\end{aligned}
\tag{7}
$$
这里用了仿射项交错和为零以及 $\delta_S\ne0$。有 $c_S+\eta=k_\xi(n/X)+O(X^{-1/2})$。只须估计每个 $K_\eta$ 的带权和。

**对称壳积分。** 按所有有序互异素因子求和再除以 $j!$。$|\delta_S|>16H$ 的部分总共至多付 $O_j(X/L^4)$。其余部分 $S$ 及补集的对数比例之和各大于 $1/3$，两侧均非空。为了选取可用普通素数定理的两个变量且保留壳对称性，取分段线性函数 $\psi$，在 $[0,1/(4j)]$ 为零，$[1/(3j),\infty)$ 为 1，中间线性连接。对 $i\in S$ 赋权
$$
 \omega_i=\frac{\psi(\alpha_i)}
 {\max(1,\sum_{\ell\in S}\psi(\alpha_\ell))}.
$$
在壳内，这些权的和为 1。补集同样分配。取两侧各一个指标 $i,k$，乘对应的两个权再求和。被选素数 $p_i,p_k$ 均至少为 $X^{1/(5j)}$。放宽它们与其他变量及彼此的互异性，费用 $\ll_j X^{1-1/(5j)}$，由相应大素数平方的倍数计数得到。未选变量间仍保留原互异条件。

固定未选变量。对两个所选变量相继使用普通素数定理，每次单变量截面有界变差范数 $\ll_j H$。这是因为每个 $\alpha_\ell$ 在任一变量上单调，选取权的分母至少为 1，且 $\eta\pm\delta_S$ 各为一个除数的截断对数，单调或恒定。在壳内 $\Phi$ 最大为 $O(H)$，支撑及壳条件都是区间。因此全部替换误差至多 $O_j(XH^j e^{-c_j\sqrt L})$。

令 $d_0=\prod_{\ell\in S\setminus\{i\}}p_\ell,\ e_0=\prod_{\ell\in S^c\setminus\{k\}}p_\ell$，$Y=L+\log u$。换元
$$
 p_i=e^{Y/2+\delta}/d_0,\qquad p_k=e^{Y/2-\delta}/e_0
$$
的雅可比绝对值为 $X/(d_0 e_0)$。在 $[-16H,16H]$ 上，函数
$$
 B(\delta)=\frac{\omega_i\,\omega_k}{\log p_i\log p_k}
$$
按任一所选坐标不超过 $1/(4j)$ 时置零。其 Lipschitz 常数 $\ll_j L^{-3}$。分母两个对数在非零处均 $\gg_j L$，每个比例坐标随 $\delta$ 的导数绝对值至多 $1/Y$，权在零延拓边界连续。这里权函数可按负自变量时为零延拓，确保换元后在整段上有定义。对固定 $u$，$\eta$ 固定，故
$$
 \int_{-16H}^{16H}K_\eta(\delta)B(\delta)\,d\delta
 =\int_{-16H}^{16H}K_\eta(\delta)(B(\delta)-B(0))\,d\delta
 \ll_j L^{-3}.
$$
其余 $j-2$ 个变量的倒数和各为 $O(H)$。所以全部壳贡献 $\ll_j XH^{j-2}/L^3$ 加上述替换费用。至此证毕 (6)。用 (4) 取 $N=X,\ g=f k_\xi$，即得到 (1) 中除 $60d_{j-2}$ 以外的各项。

## 4. 重复幂如何传到前两层

若某个 $p>U$ 重复，直接以 $O_j(L)$ 的权和平方倍数计数支付 $O_j(XL/U)$。故只考虑重复素数都在 $(z,U]$ 的情形。若 $p^2\mid n$，根基上的子集配对给 $|L_R(n)|\ll_j1+\log p$，见[固定层证明第三节](../fixed_odd.md)。若 $p^3\mid n$ 或 $p^2q^2\mid n$ 且 $p\ne q$，除去这些小素数的幂后仍有固定正幂大小的素因子，若没有剩余素因子则支撑条件不可能。计一个最大素因子及其余变量的倒数和，费用至多
$$
 \ll_j\frac{XH^j}L
 \left[
 \sum_{p>z}\frac{1+\log p}{p^3}
 +\sum_{p>z}\frac{1+\log p}{p^2}\sum_{q>z}\frac1{q^2}
 \right]\ll_j XH^j/L^3.
$$

只剩唯一一个平方因子 $n=p^2m$，$z<p\le U$，$m$ 平方自由且 $p\nmid m$，含 $j-2$ 个粗素因子。设 $H_d(y)=d h_y^{(d)}/\varphi(d)$，小于 1 时取零。真实恒等式为
$$
 L_R(n)=\sum_{d\mid m}\mu(d)\left\{H_d(R/d)-H_{pd}(R/(pd))\right\}.
$$
除去存在 $d\mid m$ 满足 $|\log d-\tfrac12\log m|\le \log p+20H$ 的壳。在壳外，两个截断同时活跃当且仅当 $d<\sqrt m$，且活跃时 $R/(pd)\ge e^{16H}$。逐项局部反演，$d$ 中各素因子的修正精确相消。因此
$$
 L_R(n)=\log p\,(1-1/p)\,
 D_{j-2}\left(\tfrac12,\left(\frac{\log q}{\log m}\right)_{q\mid m,\ q\ {\rm prime}}\right)+O_j(L^{-4}).
\tag{8}
$$
$j=3$ 时 $m$ 为大素数，壳为空。$j\ge5$ 时壳内两侧各有固定正幂大小的素数，计数 $\ll_j X(\log p+H)H^{j-4}/(p^2L^2)$。两边的权各 $\ll_j1+\log p$，故总误差 $\ll_j XH^{j+1}/L^3$。在 (8) 主项求和时可允许 $p\mid m$，新增费用由上述立方倍数计数支付。

现在对 $m$ 调用 (4)，取 $N=X/p^2,\ g=f$。$Y=L+\log u-2\log p=L+O(H^4)$，所以积分主项为 $N d_{j-2}(\int f)/L+O_j(NH^4/L^2)$。每个 $n$ 的平方素因子唯一，组合归一化已经在 $m$ 的无序求和中。由
$$
 \sum_{z<p\le U}\frac{\log p\,(1-1/p)}{p^2}
 =\frac{1+O(\rho)}z
$$
得重复部分的主项为 $60d_{j-2}X(\int f)/L^2$，余项 $O_j(X\rho/L^2)$。这与第三节合起来证明 (1)。
