# 六维透镜中十二个仿射分片的直径下界

对同一类立方体面锥分区，完整透镜上把下界从 $1.0909353995$ 提到 **严格超过 $1.138$**。加四个水平正交、居中、单位宽的条带后，把下界从 $1.0378973373$ 提到 **至少 $1.064$**。即使条带数不限，只要求法向矩阵是水平收缩，仍至少为 **$1.056$**。

母题 `OBJ-EXTERNAL-GEOMETRY-BORSUK-R6-UPPER-BOUND-PRESSURE-20260902`，2026-12-13，R50。知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者研究。范围为外部欧氏几何。没有独立审查、正式准入、原生任务执行或 X6 迁移。

## 定理的范围

令 $v\in\mathbf R^6$ 为任意单位向量，$B_r(a)$ 表示闭球。以原题的直径单位取

$$
 L=B_{\sqrt{3/7}}(0)\cap B_1(\sqrt{3/7}\,v).
$$

任取一组正交单位标架和十二个独立实偏置，在每点 $x$ 选取实现下式最大值的一个标记

$$
             \max_{\gamma\in\{\pm e_1,\ldots,\pm e_6\}}
                         (\gamma\cdot x+b_\gamma).
$$

平局任意。特别地，$b_\gamma=-\gamma\cdot a$ 覆盖任意单一锥顶 $a$，无位置限制。设 $D$ 是分片直径的最大值。对带有有限多个行向量的实矩阵 $N$，要求 $Nv=0,\ \|N\|_{2\to2}\le1$。

| 要分片的完整区域 | 所证下界 | 证明 |
| --- | --- | --- |
| $L$ | $D>1.138$ | [沿透镜轴或标架轴选择基点](full.md) |
| $L\cap\{\|Nx\|_\infty\le1/2\}$，至多四行 | $D\ge1.064$ | [两球条件和一条边的两个端点](strips.md) |
| $L\cap\{\|Nx\|_\infty\le1/2\}$，行数不限 | $D\ge1.056$ | [支持重数、局部表和奇异值界](finite.md) |

各证明都把坐标放大两倍，并相应重标偏置。于是透镜成为 $\mathcal L=B_R(0)\cap B_2(Rv)$，其中 $R=\sqrt{12/7}$，条带成为 $|n_i\cdot x|\le1$。这时长 $2q$ 的弦对应原直径 $q$。在带条带的情形，足以找到两端同一标记弱胜的弦，再由内部严格胜出点向该弦取极限。第一、第二行只需有限个有理根式比较。第三行还使用小规模、精确的组合穷举。

### 一个直接推论

若条带宽度统一缩为 $0<\eta\le1$，则相应下界可乘以 $\eta$，因透镜为含原点的凸集，整体缩小后的区域仍包含在目标中，偏置可重标。类似地，对一般水平矩阵把它除以 $\Lambda=\max(1,\|N\|_{2\to2})$，取 $\eta=1/\Lambda$。于是四行时只要 $\Lambda\le1.064$、任意有限行时只要 $\Lambda\le1.056$，仍不可能实现所有片直径严格小于 $1$。

## 来源、复算与余项

* 继承 [R50 先稿](https://github.com/awdawmip/enterprise-math/blob/304e1fe9ca83162f30ee9043bbe4cf1045dbb7fc/research_notes/portfolio/2026-12-12_r50/cube_lens/README.md) 的完整透镜、偏置模型和原下界。使用它的[盒截面及顶点平均](../cube_lens/cones.md)以及[相邻面的计数恒等式](../cube_lens/incidence.md)。此处新增离轴基点的两组分数比较、随胜出方向选取边长、保留水平投影的端点估计，以及五个活跃指标的全局有限归约。
* [EM-GEO8-4BBDEB 原返回](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_returns/GEO8_BORSUK_R6_LASSAK_33_COMPRESSION_PRESSURE_RETURN_20260902.md) 第 2、9、10、13 节及[原结果](../../../../research_result_records/RS-GEO8-BORSUK-R6-LASSAK-33-COMPRESSION-PRESSURE/RR-68BA014D54542DA7221C.json) 给出模型、四条带、中心固定未截断时的 $10/7$ 平方距离障碍和开放余项。本文保留其归属。原固定中心结论在它自己的适用范围内更强。
* [GEO8 Gen2](../../../../research_tasks/GEO8_BORSUK_R6_LASSAK_33_COMPRESSION_PRESSURE_REVALIDATION_GEN2_20260902.md) `TP2-75A6C3F81E2D094B67CF` 和 [GEO9](../../../../research_tasks/GEO9_BORSUK_R6_ATOM_SPLITTING_5D_UCS_CONSTRUCTION_20260909.md) `TP2-E60B91F0492D6AACE1AA` 只作边界锚点。本文未执行复审或开启后继任务。

在本目录用 Python 3.10 以上标准库复算

```sh
python3 -BI -S verify.py | cmp - results.json
```

[程序](verify.py)以有理数和整数平方根向外包围所有严格比较，[输出](results.json)列出余量下界及有限分支计数。穷举只用于第三行五指标的最后一步，其余连续推导见各证明。

本结果只排除表中区域上的特定分区。**一般的 $7\le b(6)\le33$ 界保持不变。** 继续缩小保留体时尤其要注意，全部水平单位条带的交等价于水平半径 $1/2$ 的实心柱体，不能由这里的收缩矩阵假设推出。可以从该柱体内最大同标弦的方向限制入手，或改用非正交标架和多锥顶。
