# 每个指定余类的平方根短窗均方界

## 要用的结论

令 $X\to\infty$，$L=\log X$，$V=L^{1/4}/(\log L)^{3/4}$。令 $m\ge3$ 的素因子属于 $\{3,5\}$，$\phi=\varphi(m)$，取 $m\le X^{1/20}$。固定 $0<c<C$ 及 $0<c'<C'$。对任意单位类 $a\bmod m$，长度 $c'\sqrt X\le H\le C'\sqrt X$，记

$$
 \Pi_a(y,H)=\#\{p\text{ 素数}:y-H<p\le y,\ p\equiv a\bmod m\},\qquad
 I(y,H)=\int_{y-H}^{y}\frac{dt}{\log t}.
$$

存在 $b>0$，使下式对所有上述 $m,a,H$ 一致成立

$$
 \boxed{\displaystyle
 \int_{cX}^{CX}|\phi\Pi_a(y,H)-I(y,H)|^2\,dy
 \ll XH^2 e^{-bV}.} \tag{1}
$$

余类可以随尺度变化。这里的最大值在积分之外。下面先控制长度一的任意高度区间内聚集的不同特征零点数，再用所有特征零点的总数。两种估计在平方和中各用一次。这一点使逐类结论能够保留余量。

## 1. 两项解析输入

取 $D=X^{101/200}$，计非平凡零点 $\rho=\beta+i\gamma$，按重数计。非本原特征取诱导它的本原 $L$ 函数，主特征取 $\zeta$。附加欧拉因子在正实部没有零点。固定模数下每个特征恰出现一次。

* 对 $|\gamma|\le D+2$ 有 $1-\beta\ge c_0(L\log L)^{-3/4}$。Iwaniec [1974 年论文定理 2，印刷页 97](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0023/PPN356556735_0023.pdf#page=104) 给 $\vartheta^{-1}=4\cdot10^4(\log\operatorname{rad}(m)+(\ell\log(2\ell))^{3/4})$，其中 $\ell=\log(m(|t|+3))$。唯一可能的例外是实特征的实单零点。这里实特征的本原导子整除 15，因为模奇素数幂的主单位群阶为奇数。有限多个非主实本原特征的 $L(1,\chi)$ 非零，故可缩小共同常数。主特征用 $\zeta$ 的 Vinogradov–Korobov 无零区。
* 对 $3/5\le\sigma\le1$，
$$
 N(\sigma,D)=\sum_{\chi\bmod m}\#\{\rho:\beta\ge\sigma,\ |\gamma|\le D\}
 \ll (mD)^{A(1-\sigma)}L^{O(1)},\qquad A=2401/1000. \tag{2}
$$
采用 Maynard [博士论文命题 2.9 和式 (2.4.2)，印刷页 14](https://ora.ox.ac.uk/objects/uuid%3A3bf4346a-3efe-422a-b9b7-543acd529269/files/m974d52162ce264f85c240598419ddbfe#page=19) 所列固定模数全特征零密度估计。命题 2.9 本身没有要求存在例外零点。也可用 Huxley 的 $12/5$ 指数并保留固定对数幂。不能在靠近 1 时直接把任意 $(mD)^{o(1)}$ 当成对数幂。

以下还用标准的单个本原特征单位高度零点数 $O(\log(m(|t|+3)))$（由 Riemann–von Mangoldt 计数公式相减），以及非主特征临界线凸性界
$|L(1/2+it,\chi)|\ll (m(|t|+3))^{1/4}\log^{O(1)}(m(|t|+3))$。
后者可在 $1+1/\log(m(|t|+3))$ 取绝对收敛界，关于 $1/2$ 的对边用函数方程及 Stirling 公式，在条带内用三线原理（可先乘以在目标高度中心的高斯因子）。非本原情形至多增加两个有界因子。这里保留固定对数幂。

## 2. 单位高度聚集估计

令 $|u|\le D+1$，$3/5\le\sigma<1$，$Y=m(mD)^{1/2}$。我们证明

$$
 N_u(\sigma)=\sum_{\chi\bmod m}\#\{\rho:\beta\ge\sigma,\ |\gamma-u|\le1\}
 \ll L^{O(1)}Y^{2(1-\sigma)}. \tag{3}
$$

每个特征在此窗只有 $O(L)$ 个零点，先对每个有零点的非主特征任选一个，最后乘回 $O(L)$。主特征可单独计入 $O(L)$。对所选零点取
$$
 M_\chi(s)=\sum_{d\le m}\mu(d)\chi(d)d^{-s},
 \qquad b_n=\sum_{d\mid n,\ d\le m}\mu(d).
$$
于是 $b_1=1$，$b_n=0$ 对 $2\le n\le m$ 成立，$|b_n|\le d(n)$。对
$L(\rho+w,\chi)M_\chi(\rho+w)\Gamma(w)Y^w$
作 Mellin 反演，把积分线从 $\Re w=2$ 移至 $1/2-\beta$。$\Gamma$ 在 0 的极点被 $L(\rho,\chi)=0$ 消去，没有别的越过的极点。得到
$$
 e^{-1/Y}+\sum_{n>m} b_n\chi(n)n^{-\rho}e^{-n/Y}
 =\frac{1}{2\pi}\int_{\mathbb R}
 (LM_\chi)(1/2+i(\gamma+v))\,
 \Gamma(1/2-\beta+iv)Y^{1/2-\beta+iv}\,dv . \tag{4}
$$
此处 $LM_\chi$ 表示 $L(\cdot,\chi) M_\chi(\cdot)$。因此左侧尾和或右侧积分至少一项绝对值大于 $1/4$（$X$ 充分大）。

**尾和大。** 在 $YL^2$ 截断的总尾误差为 $o(1)$，由指数衰减及 $d(n)\le n$ 即可。按 $B<n\le 2B$ 分段，从 $B=m$ 起逐次翻倍，末段可不满。固定中心 $u$ 后，对 $n^{-\beta-i(\gamma-u)}e^{-n/Y}$ 分部求和，其端点与总变差之和 $O(B^{-\sigma})$，因为 $|\gamma-u|\le1$ 且指数权单调。于是至少一段满足
$$
 \max_{B<z\le 2B}\left|\sum_{B<n\le z}b_n n^{-iu}\chi(n)\right|
 \gg B^\sigma/L .
$$
对任意长至多 $B$ 的一段 $J$ 和系数 $c_n$，把同余项分组，用特征正交与 Cauchy–Schwarz 得
$$
 \sum_{\chi\bmod m}\left|\sum_{n\in J}c_n\chi(n)\right|^2
 \le (m+B)\sum_{n\in J}|c_n|^2 .
$$
对最大部分和，补零到二幂长，再把任一前缀拆成至多 $O(L)$ 个二进区间，用 Cauchy–Schwarz 后逐层求和。每层的区间不交，损失至多 $O(L^2)$。由 $\sum_{n\le 2B}d(n)^2\ll B\log^3(2B)$（亦可用 $d(n)^2\le d_4(n)$），第 $B$ 段至多贡献 $L^{O(1)}B^{2-2\sigma}$ 个特征。关键是 $B\ge m$。所有段合计 $\ll L^{O(1)}Y^{2(1-\sigma)}$。

**积分大。** 置 $t=\gamma+v$。因 $1/2-\beta\in[-1/2,-1/10]$，Gamma 因子没有近极点，且绝对值一致 $\ll e^{-c_1|t-u|}$。凸性界在该权下允许提取 $(mD)^{1/4}L^{O(1)}$，多出的多项式增长可通过缩小 $c_1$ 吸收。对积分用加权 Cauchy–Schwarz，将各特征的右侧平方求和，上界为
$$
 L^{O(1)}Y^{1-2\sigma}(mD)^{1/2}
 \int_{\mathbb R} e^{-c_2|t-u|}
 \sum_{\chi\bmod m}|M_\chi(1/2+it)|^2dt
 \ll L^{O(1)}Y^{1-2\sigma}(mD)^{1/2}m .
$$
最后一步用长度恰为 $m$ 的多项式的特征正交，内和至多 $\phi\sum_{d\le m}1/d$。不同的 $\gamma$ 已吸收到同一个权中，所以这是在同一 $t$ 上求和。由 $Y=m(mD)^{1/2}$，此界仍是 $L^{O(1)}Y^{2(1-\sigma)}$。这就证明了 (3)。

## 3. 不同特征零点的短窗平方和

取 $W\in C_c^\infty([-1,2])$，$0\le W\le1$，并设对固定整数 $j\le 400$ 有 $\|W^{(j)}\|_\infty\ll_j e^{j\varepsilon V}$。下文 $\varepsilon>0$ 充分小。定义
$$
 \Psi_a(y)=\sum_{n\equiv a\bmod m}\Lambda(n)W((y-n)/H),
 \qquad K_\rho(y)=H\int W(w)(y-Hw)^{\rho-1}\,dw.
$$
对每个本原特征应用平滑显式公式，再用特征正交，可得
$$
 \phi\Psi_a(y)-H\int W
 =-\sum_{\chi\bmod m}\overline{\chi(a)}
       \sum_{\rho} K_\rho(y)
   +O\big(m(L^2+H/X)\big). \tag{5}
$$
为说明误差来源，将测试函数 $t\mapsto W((y-t)/H)$ 的 Mellin 变换乘以 $-L'/L$，由实部 2 向左移线。主特征在 1 的留数给主项，非平凡零点给所示和。零及负整数处的平凡零点每个特征总计 $O(H/X)$，因为支集在 $t\asymp X$。可沿避开零点的高度取极限，逐次取左边界为负半整数，Mellin 变换的快速衰减与函数方程给出消失的余积分。换到本原特征增加的项只来自 $3,5$ 的幂，每个特征至多 $O(L^2)$。该式不需要为每个余类各自选截断高度。

对 $|\gamma|>D$，在 $w$ 上分部积分 400 次（依次取 $(y-Hw)^{\rho+j}$ 的原函数），有
$$
 |K_\rho(y)|\ll H X^{\beta-1} e^{400\varepsilon V}
       (X/(H|\gamma|))^{400}.
$$
每个二倍高度段 $[R,2R]$ 的零点数 $O(mR\log(mR))$，故 (5) 的高尾总计
$\ll HmD L\,e^{400\varepsilon V}X^{-400/200}\ll HX^{-1}$
（取 $X$ 足够大）。固定阶光滑化成本在此仅为 $X^{o(1)}$。

按实部将余下零点分层。对一层 $\mathcal Z$，记 $\sigma_+$ 为实部上界，$n$ 为层内零点数，$n_*$ 为其中任意长度一的高度段内零点数的最大值。对任意 $|c_\rho|\le1$ 有
$$
 \int_{cX}^{CX}\left|\sum_{\mathcal Z} c_\rho K_\rho(y)\right|^2dy
 \ll XH^2 X^{-2(1-\sigma_+)} n n_* L . \tag{6}
$$
确实，对积分变量 $w$ 先用 Cauchy–Schwarz，接下来每个平方中两项共用同一个平移 $t=y-Hw$。再展开并对 $t$ 积分。单个交叉项的积分为
$\int_{cX-Hw}^{CX-Hw} t^{\beta+\beta'-2+i(\gamma-\gamma')}\,dt$，
绝对值至多 $O(X^{\beta+\beta'-1}/(1+|\gamma-\gamma'|))$，可由变换 $t=Xe^v$ 后一次分部积分得到。对每一固定零点按高度差分单位段求和，至多 $O(n_* L)$。这一步保留了不同特征之间的交叉项。

实部 $<3/5$ 的一层，取 $n\ll mDL$，$n_*\ll mL$，则 (6) 除以 $XH^2$ 后至多 $X^{-4/5+121/200}L^{O(1)}$。其余按实部宽 $1/L$ 分层，记每层下端为 $\sigma$。对非空层，由 (2)、(3) 得
$$
 \frac{\text{式 (6) 左侧}}{XH^2}
 \ll L^{O(1)}X^{-2(1-\sigma)}
     (mD)^{A(1-\sigma)}[m^2(mD)]^{1-\sigma}
 \le L^{O(1)} X^{-\kappa(1-\sigma)} ,
$$
其中 $X^{2/L}=e^2$ 已吸收，并且
$$
 \kappa=2-(2401/1000+1)(1/20+101/200)-2/20
       =2489/200000>0.
$$
由无零区，$(1-\sigma)L\gg V$。总层数及求和的 Cauchy–Schwarz 损失均为固定对数幂，由 $V/\log L\to\infty$ 可吸收。主误差平方积分遂为 $O(XH^2e^{-b_0V})$，某 $b_0>0$。显式公式余项亦符合此界，因为 $m\le X^{1/20}$。上述界对允许的光滑权一致。

## 4. 还原精确短窗和素数

取尺度 $\delta=e^{-\varepsilon V}$ 的非负光滑卷积核，积分为 1，支集 $[-\delta,\delta]$。把 $[\delta,1-\delta]$、$[-\delta,1+\delta]$ 的示性函数分别与之卷积，得到夹住 $\mathbf1_{[0,1)}$ 的下、上权，均值 $1+O(\delta)$，满足上述导数条件。因 $\Lambda\ge0$，由两侧平滑平方界可得硬窗的同类平方界，主项差付 $O(XH^2\delta^2)$。每个整数次幂指数 $j\ge2$ 在此窗中至多有 $O(1)$ 个底数（间距 $\gg\sqrt X$），共 $O(L)$ 个指数，故付 $O(\phi L^2)$ 即可逐点删去高次素数幂。对余下项，$\log p=\log y+O(H/X)$。在固定余类内至多 $1+H/m$ 个整数，故以 $\log y$ 除回计数的误差，以及 $I(y,H)-H/\log y$，经相同正规化后均可吸收。取更小的 $b>0$ 即得 (1)。

**适用范围。** 若 $m\le X^\theta$，令 $D=X^{1/2+\xi}$，相应严格条件是
$(A+1)(\theta+1/2+\xi)+2\theta<2$。
低实部层还需 $2\theta+1/2+\xi<4/5$。对任意固定 $\theta<599/10802$ 可选充分小的固定 $\xi>0$ 满足二者，将 400 换成使 $j\xi>2$ 的任一固定整数即可。这里只给出该方法的充分范围。对其他素因子支集，仍须另核无零区和实特征。

**复核来源。** 2026-12-12 核读上述两份原件。哥廷根期刊合卷 PDF 的 SHA-256 为 `d98fe83def66ce90801760710d21f34458637d32de6ac77d726698220ae25832`，第 104 个 PDF 页面。牛津大学论文 PDF 的 SHA-256 为 `d6f24256cee2014d85a9b30229c92222e0faf961305052f1f8618d595feb4c7c`，第 19 个 PDF 页面。式 (3)–(6) 的推导和逐类应用由本稿负责。
