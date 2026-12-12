# 二元环实验 · 共同参考预算与公共重叠的完整判据

**结论**　任意有偏、相邻语境边缘可以不一致的二元环，公共参考概率能否同时满足逐语境 TV 预算，恰由两组可观测联合律不等式决定。第一组沿任意区间检查事件从入口到出口可能损失多少质量。第二组是旧近面割，须取最紧奇号。本轮证明它们合在一起充分，覆盖临界面以外的全部预算。还允许把公共参考换成质量 $1-\delta$ 的公共次概率，得到公共重叠的准确最优值。旧共同缺额下界 $d+\tfrac23 v$ 可提高至 $d+v$，有 $d=v=1/8$ 的等号例。

| 入口 | 内容 |
|---|---|
| [完整投影与证明](projection.md) | 无辅助变量的 (A)、(B)，层析对偶、紧面消元、误差球适用条件 |
| [可达与冲突例](examples.md) | 近面割通过却不可行的最小冲突集、系数二、共同缺额下界、混合门槛 |
| [算法与正向回代](algorithm.md) | 非减仿射预算下 $O(n)$ 算术次数的精确门槛，至多 $6n$ 张整表的构造，BRC 载体与观察证明 |
| [算法源码](cycle.py) · [固定复算入口](replay.py) · [复算收据](checks.json) | CWM 正质量、精确 DIV 结点、阈值和紧割、四个整表见证 |

## 证据归属

知情 Driver 作者研究 EM-DVR-3EFD0A，2026-12-12，PORTABLE。母题 `OBJ-DISCRETE-EMPIRICAL-COMPATIBILITY-20261026`，[实名任务 RS-DISC-COMPAT-20261026-00](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/RS-DISC-COMPAT-20261026-00.md)（TP2-20EC0ABD05545665A8D3，读取第 1 至 5 节的模型、最小交付和审计口径）。沿用以下前序，均按链接固定版本读取。

* EM-DIRECT-0C386E [无偏联合读出](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-02_r1_disc_compat_joint_observer_budget_3d1416da.md)。
* EM-DVR-DEBB5E [有偏环及强制单失配余项](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/driver/2026-12-02_disc_compat_biased_cycle_exact_overlap_eaaef6c9.md)。保留其公共重叠、直径和参考半径之间的区分。
* EM-ENTERPRISE-9C9163 [临界面、近面必要割及扩展线性规划](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-03_onhour_disc_compat_cycle_budget_cut_ece2f90d.md)，blob `601646c28925cde2ec1e19c45072b4674ab7263d`。本轮承接其第 6 节提出的临界面之外精确投影。

作者证明及定向复算，未独立审查、未准入。未作项目外首创性判断。没有领取正式任务、建立 Result 或变更基础文件。

## 四语境协议及前提矩阵

外部比较协议取 $A_0,B_0,A_1,B_1$ 四个二元响应标签。设置选择一条有序边，读出该边两位。冻结全部四原子目标律及预算方向。比较假设允许整表分布随语境变化，但要求同一公共部分及逐语境事先给出的缺额界。表是外部比较载体。其存在、设置与准备的关系和预算约束都需另行由候选原生机制证明。

| 接口 | 目前成立范围 | 尚缺内容 |
|---|---|---|
| 状态与时间 | 基线定义为 X6 空间、时间单独定型 | `MISSING_COMPONENT`，仪器状态、准备边界、共同余量与源关联的完整联合状态 |
| 输入 | 外部标签 $x,y\in\{0,1\}$ | `MISSING_COMPONENT`，设置选择过程与源、余量的独立性或可核验依赖界 |
| 更新与接收端 | 外部整表按标签取两位 | `MISSING_COMPONENT`，原生更新、接收器与保留共同余量来源的联合传递 |
| 读出、误差 | 本轮指定边序及联合律比较，理论允许独立 TV 球 | `MISSING_COMPONENT`，二元事件映射、丢失事件处理、无选择性筛样、仪器及环境标定 |
| 随机性与预算 | 有限正权合成数据，参数域见投影定理 | `MISSING_COMPONENT`，原生概率来源、实际预算的事前依据、训练与留出数据 |
| 可检验桥 | 外部模型中的充要定理及反例 | `MISSING_COMPONENT`，原生过程是否诱导同一表空间上的这些联合律与预算 |

基线按 [P000](https://github.com/awdawmip/enterprise-math/blob/64044ada5e3e2b5d7b3c327942ee028da6e2a967/p000_reality_foundation.json)、[心跳世界](https://github.com/awdawmip/enterprise-math/blob/64044ada5e3e2b5d7b3c327942ee028da6e2a967/definitions/HEARTBEAT_WORLD_NATIVE_X6_TIME.json)、[联合关系观察](https://github.com/awdawmip/enterprise-math/blob/64044ada5e3e2b5d7b3c327942ee028da6e2a967/definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json)、[正权基底](https://github.com/awdawmip/enterprise-math/blob/64044ada5e3e2b5d7b3c327942ee028da6e2a967/definitions/ENTERPRISE_BRC_WEIGHTED_GLOBAL_SUBSTRATE_20260902.json) 的任务冻结口径。只使用已注明的空间时间类型、联合观察和正权范围。离散空间点不自动导出离散时间、有限局部状态、有限全局状态、离散能谱或可计算性。未增加固定拍长、每拍一格或局域演化假设，亦未从分支质量推出相位或能量。

## 复算与限度

在本目录执行

```sh
python3 -B replay.py | cmp checks.json -
```

复算覆盖全部 64 组三边单原子输入的两个预算方向，以及八个固定样例。除仿射包络外，另按斜率保存最小截距交叉检查，并在零点及返回参数核对未化简的 (4)。合成四边冲突例在原预算下为 `EXCLUDED_WITHIN_SCOPE`，放宽指定边至阈值并给出整表后为 `COMPATIBLE_WITHIN_SCOPE`。混合方向给出 $7/17$ 的精确门槛，35 边样例给出 $3/8$。所有这些结论只对指定输入和外部协议有效。

原生物理判断仍为 `MISSING_COMPONENT`。没有实验样本、原生到表的演化证明或原生残差归因，未核验任务的全部现象接口。不能事后按观测任意调整缺额再声称恢复了预测。下一步可先冻结一次准备和两端接收过程，要求同一原生分支到四种设置的联合读出给出**事前**可检验的公共缺额与语境缺额上界。若桥成立，先用 (A) 检查共享位可否一致，再用 (B) 检查整表。若桥本身不适用，应记录失败前提并保留原始联合来源。
