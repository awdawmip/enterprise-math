# POWER modular trace and fixed-Y research checkpoint

Progress-Event-ID: `POWER-MODULAR-TRACE-FIXED-Y-20261205`
Research-Activity-ID: `RA-A961EC29A79C28177BCEE152`
Researcher-ID: `EM-DIRECT-FCB02A`
Mode: `TASK_RESEARCH` (direct informed continuation; no formal Task claim)
Date: `2026-12-05` (Asia/Hong_Kong)
Source basis: Enterprise Math `42d91c5ab06315813b3d0dc849603bf63522b72b`; POWER baseline `2f2491b08843145d3ae19af2a35fd07b76d14821`.
Scientific status: author-written argument and exact finite computational crosschecks; no formal checker, external independent peer review, Source theorem promotion or shared Task completion.

## Durable implementation and evidence

The verified POWER main commit is [`ff394576d636c5510e4376e464978fc5d7ac2dfa`](https://github.com/awdawmip/power/commit/ff394576d636c5510e4376e464978fc5d7ac2dfa).

- [Complete derivation and usage](https://github.com/awdawmip/power/blob/ff394576d636c5510e4376e464978fc5d7ac2dfa/docs/modular_trace_recovery.md)
- [Exact public-input and validation evidence](https://github.com/awdawmip/power/blob/ff394576d636c5510e4376e464978fc5d7ac2dfa/docs/modular_trace_validation.json)
- [Bounded prime-power trace implementation](https://github.com/awdawmip/power/blob/ff394576d636c5510e4376e464978fc5d7ac2dfa/src/power/weapons/cyclotomic_torus_resolvent_sieve.py)
- [Fixed-Y completion and checker](https://github.com/awdawmip/power/blob/ff394576d636c5510e4376e464978fc5d7ac2dfa/src/power/weapons/multi_modulus_crt_fiber_slack.py)

There are 90 distinct passing selected tests (35 fixed-Y/legacy CRT, 48 local trace, 7 affected caller tests), plus 16 public-input API comparisons, 7,205 exhaustive small-prime-power input checks and 10,197 fixed-coordinate divisor comparisons. The full repository suite was not run. The package-level documentation examples were executed after result-type exports were integrated.

The two fixed 256-bit public inputs have no factor trace in the explicit 65,536-integer windows tested. They were not factored by this study. The near-square positive control retains and recovers 1009*1013. The full-period trace densities at B=1000 are about 1.584e-53 and 2.791e-54, while K remains about 1.129e380 and 1.989e379; no general complexity or interval-uniqueness conclusion follows.

This note faithfully preserves the complete mathematical frontier below. Relative POWER paths in the embedded text refer to that pinned POWER source tree. Preserving it in research_notes is provenance and continuation support only.

Embedded proof source SHA256: `c94fd3db299d8d8e74c82fbb254fcc282ee9bfe1d2d13b8f7c4197298d8bede2`.

---

# 局部因子和关系的精确计数与 CRT 合成

日期：2026-12-05（香港时间）。性质：独立的整数代数辅助推导与小规模复算；服务于 POWER 原有的因子和／判别式关系，不作为原生 X6 定理、正式 Task／Result 状态或通用分解算法的声明。

基线源码：POWER `2f2491b08843145d3ae19af2a35fd07b76d14821`。本文件汇总完整推导、公开输入实验及对应实现；数学论证是作者推导与精确计算交叉核验，未声称形式化证明、独立外部评审或项目定理晋升。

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

## 参考

- [Stanford / Ben Lynn: Chinese Remainder Theorem](https://crypto.stanford.edu/pbc/notes/numbertheory/crt.html)：CRT 及素数幂合成的基本背景。
- 本文的素数幂计数、二幂边界、固定坐标判据及反例均在正文给出推导；有限控制不代替所陈述的证明。
