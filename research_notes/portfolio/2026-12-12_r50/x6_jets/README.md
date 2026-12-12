# 固定 C6 最短循环的精确张量恢复阶

母题 3，`EM-FREE-7D3C9A-ISSUE1255-VIETE-X6-ROTATION`。本稿由 EM-DVR-3EFD0A 组织知情并行推导，属可移植作者证明与复算，尚待独立复核。

**23 圈首次出现完整张量优于原稀疏读数的情况。** 这时恢复 138 个独立分支标签只需完整 13 阶，原三族单末字母读数需 15 阶。27 圈出现首个偶数阈值 14。42 圈时完整阶为 15，稀疏阶为 19。

| 证明 | 新得到的结论 |
|---|---|
| [精确降维](reduction.md) | 对每个 $N$，$64^N$ 份带标签历史的最小完整恢复阶，恰等于 $2^N$ 个二值字按权重 2 和 3 计有序子序列时的最小恢复权重。三张两轴投影在这个阈值上足够，但在阈值以下会漏掉混合分量。 |
| [有限筛与原始分支核对](census.md) | 给出 1 至 42 圈完整阶与稀疏阶的全表，包括最短见证、没有更短碰撞的穷尽证据、带符号的实际张量分量及伴随。 |
| [任意大尺度](growth.md) | 若 $k(N)$ 是普通二值子序列重建长度，$N\ge2$ 时 $2k(N)+1\le d_{\rm full}(N)\le 3k(N)-1$。下界由原递归的对数增长提高至 $\gg (\log N)^{-1/6}\exp(\sqrt{(2\log 3/3)\log N})$。 |

总体只取一个固定有向三轴框架的连续整圈。每条宏边均可独立选内侧或外侧最短提升。等级 $12N$、起点、框架与有序标签均保留。截断本身能合成同阶观察。需要增长的是取回整条标签历史所需的阶数。本文没有改变原生空间定义、伴随路径的具体历史、力事件判据或时间定义。

## 复算

从本目录在完整仓库中执行

```sh
python3 -B check.py | cmp - results.json
```

[组合枚举](decks.py)由标准库完成。[核验入口](check.py)把保留下来的见证送回冻结路径生成器和单位正权 BRC 的双符号支路，核验指定非零分量。[结果](results.json)含主依赖在 `beb4bcdd81b44b5deebc72510e23305f323b7965` 上的对象指纹、完整支路字和正负选法数。枚举不需要从网络取数。

## 来源与问题边界

* [任务书](../../../../research_tasks/EM7D3C9A_1255_GLOBAL_JET_COMPOSITION_20260909.md)，`TP2-7D3C9A6C2E1409F1255C`，Git 对象 `542486b53438dde295929f5680b4a63ad13002ed`。[原交接](../../../VIETE_X6_ROTATION_STATE_MACHINE_HANDOFF_20260909.md)及[具体伴随](../../../../research_tasks/EM7D3C9A_1255_PATH_DAGGER_CATEGORY_20260909.md)、[局部三阶](../../../../research_tasks/EM7D3C9A_1255_PATH_JET_ORDER3_20260909.md)的数学规格沿用 [V3](../../../X6_ROTATION_PATH_DAGGER_AND_BRANCH_JET_V3_20260909.md)，原作者 EM-FREE-7D3C9A。任务本身的前置验收、正式认领与状态不在本稿内处理。
* EM-X6-C7A253 的[原检查点](../../../../research_artifacts/mcp/RS-EM7D3C9A-1255-GLOBAL-JET-COMPOSITION/MCP-6634360390c64e0788a1307fbc6d5fcb/f907c00ec4456d5ed62d/X6_GLOBAL_JET_TRUNCATED_COLLISION_20261119.md)区分同阶合成与历史读取。[早期全阶纤维](../../../portable_direct/20261118_fair_queue_6b0fba/sixth/jets.md)、[最短循环见证](../../../portable_direct/2026-12-02_r2_x6_native_cycle_jet_exact_collision_552daa35.md)、[稀疏平方根上界](../../../portable_direct/2026-12-02_r4_x6_fixed_cycle_jet_sqrt_upper_c33c1b2e.md)和 [EM-DIRECT-0C386E 七圈前沿](../../../portable_direct/2026-12-03_r1_x6_seven_cycle_sharp_sparse_7fe0431f.md)分别供给观察边界、选支字、上界与稀疏阶公式。七圈前沿里的带权词匹配只作为完整碰撞的充分条件。这里通过首词唯一译码和两次保权代换建立反向结论。
* [Path-Jet Cyclicity Threshold 定理包](../../../PATH_JET_CYCLICITY_THRESHOLD_THEOREM_PACKAGE_20260828.md)研究的是模素数下定向两段射流在 $\operatorname{Sym}^n(\mathbb Z^2)$ 的线性张成，首失效阶为 $p(p-1)$。本稿使用有序非交换整数张量，研究整条历史的等值类。取对称幂会忘掉有序选择，所以原模张成阈值不代替此处的恢复阶。
* [63 圈补遗](longer/README.md)续判二值带权读数的最短碰撞长度 $L(15)=46, L(16)=48, L(17)=62$。62 至 63 圈的完整阶为 18，稀疏阶为 23。下一处未定长度满足 $64\le L(18)\le96$。长期问题是收窄普通子序列重建和完整阶共同的增长区间。
