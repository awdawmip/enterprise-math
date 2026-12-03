# 本分支的核验记录

日期：2026-12-03（UTC）。范围为作者推导与作者团队交叉核查；没有独立 Formal Review。

## 已完成

1. `POWER_WINDOWS_DEEP_COUNTS_AND_ERROR_THRESHOLD.md` 给出了每个充分大幂次窗口的深计数、深能量、两种幅度门槛、严格平方误差指数条件及其临界限制。
2. `TARGETED_GRAM_CERTIFICATE.md` 给出了有限谱包目标 Schur 补的最优不等式，并把它准确接回第16轮原高斯阈值。
3. `certify_power_window_parameters.py` 已执行并额外重生成比较，结果均为 `PASS_EXACT_RATIONAL` / `BYTE_EXACT`。
4. 主稿第4–7节已由 exception_arithmetic 作者分支独立重推通过，记录保存为 `../arithmetic/AUTHOR_CROSSCHECK_POWER_WINDOWS.md`；root 同时已读主稿并确认主要推导。
5. 本分支独立核查了 root 的 p 矩及可求和背景误差稿，记录在 `AUTHOR_CROSSCHECK_SUMMABLE_P_MOMENTS.md`。
6. 本分支独立核查了两盒正帽实现，记录在 `AUTHOR_CROSSCHECK_TWO_BOX.md`。辅助脚本 `crosscheck_two_box_algebra.py` 做54组直接帽概率积分、4个朴素卷积前缀、7个常数／恒等函数积分及早退出检查；未重新计算实际 G。

## 新有限证书的准确范围

证书检查74组有理参数，覆盖整数与原四分之一网格、点态与下端深阈值、递增／递减／常数权，以及误差指数接近临界的情形。
每组核验参数选择、早期标签删除间隙、坏标签删除间隙、浅层能量间隙和临界深度的费用恒等式。
另检查一个有理正定矩阵的目标 Schur 补及121个有理向量的配方恒等式。

这些有限例子不替代一般证明，不是实际 ζ 谱包认证。
新证书未查询 G、素数或零点，未执行任何前驱主程序。

保存证书 SHA256：

`88b9658af17bbd320a232d2e97b74406c4c94a388dc846c2e9b455b442edc2eb`

## 重现入口

在含冻结的 `research_round15/`、`research_round16/`、`research_round17/` 的共同目录执行：

```bash
python research_round17/spectral/certify_power_window_parameters.py --check
```

若冻结依赖置于另一目录，可通过 `--dependency-root` 指定；该目录下须保持证书列出的4个前驱证明相对路径。
工具只读取这些证明并绑定 SHA256，不导入或执行前驱程序。

## 未声称的结果

本分支没有取得实际离线零点，没有认证一个实际有限高斯谱包，也没有计算它的 Schur 补。
没有扩展实际有限正性端点，没有证明真实无界负预算有限，没有把作者核查升级为正式独立 Review。
实际整数误差预算也没有被无条件转移成稀疏帽权预算。
