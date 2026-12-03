# 原核累计完整极限、五分之一对角项与有限正盒求值

第16轮，2026-12-03。继续既有 `EM-DIRECT-E7559A / TASK_RESEARCH` 活动。

先读 `REPORT.md`。完整证明分为四部分：

| 对象 | 完整证明 |
|---|---|
| 原 G 两侧累计能量和深例计数的完整极限 | `spectral/GAUSSIAN_PACKETS_AND_FULL_CUMULATIVE_EXPONENTS.md` |
| 累计整数／四分之一网格检查点判据 | `CUMULATIVE_CHECKPOINT_CRITERIA.md` |
| 更长除数背景、均方支付和 d/5 对角首项 | `arithmetic/RAMANUJAN_LATTICE_ENERGY_AND_FOUR_FIFTHS.md` |
| 负例计数对均方观察误差的稳健性 | `NEGATIVE_COUNTS_WITH_MEAN_SQUARE_ERRORS.md` |
| 正整数卷积与未归一化负见证返回 | `sampling/POSITIVE_BOX_DP_AND_UNNORMALIZED_WITNESS.md` |
| 真实普通素数的12窗完整 Gram 证书 | `gram/FINITE_DIVISOR_GRAM.md` |

## 复算

使用 Python 3 标准库。在完整 ZIP 的根目录运行：

```bash
python3 replay.py
```

若单独取得本轮源码，可显式提供完整第15轮包：

```bash
python3 replay.py --previous /absolute/path/to/riemann_divisor_gram_critical_height_20261201
```

统一入口先核对14份固定依赖，再在临时目录重新生成本轮4份证书，逐字比较，
并检查跨分支的精确有理常数及旧证书绑定。它不运行任何前驱主程序。
运行会更新本轮 `REPLAY_RESULT.json`；初次完整重放已保存为 PASS。

完整包的 `previous/` 保留第15轮473份文件及其前置依赖。
发布后的 Source、Activity 和全局 journal 证据见 `PUBLICATION_RECEIPTS.json`。

## 科学范围

全部推导保持原固定道路核、普通素数、完整整数／合数背景、真实 1/n 权及实端点。
新谱定理不假设最右零点实部被取得。有限正数据不证明无界相关上界或 RH。
两盒二阶量化附录已经证明，但完整高层实现尚未执行。
实际普通素数、合成负函数、非 zeta 双频模型在证书中分别标明。

本轮为作者证明、作者团队交叉核对与有限复算；没有新增正式 Result 或独立 Review。
历史失败 `NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED` 保持原状。
