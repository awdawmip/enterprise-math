# 原核累计完整极限、五分之一对角项与正盒有限返回

第16轮研究报告 · 2026-12-03（Asia/Hong_Kong）  
Researcher-ID: EM-DIRECT-E7559A / TASK_RESEARCH  
Activity: RA-D2F111EA1C0D4B1DBEFBC1B4

## 本轮完成的推进

本轮接续已经保存的第15轮原核研究，取得四项结果。

1. 原 G 两侧累计能量的增长指数由上极限提升为完整极限；非 RH 时，累计深正例、深负例的计数指数也由上极限提升为完整极限。证明不要求最右零点实部的上确界被取得。
2. 由此把负例计数判据进一步放宽：只需在一列趋向无穷的**累计检查点**上取得固定幂次节省。原四分之一次方网格也得到相同的累计检查点版本。
3. 同一原核的有限除数背景，经同频合并和均方估计，允许长度推进到 R=o(X^(4/5))；与 Hooley 无条件平方均值结合后，新的带支付分解把对角首项降到 (d/5)log X。
4. 有限正盒观察和负见证返回已有不使用高阶子集展开的实现：正整数卷积给出可认证积分，未归一化二分避免极小条件概率引起的额外精度费用。两连续盒的二阶改进另有完整证明，尚未实施高层流程。

本轮统一入口读取14份固定前驱文件，重生4份新证书，全部达到 BYTE_EXACT。
完整证明、来源条款、代码、准确有限输入和作者交叉核对均随报告保存。

**未关闭的核心仍是实际普通素数的无界上界。** 本轮没有证明真实负例累计数取得固定幂次节省，也没有证明剩余非对角相关正部为次多项式。

## 一、研究对象与接续边界

继续使用原固定核

\[
\Omega_x(t)=
\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其他},
\end{cases}
\qquad
G(x)=\sum_{n\ge1}\Omega_x(n)-\sum_{p\ \mathrm{prime}}\Omega_x(p)\log p.
\]

完整整数／合数背景、普通素数、真实1/n权及实端点全部保留。该 G 仍是 P000／Heartbeat X6 固定轴上的既有辅助标量观察，不把本轮解析结论自动提升为原生全局对象的结论。

前驱的准确道路关系为 G=T−K+Q，其中

\[
T(x)=3q^*(2x)-q^*(4x)-2q^*(x),\qquad
K(x)=2x\log2-\sum_n\Omega_x(n),
\]

\[
Q(x)=\sum_{p,j\ge2}\Omega_x(p^j)\log p.
\]

正号仍表示普通素数加权质量低于完整整数背景。它不能被换成原正亏缺预算所要求的逐窗素数质量下界。

第14轮已经保存的全实参数正性区间为

\[
G(x)>\frac{\sqrt x}{50}\qquad(1\le x\le10^{29}).
\]

本轮沿用该结论，没有扩展这个有限上端，也没有重新执行其历史主程序。完整前驱包包含该证明及依赖；本轮主要推进无界接口、除数背景和有限实施。

## 二、累计能量取得完整极限

令

\[
\Theta=\sup_\rho\Re\rho,\qquad \kappa=2\Theta-1\in[0,1],
\qquad
S_\pm(B)=\sum_{1\le n\le B}\frac{G(n)_\pm^2}{n^2}.
\]

本轮证明两个符号各自满足

\[
\boxed{
\lim_{B\to\infty}\frac{\log(1+S_\pm(B))}{\log B}=\kappa.
}
\tag{2.1}
\]

连续累计能量 \(\int_1^B G(x)_\pm^2x^{-2}dx\) 也具有同一个完整极限。
前驱只有 limsup；现在每个充分大的累计上端都服从这个指数，而非仅一列能量较大的窗口。

### 2.1 原核留数、绝对质量和低阶项

绝对零点展开可写成

\[
G(x)=\sum_\rho a_\rho x^\rho+P(x),\qquad
a_\rho=-\frac{(2^\rho-1)(2^\rho-2)}{\rho(1-\rho)}.
\tag{2.2}
\]

乘子在0<Reρ<1内不为零。重复零点先按重数合并，不能把同一指数的多重贡献当成相消项。

写 cρ=1/[ρ(1−ρ)]。准确谱质量给

\[
\sum_\rho\Re c_\rho=2+\gamma_E-\log(4\pi)<1/16,
\qquad
\Re c_\rho\ge\frac1{\gamma^2+1}>0.
\]

由此可直接推出 γ²>15 和

\[
\sum_\rho|a_\rho|<4/5.
\]

完整素数幂与平凡零点、整数背景分别支付后，可统一取

\[
|P(x)|\le80\sqrt x,\qquad |G(x)|\le81x^\Theta\quad(x\ge1).
\tag{2.3}
\]

本轮为这些简单常数提供有限有理证书，没有使用新的逐零点表。

### 2.2 有限高斯谱包避免全局最右零点假设

在非 RH 情形，任选一个 β0>1/2 的零点 ρ0=β0+iγ0。固定0<ε<1，置

\[
\sigma=\frac{\beta_0+1/2}{2},\quad h=\frac{\varepsilon^2}{16},\quad
T=\max\{\gamma_0,4/\varepsilon\}.
\]

只在有限集合 |γ|≤T 内选择实部最大的零点 ρc，再围绕 γc 取
\(\mathcal P=\{\rho:|\gamma-\gamma_c|\le4/\varepsilon\}\)。整个包在高度2T以内。
更高零点仍允许位于更右侧；它们由高斯的虚部衰减支付。

令 wρ=ρ−σ−iγc，zρ=wρ+hwρ²。这个二次映射在所用条带内单射。
不同指数函数在单位区间上线性无关，因此有限 Gram 矩阵

\[
\mathsf G_{ij}=\int_0^1e^{(\overline z_i+z_j)v}\,dv
\]

严格正定。记其最小特征值为 λ>0，合并重数后的系数为 Aρ，置

\[
B_0=\min\{1,\sqrt\lambda|A_{\rho_c}|\},\quad
r_c=\beta_c-\sigma+h(\beta_c-\sigma)^2,
\quad q=\sigma-1/2-h(\sigma-1/2)^2.
\]

调制与未调制两个高斯平均相互比较，先在每个单位对数区间选到足够大的调制幅度，
再用未调制平均较小的事实同时保留正、负两侧质量。这样无需指定主相位，
也无需假设某个最高指数独占主导。

半线延拓的费用为81e^(−qt)，包外谱合并后为82e^(−qt)，
物理目标区间外的两个高斯尾合计不超过162e^(−3t)。所有费用均写入

\[
M_0=\max\left\{1,
\frac{\log(656/B_0)}{r_c+q},
\frac{\log(24/B_0)}{15h},
\frac{\log(2592/B_0)}{r_c+3}\right\}.
\]

对每个 M≥M0，两个符号分别有

\[
\boxed{
\int_{e^{(1-\varepsilon)M}}^{e^{(1+\varepsilon)(M+1)}}
\frac{G(x)_\pm^2}{x^2}\,dx
\ge\frac{B_0^2}{8}\sqrt{2\pi hM}\,e^{(2\beta_0-1)M}.
}
\tag{2.4}
\]

关键的准确指数是

\[
2r_c+(2\sigma-1)-\frac h2(2\sigma-1)^2
=2\beta_c-1+2h(\beta_c-1/2)(\beta_c-\beta_0)
\ge2\beta_0-1.
\]

给任意充分大的累计上端B，取 M=logB/(1+ε)−1，(2.4)便给累计能量的统一下包络。
分别固定参数后令 ε趋零、β0的上确界趋向Θ，即得 liminf≥κ；(2.3)给反向上界。
这些参数对应的有限起点不必一致，所以不需要Θ实际被某个零点取得。

### 2.3 整数累计费用和数值有效性的范围

前驱全局 Lipschitz 常数48与(2.3)给单位格转换，准确保留闭右端点后有

\[
\left|\sqrt{S_\pm(N)}-
\left(\int_1^N\frac{G(x)_\pm^2}{x^2}\,dx\right)^{1/2}\right|<264.
\tag{2.5}
\]

这个有界根费用不能改变非 RH 时的正幂指数。RH情形则直接由 G=O(√x) 得到指数0。

(2.4)是有明确有限输入的定量定理，但本轮没有取得实际离线零点、完整谱包或其认证 Gram 下界。
当前可无条件使用其定性后果(2.1)；若要报出实际数值起点，仍须提供上述真实有限谱输入。

完整证明见 `spectral/GAUSSIAN_PACKETS_AND_FULL_CUMULATIVE_EXPONENTS.md`。

## 三、深例计数和累计检查点判据

### 3.1 全部整数上的完整计数指数

若非 RH，对每个预先固定的 a<Θ、c>0，定义

\[
C_{a,\pm}(B;c)=\#\{n\le B:\ \pm G(n)>cn^a\}.
\]

本轮得到

\[
\boxed{\lim_{B\to\infty}
\frac{\log(1+C_{a,\pm}(B;c))}{\log B}=1.}
\tag{3.1}
\]

证明先删去浅点。其平方费用至多
\(c^2\sum_{n\le B}n^{2a-2}\)，指数严格小于κ。
若剩余深点为 n1<⋯<nD，则κ≤1使权 n^(κ−1) 非增，故

\[
E_{\rm deep}(B)\le81^2\sum_{j\le D}j^{\kappa-1}
\le\frac{81^2}{\kappa}D^\kappa.
\]

深层能量的完整指数κ迫使D具有完整指数1。这里不能把递减权的最大值放到B处。

特别地，原负例累计数 C−(B)=#{n≤B:G(n)<0} 满足二分：

\[
\lim_{B\to\infty}\frac{\log(1+C_-(B))}{\log B}
=\begin{cases}0,&\mathrm{RH},\\1,&\neg\mathrm{RH}.
\end{cases}
\tag{3.2}
\]

因而得到比“所有充分大B都节省”更宽的接口：

\[
\boxed{\mathrm{RH}\iff
\exists\delta\in(0,1),\ B_j\to\infty:
C_-(B_j)\le B_j^{1-\delta}.}
\tag{3.3}
\]

检查点可非常稀疏，但每个检查点的C−必须包含此前全部整数。
不能只累计有利窗口或漏去两次检查之间的数据。

### 3.2 原四分之一网格也有完整累计指数

保留用户前述原网格

\[
X_k=2^k,\quad r_k=2^{\lfloor3k/4\rfloor},\quad
x_{k,i}=X_k+ir_k,
\quad0\le i\le2^{\lceil k/4\rceil}.
\]

设准确帽权为μki、节点平方预算为A²k,±。定义累计节点出现次数

\[
D^{(4)}_\pm(K)=\sum_{k=1}^K\#\{i:\ \pm G(x_{k,i})>0\},\qquad B=2^K.
\]

闭窗口共享端点按出现次数计算，重复仅为固定常数。
已有单向插值不等式的每窗根费用O(k)，累计根费用O(K^(3/2))，
故由(2.1)得到累计节点平方预算的完整指数κ。

单节点费用至多常数乘 X_k^(κ−1/4)。κ≥1/4时使用末端尺度；
0<κ<1/4时按尺度排序，利用截至Y的总节点数<20Y^(1/4)，
第j个所选节点尺度至少(j/20)^4，从而总预算≤常数乘D^(4κ)。
两个分支共同给出，非RH时

\[
\boxed{\lim_{K\to\infty}
\frac{\log(1+D^{(4)}_\pm(K))}{K\log2}=\frac14.}
\tag{3.4}
\]

每个固定a<Θ的累计深节点数也具有这个完整指数。RH时负节点最终消失，因此

\[
\boxed{\mathrm{RH}\iff
\exists\delta\in(0,1/4),\ K_j\to\infty:
D^{(4)}_-(K_j)\le2^{(1/4-\delta)K_j}.}
\tag{3.5}
\]

完整证明见 `CUMULATIVE_CHECKPOINT_CRITERIA.md`。
以上没有推出每个单独二幂窗口的计数下界，也没有推出正自然密度。

## 四、除数背景推进到四分之五范围

### 4.1 准确观察修正与同频合并

使用前驱的精确有理权

\[
h_R=\sum_{q\le R}\frac{\mu(q)^2}{\varphi(q)},\qquad
\lambda_d=d\sum_{j\le R/d}\frac{\mu(j)\mu(dj)}{\varphi(dj)},
\quad L_R(n)=\sum_{d\mid n,\ d\le R}\lambda_d.
\]

这是经典 Selberg／Goldston–Yıldırım 权；本轮增量在于它进入原核后的准确误差支付。[1]

令

\[
F_R(x)=\sum_n(L_R(n)-\mathbf1_{n\ \mathrm{prime}}\log n)\Omega_x(n)
=G(x)+\Delta_R(x).
\]

完整背景给准确恒等式

\[
\Delta_R(x)=K(x)-\sum_{d\le R}\lambda_dK(x/d).
\]

令ν=dΩ′1，其总变差为6。Bernoulli分布公式把修正写成

\[
\Delta_R(x)=\frac1{2x}\int_{[1,4]}S_R(xu)\,d\nu(u),
\quad
S_R(t)=\sum_{d\le R}(\mathbf1_{d=1}-d\lambda_d)\widetilde B_2(t/d).
\]

先将相同的约分频率合并，再使用有限正规方程，得到

\[
S_R(t)=-\frac1{2\pi^2}\sum_{2\le q\le R}\frac{\mu(q)q^2}{\varphi(q)}
\sum_{a\ne0,(a,q)=1}\frac{e(at/q)}{a^2}.
\]

分母为1的所有频率准确消失。不同约分频率相距至少R^(−2)，平方系数和准确为J_R/180，其中

\[
\mathfrak J_R=\sum_{2\le q\le R}\frac{\mu(q)^2q^4}{\varphi(q)^2}
\prod_{p\mid q}(1-p^{-4})<7R^3.
\]

### 4.2 连续和闭整数费用都已支付

自包含的sinc²间距均方界及ν的总变差给

\[
\boxed{\int_X^{2X}\frac{\Delta_R(x)^2}{x^2}\,dx
\le\frac{\pi^2}{80}\frac{X+R^2}{X^4}\mathfrak J_R
<\frac78\frac{R^3(X+R^2)}{X^4}.}
\tag{4.1}
\]

写νX,R为首个上界的平方根、W_R=Σ|λd|<8R、A_R=Σd|λd|<8R²。
闭整数版本为

\[
\left(\sum_{n=X}^{2X}\frac{\Delta_R(n)^2}{n^2}\right)^{1/2}
\le\nu_{X,R}+
\frac{4(W_R+1)}{\sqrt3X^{3/2}}+
\frac{A_R+1}{2\sqrt3X^{5/2}}+
\frac{A_R+1}{8X^2}.
\tag{4.2}
\]

最后一项专门支付闭右端点。对R=floorX^r、0<r<4/5，两种平方费用都是

\[
O\bigl(X^{\max(3r-3,5r-4)}\bigr)=o(1).
\]

这将旧逐点费用只允许的R=o(X^(3/4))扩大到均方意义的R=o(X^(4/5))。
结论没有变成所有节点上的逐点o(√X)误差。

### 4.3 无条件对角首项降到五分之一

Hooley的无条件Lemma2给同一归一化权

\[
\sum_{n\le t}L_R(n)^2=t h_R+O(t\sqrt{\log t}),\qquad
R\le t\exp[-(\log t)^{3/5}].
\tag{4.3}
\]

本轮核对了原文的外乘因子、有限正规方程、参数范围与无条件性。[2]
Walker较强的对角幂次误差明确假定RH，本轮没有导入该条件性结论。[3]

将(4.3)对真实平方核分部积分，普通素数交叉项另用已核对的θ界支付，可得

\[
D_R(X)=d\log X+d_0-d(h_R-1)+O(\sqrt{\log X}),
\quad d=(12-16\log2)\log2.
\]

当R>√X时，logt−2hR可能为负，因此本轮分开支付两项绝对误差，
没有沿用前驱要求logX≥2hR的旧界。

取

\[
R=\left\lfloor\frac{X^{4/5}}{\log X}\right\rfloor,
\]

利用hR=logR+cS+o(1)，得到

\[
\boxed{D_R(X)=\frac d5\log X+O(\sqrt{\log X}).}
\tag{4.4}
\]

对应观察的根能量误差仍趋零，主平方费用为O(log^(−5)X)。
这里改变的是带有明确修正的分解F_R；原G的原对角项D并未自行变小。
Hooley误差常数和数值起点尚未数值化，(4.4)是渐近结论，不是新的有限起点证书。

完整证明见 `arithmetic/RAMANUJAN_LATTICE_ENERGY_AND_FOUR_FIFTHS.md`。

## 五、均方观察误差允许少量错误符号

对闭整数窗，若实际观察H_k(n)=G(n)+e_k(n)满足

\[
\sum_{n=X}^{2X}\frac{|e_k(n)|^2}{n^2}=O(X^{-\eta}),\quad\eta>0,
\]

RH下原G最终≥c√X，每个H负点至少花费c²/(4X)，故

\[
\#\{n\in[X,2X]:H_k(n)<0\}=O(X^{1-\eta}).
\]

非RH时，任选1/2<a<Θ。使误差超过X^a的点至多O(X^(2−2a−η))，
不足以删除具有上计数指数1的全部深负点。因此同样的固定幂次负例节省判据仍与RH等价。

具体取R=floorX^(4/5−ε)、0<ε<3/10，本轮给η=5ε。
例如R=floorX^(79/100)，RH方向可支付O(X^(19/20))个变换观察负点。
这一结论允许少数点有较大误差，所需的是总平方费用。

临界安排R=floor(X^(4/5)/logX)只直接给RH下O(X/log^5X)个可能负点，
不能把对数节省改写成固定幂次节省。完整整数费用也不能自动代替任意稀疏网格的帽权费用。

关于剩余真实相关，写

\[
E_R(X)=\int_X^{2X}\frac{F_R(x)^2}{x^2}\,dx=D_R(X)+C_R(X).
\]

临界安排下仍有

\[
\mathrm{RH}\iff(C_R(2^k))_+=2^{o(k)}
\iff C_R(2^k)\le0\quad\text{最终}.
\tag{5.1}
\]

RH方向由E_R=O(1)和(4.4)得到；反向由E_R≤D_R+(C_R)+及原核能量接口得到。
当前C_R正部的无界上界仍开放。无条件C_R≥−D_R是反方向，不能承担这一步。

证明见 `NEGATIVE_COUNTS_WITH_MEAN_SQUARE_ERRORS.md`。

## 六、正盒观察与负见证返回已有实际实现

### 6.1 不除子区间概率的二分

继续前驱有限正盒rj=1+1/[4j(j+1)]、hj=logrj及
U_J=ΣhjVj，Vj独立均匀分布于[0,1]，物理坐标t=ye^U。
总对数跨度小于1/4，完整物理跨度小于4y/3。

对于支撑[a,b]、W=b−a上的根概率测度ν，若密度≤D、C≥DW、
g的Lipschitz常数为L，并有根平均≤−B且B≥8LC，定义

\[
d=\max\left\{0,\left\lceil\log_2\frac{8LCW}{B}\right\rceil\right\},
\qquad\epsilon_j=\frac{B}{8(d+1)2^j}.
\]

每层比较两个半区间的 \(\int_I g\,d\nu\)，始终相对于原根测度。
选择认证上端较小的一半；递推2^jW_j保留负余量。最终整数舍入得到

\[
g(n)<-\frac{B}{2C},\qquad
\epsilon_d>\frac{B^2}{128LCW(d+1)}.
\]

有限盒统一可取C=3。原G用L=48、B=2^floor(k/2)、k≥22时，

\[
d\le\lceil k/2\rceil+11,\quad2d\le k+23,\quad
\epsilon_d>\frac1{36864(d+1)},\quad G(n)<-B/6.
\tag{6.1}
\]

最小精度只随k缓慢缩小。证明用密度界控制条件均值，但实际计算不除未知的小条件质量。

### 6.2 正整数卷积替代2^J子集展开

选共同对数格Δ，将每个盒向下量化为均匀整数盒，使用生成多项式

\[
\prod_{j=1}^J(1+z+\cdots+z^{m_j-1})=\sum_s c_sz^s.
\]

全部系数为非负整数，滑动和递推在O(JN)次整数更新内取得它们，
无需展开2^J个子集。耦合后的物理误差ω与密度控制给任意截断积分

\[
\left|\int_Ig\,d\nu-\sum_s p_sg(t_s)\mathbf1_I(t_s)\right|
\le(L+4HD)\omega,
\]

其中H是支撑上的|g|界。指标函数在截断端点产生的费用已包含其中。

原G在四分之一段上仿射。对正格保存零阶、一阶矩后，每个完整仿射段的贡献可聚合，
不必在每个内部格点重求全部源。完整整数和普通素数源仍需一次取得。
在触发精度下，第一版实施的内部格长为O(X(k+1)²)，
卷积更新O(X(k+1)³)，整数系数O((k+1)²)位，给该模块X(logX)^{O(1)}位成本。

### 6.3 两连续盒的二阶改进已证，完整流程未执行

将截断函数f_I先与两个连续正盒卷积，所得H_I满足

\[
\|H_I'\|_\infty\le2H/h_1,\qquad
\operatorname{Lip}(H_I')\le4H/(h_1h_2).
\]

其余盒用保持条件均值的正帽量化，准确费用为

\[
\frac{2H}{h_1}\sum_{j=3}^J|h_j-q_j|
+\frac{(J-2)H}{2h_1h_2}\Delta^2.
\]

这给解析格长O(√X(k+1))。每个两盒值可用固定四项连续前缀积分得到。
当前低盒实验已核对四项公式；高层正帽卷积和整条二阶位精度实现尚未执行，
因此上述较小格长不是本次运行数字。

这些改善覆盖给定标签后的有限求值和返回模块。外层Gauss标签、尾矩与正规则的构造成本仍单列，
完整O(X)源前缀也未消失，尚无端到端多对数成本结论。

完整证明及附录见 `sampling/POSITIVE_BOX_DP_AND_UNNORMALIZED_WITNESS.md`。

## 七、真实有限数据与统一复算

### 7.1 十二个完整实窗口

本轮计算X=2^k、1≤k≤12的全部仿射段，
R=min(X−1,max(1,floor(X^(4/5)/logX)))。
一次筛到32768，生成3512条有限素数对数，处理32760个完整仿射段、57318个对角积分、8202次闭整数节点出现。

最大窗口X=4096、R=93的结果如下；完整严格区间在JSON中。

| 量 | 数值摘要 |
|---|---:|
| 原能量E | 0.20232130146404124843… |
| 修正能量E_R | 0.20232138152254575777… |
| 原对角D | 5.24609922953353287958… |
| 新对角D_R | 2.21032568771937445391… |
| 新非对角C_R | −2.00800430619682869614… |
| 连续背景实际根费用 | 0.00013073293572128327496… |
| 新解析根费用上界 | 0.00166671136143934999778… |
| 旧逐点根费用上界 | 0.00531572017726147548035… |

12窗的F_R整数节点均严格为正，12个C_R均严格为负。
这些是有限普通素数数据；不将其外推为C_R的无界符号，也不把X=4096当成Hooley渐近式的认证起点。

### 7.2 正盒的实际高层例子

J=40、y=512使用61709个正格位置、544个原核仿射段，
完整源筛到2592，共377个普通素数。根平均被包围为

\[
\mathcal F_{40}(512)\in
[14.2654909432010750484049991,
14.3276902142733546211013705].
\]

低盒J=1、2共8个实际原核积分通过独立连续公式的完整包含检查。
合成负函数经过6层、12个根测度积分返回整数1087，准确值−96；
该合成测试不冒充原G的实际负例。

### 7.3 四份证书的范围

| 新证书 | 统一重放 | 范围 |
|---|---|---|
| lattice_energy_certificate.json | BYTE_EXACT | 有限有理权、频率合并、Bernoulli值、间距常数 |
| divisor_gram_certificate.json | BYTE_EXACT | 真实普通素数12窗、完整仿射段、三类误差支付 |
| positive_box_dp_certificate.json | BYTE_EXACT | 正卷积、实际原核积分、合成负返回 |
| gaussian_packet_certificate.json | BYTE_EXACT | 准确符号恒等式、常数、声明非zeta的双频Gram模型 |

统一入口另核对14份固定依赖及跨分支常数。它是一次额外实际执行，
没有重跑旧主程序。原核Gram和正盒各自的源筛、对数、内部坐标与运算计数分别保留，
不将重复执行或源取得记为免费。完整执行账目见 `VALIDATION.md` 与 `REPLAY_RESULT.json`。

## 八、下一步真正需要取得的上界

现在最宽的原四分之一网格计数目标可以写为：对某个固定δ>0，
在一列趋向无穷的累计检查点Kj上证明

\[
\boxed{D^{(4)}_-(K_j)\le2^{(1/4-\delta)K_j}.}
\]

它允许负节点，也允许检查点之间很稀疏，但累计量必须包含中间全部窗口。
本轮已经证明它与RH等价，尚未证明实际普通素数满足它。

另一条具体算术接续对象是临界除数背景下真实相关正部

\[
\boxed{(C_{R_k}(2^k))_+=2^{o(k)},\qquad
R_k=\left\lfloor\frac{2^{4k/5}}{k\log2}\right\rfloor.}
\]

当前已经支付背景误差并降低对角首项，剩余的是普通素数参与的真实非对角相关上界。
本轮没有用正半定性给出的下界替代它。

原来的实际中粗层帽混合亏缺、真实道路骨架锚点也仍开放。
谱包的定量数值起点需要实际完整谱输入；两连续盒高层流程需要继续实现；
这些均未被有限PASS或作者交叉核对自动关闭。

## 来源、证明与状态

[1] Goldston–Yıldırım, *Higher correlations of divisor sums related to primes II*，
作者稿：<https://arxiv.org/pdf/math/0412366>。本轮仅将经典权识别为已有文献对象。

[2] Hooley, *On the Barban–Davenport–Halberstam theorem: XIII*，
Acta Arithmetica 94 (2000), 53–86，Lemma2，p.66。
DOI：<https://doi.org/10.4064/aa-94-1-53-86>；
原文：<https://matwbn.icm.edu.pl/ksiazki/aa/aa94/aa9414.pdf>。
准确条款、归一化和排印更正范围见 `arithmetic/SOURCE_NOTES.md`。

[3] Walker, *Correlations of sieve weights and distributions of zeros*，作者v2：
<https://arxiv.org/pdf/2101.04418>。其Proposition1.3的RH条件及脚注4已核对。

Dusart、Ford等沿用输入的来源和范围保存在前驱包及各分支来源说明中。
核心新推导在本轮各证明文件自包含展开，不以有限证书代替无界证明。

科学前驱：`awdawmip/enterprise-math@c613a8406ae602098475ec5e7b92d95db848271c`。
当前规范入口、固定轴基础与读取证据见 `CONTEXT_PROVENANCE.json`。
发布后的Source、Activity及全局journal不可变回读证据随完整包保存。

**科学状态：作者证明与有限精确证书；作者团队交叉核对已完成。**
**形式状态：没有新正式Result，没有新独立Review；历史失败
NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED保持不变。**
