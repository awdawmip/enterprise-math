# 第18轮完整复算包

日期：2026-12-05，Asia/Hong_Kong。
身份：EM-DIRECT-E7559A / TASK_RESEARCH。

主报告是 `REPORT.md`。它给出原固定核的共同轮频率估计、真实平滑对角、
移除合数块的负相关渐近、同一个可求和观察家族，以及三盒正积分的实际改进。
真实剩余互素源的所需无界上界仍开放。

## 直接重放本轮三份证书

解压完整 ZIP 后，进入含有本 README 的根目录，运行：

```bash
python -B replay.py
```

已在 Python 3.12 下完成该入口；使用标准库，不需下载数据或调用网络。
入口验证15份冻结依赖，只运行本轮的三个主生成器，并要求保存证书与新输出
逐字一致。它还检查11组联合轮系数和周期平方均值的一致性、程序/主稿绑定、
固定家族指数，以及三盒同目标比较。

当前实际结果在 `REPLAY_RESULT.json`：三份证书均为 `BYTE_EXACT`，整体 `PASS`。
再次执行会重新生成该结果文件，并再次发生文件中所列的本轮计算成本。
它不执行任何旧轮次的主程序。

若只拥有本轮源目录，可用已有完整第17轮目录显式指定依赖：

```bash
python -B replay.py --previous /absolute/path/to/riemann_composite_blocks_power_windows_two_box_20261203
```

## 文件分工

| 目录或文件 | 内容 |
|---|---|
| `REPORT.md` | 完整中文研究报告、结论和仍开放的对象 |
| `arithmetic/` | 联合轮系数、主费用常数6、单素数质量/间距障碍、有限证书及作者记录 |
| `diagonal/` | 实际互素平方均值完整证明、统一周期损失、真实对角、来源和有限周期证书 |
| `sampling/` | 三盒正积分、三阶正格、准确程序、认证区间及代数核查 |
| `POLYNOMIAL_WHEEL_AND_SUMMABLE_ERRORS.md` | 固定多项式安排、闭整数费用、源候选计数、所有固定 p 的可求和误差 |
| `AUTHOR_CHECK_DIAGONAL_TRANSFER.md` | 根会话的解析作者核对范围 |
| `TASK_RECORD.md`、`CONTEXT_PROVENANCE.json` | 新任务样本、控制/科学入口和真实状态 |
| `REPLAY_DEPENDENCIES.json` | 本轮实际使用的冻结前驱文件及 SHA256 |
| `SOURCE_MANIFEST.json` | 本轮其余科学文件的长度和 SHA256 |
| `publication/` | 本轮实际 Source、Activity、全局追加记录及校验回执 |
| `previous/riemann_composite_blocks_power_windows_two_box_20261203/` | 第17轮完整554文件包，包含所有更早完整前驱依赖 |
| `PACKAGE_MANIFEST.json` | 整包其余文件的长度和 SHA256 |

## 成本与验证边界

本轮三个主生成器各执行两次研发/最终绑定生成，再由统一入口各重放一次。
最小任务样本和人工推导另行记录。原17轮主生成器执行数为零。
一次新的三盒主体仍生成到2592的完整源，含377个普通素数和完整整数/合数背景；
内部格数降低并不移除这项成本。

算术作者的首个手算样本有四处差错，其原预测、失败和收窄处理均原样保留。
最终新证书通过不能覆盖该历史记录。作者团队核查也不等于形式独立 Review。
历史 `NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED` 状态不变，本轮没有新增
formal Result；没有声称 RH 已获证明，也没有扩大原核的有限正性上端。
