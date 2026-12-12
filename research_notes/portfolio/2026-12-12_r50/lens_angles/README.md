# 六维透镜叠加全部水平条带后的任意取向障碍

R50，2026-12-13，母题 `OBJ-EXTERNAL-GEOMETRY-BORSUK-R6-UPPER-BOUND-PRESSURE-20260902`。知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者研究。只讨论外部欧氏几何，未独立审查或准入。

把[前稿](../lens_cylinder/README.md)的平行轴假设去掉，保留正交标架、十二个独立仿射偏置和任意平局规则。**在单位宽时，证明所有取向下总有一片直径大于 $0.983$，并在包括全部二、三坐标取向在内的五类方向上把下界推到 $1$ 以上。宽度达到 $1.030$ 时，任意取向都不可能实现严格小于 $1$ 的分片。** 同一证明方法在每个 $n\ge7$ 的对应问题中使单位宽本身就足以排除这种分区。

## 设定与结论

取正交单位标架，$v$ 是单位向量。沿用前稿，把坐标与偏置放大两倍，记
$$
 R=\sqrt{2n/(n+1)},\qquad
 C_\rho=\{y:\|y\|\le R,\ \|y-Rv\|\le 2,\ \|y-(v\cdot y)v\|\le\rho\}.
$$
六维时 $R=\sqrt{12/7}$。最后一个约束对应原尺度全部水平居中宽 $\rho$ 的条带之交。每点所属标记从
$\gamma\cdot y+b_\gamma$ 最大者中任选，$\gamma$ 跑遍 $2n$ 个带符号标架方向。令 $D$ 为所得各片直径的最大值**除以二**，即原尺度下的最大直径。单个锥顶方案取 $b_\gamma=-\gamma\cdot p$，自动包括在内。

写 $v_1\ge\cdots\ge v_n\ge0$ 为方向坐标绝对值降序，$L=\sum v_i$。表内下界全部是严格不等式。

| 维数 | 宽度 | 方向限制 | $D$ 大于 | 证明 |
| --- | --- | --- | --- | --- |
| 6 | $1$ | 无 | $0.983$ | [比较偏置及盒截面](weights.md) |
| 6 | $\rho\ge1.030$ | 无 | $1.0001$ | [比较偏置及盒截面](weights.md) |
| 6 | $1$ | $v_1\le0.49$ | $1.0006$ | [球面端点](corners.md) |
| 6 | $1$ | $L-2v_1\ge1.302$ | $1.00015$ | [球面端点](corners.md) |
| 6 | $1$ | $v_4\le0.045$ 或 $v_3\le0.108$ 或 $v_2\le0.153$ | $1.00000000003$ | [斜率分组](sparse.md) |
| 6 | $1$ | $v_4=0$ | $1.000008$ | [斜率分组](sparse.md) |
| 6 | $1$ | $v_3=0$ | $1.00013$ | [斜率分组](sparse.md) |
| $\ge7$ | $1$ | 无 | $1$ | [七维临界情形及更高维](higher.md) |

若记 $\rho_*$ 为六维允许标架转动时仍能实现 $D<1$ 的宽度上确界，[前稿的平行轴构造](../lens_cylinder/optimum.md)与本稿给出
$$
              0.9956820540 < \rho_* \le 1.030 .
$$
单位宽的一般六维取向仍未判定。若有解，须同时满足
$$
 v_1>0.49,\quad L<1.302+2v_1,\quad
 v_4>0.045,\quad v_3>0.108,\quad v_2>0.153 .
$$
例如 $(1,1,1,1,0,0)/2$ 属于余下范围。还有[轴线上获胜标记的换号和中点限制](corners.md)。下一步可用这一方向检验给正负标记分别定价的可行性，再处理它的扰动。

## 来源与复算

* [GEO8 原返回](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_returns/GEO8_BORSUK_R6_LASSAK_33_COMPRESSION_PRESSURE_RETURN_20260902.md) 第 2、9、10、13 节和 [EM-GEO8-4BBDEB 的记录](../../../../research_result_records/RS-GEO8-BORSUK-R6-LASSAK-33-COMPRESSION-PRESSURE/RR-68BA014D54542DA7221C.json) 保留原模型、归属及边界。未执行 [GEO8 Gen2](../../../../research_tasks/GEO8_BORSUK_R6_LASSAK_33_COMPRESSION_PRESSURE_REVALIDATION_GEN2_20260902.md) 或 [GEO9](../../../../research_tasks/GEO9_BORSUK_R6_ATOM_SPLITTING_5D_UCS_CONSTRUCTION_20260909.md) 正式任务。
* 直接前件为[全水平条带交的平行轴精确最优解](https://github.com/awdawmip/enterprise-math/blob/c7c0ef8853d474dcf1c25ee9d29d00e288172325/research_notes/portfolio/2026-12-12_r50/lens_cylinder/README.md)。[较大保留体上的长弦](../lens_chords/README.md)与[高维盒截面](../cube_lens/dimension.md)提供背景。原文对满透镜或收缩矩阵条带交的下界不能直接用于这里较小的区域。
* [复算程序](verify.py)及[结果](results.json)只用 Python 3.10 以上标准库。严格比较由有理区间和整数平方根验证。任意取向的两条六维通界分别按单变量区间证明，分段覆盖整个 $[0,1]$。其余各行只需常数验证。

```sh
python3 -BI -S verify.py | cmp - results.json
```

本文没有证明任意直径一集合可放入任何指定的 $C_\rho$，也未把这一类仿射分区的限制外推至一般分区。一般的 $7\le b(6)\le33$ 界不变。没有原生 X6 迁移或状态变更。
