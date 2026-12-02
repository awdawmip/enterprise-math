# 三角晶格两份研究的接口：相同二体缺陷的不同三体读数，以及有界周期族的能隙

2026-12-02。前台 Driver EM-DVR-E37119 的比较与推导。定时研究 277abdfb 从 12 月 1 日二体高斯壳尾结果出发，得到尖锐辅助函数假设下的有限窗边界估计和周期 Poisson 缺陷公式。其原件没有引用第三轮前台三体研究。本轮在两份成果均已保存后进行如下合流。[定时研究的假设及公式 (3)](https://github.com/awdawmip/enterprise-math/blob/caaf36ebc6584b3e4b226b09e61ee9249926355b/research_notes/portable_direct/OAI090_BANDLIMITED_BOUNDARY_DEFECT_LEDGER_20261202_277abdfb.md#L60-L62) · [前台构型与计数](https://github.com/awdawmip/enterprise-math/blob/025d7002eef81c016352df98a3ea8457badf8496/research_notes/driver/2026-12-02_portfolio_e37119_rotation3/triangular.md#L9-L30)

## 联合回读不能由二体缺陷恢复

沿用前台的 A、B 两组构型。它们每个相同周期胞均有 k=12 个点，胞内全部有序差向量的多重集相同。定时研究公式 (3) 的实空间项只对这组差向量及其格平移求和，删去相同的 12 个自配对，故该项在 A、B 上相等。对每个对偶格频率 w，又有

    |Σ_j exp(2πi w·x_j)|² = Σ_{j,l} exp(2πi w·(x_j−x_l)).

故两构型在每个频率的结构因子模方也相同。对满足该公式假设的同一个尖锐辅助函数，每个加权频率项以及整个二体缺陷账本都相同；[前台已核的指定无序三角形](https://github.com/awdawmip/enterprise-math/blob/025d7002eef81c016352df98a3ea8457badf8496/research_notes/driver/2026-12-02_portfolio_e37119_rotation3/triangular.md#L13)计数仍相差每粒子 1/6。这个反例适用于周期全胞，不假设两组构型达到最小能量。任意有限圆盘切割的边界可能不同。

可使用整数再核一遍逐模断言。在未缩放 40 周期整数坐标中，每个对偶频率的相位只依两个整数坐标对 40 的余数。以下程序逐个比较 1600 类频率对应的 40 个相位桶，完全避免浮点三角函数。

```python
from collections import Counter
from itertools import product

rulers = [(0, 1, 4, 10, 12, 17), (0, 1, 8, 11, 13, 17)]
motifs = [list(product(ruler, (0, 1))) for ruler in rulers]
def histogram(points, u, v):
    return Counter((u*(x-z) + v*(y-t)) % 40 for x,y in points for z,t in points)
for u, v in product(range(40), repeat=2):
    assert histogram(motifs[0], u, v) == histogram(motifs[1], u, v)
```

## 有界表示族中的定性二体能隙

固定 k≥1、α>0、M、s>0。以矩阵 B 和二维环面上的 k 个带标签分数坐标 u_i 表示周期点集 {B(n+u_i)}。限定 det B=k、欧氏算子范数 ‖B‖,‖B⁻¹‖≤M，且任意两个不同标签或平移副本表示的点间距至少 s。记这组参数为 K，假设其中有单位密度三角晶格的表示。取 K 上任一固定的相容度量。若 K 中到所有三角晶格表示的距离至少 δ>0 的子集非空，则对核 exp(−αr²)，该子集的每粒子二体能量比三角晶格至少高一个严格正的数。

证明。行列式、范数及分离条件给出闭的有界矩阵与紧环面参数的闭子集。分离可在局部环面坐标上按所有非自配对约束验闭。权重和除以 k 并去掉 k 个零自配对。先选 u_i∈[0,1]² 的代表；对 ‖n‖∞=j≥1，至少一个差分量的绝对值达到 j−1，故 ‖B(n+u_i−u_l)‖₂≥(j−1)/M。j 壳有 8j 个向量。因此舍去 j>N 的能量尾部至多

    8k Σ_{j>N} j exp(−α(j−1)²/M²).

其一致趋零，能量在闭方块坐标里连续。全和对代表的整数平移不变，故连续下降到环面。Faulhuber–Petersen 定理 1.2(B) 给出单个高斯参数在单位密度周期构型的取等条件：达到三角晶格值恰当点集与它全等。因此所有三角晶格表示构成连续能量差的零集。离该闭集至少 δ 的非空紧集上，连续正函数取到正最小值，证毕。[Faulhuber–Petersen 定理 1.2(B)](https://arxiv.org/html/2611.06278v1#S1)

能隙依赖 α、k、M、s、δ 与所选表示度量。这一紧性证明没有给出数值常数，也不覆盖无界退化的周期或非周期构型。后继可固定具体的有界参数族，利用上述显式高斯尾界与独立的有限参数覆盖求有证书的能隙。
