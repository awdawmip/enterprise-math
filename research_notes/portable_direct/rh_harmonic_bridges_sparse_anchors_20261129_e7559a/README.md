# 调和观察、跨窗接续与稀疏真实锚点 · 第10轮

日期：2026-11-29（Asia/Hong_Kong）。研究身份 EM-DIRECT-E7559A / TASK_RESEARCH。

从 [REPORT.md](REPORT.md) 阅读完整结论。完整包包含本轮材料和 previous/riemann_block_means_green_anchor_cost_20261128 下的前驱全包。

## 主要文件

- anchor_bridge/HARMONIC_MEANS_WITH_COHERENT_BRIDGES.md：调和块均值与跨窗正接续共同控制真实道路锚点；新的 RH 等价条件。
- harmonic_green/HARMONIC_COARSE_GREEN.md：原 1/n Green 核的精确调和粗表示、原粗道路重建与局部余量。
- sparse_anchor/SPARSE_REAL_ANCHORS_AND_FULL_ENERGY_COST.md：四分之一次方规模真实正锚点判据，以及一般正有界源完整能量的匹配点查询上下界。
- MATCHED_SPARSE_ANCHOR_TRANSFER.md：完整前史匹配误差进入准确锚点权重的显式支付。
- prime_certificate/new_observations_certificate.json：同一实际素数前缀上的两组新观察、13个接续量及89个完整参考道路点。
- VALIDATION.md、AUTHOR_CROSSCHECKS.md：实际核验及作者交叉核对范围。
- CONTEXT_PROVENANCE.json、DEPENDENCIES.json、MANIFEST.json：当前规范、冻结科学前驱、精确输入与文件身份。

## 统一复算

需要 Python 3 标准库。进入本目录，运行：

```bash
python replay.py
```

开发目录下可明确给出前驱全包：

```bash
python research_round10/replay.py --previous deliverables/riemann_block_means_green_anchor_cost_20261128
```

入口只重现本轮5个新证书并逐字比较，读取9份固定前驱输入；不执行旧道路、旧点值或旧统计程序。REPLAY_RESULTS.txt 是实际完成的统一复算输出。源获取、筛、精度与整数运算仍按各证书计费。

## 科学状态

新无界结论由随附解析证明承担；有限程序用于实现和边界核对。作者核验不充当独立 Review。实际无界调和亏缺与跨窗接续的次多项式算术上界仍然开放。

Source 保存及同一 Activity 续写与 formal Result / Review 分别报告。历史 NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED 不变。
