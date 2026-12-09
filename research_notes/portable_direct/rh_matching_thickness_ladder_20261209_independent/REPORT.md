# 单节点匹配的厚度阶梯：精度—位长—窗口的显式交换

Status: `INDEPENDENT PORTABLE RESEARCH NOTE / AUTHOR CHECK / NOT AN INDEPENDENT REVIEW / NO FORMAL TASK, CLAIM, RESULT OR REVIEW`

Date: `2026-12-09` (Asia/Taipei)

对应任务机任务：`RS-RH-MATCHING-PRECISION-TRADEOFF-20261122`（误差系数 \(\varepsilon\) 与节点数、权重规模、有理位长、条件数的联合范围）。本笔记不给 RH 输入的新应用，也不改匹配桥；只研究冻结单厚度族内部的参数交换。

## 1. 冻结输入

| 文件 | 规范化 SHA-256 |
|---|---|
| `rh_matching_isotonic_anchors_20261124_e7559a/matching/ACTUAL_MATCHING_SCALE_AND_LAPLACE.md` | `3999fc1fa9dd1f715ead39fb772b7db6638a66ce41c046ebae8613531f161b71` |
| `rh_matching_isotonic_anchors_20261124_e7559a/REPORT.md` | `46698bbeea109423fdada42c488cd823ad52ee682800d6d0fcf3d8fbd546bc6d` |

复用的已证引理（不在此重证）：

- 对任意 \(a>0\)、\(2\le y\)，\((2.10)\) 给出
  \(\sum_{n\le y}|D_a(n)-\Lambda(n)|/n\le\frac a2[(\log y)S(y)+S(y)^2e^{aS(y)}]\)，其中 \(S(y)=\sum_{n\le y}\Lambda(n)/n\)。
- 初等 Chebyshev 界给 \(S(y)\le\log y+C\)，\(C=4\log2\)。
- \((2.3)\) 的完整前缀权满足 \(0\le y/n-1\le y/n\)，故 \(|q_a(y)-q^*(y)|\le y\sum_{n\le y}|e_n|/n\)；任意含真实端点的分段仿射插值保持该线性界。

## 2. 一个非空参数域：厚度阶梯

原族取 \(a_Z=1/Z\)，得匹配半径系数 \(\varepsilon_{Z,0}\asymp(\log Z)^2/Z\)。本轮取任意整数 \(k\ge0\) 并令

\[
\boxed{a_{Z,k}=\frac1{Z(\log Z)^k}},\qquad Z\ge16 .
\]

记 \(L=\log Z\)。对全部 \(2\le y\le Z\)，由于 \(x\mapsto x(x+C)\) 与 \(e^{ax}\) 单调递增，

\[
|q_{Z,k}(y)-q^*(y)|
\le \varepsilon_{Z,k}\,y,
\qquad
\varepsilon_{Z,k}:=
\frac{L(L+C)+(L+C)^2\exp\!\big((L+C)/(Z L^k)\big)}{2Z L^k}.
\tag{1}
\]

同一 \(\varepsilon_{Z,k}\) 控制 \(I_\Pi(q_{Z,k}-q^*)\) 与正部根能量：

\[
\|q_{Z,k}-q^*\|_{w,[A,B]},\ \|I_\Pi(q_{Z,k}-q^*)\|_{w,[A,B]}
\le \varepsilon_{Z,k}\sqrt{B-A+1}.
\tag{2}
\]

因为 \(Z\ge16\) 时 \(C\le L\) 且 \((L+C)/(Z L^k)\le 2L/Z\le\log2\)，括号 \(\le(2+4\sqrt2)L^2<8L^2\)，故

\[
\boxed{\varepsilon_{Z,k}\le\frac{4(\log Z)^{2-k}}{Z}} .
\tag{3}
\]

这给出一条**严格改善的阶梯**：相对冻结的 \(k=0\) 族，每增加一层 \(\log Z\) 分母就把匹配半径系数除以一个 \(\log Z\)，而节点数仍为 1、Lagrange 权仍为 \(v=1\)，节点插值条件数为 1。代价仅是厚度分母从 \(Z\) 变为 \(Z(\log Z)^k\)，即输入位长由 \(\log_2 Z\) 增至 \(\log_2 Z+k\log_2\log Z\)。

这不是“把 \(\varepsilon\) 机械替换”：它改变了允许的厚度尺度，给出新的非空参数域 \((Z,k)\)、显式有效阈值和位长成本，且条件数没有恶化。

## 3. 有效阈值（\(\varepsilon_{Z,k}\le\varepsilon_0\) 的最小整数 \(Z\)）

阈值由 (1) 的严格表达式定位，`verify.py` 用 60 位 `Decimal` 在候选点及其前一点复核；搜索用浮点只用于定位，不作为证明。

| \(k\) | \(\varepsilon_0=1/2\) | \(1/4\) | \(1/8\) | \(1/16\) |
|---:|---:|---:|---:|---:|
| 0 | 91 | 229 | 570 | 1387 |
| 1 | 19 | 37 | 77 | 161 |
| 2 | 16 | 16 | 23 | 40 |
| 3 | 16 | 16 | 16 | 17 |

对应厚度分母位长（\(\log_2(Z(\log Z)^k)\)，\(k=0\) 为 \(\log_2 Z\)）：\(\varepsilon_0=1/2\) 时 \(k=0\) 为 6.51 位、\(k=1\) 为 5.81 位、\(k=2\) 为 6.94 位；\(\varepsilon_0=1/16\) 时分别为 10.44、9.68、9.09 位。大 \(Z\) 的严格阶梯（\(Z=10^6\)）：\(\varepsilon_{Z,0}=2.52171\times10^{-4}\)、\(\varepsilon_{Z,1}=1.8253\times10^{-5}\)、\(\varepsilon_{Z,2}=1.321\times10^{-6}\)、\(\varepsilon_{Z,3}=9.6\times10^{-8}\)。

**成本读法**：达到同一 \(\varepsilon_0\) 时，\(k\ge1\) 显著缩小需要枚举的完整前缀终点 \(Z\)（如 \(1/2\)：91 → 19），而厚度分母位长几乎不变（增加不到 1 位）。若完整前缀枚举是主要成本，这是同保证下的实质改进；若厚度位数主导，则 \(k\) 的收益较小。

## 4. 边界

- (2.10) 与 \(S(y)\le\log y+C\) 是冻结引理；本笔记只做参数代入与阈值复核，不重证分析部分。
- 这是**上界族**，不证明 \(k\) 是必要的，也不给出下界；没有声称 \(Z(\log Z)^k\) 形式最优。
- 没有改变 RH 匹配桥、节点构造的适用性或骨架能量；\(\varepsilon_{Z,k}\) 是道路差系数，窗口匹配半径按 \(\varepsilon_{Z,k}\sqrt Z\) 计。
- 位长估计沿用冻结稿第 3 节：直接乘积需分数位数 \(\log_2(1/a_{Z,k})+O(\log\log Z+\log(1/\eta))\)，\(\eta\) 为允许的单个源误差；没有端到端运行时间声明。
- 不是独立 Review、foundation 或 working truth。

## 5. 复现

```bash
cd research_notes/portable_direct/rh_matching_thickness_ladder_20261209_independent
python -B verify.py
```

只用标准库，4 项断言 PASS，写出 `verification_output.json`（含全部阈值的 60 位精确值与大 \(Z\) 阶梯）。

## 6. 归属

冻结匹配稿与前驱作者归原作者；本轮贡献是厚度阶梯 \((Z,k)\)、显式阈值表与位长/条件数对照。作者自检，不登记正式 Task/Claim/Result/Review。
