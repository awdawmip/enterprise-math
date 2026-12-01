# 原固定核：临界四次高度、对数六次支付与零自由区加强

日期：2026-12-01（UTC）。作者分支：finite_tail / height。
科学前驱：第14轮 Source `2e2f0d345bfe2f7c7c0f56835a6a9e6cbab82e59`。
继续 P000 / Heartbeat X6 固定原生轴上的既有辅助标量观察；本文使用原
\(G=G_2\)、完整整数背景、普通素数、原 \(1/n\) 与全部实端点。

## 1. 本轮的三个结论

令 \(\mathrm{RH}(H)\) 表示所有非平凡零点 \(|\Im\rho|\le H\)
均在临界线上。以下结论的条件是这个有限高度命题，不包含新的实际零点验证。

**定理 A（明确阈值的临界对数六次转移）。** 若
\(\mathrm{RH}(H)\) 且 \(\log H\ge1000\)，则

\[
\boxed{G(x)>\frac1{50}\sqrt x\qquad
1\le x\le\frac{10^{-12}H^4}{(\log H)^6}.}
\tag{A}
\]

在其高段 \(x\ge10^{14}\) 上，本文实际支付的安全余量超过
\(0.06254993626469151383\)。

**定理 B（连续密度包络的准确临界常数）。** 令
\(Y_c(H)=cH^4/(\log H)^6\)，\(c>0\) 固定。
本轮定义的反射—连续密度包络 \(\mathcal E_H\) 满足

\[
\boxed{\frac{\mathcal E_H(Y_c(H))}{\sqrt{Y_c(H)}}
\longrightarrow69480\sqrt c.}
\tag{B}
\]

因此对每个固定

\[
0<c<
\left(\frac{\delta_*-1/50}{69480}\right)^2,
\]

充分大且满足 \(\mathrm{RH}(H)\) 的 H 都可转移到 \(Y_c(H)\)。
仅使用已认证 \(\delta_*\) 的下端，充分的 c 上限已经超过
\(8.28419111780531299\cdot10^{-12}\)。
六次对数是这个未加入零自由带的密度包络的临界幂，不是实际零点尾的下界。

**定理 C（已证零自由带带来的加强）。** 令

\[
L=\log H,\qquad V=\left(\frac L{\log L}\right)^{1/3}.
\]

采用 Ford 的已证显式 Vinogradov–Korobov 零自由带。若
\(\mathrm{RH}(H)\) 且 \(L\ge10^{24}\)，则

\[
\boxed{G(x)>\frac1{50}\sqrt x\qquad
1\le x\le H^4\exp(V/25).}
\tag{C}
\]

在高段 \(x\ge10^{14}\)，本文安全余量超过
\(0.21587807994308347\)。阈值非常保守，作用是把充分大条件变成明确有效条件。
更一般地，对任意预先固定

\[
0<d<\frac8{3\cdot57.54}
=0.04634457189201714749\ldots,
\]

存在有效 H 阈值，使 \(\mathrm{RH}(H)\) 可转移到
\(H^4\exp(dV)\)。当前实际验证高度及第14轮的数值上端均未因此改变。

## 2. 同一原核与通用反射尾包络

原核为

\[
\Omega_x(t)=\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其余},
\end{cases}\qquad
G(x)=\sum_n\Omega_x(n)-\sum_p\Omega_x(p)\log p.
\]

前驱已经证明完整道路的绝对零点展开及准确分解

\[
G(x)=T(x)-K(x)+Q(x),\qquad |K(x)|\le2,
\]

\[
T(x)=3q^*(2x)-q^*(4x)-2q^*(x),\quad
c_\rho=\frac1{\rho(1-\rho)},\quad |c_\rho|\le\gamma^{-2}.
\]

若 \(\mathrm{RH}(H)\) 成立，低谱幅值至多
\(\sqrt x(C_T+4\sqrt2R_H)\)，且平方素数项给出

\[
\frac{G(x)}{\sqrt x}\ge
\delta_*-2\sqrt2\epsilon-4\sqrt2R_H
-\frac{|T_{>H}(x)|}{\sqrt x}-\frac2{\sqrt x},
\tag{1}
\]

其中

\[
\delta_*>0.21997921744308347363772603210364505.
\]

第14轮的反射低谱改进
\(4\sqrt2R_H\mapsto\sqrt2R_H/(6H^2)\) 可直接代入；本附件保留较宽的旧项，
使新高度结论可独立接到原公式。平方误差在所有 \(x\ge10^{14}\) 上可统一取
\(\epsilon\le1/1280\)，前驱初段 \([1,10^{14}]\) 有既有全实证据。

对任意截断高度 \(U\)，定义

\[
R_U=\sum_{|\gamma|>U}\gamma^{-2},\qquad
D_U(\sigma)=\sum_{|\gamma|>U,\,\beta>\sigma}\gamma^{-2}.
\]

记作者密度函数为 \(N(\sigma,t)\)，只计正高度且实部严格大于 \(\sigma\)。
本稿统一取高度约定 \(0<\gamma\le t\)。若来源在高度端点使用严格不等号，
对 t 从上取极限即可得到同一连续右端上界；这不改变任何系数。
无论是否知道 \(\mathrm{RH}(U)\)，分部积分都给

\[
D_U(\sigma)
=-\frac{2N(\sigma,U)}{U^2}
+4\int_U^\infty\frac{N(\sigma,t)}{t^3}\,dt
\le4\int_U^\infty\frac{N(\sigma,t)}{t^3}\,dt.
\tag{2}
\]

所以高度恰为零点时，边界项中的 \(N(\sigma,U)\) 包含该高度的零点，
而左侧开尾不包含它们，公式仍准确；积分单点没有影响。
式 (2) 的上界保留了有利边界项的方向，后面在辅助高度 K 使用它时
无需假设 \(\mathrm{RH}(K)\)。

令

\[
f_x(b)=3(2x)^b+(4x)^b+2x^b,\qquad
P_x(b)=f_x(b)+f_x(1-b).
\]

零点反射配对与连续层积分给

\[
|T_{>U}(x)|\le
\frac12P_x(5/8)R_U+
\int_{5/8}^1P'_x(\sigma)D_U(\sigma)\,d\sigma.
\tag{3}
\]

这里 \(P'_x\) 对 \(\sigma\) 求导。低于首层的右侧零点与临界线零点
由基线支付。所有项非负，所以 Tonelli 换序成立。
实部恰等于层端点的零点不进入该端点的严格计数，但其此前连续层积分
完整保留；Lebesgue 积分的单点没有漏掉任何质量。

设 \(u=1-\sigma\)、\(u_0=3/8\)、\(\ell=\log x\)。准确有

\[
\frac{P_x(\sigma)}{\sqrt x}
=2\sum_{(m,s)=(3,2),(1,4),(2,1)}
m\sqrt s\cosh((\sigma-1/2)\log(sx)).
\tag{4}
\]

因此基线与连续层归一化上界随实数 \(x\ge1\) 非减。以下端点支付覆盖
整个相应实区间。另有简单上界

\[
\frac{P_x(5/8)}{\sqrt x}\le24x^{1/8},
\qquad
0\le\frac{P'_x(1-u)}{\sqrt x}
\le12(\ell+\log4)\sqrt x\,e^{-u\ell}.
\tag{5}
\]

## 3. 连续密度界与对数费用

沿用第14轮已核对的修正 Ramaré 公式（KLN 作者稿式 (1.5)）：

\[
N(\sigma,t)\le965(3t)^{\frac83(1-\sigma)}(\log t)^{5-2\sigma}
+51.5(\log t)^2,
\quad\sigma\ge0.52,\quad t\ge2000.
\tag{6}
\]

使用修正版965，不使用该稿脚注指出有误的旧4.9系数。
令 \(\alpha=8/3\)、\(M=\log U\)。对 \(0\le u\le3/8\)、\(M\ge1000\)，
式 (2) 与 \((1+v/M)^q\le e^{qv/M}\) 给出明确的统一上界

\[
\begin{aligned}
D_U(1-u)\le\mathcal D_U(u):={}&
\frac{3860\,3^{\alpha u}U^{\alpha u-2}M^{3+2u}}
{2-\alpha u-(3+2u)/M}\\
&+\frac{206\,U^{-2}M^2}{2-2/M}.
\end{aligned}
\tag{7}
\]

分母均为正。全零点计数的同一 Rosser 界也给

\[
R_U\le M/U\qquad(M\ge1000).
\tag{8}
\]

例如，其主项小于 \(M/(3U)\)，误差小于 \(3M/U^2\)，且 \(U>2000\)。

定义 \(\mathcal E_U(x)\) 为式 (3) 右侧用 (7)、(8) 放大后的包络。
令

\[
B(U,x)=\ell-\alpha M-2\log M-\alpha\log3.
\tag{9}
\]

若 \(B(U,x)>0\)，主密度层的积分是一个真正衰减的指数积分，
其宽度为 \(1/B(U,x)\)。这一步保留了此前粗估计丢掉的
\(1/\log H\) 因子。

在 \(M\ge1000\)、\(3M\le\ell\)、\(\ell+\log4\le5M\)、
\(B(U,x)\ge6M/5\) 下，有可复用的粗界

\[
\frac{\mathcal E_U(x)}{\sqrt x}
\le12x^{1/8}\frac M U
+210000\,\frac{\sqrt x}{U^2}M^3.
\tag{10}
\]

若该段全部零点另外满足 \(\beta\le1-\eta\)，则连续层只需积分
\(u\ge\eta\)，得到

\[
\frac{\text{该段高尾包络}}{\sqrt x}
\le12x^{1/8}\frac M U
+210000\,\frac{\sqrt x}{U^2}M^3e^{-B(U,x)\eta}.
\tag{11}
\]

常数来源可直接核对：第一分母大于199/200，第二分母大于199/100，
两项密度系数分别小于3880与104；结合 (5) 后，常数不超过
\(3880\cdot12\cdot25/6+104\cdot12\cdot5/3<210000\)。
第二密度项的 \(M^2\) 由 \(M^3\) 包住，且其指数衰减更快。

## 4. 定理 A 的有效支付

取 \(L=\log H\ge1000\)、\(c=10^{-12}\)、
\(Y=cH^4/L^6\)。于是

\[
\ell=\log Y=4L-6\log L-12\log10.
\]

有限有理 Taylor 和认证了
\(\log1000<7\)、\(\log10<7/3\)、\(\log3<9/8\)。
在 \(L=1000\) 检查并用导数延伸可得

\[
3L\le\ell,\quad\ell+\log4\le4L,\qquad
B(H,Y)=\tfrac43L-8\log L-12\log10-\tfrac83\log3
\ge\tfrac65L.
\tag{12}
\]

这次使用比 (10) 稍细的有理常数：主密度层至多

\[
\frac{3860}{199/200}\cdot\frac{12\cdot4L}{6L/5}
\frac{\sqrt Y}{H^2}L^3
=\frac{30880000}{199}\sqrt c.
\tag{13}
\]

第二密度项至多
\((329600/199)\sqrt c/L\)。基线利用 \(c\le1\)、
\(L^{1/4}\le e^{L/4}\) 及 \(e^{L/4}\ge(L/4)^3/6\)，至多
\(4608/L^3\)。低谱项由 \(4\sqrt2<6\)、
\(e^L\ge L^3/6\) 得 \(4\sqrt2R_H\le36/L^2\)。

因此 \(x\in[10^{14},Y]\) 的统一安全下界为

\[
\begin{aligned}
\frac{G(x)}{\sqrt x} >{}&
0.21997921744308347363772603210364505\\
&-\frac{30880000}{199}\,10^{-6}
-\frac{329600}{199}\,10^{-9}
-\frac{4608}{1000^3}-\frac{36}{1000^2}\\
&-\frac{2(283/200)}{1280}-2\cdot10^{-7}\\
>{}&0.06254993626469151383873105722927319.
\end{aligned}
\tag{14}
\]

连同既有 \([1,10^{14}]\) 证据，证明定理 A。

## 5. 定理 B：69480 与临界对数六次

固定 c，令 \(x=cH^4/L^6\)，在连续层中作 \(z=uL\)。
对固定 z，第一密度项满足

\[
\mathcal D_H(z/L)
\sim1930 H^{-2}L^3e^{\alpha z}.
\]

原核导数满足

\[
\frac{P'_x(1-z/L)}{\sqrt x}
\sim12\sqrt x\,(4L)e^{-4z}.
\]

这里12是 \(3\cdot2+1\cdot4+2\cdot1\)。因
\(\sqrt xH^{-2}L^3=\sqrt c\) 且 \(du=dz/L\)，主层极限为

\[
1930\cdot12\cdot4\sqrt c
\int_0^\infty e^{-(4-8/3)z}\,dz
=69480\sqrt c.
\]

支配收敛成立：对充分大的 L，指数至少按
\(\exp[-(4-8/3)z/2]\) 衰减，分母统一有正下界，系数有统一上界。
第二密度项为 \(O(\sqrt c/L)\)，基线为
\(O(H^{-1/2}L^{1/4})\)，均趋零。

更一般地，把 \(L^6\) 换成 \(L^A\)，同一包络满足

\[
\frac{\mathcal E_H(cH^4/L^A)}{\sqrt{cH^4/L^A}}
\sim69480\sqrt c\,L^{3-A/2}.
\tag{15}
\]

因此 A>6 时该包络趋零；A=6 时需支付固定常数；A<6 时这个包络发散。
式 (15) 只描述这一明确包络，不构成实际零点尾必然很大的结论。

若 \(69480\sqrt c<\delta_*-1/50\)，可选一个固定大 X0 使平方及背景
费用小于剩余余量，再用上述极限控制 \([X0,Y_c(H)]\)。
中间固定区间 \([10^{14},X0]\) 用原有限高度转移式，其高尾随
\(H\to\infty\) 一致趋零；初段继续复用前驱。这完整说明定理 B 的
全实区间量词，没有要求 X0 之前的无限新源计算。

## 6. 定理 C：零自由带在随高度变化时如何支付

Ford 修订作者稿 Theorem 5 给出：对 \(|t|\ge3\)，

\[
\zeta(\beta+it)\ne0\quad\text{若}\quad
1-\beta\le\nu(t):=
\frac1{57.54(\log|t|)^{2/3}(\log\log|t|)^{1/3}}.
\tag{16}
\]

不能把 \(\nu(H)\) 当作全部 \(t>H\) 的统一宽度。为准确处理其变化，取

\[
Y=H^4e^{V/25},\qquad K=He^{V/50},\qquad M=\log K=L+V/50.
\]

将尾分为 \(H<|\gamma|\le K\) 和 \(|\gamma|>K\)。第一段由于
\(\nu(t)\) 递减，全部满足 \(\beta<1-\nu(K)\)；使用 (11)。
第二段使用 (10) 和式 (2) 的有利边界，完全不假设 \(\mathrm{RH}(K)\)。

### 6.1 近尾

若 \(L\ge10^{24}\)，有 \(V/L\le L^{-2/3}\le10^{-16}\)。
所以

\[
M\le\frac{1001}{1000}L,\qquad
\log M\le\frac{1001}{1000}\log L,
\qquad
\nu(K)\ge\frac{99}{100\cdot57.54}\frac VL.
\tag{17}
\]

例如后一式先有系数1000/1001，再向下取99/100。
\(\log L\le L/1000\)、\((8/3)\log3\le3\) 给

\[
B(H,Y)=\tfrac43L+V/25-2\log L-\tfrac83\log3
\ge\frac{33}{25}L.
\]

精确有理比较认证

\[
\frac{33}{25}\frac{99}{100\cdot57.54}-\frac1{50}
>\frac1{400}.
\tag{18}
\]

于是近尾密度费用至多
\(210000L^3e^{-V/400}\)。

### 6.2 远尾

有 \(3M\le\log Y\)、\(\log(4Y)\le5M\) 及

\[
B(K,Y)\ge\frac65M.
\]

后一式例如由
\(4000/1001-8/3-3/1000>6/5\) 验证。
由于

\[
\frac{\sqrt Y}{K^2}=e^{-V/50},\qquad M^3\le8L^3,
\]

远尾密度费用至多 \(1680000L^3e^{-V/50}\)。
两段基线合计小于 \(48Le^{-L/3}\)。因此

\[
\frac{|T_{>H}(Y)|}{\sqrt Y}
\le48Le^{-L/3}+1890000L^3e^{-V/400}.
\tag{19}
\]

### 6.3 明确阈值

对 \(L\ge10^{24}\)，有 \(\log L\le L^{1/4}\)，故
\(V\ge z:=L^{1/4}\ge10^6\)。函数 \(z^{12}e^{-z/400}\)
在 \(z\ge10^6\) 递减。有限整数比较给

\[
e^{2500}\ge\frac{2500^{50}}{50!}>10^{81}.
\]

所以式 (19) 的密度部分小于
\(1890000\cdot10^{72}/10^{81}=0.00189\)。
基线由 \(e^{L/3}\ge(L/3)^3/6\) 支付为 \(7776/L^2\)。
归一化总尾小于 \(1/500\)。把它代入 (1)，连同
\(4\sqrt2R_H\le36/L^2\) 与旧平方、背景支付，得到定理 C。

### 6.4 一般 d 的阈值

取 \(Y=H^4e^{dV}\)、\(K=He^{\lambda V}\)。
近尾的指数主量为

\[
\left[\frac d2-\frac{4-8/3}{57.54}+o(1)\right]V,
\]

远尾的指数主量为 \((d/2-2\lambda)V\)。
选择 \(d<8/(3\cdot57.54)\) 和任意固定 \(\lambda>d/4\)，
两者均严格衰减，且吸收全部对数因子。式 (C) 选用
\(d=1/25,\lambda=1/50\) 并将充分大条件显式化。

## 7. 一般零密度指数怎样改变高度尺度

这部分给出接口，不引入未核对的现代数值常数。
设近 \(\sigma=1\) 的已证密度界为

\[
N(1-u,T)\le A(u)T^{a u}(\log T)^{b+cu}
+B(\log T)^{b_0},
\]

其中 \(0\le a<4\)、\(A(u)\to A_0>0\)、\(0\le b_0<b\)，
各条件在一个固定小区间 \(0<u\le u_1\) 上统一。
余下固定实部区间可继续用现有 Ramaré 界控制。相同端点积分给

\[
\frac{\mathcal E_H(c_0H^4/(\log H)^{2b})}
{\sqrt{c_0H^4/(\log H)^{2b}}}
\longrightarrow\frac{96A_0}{4-a}\sqrt{c_0}.
\tag{20}
\]

若 \(b_0=b\)，再加 \(24B\sqrt{c_0}\)；若 \(b_0>b\)，
对数阶须按较大的 \(b_0\) 支付。零自由带常数 R 则给允许的
伸展系数 \(d<2(4-a)/R\)。

若只有一个统一幂次描述 \(N(\sigma,T)\ll
T^{p(\sigma)}(\log T)^{O(1)}\)，并满足交换与统一界条件，
全计数 \(R_H\ll H^{-1}\log H\) 和密度积分共同给质量幂

\[
m(\sigma)=\max\{1,2-p(\sigma)\}.
\]

未使用零自由带时，严格幂次转移的包络阈值为

\[
r_* =\inf_{1/2<\sigma\le1}
\frac{m(\sigma)}{\sigma-1/2}.
\tag{21}
\]

例如 \(p(\sigma)=a(1-\sigma)\)、\(a\ge0\) 时，

\[
r_*=\begin{cases}
4,&a\le4,\\
\dfrac{2a}{a-2},&a>4.
\end{cases}
\]

因此将已有 a<4 的密度指数继续改善，首先改善临界常数、对数损失和
零自由带的伸展系数；在仅有这些非振荡质量包络的接口中，\(\sigma\uparrow1\)
给出的固定幂次端点仍是4。零自由带改变的是临界幂次附近的更细尺度。
这属于所声明包络方法的结论，不限制真实相位抵消可能带来的进一步改善。

### 7.1 原三点共同相位的点态界已达到几何最大值

令 \(\theta=\gamma\log2\)。原三点的无分母乘子为

\[
M_\beta(\theta)=3\cdot2^\beta e^{i\theta}
-4^\beta e^{2i\theta}-2.
\]

三角不等式在 \(\theta=\pi\pmod{2\pi}\) 准确取等号，因此

\[
\max_\theta|M_\beta(\theta)|
=4^\beta+3\cdot2^\beta+2.
\tag{22}
\]

特别地，这个上界在 \(\beta\uparrow1\) 时趋于12。
反射零点具有同一个 \(\theta\)，而
\(\gamma^2c_{\beta+i\gamma}\to1\)（\(\beta\) 在闭条带上统一），
所以反射对的三角包络也不能仅靠保留这一共同相位取得一个统一的
渐近严格比例改进。这只说明：在容许参数 \((\beta,\gamma)\) 上的
点态几何支付已紧。没有声称真实 zeta 零点占据这些相位，亦没有声称
真实零点尾达到此上界。若要从相位继续改善，须额外证明真实零点纵坐标
的分布或相互抵消；本轮没有取得该项算术信息。

## 8. 来源、复算及证据层级

新增外部输入只有 Ford 显式零自由区；Ramaré密度、低谱常数、平方项和
前驱有限区间证据均接续第14轮。已实际打开的主来源为：

1. Kadiri–Lumley–Ng，作者2018年5月稿，式 (1.5) 与纠错脚注：
   <https://www.cs.uleth.ca/~kadiri/articles/Explicit-zero-density-for-the-Riemann-zeta-function-JMAA-May2018.pdf>
2. Kevin Ford，*Zero-free regions for the Riemann zeta function*，
   **2025-02-11 修订作者稿** Theorem 5（PDF第3页），包含红色勘正：
   <https://www.ford126.web.illinois.edu/wwwpapers/zeros.pdf>。
   版本日期由作者论文目录第19项明确给出：
   <https://www.ford126.web.illinois.edu/papers-ann.html>。
   原发表于 *Number Theory for the Millennium*, vol. II (2002), 25–56；
   本轮使用修订稿，访问日期为2026-12-01。

运行 `python3 certify_height_constants.py` 得到
`height_constants_certificate.json`。该程序用整数和 Fraction 检查全部
关键有理不等式、四条正 Taylor 多项式及一个指数正项；小数向外舍入。
分析中的单调性、分层、变量替换和支配收敛由本稿证明承担。

没有新增素数筛、素数查询、零点求值或新的 RH 验证高度。
这是作者证明与精确常数核验，尚无新增独立 Review 或形式化 Result。
