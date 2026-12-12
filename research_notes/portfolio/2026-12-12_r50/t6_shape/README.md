# T6 形状矩阈值　从最大素因子 13 推至 7

2026-12-12，知情作者研究，归入 Driver EM-DVR-3EFD0A。本次解析证明和有限验算待独立核验。母题 `EM-T6-SHAPE-MOMENT-EXACT-THRESHOLD`，沿用[持续研究路线](../../../../research_tasks/T6_SHAPE_MOMENT_PERSISTENT_LINE_DRIVER_20260909.md)和[原数学任务](../../../../research_tasks/T6_SHAPE_MOMENT_GLOBAL_LOWER_BOUND_20260909.md)的适用范围。保留 `TP2-34B106D2512A298C9647`、[原 RR-C428294CF760BD8D99AA](../../../../research_result_records/RS-T6-SHAPE-MOMENT-GLOBAL-LOWER-BOUND/RR-C428294CF760BD8D99AA.json) 及原科研归属，未代行原任务登记、审查或结案。

**本轮独立取得的两个结论。**

1. 最大分母素因子 13、消去共同项及高赋值项后，一次赋值层总正阶 14、15、16 均不可能。19 个阶分配共 5,634,656,298 个不交支持的有向正阶配对，全部六项模签名一致的情形为零。[证明与整数提升](p13.md)
2. 最大分母素因子 11、同样消去后，总正阶 0 至 35 有且仅有一组非空、不交且双侧预算内的局部模解，交换两侧视为相同。其质量为 2,257 和 2,013。它不能补成形矩相同的两侧。关键在于 $16H_2-8H_1$ 的单项值非负且不超过该项的指数质量。既有两侧的读数差精确为 $4320573923/12757500$，大于较小读数一侧全部余量 318。[完整模核、补全反证与批量判据](p11.md)

**接续结论。** 若下表列明的前代排除均成立，则质量各至多 2,331 的相异碰撞，在抵消共同指数后只能有最大分母素因子至多 7。该推论继承前代证据的原范围与审查状态。本轮没有重跑已验过的前代大规模搜索。小素数仍可能有非平凡解。全局 $T_6=2332$ 尚未证明，也未发现更小的有理形矩碰撞。

## 1　从全指数载体到必要的分层同余

原问题对正整数多重集 $\lambda=(e_i)$ 保留
$$
H_k(\lambda)=\sum_i\left(\frac{e_i}{e_i+1}\right)^k,\quad 0\le k\le6,\qquad
\sum_i e_i\le2331 .
$$
原构造在 2,332 取得碰撞，故查找更低双侧预算内的相异碰撞。设 $d_i=e_i+1$，$S_j=\sum_i d_i^{-j}$。由二项式反演，
$$
S_j=\sum_{k=0}^j(-1)^k\binom jk H_k.
$$
形矩相等推出全倒数矩相等。即使仅 $H_1,\dots,H_6$ 相等，$\Delta S_j=\Delta H_0$ 仍是整数。本稿的局部同余和第 2 项的补全反证在这一较弱假设下也成立。母目标仍按完整 $H_0,\dots,H_6$ 判定。

先逐项抵消共同指数，左右质量各自不增，所有读数差不变。若不全空，按剩余分母的最大素因子 $p$ 分支。设 $p$ 的更高赋值层已消去，最大赋值为 $\nu$。对 $1\le j\le6$，将**全体**倒数矩差乘 $p^{\nu j}$ 后在局部环中模 $p^j$ 化简。全部低赋值项及右边的整数倍均消失，只留下
$$
\Delta\sum_{d=p^\nu b,\ p\nmid b} b^{-j}\equiv0\pmod{p^j} .
$$
这一步始终允许低赋值补全，没有要求某一素数层单独满足原有理等式。层内每项仍保留精确分母和质量 $p^\nu b-1$。在 $\nu=1$ 时写 $b=pq+r$，$1\le r<p$。$q>0$ 的多重集称为正阶部分，$q=0$ 的称为水平部分。每侧阶数为 $\sum q$，两侧合计为 $Q$。两题中下文的 $Q$ 均指在共同项消去之后计数。

## 2　已知层与新层如何拼接

核查使用来源版本 `66f3b5693fecfe1d357dd15552c8e34731383640`。原始数学任务书 Git blob `87b3a6f38e9350f7a3f56624b27bff2a7778a439`，原科研基准 `d84bd940cfb093cdc60e569f15cad58772a51dca`。前代贡献包括 EM-T6SM-B134BD、EM-DIRECT-D03BC9、EM-X6-FB6990、EM-DVR-DEBB5E 等，归属详见相应原文。本稿只为标明的两个范围给出新全域计算。

| 分段 | 使用的前件与证据边界 |
|---|---|
| 最大素因子至少 19 | [冻结输入与原路由](../../../../research_tasks/T6_SHAPE_MOMENT_GLOBAL_LOWER_BOUND_20260909.md)、[原交付](../../../../research_artifacts/T6_SHAPE_MOMENT_GLOBAL_LOWER_BOUND_20260920_01A079FC/RETURN.md)。保留原先的 $\ge29$、23 排除及原交付对 19 的推进 |
| 17 | [11 月 30 日汇合证据](../../../portable_direct/2026-11-30_driver_t6_p17_unrestricted_full_six_moment_exclusion.md)。该稿依赖更早的有限证书，使用其作者结论 |
| 13 的高赋值及一次层 $Q=0$ 至 8 | [高赋值与 $Q=13$ 的六矩推导](../../../driver/2026-11-29_t6_q13_exact_observer_bridge_and_uniform_large_prime_valuation_audit.md)、[$Q=0$ 至 4](../../../portable_direct/2026-11-30_driver_t6_p13_high_valuation_q0_q4.md)、[5](../../../portable_direct/2026-11-30_driver_t6_p13_q5_exact_affine.md)、[6](../../../portable_direct/2026-11-30_driver_t6_p13_q6_exact_integer_exclusion.md)、[7](../../../portable_direct/2026-11-30_driver_t6_p13_q7_complete_integer_exclusion.md)、[8](../../../portable_direct/2026-11-30_driver_t6_p13_q8_complete.md) |
| 13 的 $Q=9$ 至 13 | [9](../../../driver/2026-11-30_t6_p13_q9_split45_full_unrestricted_scope_audit.md)、[10](../../../driver/2026-11-30_t6_p13_q10_split55_full_unrestricted_scope_audit.md)、[11](../../../driver/2026-11-30_t6_p13_q11_split56_full_unrestricted_scope_audit.md)、[12 的最后十二行缺口](../../../driver/2026-12-01_t6_p13_q12_split39_len5_rows0_7_independent_exact.md)、[13](../../../driver/2026-11-29_t6_q13_exact_observer_bridge_and_uniform_large_prime_valuation_audit.md)。12 月 1 日前件明确保留早期作者搜索完整性和压缩证据忠实性的条件 |
| 13 的 $Q=14,15,16$ | **本轮** [十九个分配](p13.md)。只需最大素因子为 13 的真实域 |
| 13 的 $Q=17$ 至 26 | [17](../../2026-12-05_r44/t6/README.md)、[18](../../../../research_checks/T6_P13_Q18_COMPLETE_20261201/README.md)、[19 至 26 汇合点](../../../../research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q19_10_9_RANK_SHARDED.md)。每侧正阶上限 13，故没有更高层 |
| 11 的高赋值及 $Q=36,37,38$ | [高赋值证明与精确表](../../../driver/2026-11-23_t6_universal_p11_squared_cancellation_three_precision_moments.md)、[最高三阶](../../../portable_direct/2026-11-27_t6_p11_highest_orders/REPORT.md)。每侧正阶上限 19 |
| 11 的 $Q=0$ 至 35 | **本轮** [十个同时投影及低素补全排除](p11.md)。只需最大素因子为 11 的真实域 |

## 3　完整重放与简短重查

需要 Python 3.11 或更新版本和支持 C++17 的 `g++`。在当前目录执行，全用标准库和整数，串行编译、运行。核验程序只在系统临时目录中生成可执行文件和头文件。

```sh
python3 -B verify.py > /tmp/t6_shape_replay.json
cmp results.json /tmp/t6_shape_replay.json
```

[重放器](verify.py)依次执行 [13 层连接](join.cpp)、[11 层矩阵检验与头文件生成](parameters.py)、[11 层两种分桶](p11.cpp)。13 层用[前代 $Q=3$ 的超支叶子](../../../portable_direct/2026-11-30_driver_t6_p13_high_valuation_q0_q4.md)核对符号及五位提升。11 层的不同分桶分别枚举投影相交候选，要求逐总阶计数及模核明细相符。两层均用 Python 另一套标签筛选和生成函数，核对各阶域大小。两种分桶共享矩阵和重建代码，属于作者复算，不替代独立评审。

`python3 -B verify.py --saved` 读取[已有结果](results.json)，快速重查矩阵恒等式、计数、范围与模核的有理反证。它跳过三个 C++ 搜索，不能单独证明排除域已完整遍历。源码中 `join.cpp` 的 `all` 选项仅供更宽模型另作实验，此稿的证据只取 `smooth` 模式。

## 4　继续边界

下一最大素因子为 7，先使用[高赋值的条件性消去](../../../driver/2026-11-29_t6_small_prime_high_valuation_signature_injectivity.md)。在最大素因子不超过 7 的支中，可单独判 $v_5(d)=2$ 的必要签名，若遇到预算内真模核须检验补全。7 的一次赋值层及更低素数的联合可行性仍需保留原始双侧质量、完整分母和 $H_0,\ldots,H_6$。本轮没有把模核相等当作原问题碰撞。
