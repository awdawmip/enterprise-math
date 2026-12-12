# OAI142　从辅助素数直接造完整主部表

[任务 A](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_tasks/RS-OAI7-142-A-20261007-6F2A81.md)研究显式给定辅助素数后的确定性代数分解。[来源的造表步骤](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/01-table.tex)在每个奇素数 $q$ 上调用一次次数 $q-1$ 的一般分解。[既有 Jacobi 主部公式](https://github.com/awdawmip/enterprise-math/blob/7315ab98f8a4fe7f76a59cbf74551f4cd64084e3/research_notes/portable_direct/2026-12-02_r6_oai142_jacobi_primary_generator_90b99551.md)和 [R49 共用直方图](https://github.com/awdawmip/enterprise-math/blob/52293dc05586ec7be43d1740502a3a3d6f3e4470/research_notes/portfolio/2026-12-05_r49/jacobi/README.md)均在已经有不可约因子域之后给出生成元。

这里去掉了这项前置调用。**即使暂时没有一般多项式分裂器，也可以先把整张表完全建好。** 由此得到三项可分别核验的应用。

| 目标 | 自足的结论 | 证明 |
|---|---|---|
| 主部表和任意 $2\le m\le n$ 的 $\Phi_m$ | 给定所需辅助素数，按其数值收费，确定性多项式时间 | [圆分分解](cyclotomic.md)及下文 |
| 一般非零稠密输入 | 另有初等准多项式路线，时间 $n^{O(\log n)}\operatorname{poly}(\log p)$ 加表成本 | [递归及循环分裂](driver.md) |
| 某个 $\Phi_d(p),\ 1\le d\le n$ 除尽所有 $\le n$ 素因子后余数有固定多项式上界 | 整个分解有确定性多项式时间路线，不依赖曲线分裂命题 | [稀疏共轭幂与平移](twists.md) |

对**全部输入**取得统一多项式界依然要引入额外结论。[递归文第 5 节](driver.md)把本次未独立核实的依赖收窄到外部奇数次分裂器的正确性及位成本。辅助素数供给、大小界和相应解析命题始终分开。本文只在外部有限域模型中给出作者论证与有限核验，未作项目原生的类型化 BRC 执行或独立准入判断。

## 1. 输入与构造顺序

$p$ 为二进制给定的素数，$n$ 为待分解多项式次数，$L=\lceil\log_2 p\rceil$。常数、一次及小特征的处理见[递归文](driver.md)。下面只取 $p>n\ge2$。每个给出的辅助素数 $\ell_r$ 须满足
$$
 \ell_r\notin\{2,3,p,r\},\qquad 12r\mid \ell_r-1,\qquad
 p^{(\ell_r-1)/r}\not\equiv1\pmod{\ell_r}.
$$
用试除验 $\ell_r$ 为素数，再验同余与模幂，不需要分解 $\ell_r-1$。来源给到所有素数 $r\le n$ 的输入可以逐项核验后使用。沿用[已有的例外赋值归约](https://github.com/awdawmip/enterprise-math/blob/30a0cde0872c9c61925710e2ba42ee295564ba45/research_notes/portable_direct/2026-12-02_r1_oai142_binary_jacobi_68ff84ed.md)，本构造也允许只给
$$
 \mathcal E=\{r\le n:r\text{ 素},\ s_r=v_r(p^{d_r}-1)>1\},\qquad d_r=\operatorname{ord}_r(p)
$$
所需的辅助素数。$d_2=1$。缺少要求的输入时，程序报告缺项，不代为假定其存在或隐式搜索。

对 $r$ 递增建表。有序步骤如下。

1. $r=2$ 直接取 $g_2=Z+1$。奇 $r$ 先求 $D=(\mathbb Z/r)^*/\langle p\rangle$。按[圆分分解定理](cyclotomic.md)，只用素数 $t\mid|D|=(r-1)/d_r$ 的表项，就能得到 $\Phi_r$ 的全部不可约因子。所有这样的 $t$ 都严格小于 $r$，表项已在手。取固定系数排序中的第一个 $g_r$。
2. 令 $K_r=\mathbb F_p[Z]/g_r,\ \zeta_r=Z\bmod g_r$。若 $s_r=1$，取 $\omega_r=\zeta_r$。
3. $s_r>1$ 时使用下一节公式，取 $\omega_r$ 阶为 $r^{s_r}$。保存 $(g_r,\zeta_r,\omega_r)$，进入下一项。

因此全部建表用到的一般多项式分解次数为零。此后任一 $\Phi_m,\ m\le n$ 的分解也只用已建表，合数 $m$ 允许 $D$ 非循环。

## 2. 从辅助素数取得指定生成元

为使依赖链完整，重述前引 Jacobi 论证。写 $r$ 为目标素数，$Q=p^{d_r},\ \ell=\ell_r,\ h=(\ell-1)/r$。因 $p^h\bmod\ell$ 阶恰为 $r$，每个 $x\in\mathbb F_\ell^*$ 有唯一标记 $i(x)\bmod r$，满足 $x^h=p^{hi(x)}\bmod\ell$。这给出乘法群到加法群的满同态。取
$$
 \chi(x)=\zeta_r^{-d_r^{-1}i(x)},\qquad
 J_a=\sum_{x\ne0,1}\chi(x)^a\chi(1-x),\qquad
 c=\ell\prod_{a=1}^{r-2}J_a .
$$
逆元模 $r$，空积为 1。$\chi(-1)=1$ 因 $h$ 为偶数。为论证取抽象的本原 $\ell$ 次根 $\beta$，令 $G_a=\sum_{x\ne0}\chi(x)^a\beta^x$。按两个加数的和归类，$G_aG_1=J_a G_{a+1}$ 对 $1\le a\le r-2$ 成立，零和项因非平凡特征而消失。$G_{r-1}G_1$ 的零和系数为 $\ell-1$，各非零和的系数为 $-1$，因为 $x/(1-x)$ 遍历除 $-1$ 外的非零类。因此 $G_{r-1}G_1=\ell\ne0$，$G_1^r=c$。又 $G_1^Q=\chi(Q)^{-1}G_1=\zeta_r G_1$，所以
$$
 c^{(Q-1)/r}=\zeta_r,\qquad
 \omega_r=c^{(Q-1)/r^{s_r}},\qquad \omega_r^{r^{s_r-1}}=\zeta_r .
$$
包括 $r=2$ 时的 $c=\ell$。计算中只要模 $\ell$ 的标记和实际 $K_r$ 内的有限求和乘积，不必构造 $\beta$。标记保留 $x$ 与 $1-x$ 的配对和重数。可换用既有二进制链或共用标记法，给定同一因子域、辅助素数与归一化时输出相同。

## 3. 成本与核验

令 $E$ 为 2 与所有给入的 $\ell_r$ 的最大值，$V=L+\lceil\log_2((n+2)(E+2))\rceil$。[圆分分解的位费用](cyclotomic.md)求和后至多 $O(n^5V^6)$。每个例外项的标记用 $O(\ell_r)$ 次小模幂，逐个 $a$ 的联合标记计数至多 $O(r\ell_r)$ 次小整数更新。把指数分桶后各 $J_a$ 只需 $r$ 个系数，域乘法、指数构造和幂的费用可并入前一个宽松界。试除、输入约化、计数、索引与幂表使用朴素整数运算，加上所有表项后，$O(n^5V^6+n^2 E V^4)$ 位费用已足够。程序另做小域断言和复核。此处的 $E$ 是数值，不能换成 $\log E$。没有就搜索、总分解或实际运行作速度承诺。

在本目录使用 Python 3 标准库，以正常断言模式运行

```sh
python3 -B verify.py | diff -u verification.json -
python3 -B verify_driver.py | diff -u driver.json -
python3 -B verify_twists.py | diff -u twists.json -
```

[表程序](fields.py)和[独立输出检验](verify.py)保留固定候选池及所有测试范围。[第一组结果](verification.json)含 308 个表项、50 个例外项、834 个圆分输入和 2597 个不可约因子。88 个商群非循环，746 个坐标中 403 个降到真导子。对 109 个实际用到的 $(p,r,R)$ 根域组合另验不可约性与主部阶。拒绝 7 个不合格辅助输入及 2 个缺项输入。$p=107,\ \ell=541$ 的两项与 R49 的 $(40,90)$ 及 $(17,85,14,9)$ 完全一致。这次从 $\Phi_3,\Phi_5$ 开始，不预给它们的不可约因子。其余两组核验的边界与计数见[递归文](driver.md)和[平移文](twists.md)。

一个可单独推进的剩余问题是，对奇数次完全分裂输入，在二主部有向关系各标号的出度都恒定、最小非空出度仍大、所有可用 $T_d$ 又超出多项式预算时，能否给出统一多项式成本的非几何分裂步骤。这里的剩余范围只描述本目录算法的保证，不把不适用条件当作不可能性结论。
