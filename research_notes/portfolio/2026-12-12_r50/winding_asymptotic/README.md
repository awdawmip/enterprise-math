# 双项 Gregory–Machin 的全高度主值支配与总位数障碍

母题 9，`EM-OBJ-1160-GREGORY-MACHIN-DISCRETE-WINDING`。`EM-DVR-3EFD0A` 组织的 PORTABLE 知情作者推导和有限自查，未独立审查，未准入。研究外部有理转动证书层，未改变 P000 空间基底。

## 1. 哪个预算下已经能消去绕行

严格原子 $B+iA$ 满足 $0<A<B,\ (A,B)=1$。取恰好两个不同原子，系数是非零整数。端点要求带符号角和模 $2\pi$ 为 $\pi/4$，主值要求恰好为 $\pi/4$。记
$$
     H_0=\max B_i,\qquad \mathcal B=\sum\operatorname{bitlen}B_i,\qquad
     M_0=\max|c_i|,\qquad C=\sum_i1/\ln(B_i/A_i)=\mu/\ln10 .
$$

**对每个高度上限 $H$，即使同时限制 $M_0\le M$，两种可行集上的最低 $C$ 和全部最优无序原子对都相同。** [定理 1](records.md)将每个仅在端点可行的对换成主值对，严格降低 $C$，且最高分母和最大系数绝对值均不增。对大的余角用两条小公式直接替换。小余角的证明在同一条高斯方向线上进行，使用最佳逼近纪录和行列式为 1 的整格插值。

如果另计总位数 $\mathcal B$，上述替换保证 $\mathcal B'\le3\mathcal B/2$。限制在同一条方向线上时，[定理 3](obstruction.md)给出逼近这个比值的无穷族，说明不能指望同线替换总是维持原预算。具体地，在 $6+5i$ 生成的方向线上，82 位的唯一最优端点对用系数 $(78,-3)$ 走到 $9\pi/4$。同高要到 **103 位** 才能用主值严格降低它的成本。若允许换方向线，一组已知的 47 位主值对就能改善它。

**全字母表、同时最小化 $C$ 和 $\mathcal B$ 的联合前沿**仍有未决情形。[前稿](../winding/README.md)已证明 $H<2^{1024}$ 时两种前沿一致。本文在任意高度给出新限制。若一对仅在端点可行且进入联合前沿，则在归一化共根上高层 $m$ 必须刷新最小余角，低层要跳过上一纪录和它的差向量，见[式 (6)](records.md)。对足够大的实际高度，根本身还须是异常精确的有理逼近，见[式 (12)](budget.md)。未断言这样的例外真实存在于全字母表前沿。

## 2. 次阶成本和候选数

[预算估计](budget.md)分别处理分母位数、对数位数、最高分母三种预算。例取 $\mathcal B\le B$，令 $L=\ln(B\ln2)$。端点、主值以及额外限制全正系数的主值三种最低成本均满足
$$
 \frac1L+\frac{\ln L-O(1)}{L^2}
       \le C_{\min}\le
 \frac1L+\frac{2\ln L+\ln(\pi/4)+1+o(1)}{L^2}.
$$
[固定支撑前件](../../../portable_direct/20261118_fair_queue_6b0fba/eleventh/machin.md)已知首项。这里将双项的次阶误差量级确定为 $\ln L/L^2$，常数仍在 $[1,2]$ 内。下界另用 Baker–Wüstholz 的线性对数定理。新的主值见证用二进网格及整数八分圆标号生成，成本分析放在精确生成之后。

[定理 2](generator.md)改进[原来的四次候选界](../winding/compression.md)。给定 $H$，记 $n=\operatorname{bitlen}H$，$S=\operatorname{bitlen}n$。覆盖两种联合前沿及一切并列者，简单办法用 $O(n^3/S)$ 个候选。进一步用 (12) 和对 Stern–Brocot 长段的剪枝，渐近只需 $O(n^3/S^5)$ 个。其中仅在端点可行的例外至多需要 $O(n^2 S^2\log(2S))$ 个候选。生成和可行性标签在多项式位时间内完成。这里没有把候选数当成全部实成本比较的运行时间，也未断言这些渐近常数在 1024 位就优于前稿的扫描。大位长阈值用于保证渐近计数。

## 3. 依据

按[原始交接](../../../../research_handoffs/GREGORY_MACHIN_1160_DURABLE_HANDOFF_20260909.md)、[R1160A 任务](../../../../research_tasks/RS-R1160A-GREGORY-MACHIN-RATIONAL-ATOM-GENERATOR.md)、[R1160C 任务](../../../../research_tasks/RS-R1160C-GREGORY-MACHIN-RESOURCE-TRADEOFF.md)和[实名发布记录](../../../../research_task_records/RS-R1160A-GREGORY-MACHIN-RATIONAL-ATOM-GENERATOR/TP2-5921B8980D65DE72B6E5.json)固定对象。保留 `EM-FREE-B2817C` 的有理原子、[高斯赋值](../../../GREGORY_MACHIN_GAUSSIAN_VALUATION_LATTICE_20260903.md)、[方向生成和互补支配](../../../GREGORY_MACHIN_RATIONAL_DIRECTION_GENERATOR_H1M_PARETO_20260904.md)及[资源下界](../../../GREGORY_MACHIN_GENERALIZED_BIT_PARETO_BOUND_20260904.md)归属。

重用[跨幂方向筛](../../../portable_direct/2026-12-02_r2_r1160a_cross_power_linear_pareto_filter_01fb0470.md)、`EM-DIRECT-0C386E` 的[整数卷绕](../../../portable_direct/2026-12-02_r1_r1160a_exact_octant_pareto_a544ba41.md)、`EM-DVR-DEBB5E` 的[全高度事件](../../../driver/2026-12-03_r1160a_all_height_pareto_event_sweep_be465c1e.md)以及同轮 `7ff34cc87266d9b02052ea3336526b94f6dcf917` 的[候选路径](../winding/compression.md)和[有限证书](../winding/certificate.md)。常规连分数使用 Legendre 判据及 Stern–Brocot 路径与连分数同向段的对应，算术级数素数只用 Dirichlet 定理，可参照 Hardy 与 Wright, *An Introduction to the Theory of Numbers* 以及 Davenport, *Multiplicative Number Theory*。不主张经典反正切恒等式、连分数方法的首创性。本文不写入任何正式领取或验收状态。

## 4. 有限自查

在本目录用 Python 3.10 以上标准库运行

```sh
python3 -BI -S check.py | cmp - checked.json
```

[程序](check.py)复用前件 `../winding/frontier.py` 的定向对数界、二进标号和原子描述。另以每次乘法后按斜率折叠并约分的实现校核根幂。对数比较在分母 $2^{80}$ 网格上给出严格分离，方法见[前件](../winding/certificate.md)。[结果](checked.json)包括以下范围。

* $m\le32$ 时，全部最近整数和绝对误差次序的变化点都在分母 $\le64$ 的有理点中。分别在 1,260 个开区间取一个中介分数核验 (3)–(6) 的替换分支。再对 217 个本原异奇偶根、每根 64 层按真实分母检查替换，逐一接回原表的 59 个激活事件。
* 在 $6+5i$ 例上覆盖 52 个原子、676 个端点对、184 个主值对。对比所有主值候选时保留层号公因子，能发现 103 位的改善。
* 对 $h=1024,2048,4096,8192,16384$，取网格 $t=s^2$，逐一生成正系数主值对并复乘至正对角。较大高层原子按十六进制坐标摘要存档，可由两小参数重算。

有限程序未运行无界高度算法或校验无穷族。下一步可用 (6)、(12) 同时约束同一高层的两个逼近问题，优先研究行列式 3 且高层为素数的例外。
