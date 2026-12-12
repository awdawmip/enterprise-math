# 随窗口增长的完整因子层及带符号真尾

对应 [RS-RH-GROWING-FACTOR-LAYERS-20261212](../../../../research_tasks/RS-RH-GROWING-FACTOR-LAYERS-20261212.md)（TP2-FADB0129CE58C035411F）。沿 EM-DVR-3EFD0A 保存知情作者证据。只用 P000 固定轴的辅助标量读数和普通算术，保留原窗口、端点和粗源。本文没有独立审查、任务结案或 RH 结论。

**更强结论。** 本文先用初等分层法证明题设测试对。[完整生成函数](all_orders.md)和[带符号门槛](tail.md)再给出全层绝对偏差首常数 $7.2166980790883435\ldots$、逐层绝对真尾和更短的取整临界点。可取 $J=\lfloor 2\ell/\log\ell\rfloor$ 与 $\eta=7.217\ell/L$，其中 $L=\log X,\ \ell=\log L$。两条证明可分别阅读。

## 1. 量词、输入和结果

取 $X=2^k,\ L=\log X,\ \ell=\log L,\ s=\log2,\ r=2/3,\ z=L/60$。
同一窗口内固定 $R=\lfloor X^r\rfloor$ 和 $W=\prod_{p\le z}p$。
下文的 $x=Xt$ 遍历 $1/2\le t\le2$，所有界对这个闭区间一致。
写 $\Omega_x(n)=\Omega_1(n/x)$，其中

$$
 \Omega_1(v)=
 \begin{cases}
  2-2/v&1<v\le2,\\
  4/v-1&2<v<4,\\
  0&\text{其余}.
 \end{cases}
$$

它的变差为 2，积分为 $2s$。记

$$
 h_y^{(d)}=\sum_{m\le y,(m,d)=1}\frac{\mu^2(m)}{\varphi(m)},\quad
 h_y=h_y^{(1)},\quad L_R(n)=
 \sum_{d\mid n,\ d\le R}\frac{\mu(d)d}{\varphi(d)}h_{R/d}^{(d)}.
$$

$\nu$ 含重数。按[固定层报告](https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/REPORT.md) (1.1)–(2.2) 取

$$
 A_j(x)=\sum_{\nu(n)=j,(n,W)=1} L_R(n)\Omega_x(n),\quad
 P(x)=\sum_p(h_R-\log p)\Omega_x(p),\quad F=P+\sum_{j\ge2}A_j .
$$

用消去最后一个坐标的测度写 $\Delta=\{\alpha_i>0,\sum\alpha_i=1\}$，并令

$$
 V_j(a;\alpha)=\sum_{S\subseteq[j]}(-1)^{|S|}
 (a-\sum_{i\in S}\alpha_i)_+,\qquad
 c_j(a)=\frac1{j!}\int_\Delta \frac{V_j(a;\alpha)}{\prod_i\alpha_i}\,d\alpha .
$$

取 $c_1(a)=a$（$0<a<1$），$c_j=c_j(r)$。
以下 $C,c>0$ 是绝对常数，可逐行改变。证明的主要估计是对每个整数 $2\le J\le\ell/3$，

$$
 D_J(t):=\sum_{j=2}^J\left|A_j(x)/x-2s c_j\right|
 \ll \frac{(1+\ell)^8}{L}\sum_{h=0}^J\frac{(2(\ell+C))^h}{h!}
       +e^{-c\ell^{3/2}}. \tag{1}
$$

再令 $\tau=\sqrt{\pi^2+s^2},\ K=2/(3\pi)$。对任意 $q>1$ 有

$$
 \left|\sum_{j>J}A_j(x)/x\right|
 \le D_J(t)+ 2s\frac{q+Ke^{\tau q}}{(q-1)q^J}+O(1/L). \tag{2}
$$

因此对一切充分大的 $X$，任务要求的左端（先加两项再取上确界）可取

$$
 \boxed{\quad J=\left\lfloor\frac{2\ell}{\log\ell}\right\rfloor,\qquad
 \eta=L^{-1+20\log\log\ell/\log\ell}.\quad} \tag{3}
$$

还可取 $J=\lfloor\ell/3\rfloor,\ \eta=L^{-1/16}$。第二对的层数更长，误差较松。
这里只用素数定理、固定层报告的 $h_y$ 估计和[系数生成函数](https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/generating/COMPLETE_LAYER_GENERATING_FUNCTION.md)。不对固定层的 $o_j(1)$ 作对角化。

## 2. 真实互素权和重复因子

对 $1\le y\le R$ 用 $h_y=\log y+c_S+O(y^{-1/4})$，
$c_S=\gamma+\sum_p\log p/(p(p-1))$。这是固定报告 §2 的标量输入。
对 $\nu(n)=j\le J$ 的粗数，平方自由 $d\mid n$ 满足

$$
 d/\varphi(d)\le e^{2j/z}=1+O(j/z),\qquad
 0\le h_y-h_y^{(d)}\le\sum_{p\mid d}\frac{h_{y/p}}{p-1}\ll j L/z .
$$

这里 $y/p<1$ 时取空和。故每一除数项以 $\mu(d)(\log R-\log d)_+$ 替换的代价为 $O(1+j)$，含 $d=R$。令
$B_a(\mathbf u)=\sum_{S\subseteq[a]}(-1)^{|S|}(\log R-\sum_{i\in S}\log u_i)_+$。
若 $\mathbf p^*$ 是 $n$ 的 $a$ 个**不同**素因子，则

$$
 L_R(n)=B_a(\mathbf p^*)+O((1+j)2^j),\qquad
 |B_a(\mathbf u)|\le 2^{a-1}\min_i\log u_i \quad(u_i\ge1).
 \tag{4}
$$

后一式将含最小下标和不含它的项两两配对，只用截断函数的 Lipschitz 常数 1。
第一式只在活跃区间 $X/2<n<8X$ 使用。

把每个 $A_j$ 的主和改为

$$
 T_j=\frac1{j!}\sum_{p_1,\ldots,p_j>z}
 B_j(\mathbf p)\,\Omega_x(p_1\cdots p_j).
$$

有重复时这个表达式**允许**重复位置。相对于每个整数，它的权为 $1/\prod_p v_p(n)!\le1$，与真实除数权分别估计。若 $p^2\mid n$，式 (4) 在两边都可用 $\log p$ 控制最小值。因此 $j=2,\ldots,J$ 合起来，这类整数在 $A_j$ 及 $T_j$ 两边的绝对总贡献至多

$$
 C 2^J X\sum_{p>z}\frac{\log p+1+J}{p^2}\ll 2^J X/z . \tag{5}
$$

末步用 $\vartheta(y)\ll y,\ \pi(y)\ll y/\log y$ 和 $J\ll\log z$。若逐层都用 $O(2^j L)$ 的粗界会丢失这里的 $L^{-1}$。

其余整数有恰好 $j!$ 个排列。令 $H=\ell+C\ge1$ 大到支配 $\sum_{p\le8X}1/p$ 及 $\int_2^{8X}dv/(v\log v)$。选一个最大素因子 $q$，其余乘积为 $m$。若可行，则 $8X/m\ge q\ge(X/2)^{1/j}$，故 $q$ 的选择至多 $CjX/(mL)$。最大值有 $j$ 个位置。由 (4)，第 $j$ 层平方自由部分的误差至多

$$
 C\frac XL \frac{2^j(1+j)j^2}{j!} H^{j-1}. \tag{6}
$$

## 3. 小素因子面及内部换元

令 $B=\exp(\ell^3)$，最终有 $z<B<(X/2)^{1/J}$。在 $T_j$ 中分出最小素因子 $p\le B$ 的部分。选定最小和最大位置，以 (4) 和相同的最大因子计数，所付绝对值至多

$$
 C \frac X L\frac{2^j j^2(j-1)}{j!}\,
 \sum_{p\le B}\frac{\log p}{p} H^{j-2}
 \ll \frac X L\frac{2^j j^3}{j!}\ell^3 H^{j-2}. \tag{7}
$$

其余部分逐个将 $p_i>B$ 换为 $du_i/\log u_i$。固定其余变量乘积 $m$，有效区间是 $(B,\infty)\cap (x/m,4x/m)$。每个截断线性项作为剩余变量的函数单调且至多 $\log R$，与 $\Omega_x$ 相乘后总变差和上确界的和 $\ll L$。由经典零点自由域所给
$\pi(v)-\operatorname{li}(v)\ll v e^{-c\sqrt{\log v}}$，部分求和的端点和积分总误差
$\ll (X/m)2^j L e^{-c\ell^{3/2}}$。有 $j$ 次替换，其他变量无论素数或连续积分，其倒数质量都至多 $H$。故归一化前本层误差为

$$
 \ll X L e^{-c\ell^{3/2}}\frac{j 2^j H^{j-1}}{j!}. \tag{8}
$$

令 $v=\prod_i u_i,\ Y=\log v,\ \alpha_i=\log u_i/Y$。在对数坐标中 Jacobian 为 $Y^{j-1}$，因此

$$
 \prod_i\frac{du_i}{\log u_i}=\frac{dv}Y\frac{d\alpha}{\prod_i\alpha_i},
 \quad B_j(\mathbf u)=Y V_j(\log R/Y;\alpha).
$$

所得内层积分的域为 $\min\alpha_i>\ell^3/Y$。
由于 $\log R=rL+O(1/R)$ 且 $Y=L+O(1)$，将参数换成 $r$ 产生至多 $C2^j/L$ 的逐点误差。选最大坐标消去它，倒数因子最多为 $j$，另有 $j$ 种选择。每个自由坐标的倒数积分至多 $\log(Y/\ell^3)\le H$，故全部误差

$$
 \ll \frac X L \frac{2^j j^2}{j!}H^{j-1}. \tag{9}
$$

最后把单纯形补全。令 $\delta=2\ell^3/L$，$\lambda=\log(1/\delta)$。消去最大坐标，选最小坐标 $a$，并用 $|V_j|\le2^{j-1}a$。这次其他自由坐标从 $a$ 积到 1。因 $\lambda\sim\ell$，在 $j\le\ell/3$ 下

$$
 \int_0^\delta(\log(1/a))^{j-2}da
 =\delta\int_0^\infty (\lambda+b)^{j-2} e^{-b} db
 \le \frac{\delta\lambda^{j-2}}{1-(j-2)/\lambda}\le 2\delta H^{j-2}.
$$

补全误差遂有 (7) 同一上界。剩下的整单纯形积分正是 $2s x c_j$。
将 (5)–(9) 合计并除以 $x$ 即得 (1)。其间 (5) 用 $H^J/J!\ge1$，(8) 的指数和至多 $2 e^{2H}$，连同 $L$ 都被减小 $c$ 后的指数衰减吸收。

## 4. 原粗源的全部质量与真尾

为免在移动的 $J$ 上交换极限，直接算真实总和。由素数定理 $\log W=\vartheta(z)\le2z$，故 $W\le X^{1/30}\le R$。在 $(d,W)=1$ 时，以轮积上的 Möbius 展开和 BV 求和得到

$$
 \sum_{d\mid n,(n,W)=1}\Omega_x(n)
 =\frac{2sx}{d}\frac{\varphi(W)}{W}+O(2^{\pi(z)}).
$$

若 $(d,W)>1$ 则为零。求和于 (1.1) 的所有除数，误差为 $O(2^{\pi(z)}R L^2)$，因为 $\mu^2(d)d/\varphi(d)$ 在 $d\le R$ 的和至多 $R h_R$。主项中置 $k=md$，利用真实的 $(m,d)=1$ 得

$$
 \sum_{d\le R,(d,W)=1}\frac{\mu(d)}{\varphi(d)}h_{R/d}^{(d)}
 =\sum_{k\le R}\frac{\mu^2(k)}{\varphi(k)}
       \sum_{d\mid k,(d,W)=1}\mu(d)
 =\sum_{k\mid W}\frac1{\varphi(k)}=\frac W{\varphi(W)}. \tag{10}
$$

区间内素数全都超过 $R,z$，其 $L_R(p)=h_R$。从上式减去 $\sum_p\log p\,\Omega_x(p)$，以带经典余项的素数定理得 $F(x)/x=O_A(L^{-A})$，每个固定 $A>0$ 均可。普通素数组用同一部分求和，

$$
 P(x)/x=2s(r-1)+p_1(t)/L+O(L^{-2}),\quad
 p_1(t)=2s c_S-r(2s\log t+5s^2-2s).
$$

这里直接用了 $\int\Omega_1(v)\log v\,dv=5s^2-2s$。
由生成函数
$\mathscr C(w,r)=\sum_{j\ge1} c_j w^j=(\sin\pi w/\pi)\int_0^r((1-u)/u)^wdu$ 在 $\Re w<1$ 成立，以及整延拓
$\mathscr C(w,r)=w+\mathscr C(-w,1-r)$，有 $\sum_{j\ge2} c_j=1-r$。圆周 $|w|=q$ 的两半平面分别择用积分或反射公式，得 $|\mathscr C|\le q+K e^{\tau q}$。Cauchy 估计后对 $j>J$ 求几何和，即得 (2) 中的系数尾。精确减法给出

$$
 \frac{\sum_{j>J} A_j(x)}x =
 2s\sum_{j>J}c_j-\frac{p_1(t)}L
 -\sum_{2\le j\le J}\left(A_j(x)/x-2s c_j\right)+O(L^{-2}). \tag{11}
$$

这证明 (2)，也区分了主系数尾与算术真尾。没有对每个高层取绝对值再套用 (11)。

取 $q=J/\tau$（对所给两个截断最终大于 1），系数尾至多
$\exp(-J\log J+O(J))$。在 (3) 的截断为 $L^{-2+o(1)}$。而 (1) 的和至多 $(J+1)(2eH/J)^J$。因此除去 $-\,\ell$ 后，算术误差上界的对数增量至多
$(2+o(1))\ell\log\log\ell/\log\ell$，这给出 (3)，包括吸收所有固定常数。对 $J=\lfloor\ell/3\rfloor$，相应的指数为 $-1+\log(6e)/3+o(1)<-1/16$。

## 5. 最低层已限制总误差

[半素数全文](https://github.com/awdawmip/enterprise-math/blob/e9bc54b41c00bf6def246ab8fcdaa30d30e6338d/research_notes/portable_direct/rh_semiprime_entropy_fixed_factor_residual_spectrum_20261205_e7559a/FULL_SEMIPRIME_ENTROPY_AND_SIGNED_BLOCKS.md) (4.8)、(5.4) 在相同 $R,W$ 上给出

$$
 c_2=\log3-\tfrac23s,\qquad A_2/x-2s c_2
 =-\frac{2s\log z+s\,p_1(t)}L
 +O\left(\frac1{L\log^2 z}+\frac{\log^2 z}{L^2}\right).
$$

这项输入只用于此节的下界。特别地，任意 $J\ge2$ 的目标量都至少为 $(2s\log z-O(1))/L$。当 $\sum_{j>J}|c_j|=O(1/L)$ 时，(11) 又说明把 $j=3,\ldots,J$ 的偏差与真尾相加得到 $(2s\log z+O(1))/L$。两组分别用三角不等式，目标量至少为 $(4s\log z-O(1))/L$。轮积贡献在总和里相消，在分层绝对偏差中保留。

以上只涉及因子数截断。$G$ 的整数背景、原路长截断、全部带符号非对角及负节点个数的幂次节省，均未由这些不等式解决。

## 6. 有限核对

在本目录运行 `python3 -B check.py | cmp - checks.json`。程序逐项核对 8 个截断下的 32,768 组真实除数和与平方自由乘积展开、轮积、24 个有理窗口的完整分层、重复位置计数及 160 组局部 Euler 因子。小样本中的 $R,z,x$ 可独立指定以覆盖端点，不能从样本外推渐近速度。

## 继续增长时的相位和层选择

[指数余项](exponential.md)把固定圆盘上的误差降到 $O(\exp(-cL^{11/20}))$。[增长转折](transition.md)随后在显式项上改变圆周，得到 $j$ 到任意固定倍 $\sqrt{L/\ell}$ 时的相位修正及完整层尾的对数渐近。[临界配对与选层](critical_growth.md)给出 $r=1/2$ 处奇数层的更细主项和与普通素数的配对。若 $j/\sqrt{L/\ell}\to a>0$，奇偶两族均出现 $e^{-4a^2/\pi^2}$ 的阻尼。在任意 $0\le T=O(\sqrt{L\ell})$ 上，能量为 $o(X e^{-2T})$ 有精确的整层选择判据。

运行 `python3 -B check_transition.py | cmp - transition.json` 可检查平移导数的两种展开和指定有理输入的符号。这里使用 [Mossinghoff、Trudgian、Yang 的零点自由域定理 1.1](https://arxiv.org/pdf/2212.06867v1#page=2)。核对的 v1 原稿 SHA-256 为 `127c32eb86d0aea264cc5b1ba96cc83243ef6b763451591e1560edaca1767300`。只用该无零带的量级及经典截短显式公式。
