# 每个固定奇数层的下一项及真实算术误差

使用[主文的定义](README.md)。设 $0<a<b$、$C,M$ 固定，$|\xi|\le C$，$R=\lfloor e^\xi\sqrt X\rfloor$。令 $f$ 支撑于 $[a,b]$ 且 $\|f\|_\infty+\operatorname{Var} f\le M$。记 $H=1+\log L$，$k_\xi(u)=c_S+\xi-\tfrac12\log u$。对每个**预先固定**的奇数 $j\ge3$，

$$
\begin{aligned}
 \sum_{\substack{\nu(n)=j\\(n,W)=1}}L_R(n)f(n/X)
 &=\frac XL d_j\int_a^b f(u) k_\xi(u)\,du
   +O_{j,a,b,C,M}\left(\frac{XH^{j-1}}{L^2}\right),\\
 d_j&=(-1)^{(j-1)/2}\frac{\pi^{j-1}}{j!},\\
 \sum_{\substack{aX\le n\le bX\\ \nu(n)=j,\ (n,W)=1}} |L_R(n)|&\ll_{j,a,b,C} X/L .
\end{aligned}
\tag{1}
$$

常数不依赖于 $\xi,f$ 的具体选择。下面给出证明。用到的普通素数定理、$h_y$ 余项、真实互素反演与生成函数均列在[冻结输入清单](sources.json)。只有本节的 $j$ 固定。无限奇数层的直接算术估计另见[奇偶分解](parity.md)。

## 1. 导数与小因子面

在 $\alpha_i>0,\ \sum_i\alpha_i=1$ 的单纯形上取消去任一坐标的测度，写 $\alpha_S=\sum_{i\in S}\alpha_i$，并令

$$
 D_j(r,\alpha)=\sum_{S\subseteq[j]}(-1)^{|S|}\mathbf1_{\alpha_S<r},
 \qquad
 V_j(r,\alpha)=\sum_{S\subseteq[j]}(-1)^{|S|}(r-\alpha_S)_+ .
$$

有 $V_j(t,\alpha)-V_j(s,\alpha)=\int_s^t D_j(r,\alpha)dr$。直接以常数界 $2^j$ 除以 $\prod_i\alpha_i$ 会在边界发散。取最小坐标 $m=\alpha_i$，把含 $i$ 和不含 $i$ 的子集配对，可见 $D_j\ne0$ 必须有 $S\subseteq[j]\setminus\{i\}$ 满足
$$
 r-m\le\alpha_S<r .
\tag{2}
$$

当 $3/8\le r\le5/8,\ m\le1/8$ 时，$S$ 与剩余的 $T=[j]\setminus(S\cup\{i\})$ 总坐标都至少为 $1/4$。两者各取一个至少为 $1/(4j)$ 的坐标。消去 $T$ 中选取的坐标，$S$ 中选取的坐标只在长度至多 $m$ 的区间内积分，足以支付分母的 $m$。其余 $j-3$ 个坐标各从 $m$ 积到 1。枚举有限种选择可得

$$
 \int_{\min\alpha_i\le\delta}
 \frac{|D_j(r,\alpha)|}{\prod_i\alpha_i}\,d\alpha
 \ll_j\delta(1+|\log\delta|)^{j-3},\qquad 0<\delta\le1/8.
\tag{3}
$$

故可对 $D_j$ 先积分再对 $r$ 积分。去掉这些面后，随 $r$ 变化的间断面在单纯形中为零测集，支配收敛给出截去边界后积分的连续性。由 (3) 的一致性，完整积分也连续。于是 $c_j(r)=(j!)^{-1}\int V_j(r,\alpha)d\alpha/\prod_i\alpha_i$ 满足

$$
 \frac1{j!}\int\frac{D_j(1/2,\alpha)}{\prod_i\alpha_i}\,d\alpha
 =c_j'(1/2)
 =[w^j]\frac{\sin(\pi w)}{\pi}=d_j .
\tag{4}
$$

最后一步用前驱的生成函数 $(\sin(\pi w)/\pi)\int_0^r((1-t)/t)^w dt$。只需在 $w=0$ 附近提取固定阶系数。以下用 $D_j(\alpha)$ 表示 $D_j(1/2,\alpha)$。

## 2. 将真实系数还原到 $D_j$

对互异粗素数 $p_1,\ldots,p_j$，记 $n=\prod_i p_i\in[aX,bX]$，$Y=\log n$，$\alpha_i=\log p_i/Y$。对活跃除数 $d$，前驱的局部反演给

$$
 \lambda_d=\frac{\mu(d)d}{\varphi(d)}h_{R/d}^{(d)}
 =\mu(d)\left(\log(R/d)+c_S+\sum_{p\mid d}\frac{\log p}{p}\right)
 +O_j((R/d)^{-1/4}).
\tag{5}
$$

公式保留了内层互素条件。因 $j\ge2$，全部子集的仿射项交错和为零。改取补集给 $V_j(r,\alpha)=(-1)^j V_j(1-r,\alpha)$，所以奇数 $j$ 时 $V_j(1/2,\alpha)=0$。又 $\log R-Y/2=O(1)$，正部函数为 1-Lipschitz，故 $\sum_{d\mid n}\mu(d)(\log R-\log d)_+=O_j(1)$。连同 (5) 得 $|L_R(n)|\ll_j1$，此处及下文隐去固定窗和固定参数的依赖。

取 $T_0=L^{16}$，若某个真除数 $d\in[R/T_0,RT_0]$，将整个整数计入壳层，包括等号。指定 $d$ 的因子下标，分别在 $d$ 和 $n/d$ 中挑出一个最大素因子 $p,q$。两者都至少为 $X^{1/(3j)}$。固定其余素因子，先按 $n\asymp X$ 计 $q$，得到至多 $O_j(X/(pL\prod_{\rm 其余} p_i))$ 个。再计 $p$，因 $d$ 在壳层，$p$ 的可能区间端点之比至多 $T_0^2$，其素数倒数和为 $O_j((1+\log T_0)/L)$。这是 $\pi(y)\ll y/\log y$ 部分求和的直接结果。余下 $j-2$ 个素因子的倒数和各为 $O(H)$。故壳层源数至多

$$
 O_j(XH^{j-1}/L^2).
\tag{6}
$$

在壳层外，$d\le R$ 等价于 $d<\sqrt n$。在 $\log R$ 与 $Y/2$ 之间没有折点，故对数部分准确为 $(\log R-Y/2)D_j(\alpha)$。加上 $c_S$ 项，主式即 $k_\xi(n/X)D_j(\alpha)$，取整误差为 $O_j(X^{-1/2})$。各活跃尾至多 $O_j(L^{-4})$。全部互异源数由最大素因子法至多为 $O_j(XH^{j-1}/L)$。

对局部修正 $\sum_i\log p_i/p_i$，若指定的 $p_i\ge X^{1/(2j)}$，其系数为 $O(L X^{-1/(2j)})$。否则其余素因子仍有一个至少为 $X^{1/(2j)}$，对它计数后，指定素因子的倒数和变为 $\sum_{p>z}\log p/p^2\ll1/z$。总计至多 $O_j(XH^{j-2}/L^2)$ 加上可吸收的幂次小量。结合 (6)，

$$
 \sum_{\rm 互异源}
 \big|L_R(n)-k_\xi(n/X)D_j(\alpha)\big|
 \ll_j XH^{j-1}/L^2 .
\tag{7}
$$

## 3. 带重数的源

若 $p^2\mid n$，对数部分只看根基 $\operatorname{rad}(n)$ 的子集。将含 $p$ 与不含 $p$ 的项配对，各对绝对值至多为 $\log p$。其余项仍用 (5)，故 $|L_R(n)|\ll_j1+\log p$。当 $p>X^{1/4}$，即使用 $O_j(L)$ 的权和 $\sum_{p>X^{1/4}} bX/p^2$ 的计数，费用也只有 $O_j(X^{3/4}L)$。当 $z<p\le X^{1/4}$，$n/p^2$ 含重数有 $j-2$ 个素因子，至少一个是固定正幂尺度。计这个最大素因子、对其余 $j-3$ 个素因子取倒数和，得到

$$
 \sum_{\rm 重因子源}|L_R(n)|
 \ll_j X^{3/4}L+
 \frac{XH^{j-3}}{L}\sum_{p>z}\frac{1+\log p}{p^2}
 \ll_j \frac{XH^{j-3}}{L^2}.
\tag{8}
$$

这里允许过计，涵盖多个重复因子和高次素数幂。

## 4. 真实小因子和普通素数定理

令 $U=\exp(K H^2)$，$K$ 为充分大的固定常数。先在 $D_j(\alpha)\ne0$ 的源中计最小素数 $p\le U$ 的端部。由 (2)，其余因子有子积落在 $[\sqrt n/p,\sqrt n)$。该子积及余下因子之积均为 $X^{1/2+o(1)}$。固定 $p$，与 (6) 的两最大素数计数相同，只需把壳层的端点比换成 $O_{a,b}(p)$。于是总数至多

$$
 \ll_j \frac{XH^{j-3}}{L^2}
 \sum_{z<p\le U}\frac{1+\log p}{p}
 \ll_j \frac{XH^{j-1}}{L^2}.
\tag{9}
$$

这一步在真实素数上完成。下面所有素因子都大于 $U$。将对互异无序因子的求和改为所有有序因子求和再除以 $j!$。由于 $D_j$ 有界，新引入的重因子处至多付 $O_j(X/U)$。对每个素数变量用普通素数定理将 $d\pi(y)$ 换成 $dy/\log y$。固定其他变量后，每条子集不等式都给出一维区间或半直线，整个权 $f(n/X)k_\xi(n/X)D_j(\alpha)$ 有一致的有界变差范数。取绝对值后的 $|D_j|$ 也满足同样条件。

具体地，前驱的普通素数定理可粗化为 $\pi(y)-\operatorname{li}(y)=O(y e^{-c\sqrt{\log y}})$。在 $y\ge U$ 上取 $K$ 使指数因子至多为 $L^{-5}$。若其余因子之积为 $m$，部分求和误差为 $O_j(X L^{-5}/m)$。对其余的离散或连续变量依次取倒数和或积分，误差共 $O_j(XH^{j-1}/L^5)$。该估计也包含孤立端点。

最后作 $n=Xu,\ p_i=n^{\alpha_i}$ 的连续换元，准确测度为

$$
 \prod_{i=1}^j \frac{dp_i}{\log p_i}
 = \frac{X\,du}{L+\log u}\frac{d\alpha_1\cdots d\alpha_{j-1}}{\prod_i\alpha_i}.
$$

删去下限 $\alpha_i>\log U/(L+\log u)$，由 (3) 付 $O_j(XH^{j-1}/L^2)$。再用 $1/(L+\log u)=1/L+O(1/L^2)$ 和 (4)，结合 (7) 至 (9) 即得 (1)。用相同计数和 (3) 处理 $|D_j|$ 即得绝对质量界。

这里没有给增长的 $j$ 声明统一常数，也没有将固定层的余项直接相加到无穷。
