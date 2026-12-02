# 三维平移铺砌：将最后一步的刚化开销降至 64，并界定非周期拼装的格点刚性

2026-12-02。外部整数格及欧氏空间模型中的前台研究笔记，作者自查。项目母问题为 `MP-OAI155-APERIODIC-TRANSLATIONAL-TILING`。本次使用 D 线已保存的数学接口，未承担该任务的正式执行或独立审阅。[项目任务](https://github.com/awdawmip/enterprise-math/blob/6f8c59e9ece55e8cb5e85e176bc236229ceb02d8/research_task_records/RS-OAI7-155-D-20261007-6F2A81/TP2-2FEFB81DBDDBC6D4D0ED.json) · [12 月 1 日原作者的前沿](https://github.com/awdawmip/enterprise-math/blob/52af8dc1544a65599fe7c0932f6871d644307c0a/research_notes/portable_direct/2026-12-01_r1_oai155_explicit_rigid_transversal_and_period_lift.md)

## 文献已经解决了哪一步

Greenfeld–Tao 在充分高维构造了反例，并用带有限阿贝尔因子的铺砌问题编码 Sudoku 约束。OpenAI 的 2026 年三维预印本把有限部分控制为循环群，构造了在整数格上可铺但没有满秩周期铺法的三维有限单砖。它的单位立方体加厚也以平移几乎处处铺满实空间，排除了任意实平移向量组成的满秩周期铺法。本文沿用原文第 7 节的商群、代表集 $U$、两类小构件及刚性证明。以下改进针对最后一步开销及非满秩周期场景；“满秩”在这里关系到三个独立周期，允许个别方向仍有周期。[Greenfeld–Tao，Annals of Mathematics](https://annals.math.princeton.edu/2024/200-1/p05) · [OpenAI 预印本](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/paper.pdf) · [第 7 节正文](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/07-three-dimensions.tex)

## 一份可重验的四阶证书

原文需要在每个模 $m$ 的三元剩余类 $v$ 中各选一点 $t(v)$，使删去 $t(0)$ 后的集合 $T_*$ 的差集覆盖 $[-m,m]^3\cap(\mathbb Z^3\setminus m\mathbb Z^3)$。12 月 1 日笔记给出 $m=5$ 的显式解，并记录了当时 5,000 个种子搜索均未找到 $m=4$。本轮取 $m=4$，按 $i=16x+4y+z$ 对 $v=(x,y,z)\in\{0,1,2,3\}^3$ 排序。下面每个八进制位 $a_i$ 的低位至高位依次给出三维二进制向量 $h(v)$，令 $t(v)=v+4h(v)$。

```text
0571073125054001037043065231414226327663476723504661553465211662
```

证书由搜索取得，对它的复核无需重放搜索。63 个保留点对 702 个有向必需差向量全部给出见证，最小、最大出现次数分别为 1 和 11。实际以有序点对计数及逐偏移查询点集两种算法核对了每个数。以下 Python 可直接复核。

```python
from collections import Counter
from itertools import permutations, product

digits = "0571073125054001037043065231414226327663476723504661553465211662"
points = {
    tuple(v[j] + 4 * ((int(digits[i]) >> j) & 1) for j in range(3))
    for i, v in enumerate(product(range(4), repeat=3)) if i
}
needed = {d for d in product(range(-4, 5), repeat=3) if any(a % 4 for a in d)}
counts = Counter(tuple(a-b for a,b in zip(x,y)) for x,y in permutations(points, 2))
assert len(digits) == 64 and len(points) == 63 and len(needed) == 702
for d in needed:
    via_lookup = sum(tuple(a+b for a,b in zip(x,d)) in points for x in points)
    assert counts[d] == via_lookup > 0
assert (min(counts[d] for d in needed), max(counts[d] for d in needed)) == (1, 11)
```

由原文的逐剩余类不交性，最终离散砖的体素数恰为 $64|U|$，前一显式构造是 $125|U|$。这里固定同一输入 $U$，只计算最后的刚化步骤。$m=2$ 时，仅余七点，至多有 $7\times6=42$ 个有向非零差，而所需差有 $5^3-3^3=98$ 个，所以任何代表选法均不可能。$m=3$ 是当前界之间唯一剩下的整数。

## 全周期假设之外的对齐判据

设原文的两类有界构件 $c+\Omega_{\iota(c)}$ 几乎处处铺满 $\mathbb R^3$，中心集为 $C$。依原文引理 7.4 的局部差集论证，两个不同中心只要无穷范数距离至多 $m$，其差必属于 $m\mathbb Z^3$。这个步骤只用共同部分和两块不能正体积重叠。故辅助立方体 $Q_c=c+[-m/2,m/2]^3$ 内部互不相交。两类真实构件与 $Q_c$ 的体积均为 $m^3$。记 $G=\mathbb R^3\setminus\bigcup_c Q_c$，局部有限性使 $G$ 为开集。

**任意拼装的统一空洞界。** 写 $B_R(y)=y+[-R,R]^3$。取 $D=m/2+\max_{i=0,1}\sup_{x\in\Omega_i}\|x\|_\infty$。对任意中心位置 $y$ 及 $R>D$，每个接触 $B_{R-D}(y)$ 的真实构件所对应的辅助立方体都完整落在 $B_R(y)$。这些真实构件的体积之和至少是内部盒的体积；对应辅助立方体的体积之和相同且内部互不交。因此
$$
|G\cap B_R(y)|\le (2R)^3-[2(R-D)]^3 .
$$
右边与 $y$ 无关。取所有平移中的最大体积分数再令 $R\to\infty$，可知空洞集合 $G$ 的上 Banach 体积密度为零。此估计量度的是空洞所占体积；它没有给非对齐中心的计数密度上界。

**重复拼装的网格结论。** 若拼装在平移下具有重复性，即每个有界局部图样的精确复现位置相对稠密，则 $C=c_0+m\mathbb Z^3$。证明：若 $G$ 非空，选取闭包仍落在 $G$ 中的正半径小球。球附近一个有限窗口内的中心图样足以决定这个空洞，因为远于 $m/2$（无穷范数）的中心无法覆盖相应点。重复性使等半径空球的中心相对稠密。在任何足够大的盒中，可分割出数量正比于 $R^3$ 的互不相交的固定边长大子盒，并各在远离边界的内盒中找到一个这样的空球。这给出正的体积分数，与前式矛盾。所以辅助立方体覆盖全空间。它们局部有限，交叠图连通；沿交叠边应用局部差集约束，所有中心同属一个格陪集。缺一个格点就会漏掉其立方体内部，故陪集完整。有限局部复杂性本身不给出所需的重复性。

**商群提升的分组条件（12 月 2 日更正）。** 对任意自由混拼，上段的重复性证明只给出中心集 $C=c_0+m\mathbb Z^3$。要把原单砖的平移集写成 $c_0+m\pi^{-1}(\bar A)$ 并推出商群铺法，还需原单砖与代表集 $U$ 的固定分组。定时研究沿同一 $m=4$ 证书证明：有此分组时，等体积打包替换可对每个原单砖铺法给出完整格点对齐，无须重复性；一般自由混拼的判定仍开放。[分组的使用及商群提升](https://github.com/awdawmip/enterprise-math/blob/fbd9be65fb21532c2fc640012470b7747d27ca08/research_notes/portable_direct/2026-12-02_r4_oai155_equal_volume_packing_rigidity_0385f57c.md#L29-L49)
