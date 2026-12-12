# EC49 双侧残差保真中的局部净量与删弧错配

**知情作者证明及精确复算，待独立审查。** 母题 `MP-R4-BRC-M14-RESIDUAL-FIDELITY`。[分配地图](../../../../research_controls/mother_problem_allocation_map.json)及[对应说明](../../../control_audits/2026-12-01_equal_mother_f8fa80/mother_problem_mapping.md)将 EC49 的外部割网络问题计入 R4。本轮研究这个明确给出的数学问题。

固定两张非负整数容量有向图。两侧端点都可以选，未钉扎者自由。观察最小有向出割，保留 $0,\ldots,r$ 的真值，更高值统一读为 $k=r+1$。任一合法查询读数不同即为错配。

1. **[每个边界子集的最优净量截断](sharp.md)。** 移开 $h$ 个给定枢纽后，对强连通分量的边界 $W$ 和非平凡子集 $J$，验证存在足够的总流时，在边界净供给不等式中把内部割值截到
   $$
   1+(k-1)\min\{h+1,\ |J|,\ |W\setminus J|\}
   $$
   就够，并且逐项锐利。$k=3,h=1$ 的五点网络已迫使净供给达到五。把每项截至三，该证书只能验出两单位。结论针对流证书的存在性，固定某条路径历史时需另作检验。
2. **[确定性的双侧分类](profiles.md)。** 每块最多 $b$ 个边界点，收缩块后每对点间至多 $dL^c$ 条路径，$L$ 为输入位数，$c\ge1$ 是固定常数，保留真实端点间的不同连接。在这些条件下，错配按 $(r,h,b,d)$ 为 $\mathrm{W[1]}$ 完全。低值用首次命中计数证实，另一图的高值通过成对路径重合区间和位掩码证实。允许块内有任意多路径及回路。
3. **[删一条弧与团的计数双射](clique.md)。** 在一类显式给定分组的简单单位有向无环图中，只删一条隐藏弧，参考读数 $\le r$ 的所有查询仍然保真。完全钉扎或分工端口的全部错配与大小 $k$ 的团精确一一对应。两种判定问题、两种计数问题分别互相归约，参数始终相差一。两侧各 $r+1$ 的证人界同时锐利。此结果不依赖 ETH 的真值。

## 研究范围与出处

- [冻结的共享暴露代表包](https://github.com/awdawmip/enterprise-math/blob/78f572769b8d05fcc798340c1a564fb91e00557d/research_notes/portable_direct/EC49_SHARED_EXPOSURE_PACKET_REPRESENTATIVES.md)给出固定共享暴露预算下的确定性归约。此前另有[有限故障剖面](https://github.com/awdawmip/enterprise-math/blob/49b9a8ad0eab5b4633d37ca590734fdb729137fc/research_notes/portable_direct/EC49_TWO_SIDED_FAULT_REACHABILITY_PROFILES.md)与[一般随机化秩方法](https://github.com/awdawmip/enterprise-math/blob/5e75d2667b11f032ca1f83a82f55800fcca823e0/research_notes/portable_direct/EC49_TWO_SIDED_RANDOMIZED_RANK_BLOCK_W1.md)。本轮的多项式路径条件只检查分块后的图，允许共享暴露和故障剖面数都无界。一般双侧确定性分类仍未解决。
- [串联商](../../../driver/2026-12-02_ec49_serial_parallel_corridor_quotient.md)和[双边界凸费用商](../../../portable_direct/2026-12-03_r4_ec49_two_boundary_convex_cost_quotient_b9d59dc8.md)保留了特定费用观察。本轮扩展多边界的总流与割值接口，保留边界联合割表、真实接线、枢纽回接身份。只查总流时可交换路径去向。本轮未声称费用、指定配对或全部路径身份能由净量恢复。
- 沿用 [P000](../../../../p000_reality_foundation.json)、[心跳世界](../../../../definitions/HEARTBEAT_WORLD_NATIVE_X6_TIME.json)、[联合关系观察](../../../../definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json)及[残差保真](../../../../definitions/RESIDUAL_FAITHFUL_DISCRETE_RELATIONAL_SYSTEM.json)的范围。图顶点、整数容量、流量和掩码均为外部离散模型的有类型对象，未经原生空间或 BRC 执行桥接。没有把流量当作原生能量，也没有把同一标量读数当作相同支路历史。固定图内允许任意次合法端点重选。改弧或变更观察目标需重新证明，原始网络留存。按前述冻结来源保留历史种子 20261128、350 个模型、1002 个位置及轨迹、$25\le M14\le27$ 和下一物理步 2046，未复跑或改钉。未改正式任务、归属或控制面。

## 复算

在此目录运行 Python 3.10 或更新版本的标准库脚本，无需外部数据。

```sh
python3 verify.py | diff -u verification.json -
```

[程序](verify.py)与[结果](verification.json)记录固定种子 490050。该程序穷举小实例中的数学证书，未构造完整 Clique 实例。

| 核验 | 数量与范围 |
|---|---|
| 有序颜色赋值与团 | 至多五点全部 1099 张标号简单无向图，$k=2,3,4$，共 3297 例 |
| 槽位图 | 84526 组原值与公式比较。$kn\le6$ 的 15 例全扫两侧子集，其余择例 |
| 两侧查询 | 原图割枚举、低证书、全净量表高证书、逐项最优截断高证书，27630 个查询四路相等 |
| 首次命中 | 3099 张删点矩阵的 426584 项与直接传递闭包相等 |
| 段链 | 检验 30596 个多重集，逐位置结果与 665430 次掩码折叠构成的判定一致 |
| 尖锐性 | $h=0,1,2$、两侧各一至三点、$k=1,\ldots,4$ 共 108 例，最小需求等于公式 |

分块样本包含三点全部 64 张简单有向图（不含自环，允许有向圈），每图测试四种枢纽选择及三个阈值。另有四点固定拓扑序的全部 64 张有向无环图、60 张有重弧或大容量等情形的生成图和专门构造。二十层菱形有 $2^{20}$ 条路径，只选两条测试 41 段交替。位掩码程序在小型二元字母表测试中扫全部向量，其余仅保留左端点可能实际出现的向量，其他向量在左端本身即被排除。有限计算用于核对构造和边界，通用命题由证明给出。
