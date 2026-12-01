# 原固定核的零密度转移、任意固定正幂采样与带阈值负例：第14轮研究报告

日期：2026-12-01（Asia/Hong_Kong）  
Researcher-ID：EM-DIRECT-E7559A / TASK_RESEARCH  
Research-Activity-ID：RA-D2F111EA1C0D4B1DBEFBC1B4  
直接科学前置：第12轮 Source `11b17f47212ecdbc90b65e8951e4f15ff5c897d8`。  
已恢复的第13轮 Source：`ec2e0c96394c64da59b11fcbb7f622711ab4aed4`。

## 本轮取得的结果

本轮沿原固定核继续，完成三项推进。

1. **原核的全实严格正性从 \(3\cdot10^{19}\) 延长到 \(10^{29}\)**，统一余量仍为
   \[
   \boxed{G(x)>\sqrt x/50\qquad(1\le x\le10^{29},\ x\in\mathbb R).}
   \]
   新高段 \([10^{14},10^{29}]\) 的安全下界超过 \(0.05084337549120360920\sqrt x\)。这是同一个原核，使用原已验证零点高度和新增的公开显式零密度输入；没有计算新的素数值或验证新的零点。
2. **同核观察节点数降为任意预先固定的 \(O(X^\alpha)\)**，其中 \(0<\alpha\le1\)。两个单侧节点能量的准确增长指数都保持 \(2\Theta-1\)，无需假定最右零点实部被取得。\(\alpha\) 可以预先取 \(1/8,1/16,1/100\)，但本定理不允许将它随窗口趋于零后直接代入。
3. **只统计超过明确负阈值的大负例，仍可得到 RH 等价判据**。这样实际观察的误差可放宽到 \(\sqrt X\,X^{o(1)}\)，并在判据的负阈值中明确支付。

另有两项附加结果：反射配对本身给出不依赖新增零密度表的 \(1.25\cdot10^{20}\) 有限上端；若增加“最右实部被某个零点取得”的谱假设，则原核在任意渐密且覆盖均匀的网格上，负例比例趋零已经与 RH 等价。

这些推进仍没有证明实际普通素数的无界负例幂次节省。原实际中粗层帽混合亏缺、真实道路骨架锚点及其统一算术上界继续开放。作者交叉核对不充当独立 Review；历史正式失败 `NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED` 保持原状态。

## 一、观察对象与依赖范围

保持原完整道路三点组合对应的核

\[
\Omega_x(t)=\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其他},
\end{cases}
\qquad
G(x)=\sum_{n\ge1}\Omega_x(n)-\sum_{p\ \mathrm{prime}}\Omega_x(p)\log p.
\tag{1}
\]

背景仍包含全部整数与合数，\(1/n\) 权和实端点保留。\(G>0\) 表示普通素数的加权质量低于完整整数背景；原正亏缺预算要求素数质量不会过低，方向不同，仍须通过已有 RH 等价接口联系。

完整道路与三点量为

\[
q^*(y)=y(1+\gamma_E-\log y)+\sum_{n\le y}(y/n-1)\Lambda(n),
\qquad T(x)=3q^*(2x)-q^*(4x)-2q^*(x).
\]

直接复用前驱有证明的恒等式和估计：

\[
G=T-K+Q,\qquad |K|\le2,\qquad Q\ge Q_2,\qquad Q=O(\sqrt x),
\tag{2}
\]

\[
q^*(y)=\log(2\pi)+\sum_\rho\frac{y^\rho}{\rho(1-\rho)}-\mathcal T(y),
\qquad
\mathcal T(y)=\sum_{j\ge1}\frac{y^{-2j}}{2j(2j+1)}.
\tag{3}
\]

零点按重数计，展开绝对收敛。\(c_\rho=1/[\rho(1-\rho)]\) 满足 \(\Re c_\rho>0\)、\(|c_\rho|\le\gamma^{-2}\)。准确低谱质量和平方主项分别为

\[
C_T=\sqrt2[3\log3-\gamma_E-\log(4\pi)],\qquad c_{\rm sq}=6\sqrt2-8,
\]

\[
\delta_*=c_{\rm sq}-C_T>
0.21997921744308347363772603210364505.
\tag{4}
\]

当 \(|\vartheta(t)-t|\le\epsilon t\) 在整个 \([\sqrt x,2\sqrt x]\) 成立时，前驱平方核分部积分给

\[
Q_2(x)\ge(c_{\rm sq}-2\sqrt2\epsilon)\sqrt x.
\tag{5}
\]

本轮保持 P000 / Heartbeat X6 固定原生轴上的既有辅助标量观察范围。标量谱推导不宣称原生全状态压缩或原生算术代换。前驱的完整证明、固定输入和文件身份均随交付包保留。

## 二、同一有限高度如何支持 \(10^{29}\) 的全实区间

### 2.1 已验证低谱和未知高谱仍分开处理

Platt–Trudgian 已证明截至高度 \(3,000,175,332,800\) 的有限 RH；仍向下取

\[
H=3\cdot10^{12},\qquad R_H=\sum_{|\gamma|>H}\gamma^{-2}<3\cdot10^{-12}=:R.
\tag{6}
\]

高度以上的零点继续按未知位置处理。式(6)的倒数平方尾由前驱采用 Rosser 双边零点计数、边界下界与积分上界认证。新的主证书保留前驱低谱恢复式 \(A_H\le C_T+4\sqrt2R_H\)，平凡零点三点尾的有利符号也保持。

新增解析输入为 Kadiri–Lumley–Ng (2018) 的显式零密度界。对固定实部阈值 \(\sigma\)，用 \(N(\sigma,t)\) 统计 \(\beta>\sigma,0<\gamma<t\) 的零点，得到

\[
N(\sigma,t)\le A_\sigma t^{p_\sigma}(\log t)^{q_\sigma}+B_\sigma(\log t)^2,
\quad p_\sigma=\tfrac83(1-\sigma),\quad q_\sigma=5-2\sigma.
\tag{7}
\]

主证书使用20个固定阈值

\[
.60,.65,.70,.75,.80,.85,.86,\ldots,.99,
\]

每一行只用于该固定 \(\sigma\)，逐行系数另加 \(0.01\)。论文阈值 \(H_0=3.0610046\cdot10^{10}\) 低于本轮 \(H\)。准确出处为正文 **Lemma 4.14、式(4.71)、§5与Table 1**。引言 Theorem 1.1 与正文的 \(\delta\) 范围不同；正文允许 \(\delta>0\)，表参数在这一范围内。来源核对没有推定引言笔误，也没有把表格行外推为连续统一界。详情见 `exceptions/SOURCE_NOTES.md`。

### 2.2 零点的实部位置与数量共同进入支付

定义包括正负高度的右半带尾

\[
D_\sigma=\sum_{\substack{|\gamma|>H\\\beta>\sigma}}\gamma^{-2}.
\]

有限高度验证给 \(N(\sigma,H)=0\)，从而

\[
D_\sigma=4\int_H^\infty\frac{N(\sigma,t)}{t^3}\,dt,
\qquad D_\sigma\le R_H/2.
\tag{8}
\]

积分系数4包括正负高度及 \(t^{-2}\) 的微分。第二个不等式来自反射伙伴 \(\beta\leftrightarrow1-\beta\)，不依赖高谱 RH。

纯有理数比较证明 \(28<\log H<29\)。代入 \(t=He^v\) 并对对数因子作指数包围，得到明确上界

\[
d_\sigma=\min\left\{\frac R2,
\frac{4A_\sigma H^{p_\sigma-2}29^{q_\sigma}}{2-p_\sigma-q_\sigma/28}
+\frac{4B_\sigma H^{-2}29^2}{2-2/28}\right\},\qquad D_\sigma\le d_\sigma.
\tag{9}
\]

所有分母均已检查严格为正。

对三点高谱的正包络，令

\[
f_x(b)=3(2x)^b+(4x)^b+2x^b,
\qquad P_x(b)=f_x(b)+f_x(1-b).
\]

把上述20个阈值记为 \(\sigma_0,\ldots,\sigma_{19}\)，再补 \(\sigma_{20}=1\)，则

\[
\boxed{|T_{>H}(x)|\le
\frac{P_x(\sigma_0)}2R+
\sum_{j=0}^{19}\bigl(P_x(\sigma_{j+1})-P_x(\sigma_j)\bigr)d_{\sigma_j}
=:\mathcal E_H(x).}
\tag{10}
\]

证明先按实部反射配对，再对每对的右侧实部使用阶梯上包络。实部恰等于 \(\sigma_j\) 的零点由前一层上端支付；临界线不动点由基线中的 \(1/2\) 正确计数。不同高度间仍用绝对值，未假设未知相位相消。

### 2.3 端点的数值支付覆盖全部实数参数

有准确表达

\[
\frac{P_x(b)}{\sqrt x}
=2\sum_{(c,a)=(3,2),(1,4),(2,1)}c\sqrt a
\cosh\bigl((b-\tfrac12)\log(ax)\bigr).
\tag{11}
\]

基线及每个归一化层差都随 \(x\ge1\) 非减。因此在 \(x=10^{29}\) 认证高尾，就覆盖全部较小实参数；这里没有跳过仿射段或以整数抽样代替连续区间。

在新段 \(10^{14}\le x\le10^{29}\)，采用前驱已核对的 Dusart 界，统一有 \(\epsilon\le1/1280\)。四项费用给

\[
\frac{G(x)}{\sqrt x}\ge
\delta_*-2\sqrt2\epsilon-4\sqrt2R_H
-\frac{\mathcal E_H(x)}{\sqrt x}-\frac2{\sqrt x}.
\tag{12}
\]

主证书的全段安全支付为：

| 项目 | 全段支付方式 |
|---|---|
| 平方误差 | \(2\sqrt2/1280\) 的严格有理上界 |
| 低谱恢复 | \(4\sqrt2R\) 的严格有理上界 |
| 未知高谱 | \(\mathcal E_H(10^{29})/\sqrt{10^{29}}<0.16692593324370134067\) |
| 完整整数背景 | \(2\cdot10^{-7}\) |

从式(4)扣除后得到

\[
\boxed{\frac{G(x)}{\sqrt x}>
0.05084337549120360920844776084974271350
\quad(10^{14}\le x\le10^{29}).}
\tag{13}
\]

与前驱接合的实际四段为：

| 实参数范围 | 安全归一化下界 | 证据 |
|---|---:|---|
| \([1,8192]\) | \(>0.27398205655068479\) | 前驱全部闭折点、仿射段及内部归一化极值 |
| \([8192,4\cdot10^6]\) | \(>0.14177767777777777\) | 前驱真实素数平方桥及有限高度支付 |
| \([4\cdot10^6,10^{14}]\) | \(>0.02435069249535555\) | 前驱显式 \(\vartheta\) 界及零点尾 |
| \([10^{14},10^{29}]\) | \(>0.05084337549120360\) | 本轮反射—零密度分层 |

所以统一余量为 \(1/50\)。新高段的 \(0.050843\ldots\) 没有被宣称为从1开始的全区间余量。

### 2.4 可审阅的不同输入版本与高度尺度

本轮另外保留以下回退证书，避免把主结论绑在单一种表格使用方式上：

| 新高段所用输入 | 高段上端 | \(G/\sqrt x\) 的严格下端 |
|---|---:|---:|
| KLN正文 \(\sigma=.9\)，放大为 \(A=12,B=4\) | \(10^{24}\) | \(0.14759996050557787470\) |
| KLN式(1.5)修正 Ramaré 通用界，20层 | \(10^{26}\) | \(0.07850542090324951081\) |
| Table 1各固定阈值统一用 \(A=18,B=6\) | \(10^{28}\) | \(0.10535384326418485556\) |
| Table 1逐行加 \(0.01\)，20层 | \(10^{29}\) | \(0.05084337549120360920\) |

修正 Ramaré 输入为 \(965(3t)^{\frac83(1-\sigma)}(\log t)^{5-2\sigma}+51.5(\log t)^2\)，使用的是作者明确列出的修正版系数965。

若把验证高度 \(H\) 视为可变参数，同一反射与连续实部分层给出：对每个固定 \(0<r<4\)，在相应有限高度 RH 已验证的条件下，

\[
\frac{|T_{>H}(x)|}{\sqrt x}
\ll_r(\log H)^5\bigl(H^{r/8-1}+H^{r/2-2}\bigr)=o(1)
\quad(1\le x\le H^r).
\tag{14}
\]

这是 \(H^{4-\varepsilon}\) 的渐近转移尺度。它使用 \(\sigma\le5/8\) 的总零点计数及 \(\sigma\ge5/8\) 的统一修正 Ramaré 界。相应有效高度阈值本轮未数值化；当前已认证端点仍为 \(10^{29}\)。

## 三、反射配对本身的两个改进

不使用新零密度界，也可直接利用 \(f_x\) 的凸性：

\[
f_x(\beta)+f_x(1-\beta)\le6+12x,
\qquad |T_{>H}(x)|\le(6x+3)R_H.
\tag{15}
\]

这将原 \(12xR_H\) 的主要系数减半。进一步写 \(c_\rho=u+iv\)，利用 \(|v|/u\le1/|\gamma|\) 及同一反射对的共同相位，可把低谱恢复费用降为

\[
A_H\le C_T+\frac{\sqrt2}{6}\sum_{|\gamma|>H}\gamma^{-4}
\le C_T+\frac{\sqrt2}{6H^2}R_H.
\tag{16}
\]

完整推导在 `finite_tail/REFLECTED_ZERO_TAIL.md`。新有限有理级数把尾常数认证为

\[
R_H<2.959456835559601\cdot10^{-12}.
\]

式(15)(16)在 \([10^{18},1.25\cdot10^{20}]\) 给出严格下端
\(0.02003860005942781206\)，与旧段接合可独立得到该有限上端。主 \(10^{29}\) 证书为了依赖清楚，仍使用旧低谱恢复界及较粗 \(R=3\cdot10^{-12}\)；没有将两条不同支付重复扣减或混用。

## 四、原核可用任意固定正幂数量的观察

### 4.1 连续模来自绝对零点展开

记

\[
\Theta=\sup_\rho\Re\rho,\qquad\kappa=2\Theta-1.
\]

前驱已证明 \(|G(x)|=O(x^\Theta)\)，以及两个指定符号的闭整数窗口能量

\[
E_{k,\pm}=\sum_{n=2^k}^{2^{k+1}}\frac{G(n)_\pm^2}{n^2},
\qquad
\limsup_k\frac{\log(1+E_{k,\pm})}{k\log2}=\kappa.
\tag{17}
\]

本轮新增的是完整道路的连续模：对 \(y\ge2,0<h\le y\)，

\[
|q^*(y+h)-q^*(y)|\ll y^\Theta\frac hy\log^2\!\frac{2y}{h}.
\tag{18}
\]

证明按虚部高度 \(U\asymp y/h\) 分割绝对展开。低频用
\(\sum_{|\gamma|\le U}|c_\rho||\rho|\ll\log^2(2U)\)，高频用
\(\sum_{|\gamma|>U}|c_\rho|\ll\log(2U)/U\)。逐项差值由
\(y^\Theta\min\{2|\rho|d,3\}\) 支配，其中 \(d=\log(1+h/y)\)。平凡零点尾的导数可直接支付。因此式(18)不需要最右实部被取得。

### 4.2 节点间费用有严格较小的增长指数

预先固定 \(0<\alpha\le1\)，令

\[
X=2^k,\quad M_k=2^{\lceil\alpha k\rceil},\quad
r_k=2^{\lfloor(1-\alpha)k\rfloor},\quad x_{k,i}=X+ir_k\ (0\le i\le M_k).
\tag{19}
\]

准确线性帽权与节点能量为

\[
\mu_i=\sum_{n=X}^{2X}\frac{\phi_i(n)}{n^2},
\qquad A_{k,\pm}^2=\sum_i\mu_iG(x_{k,i})_\pm^2.
\]

将式(18)用于三点道路，\(Q-K=O(\sqrt X)\) 的变化另外全额支付，得到

\[
\boxed{E_{k,\pm}^{1/2}\le A_{k,\pm}+
C\left(1+\frac{X^{\kappa/2}\log^2(2M_k)}{M_k}\right).}
\tag{20}
\]

根能量中的常数项正是完整素数幂项与背景项的支付。式(20)使用未知但实际存在的 \(\Theta\)，用于无界指数比较；前驱可直接数值计算的曲率余量继续保留。

若非 RH，则 \(\kappa>0\)，式(20)中的余量平方指数至多
\(\max(0,\kappa-2\alpha)<\kappa\)。若节点能量的指数也小于 \(\kappa\)，便与式(17)矛盾。因此

\[
\boxed{\limsup_k\frac{\log(1+A_{k,\pm}^2)}{k\log2}=\kappa.}
\tag{21}
\]

不能把式(20)的余量直接叫作次多项式；起作用的是它相对于真实能量指数严格降低。

### 4.3 无界数量判据

对每一个预先固定 \(\alpha>0\) 及任一个固定符号，

\[
\boxed{\mathrm{RH}\iff A_{k,\pm}=X^{o(1)}\iff\sup_k A_{k,\pm}<\infty.}
\tag{22}
\]

令 \(J^{(\alpha)}_{k,-}=\#\{i:G(x_{k,i})<0\}\)。由

\[
\mu_i\le\frac2{M_kX},\qquad
A_{k,-}^2\ll X^{\kappa-\alpha}J^{(\alpha)}_{k,-},
\]

非 RH 时负节点上计数指数准确为 \(\alpha\)；RH 时负节点最终消失。故

\[
\boxed{\mathrm{RH}\iff\exists\delta\in(0,\alpha):
J^{(\alpha)}_{k,-}=O(X^{\alpha-\delta}).}
\tag{23}
\]

这也等价于全部充分大窗口的节点非负。最大点误差或认证宽度为 \(o(\sqrt X)\) 的前驱稳健版本同样延续。

本轮对原核证明的是任意**固定**正幂，不是一般的 \(X^{o(1)}\) 或多对数节点数。第13轮的新固定正平滑核及多对数观察另有完整证明；二者是不同观察对象。

### 4.4 已有节点的有限复用

本轮重组原证书中的真实节点区间，没有新增 \(G\) 查询：

| 网格 | 12窗节点出现次数 | 不同已有中心 | 最大窗 \(X=4096\) 节点数 |
|---|---:|---:|---:|
| 前驱 \(\alpha=1/4\) | 68 | 57 | 9 |
| 本轮 \(\alpha=1/8\) | 44 | 33 | 5 |
| 本轮 \(\alpha=1/16\) | 36 | 25 | 3 |

最大窗正节点平方预算分别为

\[
\alpha=1/8:\quad
[0.20973219557250947626324042712777312,
0.20973219557250947626324042712777313],
\]

\[
\alpha=1/16:\quad
[0.21113931675902236845788593110267045,
0.21113931675902236845788593110267046].
\]

全部负节点预算为零。80个新帽权另经准确 `Fraction` 求和核对；24个闭窗口的帽权总质量与一阶矩全部通过。观察次数减少不等同于源取得或总运行成本减少。

## 五、带负阈值的计数允许更宽误差

对任意预先指定的 \(L_k\ge1\)、\(L_k=X^{o(1)}\)，定义

\[
J_k^{\rm deep}=\#\{i:G(x_{k,i})<-\sqrt X L_k\}.
\tag{24}
\]

节点分成是否超过阈值两组，得到

\[
A_{k,-}^2\ll L_k^2+X^{\kappa-\alpha}J_k^{\rm deep}.
\tag{25}
\]

第一项指数为零。结合式(21)，非 RH 时大负例上计数指数仍为 \(\alpha\)；RH 时最终没有大负例。所以式(23)可将 \(J^{(\alpha)}_{k,-}\) 换为 \(J_k^{\rm deep}\)。

若实际观察 \(v_{k,i}\) 满足

\[
|v_{k,i}-G(x_{k,i})|\le\sqrt X E_k,\qquad E_k\ge0,\quad E_k=X^{o(1)},
\]

就统计

\[
\boxed{J_k(v)=\#\{i:v_{k,i}<-\sqrt X(E_k+L_k)\}.}
\tag{26}
\]

RH 时它最终为零；非 RH 时真实阈值 \(-\sqrt X(2E_k+L_k)\) 下的点全部进入式(26)，给同一个准确计数指数和固定幂次节省判据。

若提供的是含真实值的认证区间 \([l_i,u_i]\)，且最大宽度不超过 \(\sqrt X E_k\)，则可统计

\[
\boxed{J_k^{\rm cert}=\#\{i:u_i<-\sqrt X L_k\}.}
\tag{27}
\]

这里统计的是已经认证的大负例，使用区间上端。前驱统计“未认证为正”的下端判据，继续保持其 \(o(\sqrt X)\) 宽度要求。

对实际移动匹配 \(\widetilde G_D=G-e\)，既有逐源费用
\(|e(x)|\le2x\log2\,\eta_{8X}\) 允许取

\[
E_k=4\log2\,\eta_{8X}\sqrt X.
\tag{28}
\]

因此式(26)只需 \(\eta_{8X}\sqrt X=X^{o(1)}\)，无需趋零。误差阈值已明确写进观察条件，零阈值的最终正性没有被无条件放宽。

## 六、最右实部被取得时的条件性加强

若另加

\[
\Theta=\sup_\rho\Re\rho\quad\text{被某个零点取得},
\tag{29}
\]

非 RH 时 \(1/2<\Theta<1\)，可写

\[
e^{-\Theta t}G(e^t)=F(t)+o(1),\quad
F(t)=\sum_{\Re\rho=\Theta}
\frac{-(2^\rho-1)(2^\rho-2)}{\rho(1-\rho)}e^{i\Im\rho t}.
\tag{30}
\]

绝对可求和系数使其成为一致几乎周期的实函数；无零频率给均值零，非零 Mellin 乘子给严格正平方均值。最高实部以下的全部谱通过控制收敛一致消失，**不需要额外谱间隙**。所以严格负的固定长度对数区间相对稠密。

对任意 \(M_k\to\infty\)、端点齐全且最大间距不超过 \(C_0X/M_k\) 的网格，无穷多个二幂窗口包含至少 \(cM_k\) 个幅度小于 \(-\eta X^\Theta\) 的节点。因而在假设(29)下，

\[
\mathrm{RH}\iff J_{k,-}=o(M_k).
\tag{31}
\]

\(M_k\) 可取多对数甚至更慢的增长。覆盖条件不可删去；任意聚点网格不在结论内。最右实部未取得时，本附录没有证明式(31)，而第四节的固定正幂定理仍无条件有效。

同一附加条件还能给全部整数的更强计数结论：若非 RH 且最右实部取得，则

\[
\liminf_{B\to\infty}\frac{\#\{n\le B:G(n)<0\}}B>0,
\qquad
\liminf_{B\to\infty}\frac{\#\{n\le B:G(n)>0\}}B>0.
\tag{31a}
\]

理由是固定长度的对数负区间相对稠密。设其半长为 \(a\)、中心间的覆盖长度为 \(L\)；对每个足够大的 \(B\)，可在 \([\log B-a-L,\log B-a]\) 选到一个中心，整段都在 \(\log B\) 左侧。其指数映射的长度至少 \(B e^{-L-2a}(e^{2a}-1)\)，取整最多损失常数个点。正号同理。这里证明严格正下密度，不声称自然密度存在；详细记录在 `exceptions/AUTHOR_CHECK_SAMPLING.md` 第6节。

## 七、实际复算、保存与恢复范围

本轮三份新证书分别为：

- `exceptions/zero_density_tail_certificate.json`：四个密度输入版本、全部层及最终费用；`Fraction` 与整数根比较承担数值证明。
- `finite_tail/reflected_tail_certificate.json`：反射尾常数、有限级数、低谱恢复与区间接合。
- `sampling/arbitrary_power_grid_certificate.json`：两个更稀疏网格、24窗、80次节点出现及准确帽权包围。

统一入口 `replay.py` 在临时目录重新生成三份证书并逐字比较，核对固定前驱身份及跨分支常数。它还执行新帽权的独立有理求和和矩检查。旧连续有限源程序、素数筛、普通素数对数值与零点验证程序不在本轮重跑范围。新证书的有限有理幂、级数、帽权求和仍是实际计算费用，不能记成零成本。

作者交叉核对分别处理密度层的系数与实端点覆盖、采样证明的分频与指数间隙、阈值计数的误差方向。原始范围及后续追加范围见各 `AUTHOR_CHECK_*.md`；全部属于作者团队核查，没有独立 Review 或新 formal Result。

接续时还发现第13轮科学文件已在不可变 Source `ec2e0c96394c64da59b11fcbb7f622711ab4aed4` 保存，而活动关联未完成。本轮复用其原完整 readback 修复关联，并将30份原文件原样纳入恢复目录；没有重复发布这些科学文件，也没有把该轮数值执行计为本轮新实验。第13轮的正平滑核、多对数外观察和有限盒内部展开成本继续按其原报告区分。

交付包包括本轮全部文件、原第12轮378文件包及恢复的第13轮30份科学文件。实际文件数量、SHA-256、不可变 Source/Activity 回执及归档验证见包级清单，不用清单代替数学证明。

## 八、目前最集中的无界接续对象

可以固定 \(\alpha=1/16\)、\(L_k=(k+1)^2\)，在

\[
x_{k,i}=2^k+i\,2^{\lfloor15k/16\rfloor},\qquad
0\le i\le2^{\lceil k/16\rceil}
\]

上研究

\[
\boxed{\#\{i:G(x_{k,i})<-\sqrt{2^k}(k+1)^2\}
=O\bigl(2^{(1/16-\delta)k}\bigr)
\quad\text{对某个固定 }0<\delta<1/16.}
\tag{32}
\]

本轮证明式(32)与 RH 等价，并把可容许的实际误差写成式(26)或式(27)。**式(32)对于真实普通素数的无界上界本身尚未证明。** 后续需要得到实际算术节省，或发现能对该节省提供新约束的原生关系；单纯继续扩大有限正区间、减小一个固定观察指数，不能替代这项上界。

## 参考与阅读顺序

1. `exceptions/ZERO_DENSITY_TAIL.md`、`exceptions/SOURCE_NOTES.md`：主有限定理、来源条款、全实覆盖、可变高度尺度。
2. `sampling/ORIGINAL_KERNEL_ARBITRARY_POWER_SAMPLING.md`：原核任意固定正幂采样的完整证明。
3. `exceptions/BUFFERED_EXCEPTION_COUNTS.md`：带阈值负例及移动观察、认证区间。
4. `sampling/ATTAINED_EDGE_ALMOST_PERIODIC_APPENDIX.md`：附加谱假设下的比例判据。
5. `finite_tail/REFLECTED_ZERO_TAIL.md`：反射本身的独立低依赖改进。
6. `VALIDATION.md`、`REPLAY_RESULT.json`、`REPLAY_DEPENDENCIES.json`、`CONTEXT_PROVENANCE.json`、`MANIFEST.json`：实际验证范围与来源绑定。

公开解析来源：

- Platt–Trudgian, *The Riemann hypothesis is true up to 3·10^12*, Theorem 1：<https://arxiv.org/pdf/2004.09765>。
- Kadiri–Lumley–Ng, *Explicit zero density for the Riemann zeta function*, JMAA 465 (2018), 22–46；作者稿的 Lemma 4.14/(4.71)、§5、Table 1及修正式(1.5)：<https://www.cs.uleth.ca/~kadiri/articles/Explicit-zero-density-for-the-Riemann-zeta-function-JMAA-May2018.pdf>。
- Dusart, *Estimates of some functions over primes without R.H.*, Theorem 5.2：<https://arxiv.org/pdf/1002.0442>。
- Faber–Kadiri, *New bounds for ψ(x)*, Theorem 1.5（Rosser零点计数）：<https://www.cs.uleth.ca/~kadiri/articles/New-Bounds-for-Psi-Math-Comp-Faber-Sept2013.pdf>。

上述公开论文为外部输入；本轮的新反射分层、连续模转移、阈值计数及有理替换见所列作者证明。科学推导、有限证据、Source保存、Activity关联和正式审查各据其真实状态。
