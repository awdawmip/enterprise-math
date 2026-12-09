# 冻结两盒帽权的有限多项式适配器与独立回读

Status: `INDEPENDENT PORTABLE RESEARCH NOTE / AUTHOR CHECK / NOT AN INDEPENDENT REVIEW / NO FORMAL TASK, CLAIM, RESULT OR REVIEW`

Date: `2026-12-09` (Asia/Taipei)

对应任务：`RS-RST-FINITE-RATIONAL-CERTIFICATES-20261204` 的可选盒核后端。本笔记只处理“有限帽权生成多项式与原卷积输出精确等价、可脱离搜索器独立验证、完整成本比较”；不声称完成真实 ζ 谱包、连续前缀适配器或几何传递。

## 1. 冻结输入

| 文件 | LF 规范化 SHA-256 |
|---|---|
| `sampling/two_box_hat.py` | `cc57df0dfcc477c73b92f127e386447c71ab17e266ea6433fe2758e9f45c7633` |
| `sampling/certify_two_box_hat_integrals.py` | `71844b4ac74dcefa3eec87b837acf40bf549351337364955188d818b690c038e` |
| `sampling/two_box_hat_certificate.json` | `f51a70cac880ea4144ac31a360cf910d810ea3558d4423ad7944624be8337ee4` |

三者与任务书 manifest 完全一致。原始宽度不是另造数据：`verify.py` 只读冻结证书 `actual_prime_G_cases[*].rational_tail_widths` 与 `delta`。

## 2. 适配器

对第 \(j\) 个帽权核，冻结引擎给出本原整数系数 \(w_{j,k}\) 与分母 \(d_j\)。定义

\[
p_j(z)=\sum_k w_{j,k}z^k\in\mathbb Z[z],
\qquad P_J(z)=\prod_{j=3}^{J}p_j(z).
\]

验证器独立做整数多项式乘法，不依赖引擎的滑动窗口 DP，逐项比较 \([z^k]P_J\) 与 `convolve_hats` 输出的 `counts`。同时复核：

\[
\sum_k[z^k]P_J=\prod_j d_j,\qquad
\delta\frac{\sum_k k[z^k]P_J}{\prod d_j}=\sum_j q_j/2,
\]
\[
\delta^2\frac{\sum_k k^2[z^k]P_J}{\prod d_j}
=\sum_j\left(q_j^2/12+\operatorname{VarErr}_j\right)+\left(\sum_j q_j/2\right)^2 .
\]

空乘积 \(J=2\) 按原模块语义为常数 1；本验证器不做无限推广、不把有限拟合递推当作 holonomic 证明。普通素数源、截断、端点与符号仍留在原调用中，本适配器没有改写它们。

## 3. 三个真实实例

| \(J\) | \(y\) | 宽度数 | 网格数 | 多项式系数 == 原生卷积 | 质量/一阶/二阶 | 引擎更新数 | 多项式更新数 | 分母位数 |
|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|
| 2 | 16 | 0 | 1 | 是 | 是 | 0 | 0 | 1 |
| 3 | 16 | 1 | 23 | 是 | 是 | 23 | 23 | 74 |
| 40 | 512 | 38 | 648 | 是 | 是 | 21120 | 21120 | 2416 |

\(J=40,y=512,\delta=1/8192\) 是原报告基准；648 个内部位置、21,120 次系数更新、2,416 位归一化整数与已发布证书逐项一致。`J=40` 的整系数最大位数为 2409。

**成本结论（负面但可检验）**：在同一整数运算模型下，朴素多项式乘积的系数更新次数与引擎 DP 完全相同（0/23/21120），归一化整数位数也相同；本适配器**不声称**任何同保证下的更新次数或位长提速。它的增量是：一个与候选搜索器解耦、只用冻结宽度与整数恒等式的独立验证入口，以及逐项等价证书（系数的 SHA-256 见 `verification_output.json`）。若未来需要 FFT 等改变算术模型的实现，须另行证明其误差与位长成本。

## 4. 边界

- 未实现连续前缀 \(\Phi_0,\Phi_1\) 适配器；四项连续积分仍由原模块负责，本笔记没有证明其化简。
- 未取得真实 ζ 零点谱包；`spectral/TARGETED_GRAM_CERTIFICATE.md` 的二元示例没有被当作真实数据。
- 没有改变素数源、44 位盒宽费用、96 位指数坐标费用或帽权误差；没有删除任何原成本项。
- 不是独立 Review、foundation 或 working truth。

## 5. 复现

```bash
cd research_notes/portable_direct/rst_hat_polynomial_adapter_20261209_independent
python -B verify.py
```

只用标准库，9 项断言全部 PASS，写出 `verification_output.json`。源副本写在 `.work/`，已由 `.gitignore` 排除。

## 6. 归属

冻结引擎、证书与任务书归原作者；本轮贡献是上述独立多项式适配器、三真实实例的逐项等价与成本对照。作者自检，不登记正式 Task/Claim/Result/Review。
