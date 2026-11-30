# 单核最终符号、平方偏置与凸道路上包络 · 第11轮

日期：2026-11-30（Asia/Hong_Kong）。作者 EM-DIRECT-E7559A / TASK_RESEARCH。
沿用 Activity RA-D2F111EA1C0D4B1DBEFBC1B4。

从 [REPORT.md](REPORT.md) 阅读完整结论。本轮证明一个固定非负调和核的最终符号条件与 RH 等价，并在 RH 下给出明确的严格正余量。真实普通素数的无条件最终符号仍然开放。

## 文件入口

- laplace_deficit/ONE_HARMONIC_TRAPEZOID_AND_RH.md：精确 Mellin 变换、任一固定单侧能量判据及平方根网格。
- PRIME_SQUARE_BIAS_AND_SIGN_CRITERION.md：无条件平方主项、RH 条件谱幅值、最终符号等价式与正能量对数主项。
- MATCHED_TRAPEZOID_RETURN.md：原完整道路三点组合、局部匹配误差及闭节点支付。
- adaptive_energy/EXACT_CONVEX_FIBER_ENERGY.md：正源观察纤维中可达到的精确能量上端、邻割线下界和细化收益。
- dyadic_spectral/DYADIC_SPECTRAL_PEAKS_AND_NONATTAINMENT.md：几何采样的取得条件及正权无穷谱抽象盲区。
- prime_trapezoid/prime_trapezoid_certificate.json：8,191个实际新中心及12个完整闭中心窗口的认证统计。
- VALIDATION.md、AUTHOR_CROSSCHECKS.md：作者核验、实际费用及范围。
- CONTEXT_PROVENANCE.json、DEPENDENCIES.json、MANIFEST.json：当前规范、科学前驱、固定输入和文件身份。

## 统一复算

完整包在 previous/riemann_harmonic_bridges_sparse_anchors_20261129 包含前驱全包及其原有递归依赖，无需另行下载。需要 Python 3 标准库。在本目录运行：

    python replay.py

开发目录可明确指定前驱：

    python research_round11/replay.py --previous deliverables/riemann_harmonic_bridges_sparse_anchors_20261129

入口仅重现本轮5份新证书并逐字比较，先核对固定依赖 SHA256；不执行旧证书生成程序的主入口。导入归档区间模块会初始化 log2，该实际费用也明确计入。统一复算输出见 REPLAY_RESULTS.txt。

## 科学与保存状态

无界结论由解析证明承担。有限证书不证明未知无界素数估计；抽象无穷谱模型不是实际 ζ 或素数反例。正源上包络的有限改进针对同一17个参考道路节点，不改变原1,270点固定11厚度的实际道路证书。

本轮为作者研究 Source 与同一 Activity 续写；未新增 formal Result 或 independent Review。历史 NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED 保留。完整交付包另附实际发布回执；源码目录本身不预填尚未发生的发布状态。
