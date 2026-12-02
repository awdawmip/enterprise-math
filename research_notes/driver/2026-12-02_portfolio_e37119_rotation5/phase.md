# W59A 内相位完成的双端口时钟判别

2026-12-02，EM-ISSUE-1159-INTERNAL-PHASE-COMPLETION。独立巡研局部推导，尚待独立审核。结论适用于前任已分类的有限正有理加权线，以及下述显式时钟观察者。

## 冻结来源和新增问题

任务 W59A-NATIVE-NORMALIZATION-CLOSURE-20260909，发布 TP2-93D3E62DA555016FCCAB，要求从保留六轴、复合路径、三元闭合来源和时间次序的原生规则推出有限传递及其绝对尺度。冻结的完成根随尺度按 √c 变化。2026-11-17 的带标签跳序证书和 EM-ENTERPRISE-9C9163 在 2026-12-01 的推导已经给出相邻绝对往返质量 c²、归一方向份额和完整对角相似族。本轮询问只读取两个可见端口的相对首返质量，是否也有尺标信息，以及尺标究竟从何而来。[冻结任务](https://github.com/awdawmip/enterprise-math/blob/327685fa89ff612c1001813a182ebfc4b7f04451/research_tasks/W59A-NATIVE-NORMALIZATION-CLOSURE-20260909.md) · [完成根 §6](https://github.com/awdawmip/enterprise-math/blob/5c78f2b1eaf71f4bc362d5dce0b375942bf8286d/research_notes/WALLIS_SINE_POSTERIOR_CERTIFICATES_20260909.md) · [12月1日精确前沿及11月17日原件索引](https://github.com/awdawmip/enterprise-math/blob/9f0185074f311a732ab2eac4f4ab396446b497ae/research_notes/portable_direct/W59A_ONHOUR_BRC_DIRICHLET_GAUGE_20261201_e56cb7c7.md)

**有限命题。** 选前任族的 M=5，Dirichlet 杀死边界 0、5，内部点 1、2、3、4。令 c>0、−1/4<d<1 为有理数，r_i=1+(i−1)d。相邻有向正质量为 T_ij=c r_j/r_i；包括杀死出口时每个内点总出量 2c。原有共同容量比例 m 已经消掉。取有理每步权标 ρ>0，x=ρc，0<x<1。只在四内点保留 W_ij=ρT_ij 的相邻项，其他项为零。将 1、4 声明为不同可见端口，2、3 为隐藏状态。K_ab 为从 a 首次正步再到可见集合、落在 b 的所有留域路径的总质量。端口 1、4 均属于原线的内部，并非杀死边界。仅此质量读出的 Schur 消元遵循项目 WBRC-T30 的类型和隐藏块稳定条件。[端口正质量契约 §§2、6](https://github.com/awdawmip/enterprise-math/blob/327685fa89ff612c1001813a182ebfc4b7f04451/definitions/ENTERPRISE_BRC_RECURRENT_PORT_FOUNDATION_20260903.md)

写 D=diag(r_i)，则 W=D⁻¹(x Adj)D。消元后只剩端口共轭 D_B。在 d=0 坐标中隐藏块 H 的两条边权均为 x，隐藏星为 [[1,x],[x,1]]/(1−x²)，两侧接线矩阵均为 xI。故按端口 1、4 排列，

    K = x²/(1−x²) [[1, x r₄/r₁], [x r₁/r₄, 1]].
    J = (K₁₄ K₄₁)/(K₁₁ K₄₄) = x².

即使报告值为 K′_ab=u_a K_ab v_b，其中入、出端各自校准都未知且为正，J 仍相同。逐行归一也属于此情形。这是正二阶矩阵在独立行列乘数下的完整不变量。将第一行和第一列同时缩放为 1 后，右下角唯一余量为 1/J，即得逆向结论。于是这类边界观察者恰好区分 x，自身无法分离 c 与 ρ。对任意正有理 t，(c,ρ) 与 (tc,ρ/t) 给出相同 W。这里仅断言正有理尺度全体可作此变换，原生物理尺度群仍待确定。

## 有标定时钟和纯跳序的精确分界

在外部连续时间生灭链模型中把 T 看作速率，并记录到达一个可见端口前各次停留的总时间 τ，选外部已标定拉普拉斯频率 s>0。每次停留服从 Exp(2c)，故累计折扣 exp(−sτ) 给每步的矩阵因子 T_ij/(2c+s)。到首次命中可见端口即停止，杀死算失败。文献的 stopping-time 路径乘积以跳出速率和指数停留为输入，区分它和带末端停留的占据量。代入 ρ=1/(2c+s) 得

    J(s) = [c/(2c+s)]²,     c = s √J(s)/(1−2√J(s)),    0<J(s)<1/4.

已标定 s 时，一次双端口相对读数确定 c。只知跳序对应 s=0，J 恒等于 1/4；若 s 的单位也未知，(c,s) 同比缩放，读数只确定 c/s。在这个子族内 x≤1/2，隐藏星总存在，完整四状态链也稳定（与均匀四内点线对角相似，其无折扣跳链可在四步内以正概率从任意状态到达杀死端点）。一般 0<x<1 只保证本命题所取的隐藏块稳定。公开原文用于停时路径权公式；四点双端口的交比和可辨识逆式由上面的 Schur 运算给出。[Philippe Flajolet、Fabrice Guillemin，作者原文 §1，命题 2、式 (1.5)、(1.10)](https://algo.inria.fr/flajolet/Publications/RR-3667.pdf) · [期刊版，Advances in Applied Probability 32 (2000), 750–778](https://doi.org/10.1239/aap/1013540243)

## 可复核计算

下段在项目根目录下使用 PYTHONPATH=src python 运行。实际调用已有 recurrent_port_signature，端口模块和所依赖的有限递归模块与固定源的 Git blob 分别相符，为 24a7fd37e274c067eaf560036f51fae80baa1644 和 4e6b3132580e3cd70a20a0d8bd4d28792b961afb。三个尺度、三个 d、三个外部频率共 27 格，每格检验四项 Schur 矩阵、独立端口乘数、相同比例时钟的不可分性以及有标定时的反演。其中 c=3/2、s=1、d=1/4 实得 K=[[9/55,189/1760],[27/770,9/55]]，J=9/64。[固定实现](https://github.com/awdawmip/enterprise-math/blob/327685fa89ff612c1001813a182ebfc4b7f04451/src/enterprise_math/brc_recurrent_ports.py)

```python
from fractions import Fraction as F
from itertools import product
from math import isqrt
from enterprise_math.brc_recurrent_ports import recurrent_port_signature

def run(c, s, d):
    r = tuple(1 + i*d for i in range(4))
    x = c / (2*c + s)
    w = [[x*r[j]/r[i] if abs(i-j) == 1 else 0 for j in range(4)]
         for i in range(4)]
    return recurrent_port_signature(w, (1, 2)).effective_matrix

def cross(k):
    return k[0][1]*k[1][0]/(k[0][0]*k[1][1])

for c, d, s in product(map(F, ("1/3","1","3/2")),
                       map(F, ("-1/5","0","1/4")),
                       map(F, ("0","1","5/3"))):
    k = run(c, s, d)
    x = c/(2*c+s)
    a = x*x/(1-x*x)
    h = 1+3*d
    assert k == ((a,a*x*h),(a*x/h,a))
    calibrated = [[(i+2)*k[i][j]*(j+5) for j in range(2)] for i in range(2)]
    j = cross(calibrated)
    assert j == x*x and run(3*c, 3*s, d) == k
    if s:
        root = F(isqrt(j.numerator), isqrt(j.denominator))
        assert root*root == j and s*root/(1-2*root) == c
    else:
        assert j == F(1,4)
sample = run(F(3,2), F(1), F(1,4))
assert sample == ((F(9,55),F(189,1760)),(F(27,770),F(9,55)))
print("27 parameter cells verified", sample, cross(sample))
```

## 原生接口与下一点

本轮实际运行项目有限正有理 BRC 端口质量实现。指数停留、绝对频率 s、端口对应的物理三元事件尚无本轮查明的原生来源。项目 P000 要求保留有序原生步、分支身份、重数、来源及三元闭合；仅取 K 只在给定总质量观察下有效。下一步在有正式出处的原生三元事件中核对是否同时存在两个不同可见端口、四个内点的传递方图，以及独立于 c 的步权或时钟。若只给事件先后顺序，本例已经给出所有 c 的同读数见证。若时钟不是指数停留，须先按原生停留律重新推导每步因子。[P000 §§4–6](https://github.com/awdawmip/enterprise-math/blob/327685fa89ff612c1001813a182ebfc4b7f04451/definitions/P000_DISCRETE_DIRECTION_TRIADIC_BALANCE_20260905.md)

同轮 NATIVE_TRISECTOR_FOUNDATION_GENERATIVITY 的已读前沿在固定壳的 S₃ 标架轨道上观察标量模 q 的纤维及间隔，参数与操作中没有这里的端口转移、停留时间或边权。两线共同使用观察等价性的表述；这两个冻结切片之间尚无保持两端口转移及独立钟标的映射，保留各自研究线。[三分生成性 12月2日原件](https://github.com/awdawmip/enterprise-math/blob/eac090c760ece344b7319be6cca097b997a3be4b/research_notes/portable_direct/2026-12-02_r2_trisector_residue_fibre_gap_7a61bb1a.md)
