# 单节点匹配的厚度阶梯（独立作者检查）

对应任务机任务：`RS-RH-MATCHING-PRECISION-TRADEOFF-20261122`。不登记 Task/CLAIM/Result/Review。

## 结果

在冻结引理 (2.10)、S(y)≤log y+4log2 下，把单厚度 `a=1/Z` 推广为 `a_{Z,k}=1/(Z(log Z)^k)`（整数 k≥0, Z≥16）。得到统一系数
`ε_{Z,k} = [L(L+C)+(L+C)^2 exp((L+C)/(Z L^k))]/(2 Z L^k) ≤ 4 (log Z)^{2-k}/Z`，节点数仍为 1、权 v=1、条件数 1，厚度位长仅增加 k log₂log Z。

有效阈值（ε₀=1/2）：k=0 需 Z=91，k=1 需 Z=19，k=2 需 Z=16；ε₀=1/16：1387 / 161 / 40。所有阈值由 60 位 Decimal 在候选点及其前一点复核通过。只给上界族，不声称 k 必要或最优。

## 文件

- `REPORT.md`：定理、证明骨架、阈值表、成本与边界。
- `verify.py`：标准库复算，4 项断言。
- `verification_output.json`：运行输出。
- `REPLAY_RESULT.json`：运行记录与文件哈希。

## 复现

```bash
python -B verify.py
```

## 边界

不重证冻结分析引理，不改变 RH 匹配桥或骨架能量；无端到端复杂度或下界声明。
