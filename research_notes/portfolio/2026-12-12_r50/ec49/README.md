# EC49 · 素数分母在多大范围内能覆盖约分锚

**不假设 GRH。** 对 $B<b\le2B$ 内的全部约分锚，取中心 $x$、半宽 $\ell$ 的素数分母窗。当 $\ell\ge x^{7/12+\varepsilon}$ 时，决定整批锚覆盖率数量级的参数为
$$
 \lambda=\frac{\ell}{B\log x}.
$$
若 $\lambda\to\infty$，覆盖率趋于一。若 $\lambda\to0$，覆盖率渐近为 $(4\pi^2/33)\lambda$。在二者中间，覆盖率与 $\min(1,\lambda)$ 同阶。后一端的渐近式可以放宽到 $\ell\ge x^{17/30+\varepsilon}$。本稿还给出 tent 加权误差的无条件例外比例、短分母段版本和靠近上限的左邻距离界。

`EM-DVR-3EFD0A` 知情作者研究，母题 63、`RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122`。研究对象仍是冻结的 BRC16943 整数证书、真实锚、左侧行列式负一分支及其相位。使用标准外部解析数论工具，没有启动原生 X6 动力学，没有宣告正式审查或修改任务状态。[来源和依赖](sources.md)逐项标出已知结构、外部定理与新增结论。[有限复算](replay.md)单列。

## 1. 主定理与量词

固定 $0<\varepsilon<5/12$，令 $x\to\infty$，$L=\log x$，$B$ 为整数，$2\le B\le x/5$，$1\le\ell\le x/2$。记
$$
 \mathcal A_B=\{(a,b):B<b\le2B,\ 1\le a<b,\ (a,b)=1\},
 \qquad M_B=|\mathcal A_B|.
$$
对素数 $p\in I=(x-\ell,x+\ell)$，若存在正整数 $h,n$ 满足
$$
 h+n=p,\qquad bh-ap=-1,\qquad
 C_{11}(h,n)=P_{10}(h,n)\,\mathbf1_{\,9h+10n\not\equiv0\bmod11}=1,
 \tag{1}
$$
就说 $p$ 覆盖该锚。记覆盖到的不同锚数为 $C_B$，同一锚被多个素数覆盖只计一次。每个 $p$ 都大于 $2B$ 和 $11$，故自动与 $Q_b=110b$ 互素。定义允许的单位分母类为 $S_{a,b}\subset(\mathbb Z/Q_b)^\times$，密度为 $\delta_{a,b}=|S_{a,b}|/\varphi(Q_b)$。令
$$
 f(t)=(1-|t-x|/\ell)_+,\quad
 W_{a,b}=\sum_{p\text{ 覆盖 }(a,b)}(\log p)f(p),\quad
 e_{a,b}=W_{a,b}-\delta_{a,b}\ell .
$$

**定理 1，稠密侧与短段。** 若 $\ell\ge x^{7/12+\varepsilon}$，则对任意固定 $A>0$ 和任意 $\tau>0$，有
$$
 \frac{\#\{(a,b)\in\mathcal A_B:|e_{a,b}|\ge\tau\delta_{a,b}\ell\}}{M_B}
 \ll_{\varepsilon,A}\frac{1}{\tau^2}
       \left(L^{-A}+\frac{BL}{\ell}\right).
 \tag{2}
$$
在只取 $B<b\le B+D$、$\log^2(2B)\le D\le B$ 的全部约分锚时，将分母相应换成这一短段的锚数，右端可取
$$
 \ll_{\varepsilon,A}\frac{1}{\tau^2}
       \left(L^{-A}+\frac{L}{D}+\frac{B^2 L}{D\ell}\right).
 \tag{3}
$$
另有一个更强的量词适用于较小的 $B$。对固定 $0<\theta<1/30$，若 $B\le x^\theta$，则除至多 $O_{\varepsilon,A,\theta}(B L^{-A}/\tau)$ 个分母 $b$ 外，每个其余 $b$ 的**全部**锚同时有 $|e_{a,b}|<\tau\delta_{a,b}\ell$。式 (2) 的广范围只按锚合计，不能推出每个 $b$ 的所有锚均好。

**定理 2，稀疏侧和交界。** 当 $\ell\ge x^{7/12+\varepsilon}$ 时，一致有
$$
 \frac{C_B}{M_B}\asymp_\varepsilon\min(1,\lambda).
 \tag{4}
$$
在 $\lambda\to\infty$ 时，由 (2) 取 $\tau=1$ 可知 $C_B/M_B\to1$。在 $\lambda\to0$ 时，甚至只要求 $\ell\ge x^{17/30+\varepsilon}$，就有
$$
 \boxed{\ \frac{C_B}{M_B}\sim\frac{4\pi^2}{33}\lambda.\ }
 \tag{5}
$$
这些结论没有给出固定正数 $\lambda$ 下的精确极限分布。

## 2. 原相位和密度怎样保留

对每个约分锚使用原解 $(h_0,n_0)$，按原十位掩码约定把它一次平移到 $(H_1,N_1)$。于是
$$
 h_t=H_1+at,\quad n_t=N_1+(b-a)t,\quad d_t=H_1+N_1+bt .
$$
相位由这同一个 $t$ 同时送到 $U(t\bmod10)$ 和模 11 的 $V$。模 110 的 $t$ 一一对应于模 $Q_b$ 满足 $ad=1\bmod b$ 的 $d$。$S_{a,b}$ 依此生成，再剔除非单位。后文在已知 $d$ 时也可直接用 $h=(ad-1)/b,n=d-h$ 代回 (1)，这是同一解，不会额外平移 $V$。一般计数中，整除 $Q_b$ 的素数只可能由 $2,5,11$ 贡献例外，要逐个检查 (1)。本稿的窗口里没有这类素数。

回顾既有局部分类。$d$ 为单位时，按 $e=h\bmod2$ 分类，$u=h/d\bmod5$ 的允许集是
$$
 A_0=\{0,1,4\},\qquad A_1=\{0,2,4\}.
 \tag{6}
$$
因为 $P_{10}$ 使用的斜率 $n/h$ 在偶、奇两类分别取 $\{0,3,4,\infty\}$ 与 $\{2,3,4,\infty\}$，而 $d$ 为单位排除了斜率 $4$。若 $b$ 奇，$e=a+1\bmod2$，若 $b$ 偶，两种奇偶均可。若 $5\mid b$，每种允许奇偶下 $u$ 取遍五值。若 $5\nmid b$，则 $u=(a-1/d)/b$ 取遍除 $a/b\bmod5$ 外的四值。模 11，若 $11\mid b$，则 $d$ 固定而 $h$ 取遍十一值，恰去掉一个。否则由 $b(10d-h)=(10b-a)d+1$，十个单位至多去掉一个。由 CRT，允许比例在 $[9/20,3/4]$ 中，故
$$
 \frac9{20\varphi(b)}\le \delta_{a,b}\le\frac3{4\varphi(b)} .
 \tag{7}
$$
这一步沿用既有密度界，不假设不同锚之间独立。

## 3. 稠密侧的解析证明

### 3.1 短区间的小模数输入

以下保留任意固定 $\theta<1/30$ 和任意固定 $C>0$。记 $X(q,r)=\sum_{p\equiv r\bmod q}(\log p) f(p)$。对 $\ell\ge x^{7/12+\varepsilon}$，有
$$
 \sum_{q\le x^\theta}\max_{(r,q)=1}
 \left|X(q,r)-\frac{\ell}{\varphi(q)}\right|
 \ll_{\varepsilon,C,\theta}\ell L^{-C}.
 \tag{8}
$$
具体使用两条先行定理。

- Timofeev 的短区间定理，按 Maynard《Dense clusters of primes in subsets》v2 式 (6.28) 的形式。取固定 $0<\delta<\min(\varepsilon/2,1/30-\theta)$。当 $z^{7/12+\delta}\le y\le z$ 时，对 $q<z^{1/30-\delta}$ 求和，单位类中的素数个数偏离 $(\pi(z+y)-\pi(z))/\varphi(q)$ 的最大绝对值之和为 $O_{\delta,C'}(y/\log^{C'}z)$，其中 $C'$ 可任取。
- Guth–Maynard《New large value estimates for Dirichlet polynomials》v2 推论 1.3。固定 $\alpha>0$，$z^{17/30+\alpha}\le y\le z^{0.99}$ 时，素数个数为 $y/\log z+O_\alpha(y\exp(-(\log z)^{1/4}))$。因这段长度至多 $z^{0.99}$，可以用 $\int_z^{z+y}dt/\log t$ 替换主项，误差按任意固定对数幂仍成立。对更长、处于 $[x/2,3x/2]$ 内的区间可切成等长段，例如取段数 $\lceil y/x^{0.9}\rceil$，当 $y>x^{0.9}$ 时各段长介于 $x^{0.9}/2$ 与 $x^{0.9}$，同一结论相加可用。取 $\alpha$ 足够小即可。

为证明 (8)，先令 $z=x-\ell$，考虑终点 $z+y$，$0\le y\le2\ell$。若 $y\ge x^{7/12+\delta}$，首条定理适用。$y>z$ 时把区间二等分即可，$q\le x^\theta$ 在两段均留有指数余量。第二条把总量换成积分，使用 $\sum_{q\le X}1/\varphi(q)\ll\log(2X)$ 吸收一项对数损失。这个初等界由 $q/\varphi(q)=\sum_{d\mid q}\mu^2(d)/\varphi(d)$ 和收敛积 $\prod_p(1+1/(p(p-1)))$ 得出。若 $y<x^{7/12+\delta}$，用每类计数至多 $y/q+1$，上述误差和至多 $O(yL+x^\theta)$，仍是 $O_{\varepsilon,C'}(\ell L^{-C'})$。故对每个积分终点，先对 $q$ 求和的误差都有统一上界。分部求和时把这项和放入积分，权 $(\log t)f(t)$ 的总变差为 $O(L)$。选足够大的 $C'$ 后即得 (8)，因积分主项为 $\int f(t)dt=\ell$。这里没有把对每个模数取最坏终点的操作移到定理中。

对 $B\le x^\theta$ 的全锚版本，取稍大的固定 $\theta'<1/30$，使 $Q_b\le220B\le x^{\theta'}$。若某个锚坏，至少一个单位类的误差达到 $\tau\ell/\varphi(Q_b)\ge\tau\ell/(220B)$。不同 $b$ 对应不同模数，直接应用 (8)。

### 3.2 保留实际导子的锚误差投影

对任意本原特征 $\chi$ 定义
$$
 D_\chi=\sum_p \chi(p)(\log p)f(p)-\mathbf1_{\operatorname{cond}(\chi)=1}\ell,
 \qquad P_d=\sum_{\chi\ {\rm primitive}\bmod d}|D_\chi|^2 .
$$
平凡特征的本原导子为 1。对模 $Q_b$ 的任意特征，窗内素数都与 $Q_b$ 互素，故提升后的和与本原和严格相同。对每个 $d\mid Q_b$，所有导子恰为 $d$ 的特征与本原模 $d$ 特征一一对应。原锚集合因 $ar=1\bmod b$ 两两不交，故用 Cauchy–Schwarz 再用特征正交有
$$
 \sum_{a:(a,b)=1,\ 1\le a<b}\frac{|e_{a,b}|^2}{\delta_{a,b}}
 \le \varphi(Q_b)\sum_{r\in(\mathbb Z/Q_b)^\times}
   \left|X(Q_b,r)-\frac{\ell}{\varphi(Q_b)}\right|^2
 =\sum_{d\mid Q_b} P_d .
 \tag{9}
$$
该投影与精确导子分解沿用此前作者稿。取整数 $1\le D\le B$，将 (9) 对 $B<b\le B+D$ 求和。右侧的**真实重复次数**只取决于 $d'=d/(d,110)$，
$$
 \mathcal E_D=\sum_{d\le220B}m_d P_d,\qquad
 m_d=\left\lfloor\frac{B+D}{d'}\right\rfloor-
     \left\lfloor\frac{B}{d'}\right\rfloor.
 \tag{10}
$$
特别地 $m_d\le110D/d+1$，全段 $D=B$ 时另有 $m_d\le220B/d$。

### 3.3 大导子与短段端点

给出所用大筛的直接推导。若 $c_j$ 支撑在连续 $J$ 个整数上，$U\ge2$，则
$$
 \sum_{2\le d\le U}\frac{d}{\varphi(d)}
 \sum_{\chi\ {\rm primitive}\bmod d}
 \left|\sum_j c_j\chi(j)\right|^2
 \le (U^2+4\pi J)\sum_j|c_j|^2 .
 \tag{11}
$$
写 $F(t)=\sum_j c_j e^{2\pi ijt}$。本原特征满足
$\sum_{u\in(\mathbb Z/d)^\times}\overline{\chi(u)}e^{2\pi i ju/d}
=\chi(j)\tau(\bar\chi)$。
当 $(j,d)>1$ 时，沿到模 $d/(j,d)$ 的约化核平移，本原性使和为零。单位 $j$ 时换元即可。对 $j\bmod d$ 作 Parseval，得 $|\tau|^2=d$。于是 (11) 左边先用完整特征正交作上界，至多是所有不同约分点 $u/d$ 处 $|F(u/d)|^2$ 的和。这些点在圆上的间隔至少 $U^{-2}$。把 $F$ 乘一个单位相位，使频率全部在 $1,\ldots,J$，得 $F_0$。在每个点的长度 $U^{-2}$ 的居中区间，用 $|F_0|^2$ 的区间平均加上其导数绝对值积分控制点值。区间内部互不相交，故总和至多
$U^2\|F_0\|_2^2+2\|F_0\|_2\|F_0'\|_2$。再次 Parseval 即得 (11)。

取 $c_j=\mathbf1_{j\ {\rm prime}}(\log j) f(j)$，$J\le2\ell+2$。短区间素数总数界给 $\sum|c_j|^2\ll\ell L$。令 $R=L^{A+2}$。对 $d\le R$，由 (8) 对该模数的单位类和组合，任给固定 $C$ 都有 $|D_\chi|\ll_{\varepsilon,A,C}\ell L^{-C}$，至多损失 $R$ 个类，已用更高对数幂吸收。由于 $m_d\le D$ 且本原特征总数至多 $O(R^2)$，这些项在 (10) 中合计为 $O_{\varepsilon,A}(D\ell^2 L^{-A})$。

对 $d>R$，在 $F<d\le2F$ 的二倍段应用 (11)，有
$$
 \sum_{F<d\le2F}P_d\ll(\ell+F^2)\ell L,\qquad
 \sum_{R<d\le220B}\frac{P_d}{d}\ll(\ell/R+B)\ell L.
$$
第二式利用 $1/F$ 和 $F$ 两个几何级数。由 (10)，全段满足
$$
 \mathcal E_B\ll_{\varepsilon,A}
 B\ell^2 L^{-A}+B^2\ell L.
 \tag{12}
$$
短段的 $m_d\le110D/d+1$ 多出常数项，直接在全段大筛一次，得到
$$
 \mathcal E_D\ll_{\varepsilon,A}
 D\ell^2 L^{-A}+(DB+\ell+B^2)\ell L .
 \tag{13}
$$
因此没有对所有二倍段重复收取额外的 $\ell$ 项。

由 Möbius 反演 $\sum_{b\le t}\varphi(b)=3t^2/\pi^2+O(t\log(2t))$，故 $M_B\sim9B^2/\pi^2$ 当 $B\to\infty$，且始终 $M_B\asymp B^2$。短段 $D\ge\log^2(2B)$ 的锚数为 $\asymp BD$。由 (7)，每个坏锚给 (9) 的左边至少贡献 $9\tau^2\ell^2/(40B)$。把 (12)、(13) 分别除以此数与相应锚数，得到 (2)、(3)。

## 4. 反方向的精确常数

### 4.1 每枚素数到底服务多少锚

固定 $p\in I$。对每个 $b$，$p>b$，唯一的可能解为
$$
 h=[-b^{-1}]_p\in\{1,\ldots,p-1\},\qquad a=(bh+1)/p.
$$
这里 $0<a<b$，且 $(a,b)=1$。所以只需检查 $C_{11}(h,p-h)$。按 (6)，$h$ 每种奇偶下都有三个允许的模 5 类，模 11 只排除 $h=10p$。**对每枚素数都有恰好 60 个允许的 $h\bmod110$ 类。** 这与固定单锚时的允许类数不是同一个计数。

记 $T_p$ 为该素数覆盖的锚数。对所有这些 $p$，
$$
 T_p=\frac6{11}B+O(\sqrt{x}\,L^2).
 \tag{14}
$$
在 $\mathbb F_p$ 上用 $U$ 表示整数区间 $(B,2B]$ 的指示函数，用 $V$ 表示 $[1,p-1]$ 中满足上述 60 类的指示函数。取非归一化加性 Fourier 变换，反演给
$$
 T_p=\frac1{p^2}\sum_{r,s\bmod p}\widehat U(r)\widehat V(s)
    \sum_{z\in\mathbb F_p^\times}e^{2\pi i(rz-s/z)/p}.
$$
零频项为 $B(6p/11+O(1))(p-1)/p^2$。其余内和由 Weil 的素数 Kloosterman 界至多 $2\sqrt p$，若恰有一个频率为零则内和为 $-1$。两个变换的绝对值和都是 $O(p\log p)$，因为每个集合是有界多个首尾截齐的等差数列，公差 $1$ 或 $110$ 在模 $p$ 下可逆，几何和逐频按 $\min(p,1/(2\|r/p\|))$ 求和。合并得到 (14)。这一步可逐素数使用，不要求区间已有素数渐近式。

### 4.2 同一锚被重复服务的代价

令 $P=\#\{p\in I\}$，$N_{a,b}$ 是覆盖 $(a,b)$ 的素数个数。于是 $T=\sum N_{a,b}=\sum_{p\in I}T_p$。重复数用无序对控制，
$$
 0\le T-C_B\le R_2:=\sum_{a,b}\binom{N_{a,b}}2
 \ll P\frac{\ell}{\log B}.
 \tag{15}
$$
若同一锚被 $p<q$ 同时覆盖，必有 $q=p+kb$，其中 $1\le k\le2\ell/B$。给定较小素数 $p$ 和 $k$，至多有
$$
 \ll \frac{k}{\varphi(k)}\frac B{\log B}
 \tag{16}
$$
个 $B<b\le2B$ 使 $p+kb$ 为素数。下面给出所需的初等平方权证明，忽略观察器筛除只会放宽上界。

设 $z=B^{1/8}$，$\mathcal D=\{d\le z:\mu^2(d)=1,(d,k)=1\}$，
$G=\sum_{d\in\mathcal D}1/\varphi(d)$。在这一约数封闭集上取
$$
 y_r=\frac{\mu(r)}{G\varphi(r)},\qquad
 \lambda_d/d=\sum_{r\in\mathcal D,\ d\mid r}\mu(r/d)y_r .
$$
于是 $\lambda_1=1$，$|\lambda_d|\le d$，且 $\sum_{r\mid d,\ d\in\mathcal D}\lambda_d/d=y_r$。因 $p+kb>z$，素数指示至多为 $(\sum_{d\in\mathcal D,\ d\mid p+kb}\lambda_d)^2$。每个 $[d,e]$ 上都只有一个可行的 $b$ 类，展开并用 $(d,e)=\sum_{r\mid d,e}\varphi(r)$，总和为
$$
 B\sum_{d,e\in\mathcal D}\frac{\lambda_d\lambda_e}{[d,e]}+O(z^4)
 =B\sum_{r\in\mathcal D}\varphi(r)y_r^2+O(\sqrt B)
 =B/G+O(\sqrt B).
$$
把正整数按其不同素因子之积分组，组 $r$ 的全倒数和为 $1/\varphi(r)$，故
$$
 G\ge\sum_{\substack{m\le z\\(m,k)=1}}1/m
 \ge \frac{\varphi(k)}k\sum_{m\le z}1/m.
$$
最后一步把每个整数唯一拆成只含 $k$ 的素因子的部分和与 $k$ 互素的部分，前者的全倒数和为 $k/\varphi(k)$。这就证明 (16)。再由 $\sum_{k\le K} k/\varphi(k)\ll K$，得 (15)。若 $2\ell<B$，没有这种 $k$，直接有 $R_2=0$。

### 4.3 合并两侧

由 (14)、(15) 对任意合规窗口都有
$$
 C_B=\frac6{11}BP+
 O\!\left(P\sqrt x L^2+\frac{P\ell}{\log B}\right).
 \tag{17}
$$
当 $\ell\ge x^{17/30+\varepsilon}$，前述 Guth–Maynard 估计给 $P\sim2\ell/L$。若 $\lambda\to0$，则 $B/(\sqrt xL^2)\to\infty$，$\log B\asymp L$，故 (17) 的两项误差都是 $o(BP)$。再除以 $M_B$ 即得 (5)。只有单向计数 $C_B\le BP$ 得不到这里的常数。

为证 (4)，先设 $B\ge\sqrt xL^3$。由 (14)，$T\asymp BP$。于是
$$
 C_B\ge\frac{T^2}{\sum N_{a,b}^2}
 =\frac{T^2}{T+2R_2}
 \gg\frac{BP}{1+\lambda}.
$$
同时 $C_B\le\min(T,M_B)$。故在该区域，(4) 已对 $\ell\ge x^{17/30+\varepsilon}$ 成立。若 $B<\sqrt xL^3$ 而 $\ell\ge x^{7/12+\varepsilon}$，则 $BL/\ell=o(1)$，(2) 一致给出 $C_B/M_B=1-o(1)$。这就覆盖了整个范围。

## 5. 末端逼近与保留问题

改取分母上限 $H$，令 $x=H-\ell$、$H^{7/12+\varepsilon}\le\ell\le H/4$，仍取 $B\le x/5$。窗口为 $(H-2\ell,H)$。若 $B\log H=o(\ell)$，则除 (2) 给出的例外外，每个锚都有一枚合规素数 $p>H/2$。取所有不超过 $H$ 的合规行列式负一素数中的最大值 $p_*$。它给出严格在 $a/b$ 左侧的最近合规素数分母分数。因为行列式绝对值至少二的分数距离至少 $2/(bH)$，已经超过 $1/(bp_*)$。实际距离满足
$$
 0\le \frac1{bp_*}-\frac1{bH}
  =\frac{H-p_*}{bHp_*}<\frac{4\ell}{bH^2}.
$$
例如固定 $7/12<\gamma<1$ 与 $\eta>0$，令 $B=\lfloor H^\gamma\rfloor$，$\ell=B(\log H)^{1+\eta}$。几乎全部约分锚都有距离余项 $O((\log H)^{1+\eta}/H^2)$。若同一批分母的窗宽缩至 $o(B\log H)$，由单个素数至多给每个 $b$ 服务一个锚及较大窗的 (5)，覆盖率趋于零。更具体地，可以将任意更短的末端窗包含在半宽 $\max(\ell,H^{17/30+\varepsilon'})$ 的末端窗内，取 $0<\varepsilon'<\gamma-17/30$。

这些结果给的是集合比例，没有把多数锚结论改写成逐锚均匀最近邻。仍待解决的两个问题是 $\lambda$ 固定时的极限覆盖曲线，以及在 $17/30+\varepsilon$ 至 $7/12$ 的区间内对小 $B$ 得到同样的无条件大比例覆盖。前者需要更准确的合规重合次数，后者需要比本文所用 (6.28) 更强的小模数短窗输入。
