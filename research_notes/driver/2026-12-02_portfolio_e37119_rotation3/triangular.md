# 三角晶格的二体最优性向三体势迁移的界限

2026-12-02，前台数学轮巡。母问题为 `MP-OAI090-TRIANGULAR-UNIVERSAL-OPTIMALITY`。此前已保存的结果是三角晶格高斯参考能量的壳层截断误差。本次在外部欧氏平面检验 D 线的二体边际能否决定三体能量，保留原任务的正式执行与审查归属。[最近前沿](https://github.com/awdawmip/enterprise-math/blob/c5f57fcc93416b58e96ddfd845b1d72488835795/research_notes/portable_direct/OAI090_ONHOUR_HEX_SHELL_THETA_TAIL_20261201.md) · [D 线任务书](https://github.com/awdawmip/enterprise-math/blob/f3647b84b1306e2e86b116c104a913d0761d71a1/research_tasks/RS-OAI7-090-D-20261007-6F2A81.md)

公开预印本的主定理给出二体比较。平面局部有限点集按原点中心圆盘计数具有密度一，势 $g$ 是平方距离的非负完全单调函数，则有序异点对的每粒子下能量由单位密度三角晶格达到全局最小值，允许能量为无穷。原文没有分类全部最小构型。以下给出两个可单独核验的外部模型反例，未作原论文的整篇复审或原生 X6 转移。[原文主定理及其能量定义](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex#L46-L76)

## 相同的全部二体位移仍可有不同的三角形计数

取两把六点标尺 $A=\{0,1,4,10,12,17\}$ 与 $B=\{0,1,8,11,13,17\}$。该构造利用 Bloom 的同差谱标尺；新的验证对象是下述二维周期构型和无标号、非退化三角形的读数。对 $S=A,B$ 令 $F_S=S\times\{0,1\}$，$s=\sqrt{12}/40$，$C_S=s(F_S+40\mathbb Z^2)$。每个周期胞的面积和点数均为 12。[Bloom，1977 年原论文](https://doi.org/10.1016/0097-3165(77)90013-9)

两个未缩放基元的有序位移计数逐项相同，均有 93 个位移、总重数 144（含自配对）。平移全部基元差以 $40\mathbb Z^2$，去除自配对并除以 12，即得每点位移测度。两构型因此对每个紧支撑二体势都有相同的单位粒子能量。对任一非负可求和势也成立：周期点型只有有限种，可逐点型截断位移再取极限，中心圆盘边界的比例对固定截断趋零。若非负级数发散，固定截断下界已可任意大。

三边平方升序为 $s^2(1,10,17)$ 的无序三角形，$C_A$ 每胞有 2 个，$C_B$ 有 0 个。第一组的一组未缩放顶点为 $(0,0),(1,0),(4,1)$，另一组由上下两行互换得到。任何跨胞的两点至少相距 $23s>\sqrt{17}s$，所以有限枚举覆盖了这一三角形的所有平移类。按每粒子无序三角形能量归一化，差为 $2/12=1/6$。这一分离也可由光滑非负三体势实现：在无量纲平方边长 $d^2/s^2$ 的 $1,10,17$ 三处各置支撑半径小于 $1/2$ 的光滑凸起，中心值取 1；对三条边的指派求和得到对称势。两组中该变量均为整数，读数与证书完全相同。

```python
from collections import Counter
from itertools import combinations, product

rulers = [(0, 1, 4, 10, 12, 17), (0, 1, 8, 11, 13, 17)]
diffs, triangles = [], []
for ruler in rulers:
    points = list(product(ruler, (0, 1)))
    diffs.append(Counter((v[0]-u[0], v[1]-u[1]) for u in points for v in points))
    def side2(u, v):
        return (u[0]-v[0])**2 + (u[1]-v[1])**2
    triangles.append(sum(sorted(side2(u,v) for u,v in combinations(t,2)) == [1,10,17]
                         for t in combinations(points,3)))
assert len(diffs[0]) == 93 and sum(diffs[0].values()) == 144
assert diffs[0] == diffs[1] and triangles == [2, 0]
```

## 一般光滑非负三体势可改变最优构型

取非负光滑函数 $b$，紧支撑于 $(11/10,6/5)$，并令 $b(2/\sqrt3)=1$。对每个无序异点三元组赋势 $\prod_{i<j} b(|x_i-x_j|^2)$。单位密度方格 $\mathbb Z^2$ 的平方距离均是整数，所以每粒子三体能量为零。单位密度三角晶格的平方距离为 $(2/\sqrt3)(m^2+mn+n^2)$。该区间只含它的第一壳；每点属于六个最近邻等边三角形，每个三角形由三个顶点共享，因此其每粒子三体能量恰为 2。这里采用有限范围势，圆盘边界项占比趋零。此显式正代价说明，即使坚持平移、旋转、点交换不变以及光滑、非负、有限作用距离，针对一般三体势的三角晶格普适最小性也已被反例排除。

对特定三体机制仍须指定实际势及允许构型。若要单靠二体位移复用原比较，首先须使所用三体读数在每个同二体边际类上为常数，还要使降下来的能量满足可用的二体比较条件。第一组例子给出一项所缺的信息，即指定形状的联合三角形频数；该单项只修复这里构造的势。
