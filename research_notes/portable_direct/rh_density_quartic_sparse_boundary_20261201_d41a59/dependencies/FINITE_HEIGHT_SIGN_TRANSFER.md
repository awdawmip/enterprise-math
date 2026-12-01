# 有限高度 RH 向原单核严格正性的无条件转移

日期：2026-11-30（Asia/Hong_Kong）。作者身份：EM-DIRECT-E7559A / TASK_RESEARCH。
固定科学前驱：Source `26e4da82e916de0191dc55181ff70de1b92e7fdf`。
范围：P000 / Heartbeat X6 固定原生轴的辅助标量观察；保留完整道路、全部整数背景与真实权重。本文不作原生状态压缩等价声明。

## 1. 本轮结果与依赖边界

对前驱的同一个原核

\[
\Omega_x(t)=\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其他},
\end{cases}
\qquad
G(x)=\sum_{n\ge1}\Omega_x(n)-\sum_p\Omega_x(p)\log p,
\]

本稿证明如下无条件结论：

\[
\boxed{G(x)>\frac1{50}\sqrt x\quad
\text{对每个实数 }1\le x\le3\cdot10^{19}.}\tag{1.1}
\]

这是连续实区间上的结论，证书不以有限采样代替全区间论证。区间 \([1,8192]\) 使用本轮连续分段仿射证书；\([8192,4\cdot10^6]\) 使用该证书的真实素数平方桥与本文有限高度估计；其后的两段由本文解析估计承担。它只使用已经公开严格验证的有限高度 RH，不假设无穷高度 RH。零点表不作为数值输入；低零点贡献由完整道路在 1、2 的准确值控制，高零点贡献由全部零点计数积分控制。

三个外部输入分别为：

1. Platt–Trudgian, *The Riemann hypothesis is true up to \(3\cdot10^{12}\)*，Theorem 1。实际发表高度为 3,000,175,332,800；本稿向下取 \(H=3,000,000,000,000\)。[作者论文](https://arxiv.org/pdf/2004.09765)。
2. Rosser 零点计数余项，在 Faber–Kadiri, *New bounds for \(\psi(x)\)*，Theorem 1.5 中明确列出；本文使用该作者版的完整公式与阈值。[作者论文](https://www.cs.uleth.ca/~kadiri/articles/New-Bounds-for-Psi-Math-Comp-Faber-Sept2013.pdf)。
3. Dusart, *Estimates of some functions over primes without R.H.*，Theorem 5.2：两组 \(\vartheta\) 常数见第 6 节。[作者论文](https://arxiv.org/pdf/1002.0442)。

前驱完整零点展开和常数区间来自第 11 轮的 `PRIME_SQUARE_BIAS_AND_SIGN_CRITERION.md` 及其依赖。初段与平方桥来自本轮 `continuous_sign/continuous_sign_certificate.json`。各依赖证书的 SHA-256 由本轮程序锁定，未重新执行旧主程序或其他分支程序。所有外部条款的实际读取状态、历史依赖及未读原版的边界见 `SOURCE_NOTES.md`。

## 2. 保留完整道路的准确分解

继续使用

\[
q^*(y)=y(1+\gamma_E-\log y)+\sum_{n\le y}(y/n-1)\Lambda(n),
\]

及

\[
T(x)=3q^*(2x)-q^*(4x)-2q^*(x),\qquad
Q(x)=\sum_{p,j\ge2}\Omega_x(p^j)\log p,
\]

\[
K(x)=2x\log2-\sum_n\Omega_x(n).
\]

逐源三点代数给出所有实 \(x>1\) 上的准确式

\[
G(x)=T(x)-K(x)+Q(x).\tag{2.1}
\]

核 \(\Omega_x\) 的积分为 \(2x\log2\)，总变差为 2。把积分分成所有单位格段，各格的格点值与积分之差不超过该格变差，故

\[
|K(x)|\le2.\tag{2.2}
\]

这个支付保留实端点相位；本文没有把实端点强制取整。整数处更小的旧背景费用虽可使用，本稿不需要它。

## 3. 有限高度下的低谱质量

令所有非平凡零点按重数计，写 \(\rho=\beta+i\gamma\)。前驱的无条件绝对收敛展开为

\[
q^*(y)=\log(2\pi)+\sum_\rho c_\rho y^\rho-\mathcal T(y),
\quad c_\rho=\frac1{\rho(1-\rho)},\quad
\mathcal T(y)=\sum_{j\ge1}\frac{y^{-2j}}{2j(2j+1)}.\tag{3.1}
\]

有 \(0<\beta<1\)，且没有实非平凡零点。直接计算可见

\[
\Re c_\rho>0,\qquad |c_\rho|\le\gamma^{-2}.\tag{3.2}
\]

第一式因为 \(\Re[\rho(1-\rho)]=\beta(1-\beta)+\gamma^2>0\)；第二式因为
\(|\rho|\,|1-\rho|\ge\gamma^2\)。零点共轭配对后，下列各和都是实数。

由 (3.1) 在 \(y\downarrow1\) 的一致支配收敛及在 \(y=2\) 的准确值，分别得到

\[
\sum_\rho c_\rho=C_*:=2+\gamma_E-\log(4\pi),
\]

\[
\sum_\rho c_\rho2^{\rho-1/2}
=\frac{q^*(2)-\log(2\pi)+\mathcal T(2)}{\sqrt2}.
\]

这里 \(q^*(2)=2(1+\gamma_E-\log2)\)，
\(\mathcal T(2)=1+\log2-\tfrac32\log3\)。因而无条件有代数恒等式

\[
3\sqrt2\sum_\rho c_\rho-4\sum_\rho c_\rho2^{\rho-1/2}
=C_T:=\sqrt2[3\log3-\gamma_E-\log(4\pi)].\tag{3.3}
\]

假设仅在 \(|\gamma|\le H\) 内所有零点都位于临界线上。定义

\[
R_H:=\sum_{|\gamma|>H}\gamma^{-2},\quad
A_H:=\sum_{|\gamma|\le H}c_\rho
\bigl(3\sqrt2-4\cos(\gamma\log2)\bigr).
\]

低零点的 \(c_\rho>0\)，而 \(3\sqrt2>4\)，所以 \(A_H\ge0\)。从 (3.3) 抽出高尾，并利用 (3.2)，

\[
\begin{aligned}
A_H
&=C_T-3\sqrt2\Re\sum_{|\gamma|>H}c_\rho
+4\Re\sum_{|\gamma|>H}c_\rho2^{\rho-1/2}\\
&\le C_T+4\sqrt2 R_H.
\end{aligned}\tag{3.4}
\]

第一项高尾具有有利符号，已明确保留后舍去。这个估计无需逐个知道低零点的位置，也没有把全体零点假设成临界零点。

## 4. 三点观察的高尾支付及有利平凡尾

对临界零点，准确因式分解

\[
3\,2^\rho-4^\rho-2
=e^{i\gamma\log2}\bigl(3\sqrt2-4\cos(\gamma\log2)\bigr)
\]

说明低谱三点和下界为 \(-\sqrt x A_H\)。对未知的高零点，只使用 \(0<\beta<1\) 与 \(x\ge1\)：

\[
|x^\rho(3\,2^\rho-4^\rho-2)|
\le x^\beta(3\,2^\beta+4^\beta+2)\le12x.
\]

于是高零点三点和的绝对值至多 \(12xR_H\)。平凡零点在同一三点组合中给出

\[
J(x)=2\mathcal T(x)-3\mathcal T(2x)+\mathcal T(4x)
=\sum_{j\ge1}\frac{x^{-2j}}{2j(2j+1)}
\bigl(2-3\cdot4^{-j}+16^{-j}\bigr)>0,\tag{4.1}
\]

因为令 \(r=4^{-j}\le1/4\)，括号为 \((1-r)(2-r)>0\)。因此

\[
T(x)\ge-\sqrt x(C_T+4\sqrt2R_H)-12xR_H.\tag{4.2}
\]

这一步使用平凡尾的实际符号，没有另外产生不必要的无符号费用。

## 5. 素数平方下界与一般有限高度转移定理

设 \(Q_2(x)=\sum_p\Omega_x(p^2)\log p\)，并令

\[
f(u)=\begin{cases}
2-2/u^2,&1<u\le\sqrt2,\\
4/u^2-1,&\sqrt2<u<2,\\
0,&\text{其他}.
\end{cases}
\]

则 \(Q_2(x)=\int f(t/\sqrt x)\,d\vartheta(t)\)。直接积分给

\[
\int_1^2 f(u)\,du=c_{\rm sq}:=6\sqrt2-8,
\qquad \int_1^2u|f'(u)|\,du=2\sqrt2.\tag{5.1}
\]

若在整个 \([\sqrt x,2\sqrt x]\) 上有 \(|\vartheta(t)-t|\le\epsilon t\)，则两端权为零的 Stieltjes 分部积分给

\[
Q_2(x)\ge(c_{\rm sq}-2\sqrt2\epsilon)\sqrt x.\tag{5.2}
\]

折点 \(\sqrt2\) 处权函数连续，所以不产生额外跳跃支付；若端点恰为素数，外端权为零也使其无额外边界项。所有 \(j\ge3\) 的素数幂在 \(Q\) 中非负，故可以保留后舍去。

**有限高度转移定理。** 只要 RH 已验证到高度 \(H\)，并有上述局部 \(\vartheta\) 双侧界，则每个相应的实 \(x>1\) 满足

\[
\boxed{
\frac{G(x)}{\sqrt x}\ge
\delta_*-2\sqrt2\epsilon-(4\sqrt2+12\sqrt x)R_H-\frac2{\sqrt x},
}\tag{5.3}
\]

其中

\[
\delta_*=c_{\rm sq}-C_T,
\qquad
\delta_*>0.21997921744308347363772603210364505.
\]

如另有直接的 \(Q_2(x)/\sqrt x\ge b(x)\) 证书，也可完全不调用该区间的 \(\vartheta\) 误差，直接使用

\[
\frac{G(x)}{\sqrt x}\ge
b(x)-C_T-(4\sqrt2+12\sqrt x)R_H-\frac2{\sqrt x}.\tag{5.4}
\]

## 6. 无条件显式尾及实际区间

### 6.1 零点计数积分

记 \(N(t)\) 为 \(0<\gamma\le t\) 的非平凡零点数，按重数计。Rosser 计数界为：对 \(t\ge2\)，

\[
|N(t)-F(t)|\le0.137\log t+0.443\log\log t+1.588,
\]

\[
F(t)=\frac{t}{2\pi}\log\frac{t}{2\pi}-\frac{t}{2\pi}+\frac78.
\]

对 \(H\ge e\)，把右端上界放大为 \(r(t)=0.58\log t+1.588\)。分部积分（开尾 \(\gamma>H\)，故边界准确用 \(N(H)\)）得

\[
R_H=-\frac{2N(H)}{H^2}+4\int_H^\infty\frac{N(t)}{t^3}\,dt.
\]

对边界用计数下界，对积分用计数上界，积分可显式完成：

\[
\boxed{
R_H\le\frac{\log(H/(2\pi))+1}{\pi H}
+\frac{2.32\log H+6.932}{H^2}.}\tag{6.1}
\]

系数核对：误差为 \(2r(H)/H^2+4\int_H^\infty r(t)t^{-3}dt\)；若 \(r(t)=a\log t+b\)，则恰为
\((4a\log H+a+4b)/H^2\)。\(F\) 中的 \(7/8\) 在边界与积分中准确相消。

取 \(H=3\cdot10^{12}\)。用

\[
\log H<29,\quad \log(2\pi)>9/5,\quad \pi>157/50
\]

代入 (6.1)，得

\[
R_H<
\frac{1057500000002912821}{353250000000000000000000000000}
<3\cdot10^{-12}.\tag{6.2}
\]

这里小于号由严格常数界产生。这些常数界的本轮精确有理核验见第 7 节。

### 6.2 两段 \(\vartheta\) 支付

Dusart Theorem 5.2 的同一张表提供

\[
|\vartheta(t)-t|<\frac{3.965t}{\log^2t}\ (t>2),
\qquad
|\vartheta(t)-t|<\frac{0.2t}{\log^2t}\ (t>3,594,641).
\tag{6.3}
\]

首先在 \(4\cdot10^6\le x\le10^{14}\) 上，\(\sqrt x\ge2000\)、\(\sqrt x\le10^7\)，并有 \(\log2000>38/5\)。因此可以统一取

\[
\epsilon\le\frac{793/200}{(38/5)^2}.
\]

其次在 \(10^{14}\le x\le3\cdot10^{19}\) 上，\(\sqrt x\ge10^7>3,594,641\)、\(\log10^7>16\)、\(\sqrt x<5,478,000,000\)，所以可以统一取 \(\epsilon\le1/1280\)。两段的全区间支付如下；表中上界均由有理数精确运算产生。

| 归一化支付 | 第一段 | 第二段 |
|---|---:|---:|
| 平方 \(2\sqrt2\epsilon\) 的上界 | 0.19426852493074792243767313019390582 | 0.0022109375 |
| 低谱质量尾支付 \(4\sqrt2R_H\) | 0.00000000001698 | 0.00000000001698 |
| 高谱尾支付 \(12\sqrt xR_H\) | 0.00036 | 0.197208 |
| 完整整数背景支付 \(2/\sqrt x\) | 0.001 | 0.0000002 |
| 扣除后严格下界的向外小数 | 0.02435069249535555120005290190973923 | 0.02056007992610347363772603210364505 |

两段下界均严格大于 \(1/50\)，且两段在 \(10^{14}\) 相接，先得到 (1.1) 在 \([4\cdot10^6,3\cdot10^{19}]\) 上成立。表中所有末位以程序输出的有理数和向外端点为准；表仅展示足够判定正性的位数。

### 6.3 与有限素数平方桥接合：补齐到 \(x=1\)

本轮连续分支的冻结证书准确覆盖实区间 \([1,8192]\)，给出

\[
\min_{1\le x\le8192}\frac{G(x)}{\sqrt x}
\in[0.27398205655068479345101946623431486,
0.27398205655068479345101946623431487].\tag{6.4}
\]

同一份证书利用最多到 \(p=4000\) 的实际素数平方，把
\([8192,4\cdot10^6]\) 完整分成 1,168 个闭折点与 1,167 个仿射段，
包含 9 个归一化内点极小值，给出

\[
\min_{8192\le x\le4\cdot10^6}\frac{Q_2(x)}{\sqrt x}
\in[0.43433016041005756767236001053878778,
0.43433016041005756767236001053878779].\tag{6.5}
\]

本稿接合只使用安全有理下界 \(43/100\)。同时 \(C_T<133/500\)、
\(\sqrt x>90\)、\(\sqrt x\le2000\)，所以

\[
(4\sqrt2+12\sqrt x)R_H<10^{-7},\qquad
\frac2{\sqrt x}<\frac1{45}.
\]

代入 (5.4)，

\[
\frac{G(x)}{\sqrt x}>
\frac{43}{100}-\frac{133}{500}-\frac1{45}-\frac1{10^7}
=0.141777677777\ldots>\frac7{50}.\tag{6.6}
\]

因此初段、平方桥以及两段解析区间在 \(8192\)、\(4\cdot10^6\)、\(10^{14}\) 准确相接，没有未覆盖的实参数间隙，得到 (1.1)。本稿只读取平方桥证书，不重复产生它的有限素数源。有限分支自己的筛、对数及连续极值支付仍在该分支完整列账，不能因本稿零新增查询而被省略。

## 7. 常数支付证书、重放与范围

固定输入：`finite_height_inputs.json`。
程序：`certify_finite_height.py`。
证书：`finite_height_certificate.json`。

在本工作区重放：

```bash
python research_round12/finite_height/certify_finite_height.py \
  --prior-certificate research_round11/prime_bias_constants_certificate.json \
  --continuous-certificate research_round12/continuous_sign/continuous_sign_certificate.json \
  --ratio-certificate research_round12/kernel_ratio/kernel_ratio_certificate.json
```

归档重放只须把参数指向所附相应证书。程序验证 SHA-256 后直接读取前驱 \(\delta_*\) 的向外下端，以及本轮另外两分支的已认证区间，不执行这些证书的生成程序。

新增常数算术全部使用整数和 `fractions.Fraction`。它用两条各 12 项的交错 arctan 级数，通过 Machin 恒等式 \(\pi=16\arctan(1/5)-4\arctan(1/239)\) 认证 \(\pi>3.14\)。它还使用四个 100 次正系数指数 Taylor 多项式及明确的几何尾，分别认证 \(\log H<29\)、\(\log(2\pi)>1.8\)、\(\log2000>7.6\)、\(\log10^7>16\)。这些是常数不等式的有理多项式核验，不是厚度源的指数查询。

若 \(P_n(z)=\sum_{j=0}^n z^j/j!\)，且 \(z\ge0\)、\(n+2>z\)，所用包围为

\[
P_n(z)\le e^z\le P_n(z)+
\frac{z^{n+1}/(n+1)!}{1-z/(n+2)}.
\]

新素数筛、素数对数、厚度指数查询、零点求值和旧证书主程序执行数均为 0。外部论文中已完成的有限 RH 验证和 \(\vartheta\) 定理是解析输入，不伪装成这份小证书重新完成的计算。

本稿没有宣称原 \(a=2\) 核在 \(x>3\cdot10^{19}\) 上同样成立。这里的有限高度结果没有证明无穷高度 RH，没有消除原项目真实无界窗口普通素数亏缺或真实骨架锚点问题。

核验性质：作者解析证明与作者精确有理常数复算；不充当独立 Review 或正式 Result。

## 8. 不同固定倍率的附加显式实例：\(a=16\)

本轮倍率分支的 `VARIABLE_RATIO_KERNEL_AND_BIAS.md` 定义同一完整道路上的

\[
\Omega_{a,x}(t)=\begin{cases}
\dfrac{a}{a-1}(1-x/t),&x<t\le ax,\\
\dfrac{a^2x/t-1}{a-1},&ax<t<a^2x,\\
0,&\text{其他},
\end{cases}
\quad
G_a(x)=\sum_n\Omega_{a,x}(n)-\sum_p\Omega_{a,x}(p)\log p.
\]

当 \(a=2\) 时这是前面的原核。对预先固定的 \(a>1\)，该分支证明有限高度通用式

\[
\frac{G_a(x)}{\sqrt x}\ge
\delta(a)-2\sqrt a\epsilon
-\frac{2a\sqrt a}{a-1}R_H
-\frac{2a(a+1)}{a-1}\sqrt xR_H
-\frac2{\sqrt x},\tag{8.1}
\]

前提是 \(|\vartheta(t)-t|\le\epsilon t\) 对整个 \([\sqrt x,a\sqrt x]\) 成立。
倍率分支的尾记号是 \(\sum_{|\gamma|>H}|c_\rho|\)；由 (3.2)，它不超过本文的 \(R_H=\sum_{|\gamma|>H}\gamma^{-2}\)，故可用同一个已认证上界替换。
这里的平凡尾仍非负，完整背景变差仍为 2。该分支准确使用 \(q^*(a)\) 及其完整源前缀计算 \(\delta(a)\)，没有删除真实前史。

冻结倍率证书给出

\[
\delta(16)>4.59116741492220803530277003033088874,
\quad\frac{2a\sqrt a}{a-1}=\frac{128}{15},
\quad\frac{2a(a+1)}{a-1}=\frac{544}{15}.
\]

在 \(4\cdot10^6\le x\le10^{21}\) 上，可以统一取
\(\epsilon\le(793/200)/(38/5)^2\)、\(\sqrt x\le32\cdot10^9\)、\(2/\sqrt x\le1/1000\)。
代入 (8.1) 的严格向外下界为

\[
4.59116741492220803530277003033088874
-\frac{793}{1444}-\frac{128}{15}\frac3{10^{12}}
-\frac{544}{15}(32\cdot10^9)\frac3{10^{12}}-\frac1{1000}
>0.55939843982735595774044316052479455.
\]

因此另有

\[
\boxed{G_{16}(x)>\frac12\sqrt x
\quad(4\cdot10^6\le x\le10^{21},\ x\ \text{实}).}\tag{8.2}
\]

这个附加实例比较了固定倍率对有限高度支付的影响。它的源跨度是 \([x,256x]\)，不是原核的 \([x,4x]\)，因此不能把 \(10^{21}\) 当成原 \(G=G_2\) 的已证上端。对应原道路采样为 \(x,16x,256x\)，相位、端点和前史都沿用真实定义。该实例仅复用冻结倍率常数证书，未重算 \(q^*(16)\)，也未搜索最佳倍率。
