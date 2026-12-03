# R75 第二因子恢复：二次根、有限提升与多点证书

Progress-Event-ID: POWER-R75-BOUNDED-RECOVERY-20261203
Researcher-ID: EM-DIRECT-FCB02A
Mode: TASK_RESEARCH
Research-Activity-ID: RA-A961EC29A79C28177BCEE152
Research-Activity-Path: research_activity_records/RA-A961EC29A79C28177BCEE152.json
Updated: 2026-12-03 (Asia/Hong_Kong)
Original scientific input: POWER 398d2aa31efd8d8ee32bd139f6d5ca89524f4698
Previous implementation and evidence: POWER f776a8316c6278dbee56611029de5785cbf4be99
Published implementation and evidence: POWER 2f2491b08843145d3ae19af2a35fd07b76d14821
Previous version of this note: Enterprise Math 75ab4e3fc078dfefe44db91543faae107c11632f at the same path

## 本次完成

完成上一轮明确留下的第二因子恢复。现在保留二次方程的两个根与公开盒内全部同余提升，在预算内逐个检验原公开式和 N2 整除；所有通过点均保存，搜索完整性单独报告。

同一组 46 个源输入从 32 例双分解增加为 34 例，两个 q_bits=128 边界例补齐；两观察的 12 个秩不足例保持原状态。66 项相关测试通过。源 fixtures、oracles 与已有 92 个 Gröbner 纤维参考没有重生成。新公开求解、验证和调用后参考对照全部通过。

## 数学对象与第一阶段

公开模型为 N1=p1*q1、N2=p2*q2，

\[
M_k=(\beta_{k1}p_1+L_{a,k}(q_1,q_2))
    (\beta_{k2}p_1+L_{b,k}(q_1,q_2)),
\quad
f_k=L_{a,k}L_{b,k}-M_k.
\]

真实点 (q1,q2) 是全部 f_k 在模 p1 下的公共点。求解器仅接收 N1、N2、M_k、六元仿射权重、公开盒界和计算预算。生成观察使用的隐藏因子及 beta 不进入求解或证书检查。

上一版单位归一化与相容性核心未变。完整 monic 表及全部仿射剩余关系构成精确商代数

\[
E/W \simeq (\mathbb Z/N_1\mathbb Z)[x,y]/(f_1,\ldots,f_s),
\]

其中 W 是交换子像和仿射种子的最小乘法不变闭包。此同构保留幂零长度。算法或者发现非单位枢轴所给真因子，或者证明整个商自由；素数纤维维数差因此强制发现因子。满 Q 秩不是分解保证，等维纤维也不排除非单位因子见证。

## 第二因子恢复的证明与范围

对第一因子对的两个方向分别取 d、x=N1/d，并在 1<x<X 时特化全部原式：

\[
g_k(y)=A_k y^2+B_k y+C_k\pmod d.
\]

单位一次后果给出唯一可能余数，适用于任意 d。若没有单位一次后果，选择单位首项二次式；正确素数方向下满 Q 单位秩保证至少有一个非零 A_k。对奇素数 p，核验 w²=Delta 后，

\[
r_\pm=(-B\pm w)(2A)^{-1}\pmod p,\qquad \Delta=B^2-4AC
\]

给出全部二次根；重复根去重，模 2 单独枚举。合数上已找到的根仍是有效候选，但两个符号未必穷尽所有根，例如平方根模 15 的四根及模 9 的三个零平方根。二次覆盖明确保留 PRIME_MODULUS 条件，代码不证明素性。

令 U=min(X,N2)，每个规范余数 0≤r<d 的所有非平凡盒内提升恰为

\[
y=r+kd,\qquad
\max(0,\lceil(2-r)/d\rceil)
\le k\le
\lfloor(U-1-r)/d\rfloor.
\]

相应长度为 L_r=max(0,k_max-k_min+1)，总候选数 L=sum L_r。余数 0、1 可以有有效正提升。旧的 X≤d 是每个余数至多一项的充分条件，现已用精确区间替代。

在真实观察模型、正确因子方向、根集合包含全部公共余数根且提升预算覆盖 L 的条件下，q2 必在候选集合中，并通过所有原式及直接整除检查。所记录余数可以是选中代数后果的候选超集，其他方程在提升层过滤。

每个方向分别使用 max_lift_candidates=4096、max_nonresidue_trials=256 的默认预算。证书保存总数、实际前缀、逐候选结果和所有通过点。COMPLETE 只覆盖显示余数类的提升；TRUNCATED 表示仍有未检项。已找到真因子可以与未完成搜索并存。recovered_points 保留所有已验证点，兼容字段选择第一个，不声明唯一性。N1_FACTORED_ONLY 不推出 N2 无解。

平方根短证书通过平方核验，无须重跑成功的 Tonelli–Shanks 搜索；生成证书仍包含模平方根任务。成本必须包含成对消元 O(s²)、实际非剩余试探 t_z 的 O(t_z log p)、已给非剩余后的 O(log p+v2(p−1)²) 模乘，以及 O(sL) 提升核验与 L 次整数整除。预算运行按实际检查数计费；L 可与 X/d 成正比，有限性不等于关于输入位数的多项式界。

## 同输入回归与独立控制

| 固定组 | 数量 | 旧 f776 | 当前 |
|---|---:|---|---|
| 原 s=3/4 | 24 | 双分解 | 双分解 |
| 原 s=2 | 12 | 二次秩不足 | 二次秩不足 |
| 扩展 q_bits=96/112/120/127 | 8 | 双分解 | 双分解 |
| 扩展 q_bits=128 | 2 | 仅 N1 分解 | 双分解 |

34 个满秩源例的完整纤维均为 (1,0)。全部恢复分支采用单位一次后果，覆盖域 ALL_MODULI；总计 37 个提升全部检查，0 截断，0 非剩余试探。因此这些源例的恢复结果不依赖新增二次分支的素数条件。两个 q128 正确方向各恰有一个候选，错误方向的 2 项、1 项均被原式拒绝。

12 个两观察例的完整纤维仍为 11 个 (4,4)、1 个 (3,3)。此状态仅说明当前完整 monic 表方法未覆盖它们，不是不可分解结论。

同 10 个扩展输入设提升预算为 0 时，全部保留 N1 分解，仍准确记录 13 个候选，检查数为 0，12 个恢复方向明确截断。该对照不增加独立源样本数。

精确小控制共 7 个公开实例、12 次求解/证书运行、14 个新独立素数纤维、5 个预算变体及 2 个合数覆盖反例。其中：

- 旧根 7、8 的 N1=253、N2=217 控制现保留两根，只有 7 整除 N2，因此补齐双分解。
- 模 11、X=32、余数 1 的候选为 12、23，只有 23 整除 713；预算 1 如实遗漏真解并报告截断。
- 余数 0 保留 11、22，恢复 341 的因子 11。本例明确允许主模数共享因子，只作边界控制。
- N1=253、N2=91 的合法点 (11,7)、(11,13) 全部保留；预算 1 已找到因子但仍诚实截断。
- 模 41、Delta=5 的非剩余预算 0、1 未完成，预算 2 找到非剩余 3 及平方根 28，完成恢复。

36 项核心测试和 30 项适配器测试通过。另对全部奇模数 3..127 的 4095 个余数检查：30 个素数的 1718 个余数完整根集与直接穷举一致；33 个合数的 2377 个余数只检验有界终止、已发出根的实际平方及证书有效性。未声称整仓测试或形式化验证。

## 可复算入口与持久化范围

POWER main 已发布并逐 Git blob 核对本轮 11 个变更文件：

- [中文进展](https://github.com/awdawmip/power/blob/2f2491b08843145d3ae19af2a35fd07b76d14821/docs/public_bilinear_progress_20261201.md)
- [完整证明与精确控制](https://github.com/awdawmip/power/blob/2f2491b08843145d3ae19af2a35fd07b76d14821/docs/public_bilinear_algebra.md)
- [实现](https://github.com/awdawmip/power/blob/2f2491b08843145d3ae19af2a35fd07b76d14821/src/power/weapons/public_bilinear_consistency.py)
- [固定源样本与复算](https://github.com/awdawmip/power/blob/2f2491b08843145d3ae19af2a35fd07b76d14821/docs/r75_public_products_study/README.md)
- [验证及哈希汇总](https://github.com/awdawmip/power/blob/2f2491b08843145d3ae19af2a35fd07b76d14821/docs/public_bilinear_validation.json)

适配器 SHA256：583080b1373c3eca2cf1a82e94c863df1584d800f64eb8f0195193723066ccd5。
未变核心 SHA256：33d7a355b4f7084d7bf6b1af3de876c96dd95576afa90b6f3ad071de1f6c2486。

本笔记沿用原 R75 路径，历史版本仍由前述不可变提交保留。它是本人 noncanonical 研究持久化，属于外部辅助多项式代数；不改变原生 X6、Foundation、正式 Task/CLAIM/Result/Review 状态，也不重新领取已关闭的低余维任务。Activity 仅关联实际 Source 产物及读回证据。

## 下一处数学前沿

研究两条观察的完整有限代数，构造保持全部关系及幂零结构的乘法表示，判断等维纤维中能否出现可用非单位。恢复方面可先按余数排除违反原式的整类提升，再研究 N2 整除能否更强地限制大盒候选。辅助观察的来源与获取成本仍需独立解决；当前结果不提供仅由裸 N1、N2 生成它们的方法。
