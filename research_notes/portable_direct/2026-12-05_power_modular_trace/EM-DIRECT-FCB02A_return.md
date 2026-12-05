# POWER modular trace through 100000: research checkpoint

Progress-Event-ID: `POWER-MODULAR-TRACE-100000-20261205`
Previous-Event-ID: `POWER-MODULAR-TRACE-FIXED-Y-20261205`
Research-Activity-ID: `RA-A961EC29A79C28177BCEE152`
Researcher-ID: `EM-DIRECT-FCB02A`
Mode: `TASK_RESEARCH` (direct informed continuation; no formal Task claim)
Date: `2026-12-05` (Asia/Hong_Kong)
Source basis: Enterprise Math `8782b37262756a3b3d1cc23391d75915bd4fa826`; POWER baseline `ff394576d636c5510e4376e464978fc5d7ac2dfa`.
Scientific status: author-written derivation, exact finite computations, and cross-agent mathematical review. No formal checker, external peer review, Source theorem promotion, shared Task completion, or proof of GRH is claimed.

## Durable result and evidence

The published POWER main commit is [`3cb3249a178a4031dc04bfa239536af64a67b36b`](https://github.com/awdawmip/power/commit/3cb3249a178a4031dc04bfa239536af64a67b36b).

- [Complete derivation](https://github.com/awdawmip/power/blob/3cb3249a178a4031dc04bfa239536af64a67b36b/docs/modular_trace_recovery.md), particularly sections 13–16.
- [Validation and extension summary](https://github.com/awdawmip/power/blob/3cb3249a178a4031dc04bfa239536af64a67b36b/docs/modular_trace_validation.json), field `extension_mod100000`.
- Earlier implementation and the 90 passing selected tests remain at the previous checkpoint, with unchanged production source. Those tests were not rerun for this documentation/data extension.

The same two public 256-bit inputs, using only N, are coprime to all primes at most 100000. At B=100000 the joint period has 43452 decimal digits. Exact formula counts give whole-period densities about 7.998192077948273e-2891 and 9.527575757355112e-2892, while the trace counts still have 40562 and 40561 decimal digits. No global CRT product or large local tables were materialized for these counts.

Exact on-demand prime-power trace predicates were compared with independent unit enumeration in 25802 complete small-modulus decisions and 2062153 higher-channel decisions, all agreeing. Initial predictive probes and both exact B=1000 baseline comparisons passed before expansion. This removes the necessity of constructing the direct local tables, whose inverse-operation count would be 456780004 at B=100000; it does not find candidate traces.

A separate, explicitly conditional corollary uses Lamzouri–Li–Soundararajan, arXiv:1309.3595v3, Theorem 1.1(1). Assuming Dirichlet L-function GRH, for positive N,T with gcd(N,lcm(1,...,100000))=1 and 0<=D=T^2-4N<2^315, passing all local trace conditions implies D is an integer square. The character is taken modulo full D to prevent square-factor masking. The D<3000 case has an elementary argument. An exact Fraction certificate verifies 11 rational inequalities giving a prime-witness bound below 99856<100000. The certificate checks arithmetic, not GRH.

The previous two 65536-integer windows remain empty by inclusion of constraint sets, not by a new high-bound scan. Neither public input has been factored by this study. The remaining mathematical question is candidate location in large intervals with a justified total work bound.

This update reuses the existing research note surface and preserves the previous scientific material in the complete proof below; earlier event provenance remains in Git and Activity. Relative POWER paths in the embedded text refer to the pinned POWER tree. This is noncanonical research preservation only.

Embedded proof source SHA256: `dd7f9249d8f1b8f03ae352d71f2566a3b5f701d8868d26e20c20c9cec88ad087`.

---

# 局部因子和关系的精确计数与 CRT 合成

日期：2026-12-05（香港时间）。性质：独立的整数代数辅助推导与小规模复算；服务于 POWER 原有的因子和／判别式关系，不作为原生 X6 定理、正式 Task／Result 状态或通用分解算法的声明。

初始基线源码：POWER `2f2491b08843145d3ae19af2a35fd07b76d14821`。mod 100000 扩展的基线为 `ff394576d636c5510e4376e464978fc5d7ac2dfa`，新增结果见第 13—16 节；本次扩展只更新数学说明和验证数据，原有实现及其 90 项所选测试结果沿用上一检查点。本文件汇总完整推导、公开输入实验及对应实现；数学论证是作者推导与精确计算交叉核验，未声称形式化证明、独立外部评审或项目定理晋升。第 15 节单独标明依赖 Dirichlet L 函数 GRH 的条件性推论，其余精确计数及局部判据不依赖 GRH。

## 1. 对象与主结论

设整数 \(N\) 与模数 \(m\) 互素，\(U_m=(\mathbb Z/m\mathbb Z)^\times\)。定义完整局部乘积关系及其因子和投影：

\[
\Gamma_m(N)=\{(a,b)\in U_m^2:ab=N\pmod m\},\qquad
S_m(N)=\{a+Na^{-1}\pmod m:a\in U_m\}.
\]

\(\Gamma_m\) 是 \(b=Na^{-1}\) 的图，故 \(|\Gamma_m|=\varphi(m)\)；\(S_m\) 是它在 \(a+b\) 下的像。这里计数的是合法因子和的剩余类，既不是完整有序因子对的数量，也不是有限代数的维数。

对于真正的整数分解 \(N=pq\)，\(T=p+q\) 必属于每个 \(S_m(N)\)。反过来，属于有限多个局部集合只保证存在相应模数下的见证，不保证存在整数因子对。

### 1.1 奇素数幂

令 \(\ell\) 为奇素数，\(e\ge1\)，\(\ell\nmid N\)，\(\chi=(N\mid\ell)\in\{-1,1\}\)。则

\[
\boxed{
|S_{\ell^e}(N)|=
\begin{cases}
\dfrac{(\ell-1)\ell^{e-1}}2,&\chi=-1,\\[6pt]
\dfrac{(\ell-3)\ell^{e-1}}2+2+
(\ell-1)\displaystyle\sum_{j=1}^{\lfloor(e-1)/2\rfloor}\ell^{e-2j-1},&\chi=1.
\end{cases}}
\]

空和取零。因此素数一级的准确公式是

\[
\boxed{|S_\ell(N)|=\frac{\ell+(N\mid\ell)}2.}
\]

在 \(\chi=-1\) 的分支，从 \(\ell\) 升到任意 \(\ell^e\)，存活密度始终是 \((\ell-1)/(2\ell)\)。升幂扩大周期，但没有新增的相对筛除；不能把每次升幂都当成独立的一比特筛除。

在 \(\chi=1\) 的分支，等价闭式为

\[
|S_{\ell^e}(N)|=
\begin{cases}
\dfrac{(\ell^2-2\ell-1)\ell^{e-1}+4\ell+2}{2(\ell+1)},&e\text{ 为奇数},\\[6pt]
\dfrac{(\ell^2-2\ell-1)\ell^{e-1}+2\ell+4}{2(\ell+1)},&e\text{ 为偶数}.
\end{cases}
\]

其极限密度为 \((\ell^2-2\ell-1)/(2\ell(\ell+1))\)。后续每级的增益由判别式零分支决定，并非统一折半。

### 1.2 二的幂

设 \(N\) 为奇数。低指数必须单列：

| 指数 | \(N\bmod8=1\) | \(N\bmod8=3\) | \(N\bmod8=5\) | \(N\bmod8=7\) |
|---|---:|---:|---:|---:|
| \(e=1\) | 1 | 1 | 1 | 1 |
| \(e=2\) | 1 | 1 | 1 | 1 |
| \(e=3\) | 2 | 1 | 2 | 1 |
| \(e=4\) | 2 | 2 | 2 | 2 |

对于 \(e\ge5\)，

\[
\boxed{
|S_{2^e}(N)|=
\begin{cases}
\dfrac{2^{e-4}+9-(-1)^e}{3},&N\equiv1\pmod8,\\[6pt]
2^{e-4},&N\equiv5\pmod8,\\[3pt]
2^{e-3},&N\equiv3,7\pmod8.
\end{cases}}
\]

例如 \(m=512\) 时，按 \(N\bmod8=1,3,5,7\) 顺序，准确计数是 \(14,64,32,64\)。对应极限密度分别为 \(1/48,1/8,1/16,1/8\)。

## 2. 奇素数幂的证明

### 2.1 判别式条件

令 \(D(t)=t^2-4N\)。由于 2 在模 \(\ell^e\) 下可逆，

\[
a^2-ta+N=0\quad\Longleftrightarrow\quad (2a-t)^2=D(t)\pmod{\ell^e}.
\]

因此 \(t\in S_{\ell^e}(N)\) 当且仅当 \(D(t)\) 是模 \(\ell^e\) 的平方，包括零。若平方根为 \(w\)，取 \(a=(t+w)/2\)、\(b=(t-w)/2\)，便有 \(a+b=t\)、\(ab=N\)。因为 \(N\) 是单位，\(a,b\) 必都是单位。

### 2.2 素数一级的角色和

考虑有限域中

\[
t^2-w^2=4N.
\]

设 \(u=t-w\)、\(v=t+w\)。2 可逆，故这是可逆换元，而 \(uv=4N\)。每个 \(u\ne0\) 唯一决定 \(v=4N/u\)，所以共有 \(\ell-1\) 对 \((t,w)\)。另一方面，其数目是

\[
\sum_{t\bmod\ell}\bigl(1+(D(t)\mid\ell)\bigr),
\]

于是 \(\sum_t(D(t)\mid\ell)=-1\)。判别式零类的个数为 \(z=1+\chi\)，取值是 0 或 2。非零平方类个数为 \((\ell-z-1)/2\)，加上零类，得到 \((\ell+\chi)/2\)。

### 2.3 非零判别式分支的提升

一个模 \(\ell^e\) 的单位是平方，当且仅当其模 \(\ell\) 的像是平方。可逐位证明：若 \(x^2=u\pmod{\ell^r}\) 且 \(x\not\equiv0\pmod\ell\)，把 \(x\) 换为 \(x+c\ell^r\)，下一位方程关于 \(c\bmod\ell\) 是系数 \(2x\) 非零的一次方程，故唯一可解。

当 \(\chi=-1\) 时，没有判别式零类，\((\ell-1)/2\) 个可用素数级因子和类的每一个都有全部 \(\ell^{e-1}\) 个提升，给出第一分支。

当 \(\chi=1\) 时，非零平方判别式的素数级因子和类共有 \((\ell-3)/2\) 个，其贡献为 \((\ell-3)\ell^{e-1}/2\)。剩下的是两个判别式零分支。

### 2.4 判别式零分支：不能遗漏的退化情形

取其中一个 \(t_0\equiv\pm2\sqrt N\pmod\ell\)。它是单位。在所有满足 \(t\equiv t_0\pmod\ell\) 的提升上，映射

\[
t\longmapsto t^2-4N\pmod{\ell^e}
\]

是一一映射到 \(\ell\mathbb Z/\ell^e\mathbb Z\)。证明仍是逐位提升：每增加一个 \(\ell\)-进位，导数 \(2t_0\) 是单位，因此可以唯一匹配右侧的下一位。

模 \(\ell^e\) 的平方若被 \(\ell\) 整除，要么为零，要么具有偶数赋值 \(2j<e\)。固定 \(2j\) 后，平方剩余的数目是

\[
\frac{\varphi(\ell^{e-2j})}{2}
=\frac{\ell-1}{2}\ell^{e-2j-1}.
\]

因此，每个判别式零分支的可用提升数为

\[
1+\frac{\ell-1}{2}\sum_{j=1}^{\lfloor(e-1)/2\rfloor}\ell^{e-2j-1}.
\]

两个零分支相加，再加非零判别式分支，即得定理。闭式与极限由几何级数直接化简。

## 3. 二的幂的证明

### 3.1 正确的配方与单位平方事实

对奇数 \(N\)，\(a,b\) 都是奇数，所以因子和 \(t\) 必为偶数。对于 \(e\ge2\)，写 \(t=2u\)，其中 \(u\bmod2^{e-1}\)。配方给出

\[
a^2-ta+N=0\quad\Longleftrightarrow\quad (a-u)^2=u^2-N\pmod{2^e}.
\]

改变 \(u\) 的代表元一个 \(2^{e-1}\)，其平方的变化被 \(2^e\) 整除，因此条件定义良好。若 \(w^2=u^2-N\)，则 \(u+w\) 必为奇数，所以构造出的 \(a=u+w\)、\(b=u-w\) 都是单位。

不能把奇素数下的“\(t^2-4N\) 是平方模 \(m\)”无条件照搬到 \(m=2^e\)：除以 2 或 4 会丢失精度。这里使用的是上述 \(u^2-N\) 条件。

记奇单位平方剩余的个数为 \(q(r)\)。直接有

\[
q(1)=q(2)=1,\qquad q(r)=2^{r-3}\quad(r\ge3).
\]

原因是每个奇平方都是 \(1\bmod8\)。对于 \(r\ge3\)，平方映射的核 \(x^2=1\pmod{2^r}\) 有四个元素：相邻偶数 \(x-1,x+1\) 的最大公因数是 2，其积被 \(2^r\) 整除迫使较高赋值的一项被 \(2^{r-1}\) 整除；恰好得到四个类。因此像大小是 \(2^{r-1}/4=2^{r-3}\)，等于所有 \(1\bmod8\) 类的数量。这也证明每个 \(1\bmod8\) 单位都是平方。

### 3.2 \(N\equiv3,7\pmod8\)

若 \(u\) 为奇数，则 \(u^2-N\equiv6\) 或 \(2\pmod8\)，不可能是平方。所以 \(u\) 必为偶数，此时 \(u^2-N\) 为单位。对 \(e\ge3\)，单位平方判据只要求其等于 \(1\bmod8\)：

\[
u\equiv2\pmod4\quad(N\equiv3\pmod8),\qquad
u\equiv0\pmod4\quad(N\equiv7\pmod8).
\]

在模 \(2^{e-1}\) 的 \(u\) 中，共有 \(2^{e-3}\) 个类。

### 3.3 \(N\equiv5\pmod8\)

偶数 \(u\) 使 \(u^2-N\equiv3\) 或 \(7\pmod8\)，不可能是平方。奇数 \(u\) 则使 \(u^2-N\equiv4\pmod8\)，其 2-进赋值准确为 2。对于 \(e\ge5\)，平方条件等价于

\[
\frac{u^2-N}{4}\equiv1\pmod8,
\quad\text{即}\quad u^2\equiv N+4\pmod{32}.
\]

\(N+4\equiv1\pmod8\)，在模 32 下有四个奇平方根；其中相差 16 的根在 \(u\bmod16\) 下相同，因此有两个可用 \(u\bmod16\) 类。各有 \(2^{e-5}\) 个提升，总数是 \(2^{e-4}\)。低指数直接得到表中的值。

### 3.4 \(N\equiv1\pmod8\)

仍只有奇数 \(u\) 可用。对 \(e\ge3\)，从奇数 \(u\bmod2^{e-1}\) 到单位平方 \(u^2\bmod2^e\) 的映射是二对一：模 \(2^e\) 的四个平方根由相差 \(2^{e-1}\) 的两对根降为两个类。

因 \(N\equiv1\pmod8\)，平移 \(z=u^2-N\) 把单位平方集合双射到所有 \(0\bmod8\) 类。我们需要其中同时为平方的 \(z\)。它们包括零及偶数赋值 \(2j\ge4\)、\(2j<e\) 的类。因此

\[
|S_{2^e}(N)|=
2\left(1+\sum_{j=2}^{\lfloor(e-1)/2\rfloor}q(e-2j)\right).
\]

代入 \(q\) 并求几何级数，得到 \(e\ge5\) 的闭式；\(e=3,4\) 的和为空，总数为 2。\(e=1,2\) 直接由奇数因子之和得到 1。

## 4. 因子和投影会合并超过两个局部见证

不能用交换 \((a,b)\leftrightarrow(b,a)\) 的轨道数代替 \(|S_m(N)|\)。反例是 \(m=9,N=1\)：

\[
|\Gamma_9(1)|=6,\qquad
\#\{\text{交换轨道}\}=4,\qquad
S_9(1)=\{2,7\}.
\]

两个因子和各有三个 \(a\) 见证。这是判别式退化导致的合并；它解释了为什么素数级的“两根”直觉不能无修正地推广到素数幂。

若需要从因子和恢复完整关系，应保留重建方程

\[
a^2-ta+N=0,\qquad b=t-a,
\]

并记录其所有模根，而不是只保留一个因子和标记或把投影当成一一对应。

## 5. CRT 与 mod 1 到 B 的准确合成

设 \(m_1,\ldots,m_k\) 两两互素，\(M=\prod_i m_i\)，且 \(\gcd(N,M)=1\)。CRT 在单位群上给出逐坐标同构，乘积及因子和运算与该同构可交换。因此

\[
\Gamma_M(N)\simeq\prod_i\Gamma_{m_i}(N),\qquad
S_M(N)\simeq\prod_iS_{m_i}(N),
\]

从而

\[
\boxed{|S_M(N)|=\prod_i|S_{m_i}(N)|,\qquad
\delta_M(N)=\frac{|S_M(N)|}{M}=\prod_i\frac{|S_{m_i}(N)|}{m_i}.}
\]

第二个同构的关键是充分性：对每个局部因子和 \(t_i\)，选择任一见证 \(a_i\)；CRT 将这些单位见证粘合成一个单位 \(a\bmod M\)，它的因子和就是各 \(t_i\) 的 CRT 合成。这里的乘法是代数意义的精确乘法，不需要统计独立性假设。

所有 \(m\le B\) 的约束由最大素数幂足够表达：

\[
M_B=\operatorname{lcm}(1,\ldots,B)
=\prod_{\ell\le B}\ell^{\lfloor\log_\ell B\rfloor}.
\]

必要性显然；充分性由每个 \(m\le B\) 都整除 \(M_B\) 及模根约化得到。故在完整周期 \(M_B\) 中，合法因子和类的准确个数是

\[
\boxed{K_B(N)=\prod_{\ell\le B}|S_{\ell^{\lfloor\log_\ell B\rfloor}}(N)|.}
\]

因此顺着自然数增添模数时，只有遇到新的素数幂，才可能增加新的局部约束。已有素数幂的约数、或由已有互素通道组成的模数，不产生独立的新约束；其信息已被 CRT 表达。即使遇到新素数幂，实际筛除增益还依赖上面的分支公式。

若 \(\gcd(N,M_B)\ne1\)，先查看每个素数通道的公因子。总公因子本身有时等于 \(N\)，例如 \(N=77\)，但单独的 7 与 11 通道已经给出真因子。不能把非单位输入代入本记录的单位计数公式。

## 6. 大周期、低密度与有限区间的实际含义

\(M_B\) 说明全部局部约束的共同周期；\(K_B\) 是完整周期内的准确状态数；\(\delta_B=K_B/M_B\) 是完整周期中的准确比例。它们不自动给出任意短区间中候选数等于 \(\delta_B\) 乘以区间长度。

若整数区间恰好含 \(qM_B\) 个连续整数，则有准确的 \(qK_B\) 个候选。一般区间还包括一个不足整周期的余段，余段中候选数依赖其位置。没有额外分布定理或直接区间计数，不能把周期平均替换成这一余段的实际密度。

所以，即使 \(M_B\) 远大于 128 位因子和的范围，且平均密度约为 \(2^{-175}\)，也不能直接推出该范围内必定唯一，或推出唯一候选可以高效找到。真正因子和的存在只说明候选集合非空；其他局部候选是否聚集在同一区间需要独立解决。

### 6.1 一个“模数大于判别式仍然不够”的小反例

取

\[
M=\operatorname{lcm}(1,\ldots,7)=420,\quad N=1003=17\cdot59,\quad T=64.
\]

有

\[
\Delta(T)=64^2-4\cdot1003=84,\qquad 0<84<420,
\]

但 84 不是整数平方。与此同时，单位见证 \(a=221,b=263\) 满足

\[
a+b=484=64+420,\qquad
ab=58123=1003+136\cdot420.
\]

因此 \(T=64\in S_{420}(1003)\)，通过所有 mod 1 到 mod 7 的联合因子关系。判别式的模平方见证是

\[
42^2=1764=84+4\cdot420.
\]

“\(M>\Delta\)”只限制了 \(\Delta\)，没有把平方根的平方限制在 \([0,M)\) 内，不能将同余提升为相等。真因子和 \(17+59=76\) 也属于同一局部集合；\([64,76]\) 是一个远短于 \(M\) 却至少含两个候选的区间。

### 6.2 状态数与算法成本必须分开

CRT 乘积可能有非常多状态，但局部集合与重建关系可以紧凑保存。\(K_B\) 本身不是任何算法必须枚举 \(K_B\) 项的普遍下界。若某个具体实现明确枚举整个 CRT 笛卡尔积，其工作量自然至少与输出项数相当；这是该实现／输出形式的成本，不是一般分解算法的下界。

反方向也一样：很低的候选比例不能保证某个逐整数扫描实现变快相同比例。它可能只减少末端的整数平方检查，而前端仍访问区间中的每个整数。需要分别度量局部表构造、区间候选生成、重建及全局判别式验证。

本轮到此确立的是局部集合计数和全周期合成，不包含一般性的短区间唯一性定理、均匀性定理或高效整数因子恢复定理。

## 7. 独立精确复算与证据

归档内复算脚本：`evidence/math/check_trace_count_formulas.py`。有限复算结果汇入本目录的 `modular_trace_validation.json`，原始结果与脚本保存在同一研究包中。直接枚举法只遍历模数下的单位 \(a\)，计算 \(a+Na^{-1}\)，与上面的分支公式独立比较，不使用隐藏整数因子。

本次已通过的有限控制：

| 控制 | 覆盖 |
|---|---:|
| 全部不超过 257 的素数幂模数 | 71 个模数 |
| 上述模数下的全部单位 \(N\) 剩余类 | 7,205 个输入 |
| 更高二幂的定点控制 | 48 个输入 |
| 不超过 1000 的更高奇素数幂定点控制 | 94 个输入 |
| 13 个复合模数的 CRT 与直接枚举对照 | 386 个单位输入 |
| study agent 的三组公开 \(N\) 局部枚举交叉核对 | 555 行，全部一致 |
| study agent 的各层 \(K_B\) 乘积重建 | 全部一致 |

13 个复合模数是 6、12、24、30、36、45、60、72、75、105、120、144、225。交叉核对中的每组公开 \(N\) 有 185 个局部行，来自 \(B=10,30,100,1000\) 的最大素数幂并集。\(N=77\) 的另一个 study case 走公因子守卫，不计入单位公式交叉核对。

核对时的脚本 SHA-256：

`215d0e1d6b8af6b88dc880044eef17cd627ac86556ce368ca303311e3f14777a`

核对时的独立 study JSON SHA-256：

`f3c0545d3b5597fd2fe3f2f6f47d559983d9cda4162fd1a677c7b2605e3af915`

这些有限复算是实现及分支控制；全体输入的数学结论由前面的证明给出，不能用有限通过数量替代证明。


## 8. 原式、观察范围与实现对应

本轮的完整对象是整数因子关系 `p*q=N`，以及在各有限模数下的联合见证 `(a,b)`。`T=p+q` 是为“正因子对存在与恢复”选定的观察量；它不保存局部根的标号、重数或后续涉及这些信息的操作。第 4 节明确保留了重建方程。对于本轮声明的整数恢复操作，完整判据是

\[
D=T^2-4N\ge0,\qquad D=r^2,\qquad T-r\equiv0\pmod2,
\qquad p=(T-r)/2>1,\quad q=(T+r)/2>1,\quad pq=N.
\]

这些条件从因子对推出，也足以重建因子对；不存在用小余数误把结构残差置零的步骤。由最大素数幂取代所有 `m<=B` 的依据是第 5 节对这个特定观察量及恢复语言的等价性证明，不是仅因合数有素因数分解便默认删除合数关系。其他混合差分、进位、带权多重分支等观察不在该压缩声明内。

新增 `CyclotomicTorusResolventSieveEngine.scan_trace_interval`：

```python
scan_trace_interval(
    n, start, stop, *, modulus_bound=1000,
    max_interval_size=65536, max_modulus_bound=1000,
)
```

该入口独立选取 `B=modulus_bound` 内最高素数幂，包含二的幂。它先检查每个素数通道与 `N` 的公因子，再直接从单位见证枚举局部 `S_m`；逐通道过滤明确的半开整数区间 `[start, stop)`，最后执行上述整数判据。它不构造 `K_B` 项的全局 CRT 表。

返回量包括 `joint_modulus`、`joint_trace_count`、精确密度分数、各通道剩余类与前后候选数、局部遍历和求逆次数、区间模运算次数、最终平方检查次数、幸存 `T` 及全部已核验因子对。

- `WINDOW_COMPLETE`：完整处理所请求区间，结论仅限于该区间。
- `SMALL_FACTOR_FOUND`：某素数通道给出非平凡因子，未扫描区间，`M/K` 字段为空。
- `PRIME_INPUT`：输入本身等于已枚举素数，未扫描区间，不误报非平凡因子。
- 超出显式模数或区间预算时抛出 `ValueError`，不截断后宣称完整。
- `B=1` 是空通道，`M=K=1`，可作为无模筛的有界整数判据基线。

设窗口长度为 `W`、通道数为 `r`。当前具体实现的局部构造遍历量为 `sum(m_i-1)`，其中 `sum(phi(m_i))` 次求逆。区间部分最多执行 `r*W` 次模成员判断，实际数量是各通道进入前的候选数之和；还需对存活且判别式非负的候选求整数平方根。内存包含 `W` 个初始整数以及各局部集合。它是可复算、有预算的有限区间实现；没有证明其能从任意大区间以次线性成本定位所有解。

旧 `AutonomousTorusCrtRayTracerEngine.build_admissible_cosets` 会在 `max_cosets` 截取前构造完整 CRT 笛卡尔积。本轮保留其旧行为，新增区间入口避免了该具体构造。任何扩展该旧路径的工作仍需先处理这一实际成本。

## 9. 固定半差的精确整数闭合

设 `N>=2`，已经给定带符号整数 `Y`。令

\[
H=N+Y^2,\qquad X=\lfloor\sqrt H\rfloor,\qquad E=H-X^2.
\]

则固定 `Y` 对应正非平凡同奇偶因子对，当且仅当

\[
E=0,\qquad X-|Y|>1.
\]

此时，按 \(p\le q\) 排列的正因子对唯一为

\[
(p,q)=(X-|Y|,X+|Y|).
\]

本接口将 `Y` 与 `-Y` 对应到同一个无序因子对，但证书仍绑定传入的原始带符号 `Y`。

证明：若 `p*q=N` 且 `|q-p|=2|Y|`，则 `X=(p+q)/2` 为正整数，且 `X^2=N+Y^2`。反过来，由平方恒等式构造的两个整数之积正好为 `N`。因 `N>0`，平方成立时 `X>|Y|`；故小因子至少为 1，大于 1 恰好排除平凡分解。正平方根唯一，故固定 `Y` 后没有另一正中心。

新接口及结果：

```python
result = MultiModulusCrtFiberSlackEngine.solve_fixed_y_exact(n, candidate_y)
ok = MultiModulusCrtFiberSlackEngine.verify_fixed_y_exact_result(n, candidate_y, result)
```

`FixedYExactResult` 保存 `n`、原始 `candidate_y`、`floor_center`、`square_remainder`、`status` 和可选因子对。三个状态分别为 `FACTORED_FIXED_Y`、`NONSQUARE_FIXED_Y`、`TRIVIAL_FIXED_Y`。生成只做一次整数平方根；核验用

\[
X\ge0,\qquad 0\le E<2X+1,\qquad X^2+E=N+Y^2
\]

证明所保存的根确为向下取整平方根，无须重复 `isqrt`。随后核对状态和因子，故成功、非平方和平凡因子三类结论都可检查。所有结论仅针对传入的 `Y`；寻找未知 `Y` 是另一问题。整数 `Y` 对应同奇偶因子对，不能覆盖一奇一偶因子对的半整数半差。

### 9.1 两个旧路径遗漏的精确控制

| 输入 | 旧 CRT 路径 | 固定坐标新接口 |
|---|---|---|
| `N=194388398909, Y=46, X=440895` | `X=3*5*7*13*17*19`，六个默认底素数下皆为零根；旧提升跳过零根，返回 `crt_no_admissible_fibers` | 得到 `(440849,440941)` |
| `N=187, Y=3, X=14`，仅用模 9，近似中心 23 | 所选中心窗口中两个 CRT 分支均失败，返回 `crt_branches_exhausted` | 得到 `(11,17)` |

另有 `N=77,Y=±38`，两种符号均只对应 `(1,77)`，新接口返回平凡状态；`N=77,Y=0` 的证书为 `X=8,E=13`，只排除此坐标，`Y=2` 仍恢复 `(7,11)`。完整覆盖还包含重复因子、偶数同奇偶因子及 `N≡2 mod4` 的无整数半差情形。

旧 `solve`、`solve_crt_slack`、局部提升和 CRT 遥测保持原行为。新结果类型不声称进行了 CRT、局部提升或符号分支。一次 `isqrt` 是一次大整数操作，其比特成本取决于 `N+Y^2`，不代表常数比特时间。

## 10. 公开输入窗口实验

输入来自已固定的 `docs/r75_public_products_study/extension/r75_public_inputs.json`，这里只取 `q_bits=128` 的两条记录各自的公开 `n1`。实验不读取参考因子文件，也不把 R75 的其他公开辅助观测输入本算法；这两条固定材料不是重新生成的普适随机半素数基准。另用 `N=1009*1013=1022117` 作近平方正控制，以及 `N=77` 作小公因子控制。

窗口只由公开整数定义：

\[
[\lceil\sqrt{4N}\rceil,\ \lceil\sqrt{4N}\rceil+65536).
\]

| 输入 | mod 1..10 后 | mod 1..30 后 | mod 1..100 后 | mod 1..1000 后 | 窗口内精确因子结果 |
|---|---:|---:|---:|---:|---|
| 256 位 `s3-q128-t0` 的 `n1` | 624 | 4 | 0 | 0 | 该窗口无解 |
| 256 位 `s4-q128-t0` 的 `n1` | 1249 | 4 | 0 | 0 | 该窗口无解 |
| `1022117` | 937 | 6 | 1 | 1 | 保留 `T=2022`，恢复 `1009*1013` |
| `77` | 公因子通道退出 | 公因子通道退出 | 公因子通道退出 | 公因子通道退出 | 7 通道给出 `7*11` |

独立不加模筛的逐整数判别式检查验证了所有窗口内的因子结果。前两条负结果严格限定于上述 65536 个整数，不能表述为已分解大 `N`，也不能外推到整个因子和范围。正控制故意近平方，其用途是核验真解不会被筛掉，不是一般大数性能证明。

完整周期的变化如下（科学记数只是展示；精确整数保存在证据 JSON 中）：

| `B` | `M_B` | 第一大输入 `K_B` | 第二大输入 `K_B` |
|---:|---:|---:|---:|
| 10 | `2520` | `24` | `48` |
| 30 | `2329089562800` | `96588800` | `121927680` |
| 100 | `6.972037522971248e40` | `3.188366777862579e31` | `2.135574962051391e31` |
| 1000 | `7.128865274665093e432` | `1.129476874697070e380` | `1.989406242052449e379` |

`B=1000` 有 168 个最高素数幂通道，共同周期有 433 位十进制数字、1438 位二进制数字。两条大输入的密度分别约为

\[
1.58437118837\times10^{-53},\qquad
2.79063520687\times10^{-54}.
\]

对应 `log2(M/K)` 约为 175.3983 和 177.9035 比特。这个数是完整均匀迹周期的稀疏度，不是未知因子的熵、短区间的候选数或已经取得的算法加速比。前次关于因子单位余数比例 `phi(M)/M≈0.0809653` 的结论观察的是因子坐标；这里观察的是因子和，二者不能直接相减来宣称同一未知量获得了那么多新信息。

独立探索脚本按 `B=10,30,100,1000` 顺序缓存已建局部表并继续过滤，工程入口则每次对指定 `B` 单独建表与扫描。因此两个实现的逐阶段工作计数可不同；对互素且完整扫描窗口的分支，两种实现的局部集合、`M/K`、窗口幸存量及最终因子对一致；公因子分支另核对发现的非平凡因子，并保留各自的未扫描状态与元数据约定。证据 JSON 分别保存两种实际成本，避免把缓存实验的成本当作独立调用成本。

## 11. 已修正的剪枝率元数据

原 `compute_pruning_entropy` 固定使用 `(ell+1)/(2*ell)`，现在使用 `(ell+Legendre(N,ell))/(2*ell)`。重复素数不算成多个独立约束。原 `solve_near_trace` 用有效通道数重新截取原始素数前缀，在跳过公因子通道时会错位；现在从实际采用的表计数。

| 输入与通道 | 准确 bits | 旧直接接口 | 旧 solver |
|---|---:|---:|---:|
| `N=35`, `(3)` | 1.584962500721156 | 0.584962500721156 | 0.584962500721156 |
| `N=25`, `(3)` | 0.584962500721156 | 0.584962500721156 | 0.584962500721156 |
| `N=15`, `(3,5,7)` | 0.807354922057604 | 0.807354922057604 | 0 |
| `N=77`, `(3,5,7,11,13)` | 3.799975391692006 | 2.215012890970851 | 1.321928094887362 |

旧接口名称为兼容性保留，文档解释为完整周期的迹密度统计。它仍以奇素数通道为前提；新素数幂入口负责二幂与一般最高素数幂条件。旧 `solve` 全部尝试耗尽后的总尝试数及耗时汇总仍为历史行为，本轮没有把那条汇总路径作为新算法成本证据。

## 12. 使用与复算

```python
from power.weapons import (
    CyclotomicTorusResolventSieveEngine,
    MultiModulusCrtFiberSlackEngine,
)

window = CyclotomicTorusResolventSieveEngine().scan_trace_interval(
    1003, 64, 77, modulus_bound=7,
)
assert window.surviving_traces == (64, 76)
assert window.verified_traces == (76,)
assert window.factor_pairs == ((17, 59),)
assert (window.joint_modulus, window.joint_trace_count) == (420, 16)

fixed = MultiModulusCrtFiberSlackEngine.solve_fixed_y_exact(194388398909, 46)
assert fixed.factors == (440849, 440941)
assert MultiModulusCrtFiberSlackEngine.verify_fixed_y_exact_result(
    194388398909, 46, fixed,
)
```

现有测试文件承载新增回归控制：

```bash
python -m pytest tests/test_cyclotomic_torus_resolvent_sieve.py \
    tests/test_multi_modulus_crt_fiber_slack.py
```

实际运行器版本、完整所选测试命令和执行结果见 `modular_trace_validation.json`。本轮没有运行整库全部测试，也没有把既有其他武器的通过状态冒称为新验证。

可复用的下一研究问题是：给定这些紧凑局部关系及一个大的整数区间，怎样在保留重建方程的同时枚举或定位区间中的真实候选，并把局部表成本、区间访问成本、升模分支及整数闭合成本一起界定。该问题独立于本文件已经完成的局部计数公式。

## 13. 推进到 mod 100000 的精确结果

这里的“到 mod 100000”表示同时施加所有整数模数 \(1\le m\le100000\) 的迹条件，等价地为每个素数保留不超过上限的最高素数幂。只检查单个模数 \(100000=2^5 5^5\) 不具有本节的覆盖范围。

仍然只使用第 10 节两个公开的 256 位整数，记作 A、B。两者都与不超过 100000 的所有素数互素。运算先筛出素数及最高素数幂，再代入第 1—3 节的准确计数公式，最后以任意精度整数乘出 \(M_B\) 和 \(K_B(N)\)；没有生成完整 CRT 剩余类集，也没有为正式计数建立局部单位表。

| 上限 \(B\) | 素数幂通道数 | \(M_B\) 的十进制位数 | A 的完整周期密度 \(K_B/M_B\) | B 的完整周期密度 \(K_B/M_B\) |
|---:|---:|---:|---:|---:|
| 1000 | 168 | 433 | \(1.584371188372796\times10^{-53}\) | \(2.790635206871558\times10^{-54}\) |
| 10000 | 1229 | 4349 | \(3.954959569605328\times10^{-373}\) | \(5.201738768318198\times10^{-374}\) |
| 100000 | 9592 | 43452 | \(7.998192077948273\times10^{-2891}\) | \(9.527575757355112\times10^{-2892}\) |

表内科学计数法为舍入显示。原始证据保留全部精确整数、通道及局部计数；对数和密度显示使用 80 位 Decimal 精度。特别地，

\[
\begin{aligned}
M_{100000}&\approx6.952838362417072\times10^{43451},\\
K_{100000}(N_A)&\approx5.561013670953907\times10^{40561},\\
K_{100000}(N_B)&\approx6.624369422657351\times10^{40560}.
\end{aligned}
\]

对应 \(\log_2(M_B/K_B)\) 分别约为 9600.694448 和 9603.763941；它们只度量完整周期支持集的稀疏程度，不是获得了相同数量的因子信息位。候选集合依然非常大：两个 \(K\) 分别有 40562 和 40561 位十进制数字。

升界的有效事件是新增素数或已有素数的更高次幂。对 100000，最高幂包括 \(2^{16}=65536\)、\(3^{10}=59049\)、\(5^7=78125\)、\(7^5=16807\)、\(17^4=83521\)。普通合数的约束由这些通道准确合成，不必把它另算成一个独立筛除事件。各通道支持数的乘法来自 CRT 双射，未使用统计独立假设。

### 13.1 算出计数与建立整张表的成本

现有窗口实现以遍历单位并求逆的方式构造局部表。若照此方式扩大上限，其必要操作数可由 \(\sum(p^e-1)\)、\(\sum\varphi(p^e)\) 和 \(\sum|S_{p^e}(N)|\) 精确计算：

| 上限 | 逐个余数试验数 | 单位求逆次数 | A 的局部迹表总条目 | B 的局部迹表总条目 |
|---:|---:|---:|---:|---:|
| 1000 | 81279 | 80474 | 39887 | 39787 |
| 10000 | 5834455 | 5825306 | 2908957 | 2907795 |
| 100000 | 456875373 | 456780004 | 228347334 | 228335975 |

这些是对原直接建表路径的准确工作量计数，本次没有执行这 4.57 亿次求逆。公式计算只需每个通道的特征判定及整数运算；它仍承担素数生成、大整数乘法和表示成本。第 14 节进一步给出无需建表的逐候选精确判据。本次不以公式计数的耗时冒充整数分解耗时，也未提高生产扫描 API 的默认上限。

### 13.2 已执行的核验与窗口范围

扩展前先对 7 个明确预测的局部计数作直接单位枚举，并将两条公开输入在 \(B=1000\) 时的完整 \(M,K\) 与上一检查点逐整数比较；全部一致。随后完成 10000、100000 的公式计数。

上一检查点的两个 65536 整数窗口已经在 \(B=100\) 及 \(1000\) 时没有存活迹。约束集合随 \(B\) 增大而嵌套，所以这些相同窗口在 10000 和 100000 时也必然为空。这是集合包含关系的推论，本次没有把它登记成新执行的大上限窗口扫描。两条公开输入仍未由本研究分解。

完整原始结果在交付证据包的 `evidence/counts/mod100k_exact_counts.json`，本仓库 `modular_trace_validation.json` 的 `extension_mod100000` 保留摘要、来源和校验值。所有早先实验记录保持原有时间及范围。

## 14. 不建余数表的精确成员判据

本节保持同一个观察对象：判断给定 \(T\) 是否属于局部迹支持集；并不保留每个 \(T\) 下局部见证的重数。完整重建关系仍为 \(a^2-Ta+N=0\)、\(b=T-a\)。

### 14.1 素数幂平方判据

对素数 \(p\)、整数 \(e\ge1\)，令 \(r=z\bmod p^e\)，取 \(0\le r<p^e\)。若 \(r=0\)，则平方条件通过。否则写成 \(r=p^v u\)，其中 \(0\le v<e\)、\(p\nmid u\)。平方条件成立当且仅当 \(v\) 为偶数，且单位部分满足：

| 通道 | 单位部分的准确条件 |
|---|---|
| 奇素数 \(p\) | \(u^{(p-1)/2}\equiv1\pmod p\) |
| \(p=2,\ e-v=1\) | 任意奇数 \(u\) |
| \(p=2,\ e-v=2\) | \(u\equiv1\pmod4\) |
| \(p=2,\ e-v\ge3\) | \(u\equiv1\pmod8\) |

证明：非零模平方的截断赋值必须为偶数，除去该偶数次幂后归结为单位平方。奇素数的非零平方根因导数 \(2x\) 为单位而逐级提升；二幂的单位平方恰为上表条件，见第 3 节。反向把单位平方根乘上 \(p^{v/2}\) 即得原平方根。

### 14.2 迹条件与二幂精度

当 \(p\) 为奇素数且 \(p\nmid N\) 时，直接对 \(D=T^2-4N\) 应用上表，因为

\[
4(a^2-Ta+N)=(2a-T)^2-D.
\]

这里 2 可逆，故条件充要；由 \(ab=N\) 可知两根给出的因子均为单位，包括判别式为零的分支。

当 \(p=2\) 时，\(N\) 为奇数，先拒绝奇数 \(T\)。\(e=1\) 时每个偶数 \(T\) 均通过。\(e\ge2\) 时取偶数代表 \(t=T\bmod2^e\)，令 \(u=t/2\)，对

\[
u^2-N\pmod{2^e}
\]

应用平方判据。恒等式 \((a-u)^2=u^2-N\) 保留了正确精度；平方根 \(w\) 给出 \(a=u+w,b=u-w\)，而 \(u^2-w^2=N\) 为奇数保证两因子为奇数。更换 \(t\) 的代表使 \(u\) 增加 \(2^{e-1}\)，对 \(e\ge2\) 不改变其平方模 \(2^e\)。只检查未经除 4 配方的 \(D\bmod2^e\) 会损失两位精度：\(N=17,T=0,m=8\) 的原判别式模 8 是平方，但 \(S_8(17)=\{2,6\}\)，所以该迹必须被拒绝。

一次通道检查至多使用一个模幂及有限次赋值除法，不需要枚举单位或求逆。对 \(C\) 个已提供的候选、\(r\) 个通道，最坏为 \(Cr\) 次这样的检查，失败时可提前停止。若已经给定单个 \(T\)，直接对整数 \(T^2-4N\) 做 `isqrt` 也能判定；本节没有证明逐候选局部筛比该整数判定更快。研究价值在于获得紧凑、精确且可组合的局部条件，为候选生成和区间搜索保留结构。

### 14.3 独立有限核验

先核对 11 个预先列出的平方真假值及两个完整迹集合，再对所有不超过 64 的素数幂、所有单位 \(N\) 及所有 \(T\) 作完整比较，共 27 个模数、631 个单位输入、25802 次成员判定。另在 10 个较高模数下选择 47 个输入／通道组合，逐一比较全部迹与直接单位像，共 2062153 次判定；均一致。较高模数包括 65536、59049、78125、83521 和 99991。这里的有限计算核验判据实现，上文的代数推导给出一般充要性。

## 15. GRH 下的有限整数范围闭合

本节明确假设 Dirichlet L 函数的广义黎曼猜想（GRH）；普通黎曼猜想或本项目其他研究状态不替代这个假设。以下是将已发表的 LLS 显式定理用于本迹关系所得的推论。

### 15.1. 主张及条件

令

\[
M=\operatorname{lcm}(1,2,\ldots,100000),\qquad
S_m(N)=\{a+Na^{-1}\pmod m:a\in(\mathbb Z/m\mathbb Z)^\times\}.
\]

设整数 \(N>0\)、\(T>0\) 满足 \(\gcd(N,M)=1\)，并令

\[
D=T^2-4N,\qquad 0\le D<2^{315}.
\]

**条件性结论：**假设 LLS Theorem 1.1 所使用的 Dirichlet \(L\) 函数广义黎曼猜想（GRH）。若对全部 \(2\le m\le100000\) 都有 \(T\bmod m\in S_m(N)\)，则 \(D\) 是整数平方。于是

\[
p=\frac{T-\sqrt D}{2},\qquad q=\frac{T+\sqrt D}{2}
\]

是正整数且 \(pq=N\)。可以按惯例将模 \(1\) 条件视为空条件。这里要求全部模数条件；仅模 \(100000\) 不足。

本结论证明有限范围内的完备性，不提供寻找通过条件的 \(T\) 的高效算法。脚本验证下述有理数比较，**不验证 GRH**。

### 15.2. 所用原始定理

来源：Youness Lamzouri、Xiannan Li、Kannan Soundararajan，*Conditional bounds for the least quadratic non-residue and related problems*，**arXiv:1309.3595v3**，PDF 第 2 页，Theorem 1.1(1)。

固定版本：https://arxiv.org/pdf/1309.3595v3 。所有对数为自然对数。

对 \(q\ge3000\)，设 \(H\) 是 \((\mathbb Z/q\mathbb Z)^\times\) 的真子群。假设 GRH，定义

\[
A(q)=\max\left(0,2\log\log q-\frac85-
\sum_{p\mid q}\frac{\log p}{p-1}\right),
\]

\[
B(q)=\max\left(0,2\log\log q+3+
\frac{2\omega(q)(\log\log q)^2}{\log q}-2A(q)\right).
\]

则存在素数 \(\ell\nmid q\)，其剩余类不属于 \(H\)，且

\[
\ell\le(\log q+B(q))^2.
\]

由于 \(A(q)\ge0\)、\(2^{\omega(q)}\le q\)，令 \(u=\log q\) 可得

\[
\ell\le F(u)^2,\qquad
F(u)=u+2\log u+3+\frac{2}{\log2}(\log u)^2.
\]

对 \(u>1\)，\(F(u)>0\) 且

\[
F'(u)=1+\frac2u+\frac{4\log u}{u\log2}>0.
\]

因此只需严格证明 \(F(315\log2)^2<100000\)。以下证明完全使用有理数界，无浮点判断。

### 15.3. 精确有理数证明

#### 15.3.1. 控制 log 2

由 \(\log((1+x)/(1-x))=2\sum_{k\ge0}x^{2k+1}/(2k+1)\)，取 \(x=1/3\)。保留 \(k=0,\ldots,5\) 六项，得到

\[
L_6=\frac{15757912}{22733865}.
\]

余项严格小于

\[
R_6=\frac{2(1/3)^{13}}{13(1-1/9)}=\frac1{9211644}.
\]

这是因为余项各项的分母 \(2k+1\) 不小于 \(13\)，之后严格增大。精确交叉相乘得到

\[
\frac{693147}{10^6}
<\frac{15757912}{22733865}
<\log2
<\frac{2458234657}{3546482940}
<\frac{693148}{10^6}.
\]

记 \(L=693147/10^6\)、\(U=693148/10^6\)。

#### 15.3.2. 控制 log(315 log 2)

令 \(v=5387/1000\)，取指数函数的 14 次 Taylor 多项式

\[
P_{14}(v)=\sum_{k=0}^{14}\frac{v^k}{k!}.
\]

正项级数给出 \(e^v>P_{14}(v)\)。精确计算得到

\[
P_{14}(v)=
\frac{19043273250167385354198177648755565880620447559678990489}
{87178291200000000000000000000000000000000000000000000}
>\frac{1092}{5}
>315U.
\]

第一项比较与 \(1092/5\) 的差，其分母同上，分子为正整数

\[
3534452087385354198177648755565880620447559678990489.
\]

指数级数也有明确上余项界：令 \(t_{15}=v^{15}/15!\)，则

\[
0<e^v-P_{14}(v)
\le\frac{t_{15}}{1-v/16},\qquad 0<v/16<1.
\]

因为从第 15 项起，后续相邻项比值不超过 \(v/16\)。该上界也完整保存在 JSON 证书中，但主不等式只需要正项下界。

由指数函数的严格单调性，且 \(315L>1\)，得

\[
0<\log(315\log2)<v.
\]

#### 15.3.3. 合并有理数界

所有相关项为正，故

\[
F(315\log2)
<315U+2v+3+\frac{2v^2}{L}
=\frac{10946489182807}{34657350000}
<316.
\]

最后一个比较只需检查

\[
316\cdot34657350000-10946489182807
=5233417193>0.
\]

因此

\[
\boxed{F(315\log2)^2<316^2=99856<100000.}
\]

更紧的、同样精确的有理数平方上界为

\[
F(315\log2)^2
<\frac{119825625429310662664399249}
{1201131909022500000000}
<99761.
\]

不需要采用该更紧上界；\(99856<100000\) 已有严格余量。

### 15.4. 从局部条件到整数平方

若 \(D=0\)，结论成立。反设 \(D>0\) 不是平方。因为 \(D\equiv0,1\pmod4\)，存在正基本判别式 \(\Delta>1\) 与整数 \(f\ge1\)，使 \(D=\Delta f^2\)。将非主二次角色 \(\chi_\Delta\) 提升到模 \(D\) 的单位群，记为 \(\chi\)。单位群的约化映射到模 \(\Delta\) 的单位群是满射，所以 \(H=\ker\chi\) 是真子群。

**这里使用的模数为 \(q=D\)，而不是仅使用导子 \(\Delta\)。**定理据此提供 \(\ell\nmid D\)，避免见证素数整除 \(f\) 而被平方因子遮住。例如 \(D=180=5\cdot6^2\)，尽管 \((5/3)=-1\)，仍有 \(D\equiv0\pmod3\)，所以仅导子的模 \(3\) 非剩余不能拒绝该判别式。

当 \(D\ge3000\) 时，由第 2、3 节及 \(D<2^{315}\)，GRH 保证存在素数 \(\ell<100000\)，满足 \(\ell\nmid D\)、\(\chi(\ell)=-1\)。

当 \(D<3000\) 时，无需 GRH 或数表：非主角色有一个单位代表元 \(1\le a<D\) 满足 \(\chi(a)=-1\)。分解 \(a\) 后，必有素因子 \(\ell\mid a\) 满足 \(\chi(\ell)=-1\)，且 \(\ell\nmid D\)、\(\ell<D<3000\)。

又因 \(\gcd(N,M)=1\)，\(N\) 是奇数；模 \(2\) 的迹条件强制 \(T\) 为偶数，故 \(4\mid D\)。因此上述 \(\ell\nmid D\) 自动是奇素数，并且

\[
\chi(\ell)=\left(\frac\Delta\ell\right)
=\left(\frac D\ell\right)=-1.
\]

但通过模 \(\ell\) 的迹条件意味着存在单位 \(a\)，使

\[
D=T^2-4N
\equiv(a+Na^{-1})^2-4N
=(a-Na^{-1})^2\pmod\ell,
\]

与上述非剩余结论矛盾。故 \(D\) 必为平方。由于 \(D\equiv T^2\pmod4\)，\(\sqrt D\) 与 \(T\) 同奇偶，且 \(N>0\)、\(T>0\) 保证 \(0\le\sqrt D<T\)，因子公式产生正整数。

### 15.5 因子范围与证书边界

若另外要求 \(N>1\)、\(T<N+1\)，得到的正整数因子对必为非平凡因子对。对于显式限定的 \(T<2^{129}\) 区间，有 \(D<2^{258}<2^{315}\)，因此完全包含在上述条件范围内。如果目标的两个因子均小于 \(2^{128}\)，其和确实小于 \(2^{129}\)；仅知道 \(N\) 为 256 位不能自动作此推断。

精确证书脚本 `evidence/character/conditional_bound.py` 使用 Python 标准库 `fractions.Fraction`，实际完成 11 项精确比较。完整截断值、余项界、正差与文件校验值在 `conditional_bound_certificate.json` 中；该证书证明本推论所需的数值常数，不验证 GRH，也不代替所引定理和角色论证的数学审查。更小上限或更大判别式是否可用更精细界成立，是独立问题；这里未宣称 315 位是最优边界。

## 16. 固定模上限的范围与下一数学问题

任何固定 \(B\) 都不能对无界整数普遍排除局部假阳性。令 \(M=\operatorname{lcm}(1,\ldots,B)\)，取

\[
N=3M^2-1,\qquad T=4M.
\]

则 \(\gcd(N,M)=1\)，且对每个 \(m\le B\) 有 \(N\equiv-1,T\equiv0\pmod m\)。单位见证 \(a=1,b=-1\) 保证所有迹条件通过。然而

\[
D=T^2-4N=4(M^2+1)
\]

不是整数平方，因为 \(M^2<M^2+1<(M+1)^2\)。这里是一般正整数 \(N\) 的反例族，未断言 \(3M^2-1\) 总是半素数；它说明固定上限必须配合明确的整数大小范围。

对本轮工作，已经完成的是到 100000 的准确周期计数、无需建表的局部成员判据，以及第 15 节明确假设下的有限范围闭合。下一实质问题是：能否利用这些关系直接定位给定大区间中的候选 \(T\)，并证明访问节点数、提升分支数和整数重建的总成本。完整周期密度很小，或在一个范围内局部条件已经充分，都不能代替这个候选提取步骤。

## 参考

- [Lamzouri–Li–Soundararajan, Conditional bounds for the least quadratic non-residue and related problems, arXiv:1309.3595v3](https://arxiv.org/abs/1309.3595)：第 15 节使用修正版 PDF 第 2 页 Theorem 1.1(1)；[实际核对的 PDF](https://arxiv.org/pdf/1309.3595)。GRH 是该部分明确的额外假设。

- [Stanford / Ben Lynn: Chinese Remainder Theorem](https://crypto.stanford.edu/pbc/notes/numbertheory/crt.html)：CRT 及素数幂合成的基本背景。
- 本文的素数幂计数、二幂边界、固定坐标判据及反例均在正文给出推导；有限控制不代替所陈述的证明。
