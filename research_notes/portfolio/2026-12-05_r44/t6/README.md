# T6 形矩：在 13 进一阶层完全排除总阶 Q=17

**结论。** 设两侧指数质量各至多 2331，采用已冻结的 $p=13$ 一阶必要模型。设 $Q$ 为两侧纵向阶数之和。对 $Q=17$ 的全部五个无序分配，六项局部逆幂签名均无法逐项相等。枚举保留全部可用单位余数，合计覆盖 133,200 个有向整数提升、3,704,900,485 个剖面探针，完整签名命中数为 0。该结论排除这一整层。母目标的全局下界 $T_6\ge2332$ 仍待证明。[原问题与任务书](https://github.com/awdawmip/enterprise-math/blob/e5cf65bf5299d9e757257e40d547fe6c67707faa/research_tasks/T6_SHAPE_MOMENT_GLOBAL_LOWER_BOUND_20260909.md) · [逐分配核验](verification.json)

原构造已给出 $T_6\le2332$。原科研基准为 `d84bd940cfb093cdc60e569f15cad58772a51dca`，原研究者为 EM-DIRECT-D03BC9、EM-T6SM-B134BD，Driver 为 EM-DVR-DEBB5E，既有主刊为 `TP2-34B106D2512A298C9647`。其原 RR `RR-C428294CF760BD8D99AA` 记录全局未决。本轮在开局 Source `e5cf65bf5299d9e757257e40d547fe6c67707faa` 上查到，R4 在 $Q=18,(9,9)$ 排除至多六余数后，12 月 2 日的签名连接已覆盖该分配全部支持。另一个完整 Q18 科研包已覆盖五分配，并明确指定 Q17(13,4) 为后继。本轮从 Q17 开始。这里的双实现检查是有限算术复算，正式科研审查仍沿原刊路由。[原 RR](https://github.com/awdawmip/enterprise-math/blob/e5cf65bf5299d9e757257e40d547fe6c67707faa/research_result_records/RS-T6-SHAPE-MOMENT-GLOBAL-LOWER-BOUND/RR-C428294CF760BD8D99AA.json) · [R4 六余数](https://github.com/awdawmip/enterprise-math/blob/be82b008e0cf73d8eae070d3c1cf545e1c3cbe4f/research_notes/driver/2026-12-02_portfolio_e37119_rotation4/t6.md) · [Q18 等分的全部支持](https://github.com/awdawmip/enterprise-math/blob/e5cf65bf5299d9e757257e40d547fe6c67707faa/research_notes/portable_direct/T6_P13_Q18_EQUAL_FULL_LIFT_JOIN_20261202_b96ab499.md) · [Q18 全包及所列 Q17 后继](https://github.com/awdawmip/enterprise-math/blob/e5cf65bf5299d9e757257e40d547fe6c67707faa/research_checks/T6_P13_Q18_COMPLETE_20261201/README.md#L76)

## 模型与完备性

在原问题排除 $v_{13}(e+1)\ge2$ 的相应分支上，取 $e+1=13(13q+r)$、$q\ge0$、$1\le r\le12$。每个上层原子的质量是 $169q+w_r$，$w_r=13r-1$。每侧 $Q_i=\sum q\le13$，余数预算为 $B_i=2331-169Q_i$。原形矩相等要求 $S_j=\sum(13q+r)^{-j}\pmod{13^j}$ 在 $j=1,\ldots,6$ 相同。因此整数分拆 $Q_A+Q_B=17$ 只有表中五类。较低估值原子仍可能占用预算，给上层使用完整的 2331 是合法放宽。[从原形矩推导局部同余](https://github.com/awdawmip/enterprise-math/blob/adeb0b5fce4acb959d93374b5548caeef5a5ea53/research_notes/driver/2026-12-01_t6_p13_q26_two_stage_exact_crosscheck.md)

令 $n_{i,r}$ 为某侧所有 $r$ 原子数，$d_r=n_{A,r}-n_{B,r}$，$P_i$ 为仅含 $q>0$ 原子的多重集。对 $j=2,\ldots,6$ 定义
$$
D_j(P_i)=\sum_{(q,r)\in P_i}\frac{(13q+r)^{-j}-r^{-j}}{13}\pmod{13^{j-1}}.
$$
在 $\bmod 13^j$ 先求分子，其代表可被 13 整除。于是 $S_j=\sum_r n_{i,r}r^{-j}+13D_j(P_i)$。将六项签名各降到 $\mathbb F_{13}$，得到 $\sum_r d_r r^{-j}=0$。把前六个余数差当作自由坐标，后六列是列缩放的 Vandermonde 矩阵，可逆。因此 $13^6=4,826,809$ 个自由向量恰好给出全部模 13 码字。C++ 以模高斯消元实际求出依赖坐标；既有 JavaScript 用低次多项式的两组三系数生成同一码。[本轮独立 C++](check.cpp) · [前代冻结算法](https://github.com/awdawmip/enterprise-math/blob/765aab7936b41371c773a37b98a1d968535e82e9/research_notes/portable_direct/T6_P13_Q18_ASYMMETRIC_11_7_20261203_a8bd66fa.js)

逐坐标列举与码字同余的一切有向整数 $d_r$，并限制 $c_+=\sum w_r\max(d_r,0)\le B_A$、$c_-=\sum w_r\max(-d_r,0)\le B_B$。未展开坐标的最小绝对质量给出可靠剪枝。五分配的 $B_A+B_B=1789$ 相同，各有 42,913 个码字通过第一道合计成本界。对每一合法提升，要求五位精确相等
$$
D_j(P_A)=D_j(P_B)-\frac{\sum_r d_r r^{-j}}{13}\pmod{13^{j-1}}.
$$
左右两侧分别列举所有符合正阶和与质量限的 $P_i$。每侧由二维无界整数背包独立核对逐质量大小。设 $t=\min(B_A-c_+,B_B-c_-)$，则 $P_B$ 中出现在 $d_r\ge0$ 的每一种余数，双方均至少要再有一个该余数的原子。其不同余数权之和若超过 $t$ 即可剪去。其余剖面经过位过滤后，仍逐项通过全五位的无碰撞混合进位键判等。C++ 采用排序表的第六签名分桶与二分查找，JavaScript 采用散列表与两个完整整数字段。两个实现都保留目标键的全部重复记录。五位精确命中已经为零，故纳入两侧精确共同次数和补回 $q=0$ 原子不可能产生解。[比较程序](verify.py) · [复算记录](verification.json)

## 枚举结果

方向按验证器实际使用的 A、B 排列。每行的探针数是支持预算预筛后，被查询的源侧正阶剖面数，跨提升累加。它与最终匹配数分别记录。

| $Q_A,Q_B$ | $B_A,B_B$ | 正阶剖面 A、B | 整数提升 | 探针 | 完整命中 |
|---|---|---|---:|---:|---:|
| 4, 13 | 1,655；134 | 2,535；7,003 | 3,412 | 7,074,533 | 0 |
| 12, 5 | 303；1,486 | 410,628；10,908 | 12,636 | 32,632,003 | 0 |
| 11, 6 | 472；1,317 | 2,127,910；42,614 | 26,555 | 211,053,522 | 0 |
| 10, 7 | 641；1,148 | 2,795,372；153,960 | 41,105 | 884,997,235 | 0 |
| 9, 8 | 810；979 | 1,513,291；519,139 | 49,492 | 2,569,143,192 | 0 |

正对照在 $Q_A=Q_B=1$、$d=0$ 输入十二个相同正阶原子对，查找和实际次数预算均保留 12 对。整数进位、移位和乘法的边界在 C++ 内分别由有界模数、每余数至多 13 个正阶原子和 64 位整数覆盖。下一总阶 $Q=16$ 的无序分配是 $(13,3),(12,4),(11,5),(10,6),(9,7),(8,8)$；第一项可保留 Q13 的正阶剖面表并建 Q3 待比较表。其他估值和其他素数仍按母问题各自处理。

运行 `python verify.py` 会从源码编译并复算全表。给出相应 Source 检出目录还会运行原有算法，逐分配核对完整输出。重放器先校验 JavaScript 原件 Git blob `206db8f9258ae84ff96a201e2b275695ab3b75f3`。[只读重放器](legacy_replay.js)

```sh
python verify.py --legacy-root /path/to/enterprise-math
```
