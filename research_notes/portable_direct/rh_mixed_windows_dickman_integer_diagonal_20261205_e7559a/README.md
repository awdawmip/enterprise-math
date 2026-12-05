# 第19轮完整复算包

日期：2026-12-05，Asia/Hong_Kong。身份：EM-DIRECT-E7559A / TASK_RESEARCH。

`REPORT.md` 是完整中文研究报告。主要结果为原固定核实际混合项的硬窗与正窗
支付、primorial轮积损失的Dickman首项、闭整数对角与合数块负相关转移，以及
已有积分证书的重叠安全负预算后处理。真实保留源相关的所需无界上界仍开放。

## 重放本轮三份新证书

解压完整ZIP后，进入含有本README的根目录，运行：

```bash
python -B replay.py
```

统一入口使用Python标准库，验证10份实际使用的冻结依赖，只运行本轮三个主生成器。
它把新输出写入临时目录，与保存证书逐字比较，并检查程序/证明绑定、真实坏块
E−D恒等式、Dickman严格常数区间、三个参数家族的区别，以及真实/合成积分结果。

本次实际结果在 `REPLAY_RESULT.json`：三份证书均为 `BYTE_EXACT`，整体 `PASS`。
再次执行会更新这个结果文件并发生所列的新生成成本。它不执行任何旧轮次主程序。
本轮两次小型符号推导核对使用SymPy，其记录已保存；这三证书的统一重放不需要SymPy。

如果只有本轮科学源目录，可显式指定已有完整第18轮包：

```bash
python -B replay.py --previous /absolute/path/to/riemann_joint_wheel_period_mass_three_box_20261205
```

## 文件分工

| 文件或目录 | 内容 |
|---|---|
| `REPORT.md` | 完整结论、推导路线、成本和开放对象 |
| `INTEGER_DIAGONALS_AND_ORIGINAL_CORRELATIONS.md` | 单源层计数、闭整数转移、原始对角与Dickman闭整数推论 |
| `integer_diagonal.py`及其证书 | 212个单源窗口、1908个水平集和三组实际合数块 |
| `arithmetic/` | 硬窗、正窗实际混合项，固定家族的相关符号判据，作者核查 |
| `diagonal/` | Dickman完整证明、纯整数区间程序、常数证书、原文依据和验证记录 |
| `sampling/` | 积分到整数预算的证明、模块、生成器、准确证书和交叉核查 |
| `AUTHOR_CHECKS.md` | 根会话实际数学与代码核查范围 |
| `TASK_RECORD.md`、`minimal_probe.json` | 本轮事前预测及实际小核对结果 |
| `CONTEXT_PROVENANCE.json` | 当前规范入口、固定快照、同一身份和Activity的接续状态 |
| `REPLAY_DEPENDENCIES.json`、`REPLAY_RESULT.json` | 固定前驱绑定、统一重放和实际计算费用 |
| `SOURCE_MANIFEST.json` | 本轮其他科学文件的长度和SHA256 |
| `publication/` | 本轮实际Source、Activity和全局追加记录的回执 |
| `previous/riemann_joint_wheel_period_mass_three_box_20261205/` | 完整592文件的第18轮包，包含所有更早前驱 |
| `PACKAGE_MANIFEST.json` | 整包其他文件的长度和SHA256 |

## 证据边界

新三证书重放是有限计算验证，完整无穷参数结论由相应证明承担。
作者团队核查不是独立Formal Review。硬窗、正窗、闭整数分别按其已证范围使用。
R=⌊X^(3/4)⌋的坏块家族没有被写成混合项已付家族。

实际G的12条旧积分均为正；两个负值例子明确标作合成函数。
本轮没有新普通素数G源前缀、普通素数log权或ζ零点查询。
闭整数分支使用了上限10的μ/φ筛和256条有理参数有限对数级数，其成本没有省略。

原算术失败样本和本轮被弃用的浮点积分检查失败均保留记录。
历史NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED状态不变，没有新增formal Result。
RH、实际剩余互素源无界相关上界、原帽混合亏缺和真实骨架锚点仍开放。
