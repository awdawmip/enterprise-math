# 全部水平条带相交后，轴平行分区的精确最优直径

R50，2026-12-13，母题 `OBJ-EXTERNAL-GEOMETRY-BORSUK-R6-UPPER-BOUND-PRESSURE-20260902`。知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者研究，外部欧氏几何，未独立审查或准入。

[前稿](../cube_lens/README.md)末尾提出把所有水平居中单位宽条带同时加到六维透镜上。其交就是水平半径为 $1/2$ 的实心柱体。对该问题，**若正交标架的一轴平行透镜轴，可完整求出最小可能的最大分片直径和唯一的最优参数**。即使独立调节十二个偏置，最优直径仍大于 $1$。平行轴附近和体对角线附近也可给出严格障碍。

| 分区约束 | 单位宽时最优直径，两端为严格界 | 可实现所有片直径 $<1$ 的宽度 |
| --- | --- | --- |
| 任意单一锥顶，标架一轴平行 | $(1.00434929,1.00434931)$ | $0<\rho<\rho_0$ |
| 十二个独立偏置，标架一轴平行 | $(1.00405497,1.00405500)$ | $0<\rho<\rho_1$ |

其中
$$
 0.9953375838<\rho_0<0.9953375839,\qquad
 0.9956820540<\rho_1<0.9956820541 .
$$
等号处最优直径恰为 $1$。**在 $\rho_0\le\rho<\rho_1$ 内，独立调节偏置可以实现严格直径条件，移动一个锥顶则做不到。** 这些结论给出该截断区域自身的分片性质，未证明可把任意直径一集合纳入这一较窄区域。

[最优性和唯一性证明](optimum.md) · [方向误差及体对角线](tilt.md) · [精确复算](verify.py) · [结果](results.json)

## 坐标与精确公式

原透镜为 $L=B_{\sqrt{3/7}}(0)\cap B_1(\sqrt{3/7}\,v)$，$v$ 是任意单位向量。原坐标加全部水平单位法向、宽 $\rho$ 的居中条带，相当于
$\|x-(v\cdot x)v\|\le\rho/2$。以下**所有坐标和偏置都放大两倍**，于是写

$$
 R=\sqrt{12/7},\qquad x=zv+u,\quad u\perp v,\qquad
 C_\rho=\{x:\|x\|\le R,\ \|x-Rv\|\le2,\ \|u\|\le\rho\}.
$$

每点按 $\gamma\cdot x+b_\gamma$ 最大值的标记分片，平局任意。标记是六个正交单位向量的正负两个方向。普通面锥取 $b_\gamma=-\gamma\cdot p$，$p$ 为锥顶。所报直径均除以二，恢复原题单位。

设 $0.98\le\rho\le1$，令

$$
 a=R-\sqrt{4-\rho^2},\qquad b=\sqrt{R^2-\rho^2},\qquad
 c=(a+b)/2,\qquad U=(b-a)/2,\qquad h=\rho/\sqrt5 .
$$

在整个区间 $a\le z\le b$，水平截面恰是半径 $\rho$ 的五维球。写 $t=z-c$。定义
$$
 x_0=U-h,\qquad
 x_1=\frac{\sqrt{20U^2-4h^2}-4h}{5},\qquad
 \delta=x_0-x_1 .
$$
即 $x_1$ 是方程
$$
                    x_1^2+4(h+x_1)^2=4U^2                          \tag{1}
$$
的唯一正根。对标架含 $v$ 的两种分区，所求最优直径恰为
$$
 D_0(\rho)=\tfrac12\sqrt{4\rho^2+x_0^2},\qquad
 D_1(\rho)=\tfrac12\sqrt{4\rho^2+x_1^2}.
$$

* 单锥顶的唯一最优点为 $p=cv$。
* 独立偏置的唯一最优解在加减公共常数后为所有水平偏置零、竖直方向 $b_v=-c-\delta,\ b_{-v}=c-\delta$。相对于最优单锥顶，两个竖直分数同时降低 $\delta$。在 $\rho=1$ 时，$c$ 约为 $0.2112054$，$\delta$ 约为 $0.0064421$。

旋转水平标架、调换标签名称不属于这里的参数唯一性。对固定标架，任意平局规则下结论一致。$\rho_j$ 是 $D_j(\rho)=1$ 在 $[0.98,1]$ 内的唯一解。结构和单调性证明见[正文](optimum.md)。

## 任意标架的部分结论

在 $\rho=1$ 时，用标架写出 $v$ 的坐标。若 $v$ 到某个带符号坐标轴单位向量的欧氏距离至多 $1/40$，则任意独立偏置的最大分片直径严格超过 $1.0001$。若到任一个体对角线单位方向 $(\pm1,\ldots,\pm1)/\sqrt6$ 的欧氏距离至多 $1/100$，则严格超过 $1.005$。这些是[带余量的下界](tilt.md)。还没有得到对中间所有取向的统一结论。

## 锚点与复算

* [GEO8 原返回](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_returns/GEO8_BORSUK_R6_LASSAK_33_COMPRESSION_PRESSURE_RETURN_20260902.md) 第 2、9、10、13 节及 [EM-GEO8-4BBDEB 的原记录](../../../../research_result_records/RS-GEO8-BORSUK-R6-LASSAK-33-COMPRESSION-PRESSURE/RR-68BA014D54542DA7221C.json) 保留原结论、归属与适用范围。未执行 [GEO8 Gen2](../../../../research_tasks/GEO8_BORSUK_R6_LASSAK_33_COMPRESSION_PRESSURE_REVALIDATION_GEN2_20260902.md) 或 [GEO9](../../../../research_tasks/GEO9_BORSUK_R6_ATOM_SPLITTING_5D_UCS_CONSTRUCTION_20260909.md) 正式任务。
* [R50 透镜先稿最后一段](https://github.com/awdawmip/enterprise-math/blob/304e1fe9ca83162f30ee9043bbe4cf1045dbb7fc/research_notes/portfolio/2026-12-12_r50/cube_lens/README.md) 提出全水平条带交问题。有限水平收缩矩阵给出的保留体比这里更大，对较大区域的直径下界不能直接缩小到本稿区域。
* 一般的 $7\le b(6)\le33$ 界不变。未把这里的欧氏坐标解释为原生 X6 结构。下一步可对中间取向先解 $v$ 只含两个非零坐标的族，保留全部偏置自由度。

本目录仅用 Python 3.10 以上标准库。用有理区间和整数平方根复算端点、单调性余量、两个临界宽度以及倾斜标架的四个见证。

```sh
python3 -BI -S verify.py | cmp - results.json
```
