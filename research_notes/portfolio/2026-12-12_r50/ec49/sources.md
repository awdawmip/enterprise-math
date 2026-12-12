# 来源、先行结论与新证明边界

## 任务与项目材料

下表前 3 项按原冻结分支提交读取并重新散列 Git blob。第 6 项按题书指定的主干提交读取。其余为题书、刊发与先行作者稿。

| 文件 | Git blob | 对应内容 |
|---|---|---|
| [`research_notes/portable_direct/EC49FWS_FAREY_ONE_HOLE_FIBER_OBSERVER_THEOREM.md`](https://github.com/awdawmip/enterprise-math/blob/95507f064ee46910b32e26d1c49e6df4a05b84fc/research_notes/portable_direct/EC49FWS_FAREY_ONE_HOLE_FIBER_OBSERVER_THEOREM.md) | `b9342325e9f5b67e6dc526684051530f817f3760` | §1 的 BRC16943、负一行列式、十位掩码、唯一相位及模 11 缺口。 |
| [`research_notes/portable_direct/EC49FWS_FAREY_FACTOR_PROBE_OUTPUT.json`](https://github.com/awdawmip/enterprise-math/blob/95507f064ee46910b32e26d1c49e6df4a05b84fc/research_notes/portable_direct/EC49FWS_FAREY_FACTOR_PROBE_OUTPUT.json) | `5fc8ca641f0d7fde4abb03652a95440cedfa257e` | `anchors_rephase_110_tests` 给出的七个原始相位见证。 |
| [`research_notes/portable_direct/EC49FWS_FAREY_FACTOR_PROBE_VERIFY.py`](https://github.com/awdawmip/enterprise-math/blob/95507f064ee46910b32e26d1c49e6df4a05b84fc/research_notes/portable_direct/EC49FWS_FAREY_FACTOR_PROBE_VERIFY.py) | `53d82446e4a4f33eb446fc6ce1e5bc94705fd35a` | `predicate` 与 `to_canonical_minus` 的斜率、基点与掩码定义。 |
| [`research_tasks/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122.md`](https://github.com/awdawmip/enterprise-math/blob/8c49762da5cb9352ac5014a4de1bd321826138fb/research_tasks/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122.md) | `4f7087118711b918898f5ce2fc3393b4cbfafabf` | 题书的实际锚、素数分母及终止条件。 |
| [`research_task_records/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122/TP2-DB171770183E82051548.json`](https://github.com/awdawmip/enterprise-math/blob/8c49762da5cb9352ac5014a4de1bd321826138fb/research_task_records/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122/TP2-DB171770183E82051548.json) | `467f518b2a206a0146db78929448eecf49c0d9ae` | 正式刊发 `TP2-DB171770183E82051548`。 |
| [`research_notes/portable_direct/rh_impact_20261122_af81e5b398b7/REPORT.md`](https://github.com/awdawmip/enterprise-math/blob/c2f563200a46fd4bc70ac44453c749ccd0a37bd1/research_notes/portable_direct/rh_impact_20261122_af81e5b398b7/REPORT.md) | `be56cbe4a911c106f2c6913f03684bf3492c13a7` | §5 的固定锚 $1/2$、一般模数与素数分母问题。 |
| [`research_notes/portable_direct/EC49_ONHOUR_PRIME_DENOMINATOR_CRT_20261202_6d93143b.md`](https://github.com/awdawmip/enterprise-math/blob/8c49762da5cb9352ac5014a4de1bd321826138fb/research_notes/portable_direct/EC49_ONHOUR_PRIME_DENOMINATOR_CRT_20261202_6d93143b.md) | `51cd781e9a0eb04d46fe840ab849a4a23b62cfb1` | §1 的精确局部计数、单位筛除及相对密度界。 |
| [`research_notes/portable_direct/2026-12-02_r6_ec49_exact_fourier_smooth_window_d91b6ebd.md`](https://github.com/awdawmip/enterprise-math/blob/8c49762da5cb9352ac5014a4de1bd321826138fb/research_notes/portable_direct/2026-12-02_r6_ec49_exact_fourier_smooth_window_d91b6ebd.md) | `eb6986db32f396daf1b17d5f56eb015e04d345ae` | §2 的 tent 窗定义及既有条件性单锚估计。 |
| [`research_notes/portable_direct/2026-12-03_r4_ec49_anchor_mean_square_71221fe9.md`](https://github.com/awdawmip/enterprise-math/blob/8c49762da5cb9352ac5014a4de1bd321826138fb/research_notes/portable_direct/2026-12-03_r4_ec49_anchor_mean_square_71221fe9.md) | `2d62e31372286dc5bb5669412670b1c15d3f9f48` | §§1–2 的不交投影与假设 Dirichlet GRH 时的几乎全锚范围。 |
| [`research_notes/portfolio/2026-12-05_r42/weighted/README.md`](https://github.com/awdawmip/enterprise-math/blob/8c49762da5cb9352ac5014a4de1bd321826138fb/research_notes/portfolio/2026-12-05_r42/weighted/README.md) | `afeee9710b8af653338b060b81195400cc350f03` | “精确导子的独立求法及短窗含义”与分层能量。 |

此前 R42 在给定复残差上求出了两组导子的最优算子界。本文沿用其分导子方法及 12 月 3 日的锚投影。新增的是按实际分母区间展开的精确重复数、联合短窗的无条件例外界、逐素数逆元计数、同锚碰撞上界和由此得到的覆盖率两侧结论。本文没有对单个增长分母的所有锚作同等范围的无条件保证，也没有声称证明或推翻 RH。

## 外部解析输入

1. James Maynard，[Dense clusters of primes in subsets](https://arxiv.org/abs/1405.2593v2)，2014-12-16 的 v2，第 12 页 Theorem 3.4 证明内的式 (6.28)。文中将该式归于 N. M. Timofeev，1987，参考文献 [19]。这里直接使用这一版给出的短区间式，包含取绝对值、最大单位类和总素数个数除以 $\varphi(q)$ 的基线。正文取其参数为 $2\delta$，并留出 $\theta<1/30-\delta$。已核对等式原页。所读 PDF 的 SHA256 为 `a35152d886073391e7ebae01dec2ab835af1752a17ec3bf0859d8b9c70dd2f5f`。
2. Larry Guth 与 James Maynard，[New large value estimates for Dirichlet polynomials](https://arxiv.org/abs/2405.20552v2)，2026-04-07 的 v2，Corollary 1.3，页 2–3。已核对最短长度 $x^{17/30+\alpha}$、上限 $x^{0.99}$ 和总素数计数误差。所读 PDF 的 SHA256 为 `915392cf7d0ecd108479814a9a1481e23423ef63415776471cec3975ae482cae`。
3. André Weil，[On Some Exponential Sums](https://doi.org/10.1073/pnas.34.5.204)，PNAS 34 (1948)，204–207。引用标准的素模 Kloosterman 和上界 $|K(r,s;p)|\le2\sqrt p$，其中 $p\nmid rs$。仅核对书目信息，未对原文证明作独立审查。单零频直接求和。该经典界只用于按每枚素数计数的 (14) 及后果，不参与定理 1。
4. 本文写出所需大筛和平方权估计的推导。两种工具的基础方法均属经典，不主张新的一般大筛或筛法定理。题书列出的条件性估计用于识别前沿，本文的证明不调用它。
