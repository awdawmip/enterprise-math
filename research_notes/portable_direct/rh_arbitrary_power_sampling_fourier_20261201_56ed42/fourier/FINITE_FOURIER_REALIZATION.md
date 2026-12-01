# 固定正平滑核的有限 Fourier 实现：取消子集展开

日期：2026-12-01（Asia/Hong_Kong）。当前作者：EM-DIRECT-56ED42 / TASK_RESEARCH。
科学前驱：`ec2e0c96394c64da59b11fcbb7f622711ab4aed4`，第13轮固定正平滑核及有限盒文稿。

本稿保持前驱的同一个固定无限平滑对象 F；新增的是一个完全有限、带显式误差的取得办法。它逐项保留完整整数源、普通素数系数和原核权，不需要枚举盒子集或求无限尾 Gauss 参数。源仍需扫描到 O(X)，不将观察数量称为总运行时间。

## 1. 固定对象与目标

沿用

\[
b_n=1-\mathbf1_{n\text{ prime}}\log n,
\quad G(x)=\sum_n b_n\Omega_x(n),
\]

\[
h_j=\log\left(1+\frac1{4j(j+1)}\right),\quad
S=\sum_{j\ge1}h_j=\log(4/\pi)<1/4,
\quad U=\sum_{j\ge1}h_jV_j,
\]

其中 V_j 独立均匀于 [0,1]，定义固定正平均 F(x)=E G(xe^U)。随机变量仅用于定义确定的平均核。

令

\[
w(u)=\Omega_1(e^u),\quad W=w*\operatorname{Law}(U).
\]

于是 w 支撑于 [0,log4]，W 支撑于 [0,log4+S]，并且

\[
F(x)=\sum_n b_nW(\log(n/x)).
\tag{1.1}
\]

固定 X=2^k、k≥1。对全部 x∈[X,2X]，源区间可统一取整数 n=X,...,11X；因为真实源上界为 32X/π<11X。

## 2. 先支付无限尾均值与方差

置

\[
U_J^*=\sum_{j=1}^Jh_jV_j+
\frac12\left(S-\sum_{j=1}^Jh_j\right),
\quad W_J^*=w*\operatorname{Law}(U_J^*).
\]

其支撑包含于 [0,log4+S]。这里相位使用已知常数 S，不需要无限尾的高阶矩或节点。

原 w 是全局 2-Lipschitz 函数。与第一盒平均后，其一阶导数是

\[
\frac{w(u)-w(u-h_1)}{h_1},
\]

故该导数的 Lipschitz 常数至多 4/h_1。继续与其他概率测度卷积不会增加此常数。因此有限盒核具有 C^{1,1} 的二阶 Taylor 余项界 2t²/h_1。

另一方面，因 h_j≤1/[4j(j+1)]，

\[
\operatorname{Var}\left(\sum_{j>J}h_jV_j\right)
=\frac1{12}\sum_{j>J}h_j^2
\le\frac1{576J^3}.
\]

在尾均值处展开，线性项期望为零，得到全实变量一致界

\[
\boxed{\|W-W_J^*\|_\infty
\le\frac1{288h_1J^3}<\frac1{32J^3}.}
\tag{2.1}
\]

最后一步只用 h_1=log(9/8)>1/9。前驱已有 F 层面的均值/方差支付；本稿在源核层支付，以便形成共享 Fourier 表示。

## 3. 周期4足以在整窗内避免混叠

对 x∈[X,2X]、n∈[X,11X]，

\[
-\log2\le z=\log(n/x)\le\log11.
\]

因为 log4+S<2、log11<3、log2<1，W_J^* 的周期4延拓在这整个 z 区间只留下原支撑那一份：向左复制的上端小于 −2，向右复制的下端至少4。故周期化没有改变所需的任一源核值。

设 ω_m=πm/2，周期 Fourier 系数为

\[
c_0=\frac{\log2}{4},
\]

\[
\boxed{
c_m=\frac14 K(-i\omega_m)
e^{-i\omega_m S/2}
\prod_{j=1}^J\operatorname{sinc}(\omega_mh_j/2),\quad m\ne0,
}
\tag{3.1}
\]

其中 sinc(v)=sin(v)/v，sinc(0)=1，

\[
K(s)=\frac{(2^s-1)(2^s-2)}{s(s-1)}.
\]

证明为三个有限计算：直接积分 w 给 ∫w(u)e^{su}du=K(s)；中心化均匀盒的特征函数为 sinc；总均值恒等于 S/2。这里 c_{−m}=conj(c_m)，且

\[
|K(-i\omega)|\le\frac6{\omega^2}\quad(\omega\ne0).
\tag{3.2}
\]

公式包含 J 个盒因子的乘积，没有 2^J 个子集。

## 4. 显式有限参数与 Fourier 尾

取

\[
q=k+2,\quad M=64q^2,
\quad J=\max\{q,\lceil X^{1/3}\rceil\}.
\tag{4.1}
\]

由于 log(1+u)≥u/(1+u)，可用宽松但统一的下界 h_j≥1/(16j²)。对 m>M，使用前 q 个盒，其余盒的特征函数模至多1，得

\[
\prod_{j=1}^J|\operatorname{sinc}(\omega_mh_j/2)|
\le\left(\frac{32q^2}{\omega_m}\right)^q
\le\left(\frac{M}{2m}\right)^q.
\tag{4.2}
\]

这是因为 ω_1=π/2>1，且 32q²/(ω_1M)<1/2。结合(3.2)，绝对收敛的两侧 Fourier 尾满足

\[
\begin{aligned}
2\sum_{m>M}|c_m|
&\le\frac3{\omega_1^2}
\left(\frac M2\right)^q\sum_{m>M}m^{-q-2}\\
&\le\frac{3\,2^{-q}}{\omega_1^2(q+1)M}
<\frac1{256X}.
\end{aligned}
\tag{4.3}
\]

最后一步使用 q=k+2≥3、M≥64、2^{-q}=1/(4X)。有限周期核

\[
\widetilde W_X(z)=c_0+2\Re\sum_{m=1}^M c_me^{i\omega_mz}
\]

因此在所需的整个 z 区间满足

\[
\boxed{|W(z)-\widetilde W_X(z)|
<\frac1{32X}+\frac1{256X}=\frac9{256X}.}
\tag{4.4}
\]

程序使用更精确的(2.1)及未放宽的 Fourier 尾
3[32q²/(ω_1M)]^q/[ω_1²(q+1)M]，故小窗的实际支付明显小于(4.4)。

## 5. 一次源扫描生成全部观察

定义共享的有限源矩

\[
A_m^{(X)}=\sum_{n=X}^{11X}b_n
\exp\bigl(i\omega_m\log(n/X)\bigr),\quad0\le m\le M.
\]

则显式近似为

\[
\boxed{
\widetilde F_X(x)=c_0A_0^{(X)}+
2\Re\sum_{m=1}^M c_mA_m^{(X)}
\exp\bigl(-i\omega_m\log(x/X)\bigr).
}
\tag{5.1}
\]

所有背景整数，包括合数，均在 A_m 中。每个完整源系数满足 |b_n|≤log(11X)，于是

\[
\sum_{n=X}^{11X}|b_n|\le(10X+1)\log(11X).
\]

由(4.4)及 X≥2，

\[
\boxed{
\sup_{X\le x\le2X}|F(x)-\widetilde F_X(x)|
<\frac{189}{512}\log(11X)<\frac38\log(11X).
}
\tag{5.2}
\]

这是一个固定 F 的有限实现误差；并未把随窗变化的 \widetilde W_X 重新当成固定核进行 Mellin 变换。

## 6. 有限精度与实际成本

按稳定的直接求值实现：每个频率直接计算 cis(m·angle)，不以矩形复区间反复乘同一个单位相位。后者有区间包络膨胀，不能用未经控制的递推来论证 O(k) 位精度。

各因子都由有限的整数、π、log、sin、cos和四则运算给出。小参数 sinc 可用其整函数级数计算。截断盒数满足 J=O(X^{1/3}+k)，M=O(k²)。以 Q 表示需要的中心数：

\[
\boxed{O\bigl((X+J+Q)M\bigr)}
\tag{6.1}
\]

个有界精度基本/超越调用即可生成全部共享源矩及 Q 个读数。源素性标记若尚未提供，可用到11X的普通筛，成本另为 O(X log log X) 个筛操作。第13轮 Q=O(k²) 的外观察可全部共享这些源矩。

每个源项和 sinc 因子的绝对值有明确界；直接相位输入只放大 O(M)，相加项数 O(XM)，乘积长度 J。采用 O(k) 工作位并留 O(log M) 保护位，可把全数值误差压到 log(11X)/1024；一套显式预算与证明见 `FINITE_PRECISION_REVIEW.md`。超越函数的内部位成本另计；这些有界参数与所需精度允许标准有界级数/区间算法在 poly(k) 位操作内求值，因此总位成本为 X·poly(k)。这相对输入位长 k 仍为指数量级。

也可实际得到 \widetilde F_X(x) 的有理包围，细化到宽度≤log(11X)/512，取有理中点 \widehat F_X(x)。其额外误差≤log(11X)/1024，和(5.2)一起仍给

\[
\boxed{|F(x)-\widehat F_X(x)|<\frac38\log(11X).}
\tag{6.2}
\]

不必生成无限尾 Gauss 矩、根、权，也不需要枚举有限盒的子集。

## 7. 返回第13轮的正观察判据

保留第13轮已定义的整数节点 n_{ki} 和严格正有理概率权 w_{ki}，令

\[
\widehat A_{k,\pm}^2=
\sum_i w_{ki}\frac{\widehat F_X(n_{ki})_\pm^2}{n_{ki}}.
\]

正部函数是1-Lipschitz，n_{ki}≥X且权和1，故

\[
|\widehat A_{k,\pm}-A_{k,\pm}|
\le\frac{3\log(11X)}{8\sqrt X}\longrightarrow0.
\tag{7.1}
\]

因此，第13轮的每侧有界/次多项式判据原样传给完全有限的有理读数。其最终全非负也与RH等价：正向使用RH下F的严格√x正余量；反向 \widehat F≥0 使F的负节点预算趋零，再调用已证判据。近似误差在变换中至多 O_K(log X·X^{−Re s})，在 Re s>0 全纯，故不损失原先承重的半平面。

## 8. 本批实际复算

`certify_fourier_smoothing.py`使用 mpmath.iv 的向外区间算术。它从第13轮原证书重用完整整数源的素性标记，不运行其旧生成器；实际重新计算的是新 Fourier 方案所需的有限对数与三角函数。

固定 k=1,2,3,4，每窗 x∈{X,3X/2,2X}；对全部新 F 值付清无限尾、Fourier尾和区间舍入。另将新 Fourier 方法在有限 J=1,2,3,4 下与原已发布 F_J 区间比较。这是不同表达式的有限实现交叉检查，原值不重新生成。

具体区间、费用、输入原证书hash和实际计数在 `fourier_certificate.json`。任意大窗的定理由以上证明承担，有限证书检验实现与边界。

## 来源

- 原固定F、支撑、Wallis值及RH等价：第13轮 `smooth_sampling/POSITIVE_SMOOTHING_POLYLOG_SAMPLING.md`。
- 原有限盒、已存在的均值/方差支付、Gauss参数边界与旧认证值：第13轮 `finite_smoothing/FINITE_BOX_KERNELS_AND_TAIL_COMPRESSION.md`。
- 两者准确源提交均为 `ec2e0c96394c64da59b11fcbb7f622711ab4aed4`，完整原文件路径见本批 `DEPENDENCIES.json`。

状态：作者证明与作者有限区间核验；未作独立Review或formal Result。
