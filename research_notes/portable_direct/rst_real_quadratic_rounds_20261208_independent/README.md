# 真实有限 Gram 上的完整二次修正四轮检验（独立作者检查）

对应任务机任务：`RS-RST-EXACT-QUADRATIC-REPAIR-20261204` 的完整二次修正部分。不登记 Task/CLAIM/Result/Review。

## 结果

冻结 R17 设置 `X=16,R=3,W=2`：55 个真实向量、17 个节点、1357 个非零非对角 Gram 元。取 `(n0,n1)=(18,20)`，`G=-77/332928`，固定基点右逆 `L(r)=r/(2G)`。四轮中第 2–4 轮交叉项非零，且每轮“更新式残差”与“从完整对象重新代回的残差”精确相等；累计位移 `s` 逐轮记录。不声称收敛。

## 文件

- `REPORT.md`：对象、公式、四轮结果、边界。
- `verify.py`：标准库精确复算，8 项断言。
- `verification_output.json`：运行输出（含全部精确分数与源哈希）。
- `REPLAY_RESULT.json`：运行记录与文件哈希。
- `.gitignore`：排除 `.work/` 源副本。

## 复现

```bash
python -B verify.py
```

## 边界

有限四轮恒等式检验；不证明有效域、收敛或无限推进。同任务的余核/受限逆由 `rst_r17_cokernel_reproduction_20261208` 覆盖，本目录不重复。
