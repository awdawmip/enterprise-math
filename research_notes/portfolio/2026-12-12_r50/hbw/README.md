# HBW · 保留端口质量的参考系修复

对任意固定有限包，[稳定增长与延伸判据](stability/README.md)给出可计算门槛。超过门槛后，每升一层的倍率由共同中心化子给出。同一组整系数不变量也决定还需向前检验多少层，才能判定某份修复能否无限延伸。

[第 22 轮闭式的复算](stability/prior.md)给出一个具体例子。在原 WL 三进制大纤维上，深度 2 的 **387,420,489 个六轴修复只有 6,561 个能再升一层**。这些点都能无限延伸。深度 3 的全部子点共有 847,288,609,443 个，用一个仿射同余模表示。原 WM 的三进制停止包有不同的作用、保护深度和答案。

本组是母题 `PO-HBW-WEIGHTED-REPAIR-20260927` 的知情前台作者研究，沿 `EM-DVR-3EFD0A` 保存。原 WL、WM 输入、单层森林和类双射算法及其定理候选归于 `EM-DIRECT-AD0416`。以下三个子问题按整合合同的逻辑次序研究。没有领取旧任务、改变正式依赖、独立审查或准入。[溯源表](stability/prior.md)逐项区分既有合同、单层轨道原理、实例闭式与本轮推导。

| 原任务 | 这里得到的结果 |
|---|---|
| [WL 与 WM 的整合](https://github.com/awdawmip/enterprise-math/blob/143a0fe1d12f75ccef8c3a4fd25a94ae5af69c57/research_tasks/RS-HBW-WL-WM-RECONCILE-20260927.md) | [同域同解证明及适配合同](contract.md)。13 个共同输入完整比较，两种预算不可互换 |
| [稳定子的像与核](https://github.com/awdawmip/enterprise-math/blob/143a0fe1d12f75ccef8c3a4fd25a94ae5af69c57/research_tasks/RS-HBW-WEIGHTED-STABILIZER-IMAGE-KERNEL-20260927.md) | [每个几何轨道只查一行一列](image.md)。9 类例由 17 个几何对恢复两个置换生成元与 17 维核 |
| [跨层完整族](https://github.com/awdawmip/enterprise-math/blob/143a0fe1d12f75ccef8c3a4fd25a94ae5af69c57/research_tasks/RS-HBW-WEIGHTED-MULTILAYER-FAMILY-20260927.md) | [任意有限深度的分片方程、更新与复杂度证明](tower.md)，另有[精确全深度实例、可延伸条件与非仿射反例](families.md) |

科学输入保留原生有符号六轴、独立时间、全部端口、原权与重数、作用和平移。`ControlPacket` 只在固定素数下比较各安全格的线性作用类质量。精度位数与时间拍分离。参考系是格分析工具，修复计数不充当分支概率。没有对原子词、位置、首达差异或物理效应作推断。另一个首达精度任务不在这里的研究范围内。

## 来源与复算

- [WL 原文和保全快照](https://github.com/awdawmip/enterprise-math/tree/9fcdbe1ad147a125464ae35fcf1dff493cec505d/research_notes/heartbeat_weighted_lift_20260927_AD0416) 保存源模块 `4208174df9518b03608d2ea79e766430ba942ef1`。`PUBLICATION.json` 所列完整原包提交为 `9d04076c502f03254659ba51d3d6a839b475c444`，包 SHA-256 为 `882167fc6b3fbdf58d9804032805bcf09f65652257b72534594c106b51918f55`。本次使用公开保全字节，未重新下载该完整包或复验其 196 份文件。
- [WM 原模块](https://github.com/awdawmip/enterprise-math/blob/6dd526fbf08aa97baea181548c0d8240f7c12b82/src/enterprise_math/heartbeat_weighted_germ_lift.py) 的 blob 为 `9cb12b10890a14d179ea3aa036fcde1b08728134`。两个同名模块在 [carrier.py](carrier.py) 分别装入，WL 单独使用别名，二者共享同一实际 BRC 类型。没有改动历史源、测试或报告。
- [sources.py](sources.py) 与 [sources.json](sources.json) 校对 29 份公开材料，包括两版测试字节、原文与定理账、科学模块相对导入依赖、任务书、WL 记录的九份 BRC SHA-256 和 WM 记录的六份 blob。`brc_feedback` 的精确行列式用于跨层筛选。代码从原 `GermLiftProblem`、原有限域系统及 `row_certificate` 扩展。新测试与历史套件分开计。

从本目录在带上述历史的仓库内执行，使用 Python 3.11 或更高版本。`--git` 需本地含指定提交。仅有源码树时可省略该参数，仍按清单校验文件。

```bash
set -eo pipefail
python3 -B sources.py --git
python3 -B compare.py | cmp comparison.json -
python3 -B check_image.py | cmp image_checks.json -
python3 -B check_tower.py | cmp tower_checks.json -
python3 -B stability/check_growth.py | cmp stability/results.json -
```

| 当前复算记录 | SHA-256 |
|---|---|
| [两版合同](comparison.json) | `8bc33d1dbc9d84e600e573f5fed82b8ec2fb135bc6cf2b0583248d8a61d3cc3e` |
| [像核与障碍](image_checks.json) | `02fea0649690427b4e3a1b5d91ee342b05a0de2cea7b5dae9c00741288ca9876` |
| [跨层族](tower_checks.json) | `87885befb68d511baccdd56e3fa8095c9c7f631832b4b9ec72aa587ff2b3b575` |
| [稳定增长和可延伸层数](stability/results.json) | `3a953d7e75b3981bec9cbfe48ab1f61811fff43213b88dbb1346b24b7f189c78` |

一般包已有有效门槛，常数可能很大。后继可在没有有理运输见证时，利用局部结构提早认证稳定层。
