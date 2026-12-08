# 作者核对记录

Status: `AUTHOR CHECK / NOT INDEPENDENT REVIEW / NOT FOUNDATION`

本文件记录本笔记的作者自检。它不是独立 Review，不登记 Result，也不改变父节点的任何状态。所有断言都可以由 `verify.py` 重放；脚本只做代数、区间和数值核对，不重跑父节点的算术主程序。

## 1. 逐条核对

### C1. \(b(\xi_0)=0\)

- 断言：\(\xi_0=\frac54s-\frac12-c_S\) 使 \(b(\xi_0)=2(c_S+\xi_0)+1-\frac52s=0\)。
- 证据：`verify.py` 的 `b_xi0_cS_coefficient_zero` 与 `b_xi0_polynomial_zero`；脚本在 \(\mathbb Q[s]\) 中逐系数检查，\(c_S\) 的系数是 \(2-2=0\)。
- 性质：精确恒等式，不依赖 \(c_S\) 的数值精度。

### C2. \(\xi_0-\xi_*=\frac7{24}-\frac12s\)

- 断言：父节点的最优固定移位 \(\xi_*=-c_S-\frac{19}{24}+\frac74s\) 与本轮的 \(\xi_0\) 相差 \(\delta=\frac7{24}-\frac12s\)。
- 证据：`delta_cS_coefficient_zero` 与 `delta_polynomial_equals_target`；脚本在 \(\mathbb Q[s]\) 中逐系数检查。
- 数值：\(\delta=-0.054906923613305988\ldots\)。

### C3. \(V_\chi+3\delta^2=M_2\)

- 断言：父节点的窗口方差 \(V_\chi=2s-\frac32s^2-\frac{119}{192}\) 与 \(3\delta^2\) 之和等于二阶矩 \(M_2=\frac98s-\frac34s^2-\frac{35}{96}\)。
- 证据：`V_plus_3delta2_equals_M2_exactly`；`Fraction` 精确多项式。
- 意义：固定窗口族在 \(\xi_0\) 处的能量首项是 \(M_2\)，不是最小方差 \(V_\chi\)。

### C4. 矩恒等式 \(M_1-2A_0M_0=0\)

- 断言：\(A_0=c_S+\xi_0=\frac54s-\frac12\)，且 \(M_1-2A_0M_0=(5s^2-2s)-2A_0(2s)=-2s\,b(\xi_0)=0\)。
- 证据：`moment_M1_minus_2A0M0_zero_exactly` 与 `moment_M1_minus_2A0M0_numerically_below_1e_minus_40`。
- 意义：这是 §3 中心密度消去主项的精确代数核心；它与 C1 等价，但把消去写成窗口矩的形式。

### C5. 数值常数

- 断言：\(M_*=\frac{\pi^4s^2}{36}V_\chi\) 落在父节点证书的有理区间
  \(0.0595707510972376387606012375802846040454\) 与
  \(0.0595707510972376387606012375802846040455\) 之间；\(M_2/V_\chi>1\)。
- 证据：`Mstar_matches_parent_bracket`、`ratio_M2_over_V_greater_than_one`、`Efixed_exceeds_Mstar`。
- 注意：\(M_*\) 与 \(M_2/V_\chi\) 不含 \(c_S\)，所以它们的数值是父节点公式的复算；\(c_S\) 区间只用于 \(\xi_0,\xi_*\) 的显示。

### C6. 能量比较

- 断言：由 §3 的逐点上界，
  \(E_\chi(A)\le \frac34 C^2X(\log\log X)^6/L^4=o(X/L^2)\)；
  而 \(E_\chi(A_{3,\xi_0})=\frac{\pi^4s^2}{36}M_2X/L^2+o(X/L^2)\)。
- 证据：§3–§4 的推导；`Efixed_exceeds_Mstar` 核对首项系数 \(M_2>V_\chi\)。
- 性质：这是条件性结论，条件是父节点 (3.3) 的绝对误差对中心 \(x\in[X/2,2X]\) 一致。§3 的证明给出了这个一致性的逐项理由；本轮没有重写父节点的全部算术证明。

### C7. 精确二阶矩与候选系数

- 断言：\(N_2=\int_1^4\Omega_1(u)(\log u)^2du=\frac{26}{3}s^3-10s^2+4s=0.854272233628489\ldots\)；一阶密度模型给出 \(S(x)=-J(N_2-2A_0M_1)x/L^2=-0.090224519925528\ldots x/L^2\)。
- 证据：`N2_polynomial_identity`、`N2_minus_2A0M1_polynomial`、`N2_quadrature_matches_polynomial`、`naive_coefficient_value`、`finite_scan_reproduces_table`；四个尺度的实测与候选之比为 \(0.258,0.419,0.431,0.546\)。
- 边界：\(N_2\) 与候选系数是可复算的；但四个尺度只到候选的 \(0.26\)–\(0.55\)，且仍在漂移。C7 不把 \(-0.0902\) 登记为第二项，也不称其为已被排除；它是待判定候选。\(10^9\) 行由 `python -B verify.py --scan 1000000000` 生成。

### C8. 素数组主项与联合能量

- 断言：在中心 \(X=x\)，\(R(x)\) 与固定窗口 \(\xi=\xi_0\) 相同；由 `shifted` (2.7)，\(P(x)=-sx+O(x/L)\)，故 \(E_\chi(P+A)=\frac34s^2X+o(X)\)。
- 证据：`prime_block_main_term_1e6`、`prime_block_main_term_1e7`、`prime_block_deviation_decreases`；数值 \(P/x=-0.69266391=-s+4.83\times10^{-4}\)（\(10^6\)）与 \(-0.69286917=-s+2.78\times10^{-4}\)（\(10^7\)）。
- 性质：这是父节点 (2.7) 的直接使用，不是本轮新证明；交叉项界由 (3.4) 给出。

### C9. 分箱密度亏损与斜率缺口

- 断言：按 (C.2) 从 \(M_0\) 分箱测得的 \(c(u)\) 在 \(10^9\) 从约 \(4.20\) 升到 \(4.84\)；分片常数模型 (C.3) 复现直接测得的 \(S\) 到 \(0.5\%\) 以内（四档比值为 \(1.0048,1.0011,0.9969,0.9977\)）。加权斜率 \(b\) 满足 \((1-b)L=9.70,10.22,9.72,10.04\)。
- 证据：`bin_projection_matches_S`、`bin_totals_match_finite_scan`、`bin_c_shape_rises_at_1e9`、`bin_c_mean_decreases`、`bin_slope_deficit_near_10`、`bin_extrapolation_brackets_naive`；四个 JSON 为 `bin_deficit_1e6_b32.json`–`bin_deficit_1e9_b32.json`。
- 边界：误差条是启发式 Poisson，不是严格置信区间；二次拟合 \(c_0+bv+dv^2\) 会使 \(b\) 移动约 \(\pm0.15\)、\((1-b)L\) 移动约 \(\pm2\)。\(10\) 没有解析来源，C9 只登记为待解释的数值目标。对 \(S/(x/L^2)\) 的 \(1/L\) 外推截距为 \(-0.0959\)，\(1/L^2\) 外推为 \(-0.0667\)，\(-0.0902\) 落在两者之间；因此 C7 的“未判定”状态不变。

## 2. 复核顺序

1. 阅读父节点 `REPORT.md` §七，确认固定窗口族定理的表述与 `M_*` 的定义。
2. 阅读 `shifted/SHIFTED_CRITICAL_CUTOFF_AND_RESIDUAL_VARIANCE.md` (1.1)–(1.9)，确认 \(\xi_*\)、\(b(\xi)\)、\(V_\chi\)、\(M_2\) 与固定窗口限定。
3. 阅读 `critical/CRITICAL_HALF_COMPLETE_TRIPRIMES.md` (2.2)–(3.3) 与 §5，确认局部反演、绝对误差和中心密度 \(J=\pi^2/12\)。
4. 运行 `python -B verify.py`，确认全部 PASS 且 `verification_output.json` 写出；可选运行 `python -B verify.py --scan 1000000000` 复算第四尺度。
5. 检查 `REPLAY_RESULT.json` 中的文件摘要与 `verification_output.json` 的 `all_passed`。

## 3. 未做的检查

- 没有重跑父节点的五个生成器，也没有运行它的统一 `replay.py`。
- 没有查询任何非平凡零点或原 \(G\) 节点。
- 没有重证自适应族的普通素数组 \(P(x)\) 或混合块；附录 B/C8 直接使用父节点 `shifted` (2.7)，混合块的下一阶没有计算。
- 没有证明 (3.4) 的误差阶最优；它只是父节点绝对误差的直接平移。
- 没有把本笔记登记为 Task、CLAIM、Result 或 Review。

## 4. 结论

在父节点冻结输入与中心一致性的前提下，C1–C8 成立；本笔记的作者检查没有发现需要修改父节点固定族定理的地方。父节点的定理与本笔记的自适应族是两个不同的可观察对象，二者不矛盾。
