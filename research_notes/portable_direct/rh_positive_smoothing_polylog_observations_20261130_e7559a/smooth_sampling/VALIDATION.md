# 固定正平滑与正求积分支：实际核验

日期：2026-11-30。身份沿用本轮 `EM-DIRECT-E7559A / TASK_RESEARCH`。这是作者核验，不是独立 Review，不创建 formal Result。

## 已执行命令

在项目归档根目录运行：

```bash
python research_round13/smooth_sampling/certify_positive_quadrature.py
```

程序退出码为 0，状态为 `PASS_AUTHOR_EXACT_RATIONAL_CHECKS_NOT_INDEPENDENT_REVIEW`。本分支只执行一次固定输入生成，没有重新运行旧点表或旧主证书。

## 固定范围与实际数量

| 检查项 | 实际数量或范围 |
|---|---:|
| Gauss 阶数 | 1 至 12 |
| 有理 Sturm 隔离的 Legendre 根 | 78 |
| 严格为正的 Lagrange 积分权包围 | 78 |
| 精确为零的正交矩 | 78 |
| Gauss 精确次数内的矩包围 | 156 |
| 正有理复合权，计入各子段复制 | 2,912 |
| 固定盒宽所用有理不等式 | 64 个 `j` |
| 主网格、阶乘和有理权精度参数 | 64 个 `k` |
| 最大根隔离位数 | 144 |
| 已认证正有理权最大公分母位数 | 80 |

每个次数的节点来自精确有理 Legendre 递推，经 Sturm 序列隔离。权包围直接对 Lagrange 基多项式的区间系数积分，不使用浮点 Gauss 表。所保存的权区间全部下端严格大于零；对所有次数不超过 `2m−1` 的单项式，区间求和均包含准确积分值。程序还保存每个基本权在复合网格中的有理化分子与公分母，验证总和严格为 1 及总 `L1` 扰动不超过 `2^(−4k)`。

`2,912` 是这些小阶复合规则的严格正权出现总数，不是取得了 `2,912` 个实际算术核值。实际 `G`、`F` 值计算数为 0，素数查询为 0，零点查询为 0，旧证书读取为 0。

解析证明中的任意阶导数、无限乘积非消失、全纯域、Landau 正原子推断、RH 等价与谱指数不由有限检查承担。有限脚本也没有执行尾测度的 Gauss 节点生成。

## 核验文件与哈希

| 文件 | SHA-256 |
|---|---|
| `positive_quadrature_inputs.json` | `4ec4ca530167da3ccecacc6def524e2fd3798e15e906c5cb7debd8745aec3d82` |
| `certify_positive_quadrature.py` | `fbe7f3288bb21383f431f167d313b79529550c1ba0d7ecdb17f7c4aa97a03477` |
| `positive_quadrature_certificate.json` | `31ebcfc9660f0a9820e31b2390dd387a5f1bb81acd8268c25a58c54c99b58adb` |

程序只依赖 Python 标准库 `fractions`、`math`、`json` 等。证书使用精确有理字符串保存向外区间，没有十进制向内舍入。

## 本分支解析结论

在 `POSITIVE_SMOOTHING_POLYLOG_SAMPLING.md` 中，固定核由盒宽 `log(1+1/[4j(j+1)])` 构造；每窗 `m=k` 阶、`q=4(k+1)` 段的正规则只需 `4k(k+1)` 个标量观察。主外求积误差总和在 `Re s>3/8` 全纯；整数节点和严格正有理权分别支付其误差，保留原右半临界面非零留数。

每个符号的加权根能量有界、次多项式，以及节点最终非负，分别给出已证明的 RH 等价判据。正负平方能量的准确上极限指数均为 `2Θ−1`。它们没有证明这些预算在实际无界源上已满足。

有限尾压缩及有限原语融合由其他本轮文件承担。本分支已对其核心进行作者交叉核对，具体范围见 `AUTHOR_CROSSCHECKS.md`。
