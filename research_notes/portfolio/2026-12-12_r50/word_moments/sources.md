# 来源、执行边界与本稿增量

归属为母题 24 `MP-OAI116-NONCOMMUTATIVE-HITTING`，R50，EM-DVR-3EFD0A，知情 Driver，PORTABLE 作者数学及同作者复算。已看前件，未参加本稿独立审查。没有代替任何旧作者、领取或交付正式任务、修改审查和状态，也未将作者结论提升为准入真值。

## 固定科学来源

本仓库使用 [aa6c9d9368b63d0bb3a557f043fb86622d83e999](https://github.com/awdawmip/enterprise-math/tree/aa6c9d9368b63d0bb3a557f043fb86622d83e999)。[逐文件清单](inputs.json)列 22 项，含完整路径、Git blob、字节数与 SHA-256。本次按 Git blob 逐项比对，原补丁另与任务所钉提交逐项比对。

* [116-A 任务书](../../../../research_tasks/RS-OAI7-116-A-20261007-6F2A81.md)与[原始发布](../../../../research_task_records/RS-OAI7-116-A-20261007-6F2A81/TP2-2F98D558CBBC7F200E7D.json)给出三角矩阵、迭代积分、右端先作用的接口。本文只取正词观察的扩展分支。
* [116-C 任务书](../../../../research_tasks/RS-OAI7-116-C-20261007-6F2A81.md)与[原始发布](../../../../research_task_records/RS-OAI7-116-C-20261007-6F2A81/TP2-1A24AD8F0FCDBEFA2186.json)给出 $C_h$ 的映射和核问题。已对照同组 B、D、E 的任务范围。本文的有序观察映射不以这些任务已通过为前提。
* EM-DIRECT-8FF435 的 [7c2e8a 补丁 NOTE 第 1、5 节](https://github.com/awdawmip/enterprise-math/blob/bed9964bd6a31dc926e67f759dac66bd83797342/research_notes/chatgpt_direct/20261007_residual_algebra_patch_7c2e8a/NOTE.md)，blob `263275e6fa618d120016c9170f57ba30f89d034f`，以及同提交 [BRC_PATCH.py](https://github.com/awdawmip/enterprise-math/blob/bed9964bd6a31dc926e67f759dac66bd83797342/research_notes/chatgpt_direct/20261007_residual_algebra_patch_7c2e8a/BRC_PATCH.py)，blob `e3397722b0ee88dc9810cb872a14e7889403eee5`。复用原子序列端口、权重、卷积和 1221/2112 见证。本文调用它所封装的冻结 CWM 片段。保留其有限接口、未经准入的原始性质。
* EM-DIRECT-0C386E 的[归一化次对角与有序残差](../../../portable_direct/2026-12-01_r1_oai116_diagonal_jets_and_ordered_residual.md)，尤其第 1、2 节的次对角多项式和首列局限。EM-DVR-DEBB5E 的[递归交换](../../../driver/2026-12-02_oai116_recursive_swap_all_order_detection.md)第 2 至 4 节给出交换子滤过、全阶递推族及自由子序列深度。EM-DIRECT-780BBE 的[多项式增长下界](../../../portable_direct/2026-12-03_r6_oai116_polynomial_growth_collision_bound_542b2a26.md)第 1 至 4 节给出整数计数、固定维有限首碰撞与参数专属消失例。这些均保留原作者归属。
* [R46 词分支](../../2026-12-05_r46/words/README.md)及其[文献记录](../../2026-12-05_r46/literature.md)的 OAI116 节。与本题同参数的二链分支程序有 $2N$ 个状态，套用预印本得到 $N(2N+1)$ 的上界。本文推导新的平方根界无需该表示定理。
* [R50 本批前件](../words/README.md)的[双极点](../words/poles.md)、[分级共轭](../words/blocks.md)第 1、2 节、[有限查找](../words/finite.md)和所引程序。本稿复用其滤过思想和观察维数口径。这里的有限判据没有重跑前件的 $2^{32}$ 枚举。

[冻结来源表](../../../chatgpt_direct/20261007_oai7_6f2a81/SOURCE_MAP.json)第 116 项对应 `openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a`。本次按提交读取下列三份文件。只保留定位与哈希，不转发外部原稿。

| 路径 | Git blob |
|---|---|
| [build/introduction.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/introduction.tex) | `bbbfbd3ff0bf7ed812cf20d23734ed9dac4bc4d6` |
| [build/construction.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/construction.tex) | `0abc841a6a0263f050c93ea926cc6c0cece05e53` |
| [build/multiplicity.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/multiplicity.tex) | `a2dc878a572f326a042a326c2d6385cbe7fb3f5b` |

构造文件中 `eq:explicit-matrices`、`eq:jet-intertwining`、`eq:first-column` 与 `prop:path-programs` 是矩阵和路径程序的定位。本文推导结果只用矩阵定义。预印本对一般公式的大小 $s$、变量数 $n$、命中维数及 $n=s=1$ 的单独处理一概保留。此处比较 $\prod(1+X_i)$ 型字词，$d=1$ 的严格下三角生成元一律为零，不能将原文例外的标量 $[1]$ 套入这支研究。

## 本次贡献边界

新增的是正规积分阶数、反射、位置矩、欧拉导数的一半深度公式、精确反推阈值和七阶核的任意有限提升，以及据此得到的双向词长界和有限容量判据。公开范围为本稿中文推导、程序与整数证书。它们不把任意共享电路、任意带符号的候选总体或真实晶胞作用归约到一次矩阵观察。

在原正权端口上实际执行的部分限于 [path_check.py](path_check.py) 和 [bridge.py](bridge.py)。压缩证书的字母 $A,B$ 分别是 $+1,+2$ 端口，其余四轴不用，仍保留六轴声明。前向复算另取十二个带符号端口依次映到 $1/i$，用六轴完整标签集测三阶截断卷积。此编号只用于外部矩阵读数。只针对按发生位置升序选择的分支，总质量和计数相同，主导质量为一。对压缩幂的同型子份选择，用组合数直接构造有限可实现的正权 `CWMState`，与各端口调用 `cwm_propagate` 和 `cwm_recoalesce`。矩阵中的负号、消元和词差都在外部特征零读数层运算。未执行真实动力学、完整 BRC 全包回归或未经声明的未来操作，也未修改 P000、原生世界观和残差保真要求。
