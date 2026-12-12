# 六维 Lassak 透镜中的任意平移立方体面锥

**锥顶可以放在全空间任意一点。** 在完整六维透镜中，无论怎样旋转立方体、怎样选单一锥顶，十二个面锥分区里总有一片直径至少 $1.0909353995$。先用任意四个水平正交单位宽居中条带截取透镜，仍有一片直径至少 $1.0378973373$。两者都超过所需的严格门槛 $1$。

令 $r=\sqrt{3/7}$，$v$ 为任意单位向量，
$$
 L=B_r(0)\cap B_1(rv).
$$
取任意正交标架 $e_1,\ldots,e_6$。普通面锥按 $x-a$ 的绝对值最大坐标及其符号分区。以下甚至允许十二个标记 $\gamma=\pm e_i$ 各带独立偏置，按 $\gamma\cdot x+b_\gamma$ 最大者确定分区。平局可任意指派。所证下界如下，均在原始直径单位下。

| 待分区区域 | 至少有一片的直径下界 |
| --- | --- |
| $L$ | $q_4$ |
| $L\cap\{\|Nx\|_\infty\le1/2\}$，$Nv=0,\ \|N\|_{2\to2}\le1$ | $q_3$ |
| 同一条件，条带宽改为 $0<\eta\le1$，即 $\|Nx\|_\infty\le\eta/2$ | $\eta q_3$ |

其中 $R=2r$，$q_k$ 由
$$
       \sqrt{R^2-q_k^2}+\sqrt{4-q_k^2}=R+2q_k/\sqrt k
$$
唯一确定，且
$$
 1.0909353995<q_4<1.0909353996,\qquad
 1.0378973373<q_3<1.0378973374 .
$$
这里的下界未声称最优。含有表内任一整个区域的保留体也继承相应下界。第二行包括一至五条水平正交单位条带。对一般水平法向矩阵，若 $\|N\|_{2\to2}=\Lambda>1$，取 $N/\Lambda$ 和 $\eta=1/\Lambda$，可得 $q_3/\Lambda$。所以在 $\Lambda\le q_3$ 时仍无严格直径解。

## 如何得到与锥顶无关的见证

1. [长弦及二维面平均](cones.md)。放大两倍后，先在轴线上固定一点 $y$，任取该处获胜的标记 $e$，把一对端点放在 $y+se\pm w$。只要求 $w$ 同时垂直于轴与 $e$，其余坐标严格小于 $s$。无论原锥顶在哪，两个端点都严格归入 $e$。没有条带时，一个四维以上的盒截面顶点就提供长弦。
2. 加条带后，若没有长弦，则辅助多面体每个顶点恰有两个盒等式、一正一负两个条带等式。固定两个盒等式切出的二维面只能由条带正负交替围成。单独使用式 (7) 及 (3)，已有下界 $2\sqrt3/(2+\sqrt2)>1.0146$。
3. [相邻面论证](incidence.md) 把下界推进到 $q_3$。顶点平均的两项分别控制有符号和、无符号和。逼近界限时，每面只能是四边形，全部面合计只能使用一组或两组四元指标。两组时，共用一条特定边的端点迫使同一相邻面采取两种不同符号。只用一组时，沿多面体的边图符号必须不变，又和中心对称矛盾。
4. [所有 $n\ge6$ 的版本](dimension.md) 同时证明两球选点条件和根的唯一性。在 $n$ 维，即使加水平正交单位条带，最大分片直径至少为全透镜直径的 $1-2/n+O(n^{-3/2})$。

具体地，第二行对任意 $1<q<q_3$ 取 $h,s$ 依次略大于 $q/\sqrt3$，于是 $c=\sqrt{q^2-2h^2}$ 略小于 $q/\sqrt3$。式 (3) 允许一个 $0<\lambda<R$。式 (6)、(9) 的其余严格不等式在 $h=s=c=q/\sqrt3$ 处已有严格余量，故小扰动后保持。对 (9)，即使把 $q$ 放大到 $1.038$，三项上界仍分别小于 $1.9982,1.9326,1.9983$。每个 $q$ 产生距离 $q$ 的同片点对，取上确界即可。更窄条带的结论也可直接将第二行的集合关于原点缩小 $\eta$ 倍，透镜凸且含原点，分区偏置随之重标。

## 允许方向误差

对第二行，允许每个分数改为 $g_\gamma\cdot x+b_\gamma$，其中 $\|g_\gamma-\gamma\|\le1/44$，各方向可独立改变。仍有某片直径至少 $1$。在放大后的坐标中取
$$
 q=1,\quad h=0.5775,\quad s=0.632,\quad\lambda=0.211.
$$
式 (3)、(6)、(9) 均严格满足。取 $y$ 处真实获胜的标记 $e$，仍用名义方向作出 $x_\pm$。从 $y$ 到两端的分数增量差至少为
$$
 s-h-\frac2{44}\sqrt{q^2+s^2}>0 .
$$
故两端对新分区也严格同片，距离在原坐标中为 $1$。

## 复算、来源和边界

执行 `python3 -B verify.py | cmp - checked.json`。[程序](verify.py) 用有理数和整数平方根外包围核对根的范围、各严格余量与高维有限分支。对式 (11) 独立穷举 $3^6=729$ 个重数向量，筛后一个全空、六个只有一种符号且出现两次、四个含互补选择。另核对两种四元集情形的 24 种换边要求。[证书](checked.json) 列出七项输入摘要。连续几何的结论由正文推导。

本轮 2026-12-12 R50，母题 `OBJ-EXTERNAL-GEOMETRY-BORSUK-R6-UPPER-BOUND-PRESSURE-20260902`，EM-DVR-3EFD0A，知情 Driver 作者研究，PORTABLE，未独立审查或准入。只研究外部欧氏几何。未领取任务、重做 Gen2 审查、启动 GEO9 正式任务或变动任何状态。

* [Gen1 结果](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_result_records/RS-GEO8-BORSUK-R6-LASSAK-33-COMPRESSION-PRESSURE/RR-68BA014D54542DA7221C.json) 及 [EM-GEO8-4BBDEB 原返回 第 9–10 节](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_returns/GEO8_BORSUK_R6_LASSAK_33_COMPRESSION_PRESSURE_RETURN_20260902.md) 给出四个水平正交居中条带的选择和完整透镜中心固定时的 $10/7$ 平方距离界。本文保留这些结果的范围及归属。[Gen2 任务书](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/GEO8_BORSUK_R6_LASSAK_33_COMPRESSION_PRESSURE_REVALIDATION_GEN2_20260902.md) 与 [发布](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_task_records/RS-GEO8-BORSUK-R6-LASSAK-33-COMPRESSION-PRESSURE/TP2-75A6C3F81E2D094B67CF.json) 仅作来源和范围锚点。
* 前件依次为 [EM-DIRECT-780BBE 的半球证书](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-01_borsuk_r6_shifted_halfball_cube_cone_obstruction.md)、[两条射线的不等长见证](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/BORSUK_R6_AXIS_ASYMMETRIC_WITNESS_20261202_8d1d42ed.md) 和 [轴向区间至约 $[-0.26456,0.469]$ 及小离轴区域](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/BORSUK_R6_GAIN_DISPERSION_AXIAL_EXTENSION_20261202_237f5b36.md)。本文直接按透镜定义证明任意锥顶结论。

本结果不改变 $b(6)$ 的全局界。它约束把保留体整个分成上述十二片的方案。仍可考虑进一步不对称截断、多锥顶或不同法向系统。下一步可检验更小的保留体 $L\cap\{x:\|x-(v\cdot x)v\|\le1/2\}$，它相当于同时采用全部水平居中单位条带。有限收缩矩阵条件无法直接覆盖它。
