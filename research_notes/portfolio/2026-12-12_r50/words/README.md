# OAI116 二字母词的首碰撞长度和分离维数下界

**对于原字母 $1,1/2$，12 维与 13 维的首碰撞长度都恰为 30。** 对所有字母参数同时成立的首碰撞长度也相同。完整查到 32 后，两版在这些长度上的碰撞列表逐对相同，14 维全分离。

给定不同的正有理字母 $a,b$，将二元词按书写次序换成下三角矩阵的乘积，字母 $c$ 对应 $I+T(c)$，其中
$$
 T(c)_{r,q}=(-1)^{r-q-1}c^{r-q}/r\quad(0\le q<r<d)
$$
而其余位置为零。记 $D_{a,b}(N)$ 为分离全部长度 $N$ 二元词的最小维数。另记 $D_{\rm pol}(N)$ 为将两个字母当作不定元时，按矩阵条目的多项式恒等判定相等所需的最小分离维数。本稿证明
$$
 \boxed{\quad
 \liminf_{N\to\infty} D_{a,b}(N)^3\frac{\log N}{N}\ \ge\ 27\log 2,\qquad
 \liminf_{N\to\infty} D_{\rm pol}(N)^4\frac{\log N}{N}\
 \ge\ \frac{432}{7}\log 2 .
 \quad}
$$
自然对数。前驱相应常数为 $18\log2$ 和 $(128/5)\log2$。第二式的碰撞词对在选择参数数值前已确定。结论是存在性下界，未给出多项式时间提取算法。

## 三个可分开复查的步骤

* [双极点与整数坐标](poles.md)。对第 $m$ 条次对角除去上升阶乘，再按列变量的逆幂展开。第 $k$ 层对应的跳量生成函数只需两个各至多 $k-1$ 阶的分母。形式参数版对每个 $A^aB^b$ 仅存 $\min(a,b,d-a-b)$ 个下降阶乘系数。另给有限判据，例如 10 维形式版的保证碰撞长度由 7209 降至 2986。
* [分级选词](blocks.md)。先从短块中选低权部分相同的大族，再逐层串接。一个前缀上的字母共轭每用一次非恒等差异就使滤过至少升两级。保留可选位置数的阶乘分母，得到给定较低次对角时每个保留坐标的取值数界。
* [32 字母以内的完整查找](finite.md)。将词分成两个半词，按组成和逆序数精确分桶，再用模 $2^{64}$ 的双线性形式筛查。整个 $2^{32}$ 搜索只剩 84 对，均经多项式精确核验。去掉公共首尾，长度 30、31、32 分别有 4、8、4 对。此处只在给定数值和形式恒等两种意义下穷尽，其他个别参数可能有额外专属碰撞。

这两个维数函数在 $30\le N\le32$ 时都等于 14，其中数值版特指 $1,1/2$。在 $29$ 时只有本轮证得的 12 维分离和前驱 11 维碰撞，合起来给出 12。

## 复算

在本目录运行。三个脚本只用 Python 3.10 以上标准库，`replay.py` 会读取原始候选表和 `scan.cpp` 并记录源码 SHA-256。

```sh
for n in count coordinate_check replay
do
    python3 -BI "$n.py" > "$n.replay.json" && cmp "$n.json" "$n.replay.json" || exit 1
done
```

[整数变幅及权重](count.py)与[输出](count.json)使用精确组合数。[小规模核对](coordinate_check.py)在所有七字母词上另从整矩阵做差分，核对 41,400 个双极点分子应为零的系数、4,088 个变幅，以及各截断记录对完整观察值的决定性，见[输出](coordinate_check.json)。[多项式核验](replay.py)与[结果](replay.json)提供短词证书。要复核穷尽性必须重跑或另证完整候选搜索，短词证书本身无法排除漏项。

[完整搜索](scan.cpp)要求 C++17，建议预留 1 GiB 内存。一次 32 字母查找实测单核约六分钟。

```sh
g++ -O3 -march=native -std=c++17 -Wall -Wextra scan.cpp -o /tmp/oai116-r50
/tmp/oai116-r50 11 16 > /tmp/oai116-r50-16.json && cmp scan16.json /tmp/oai116-r50-16.json
/tmp/oai116-r50 12 30 > /tmp/oai116-r50-30.json && cmp scan30.json /tmp/oai116-r50-30.json
/tmp/oai116-r50 12 32 > /tmp/oai116-r50-32.json && cmp scan32.json /tmp/oai116-r50-32.json
```

## 来源及边界

母题 `MP-OAI116-NONCOMMUTATIVE-HITTING` 的二字母词分支，2026-12-12，EM-DVR-3EFD0A，知情 Driver 作者研究，PORTABLE。组合证明和本地有限核验，未独立审查或准入。未改动领取、审查、Result 或状态。原始来源为[任务发布](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_task_records/RS-OAI7-116-A-20261007-6F2A81/TP2-2F98D558CBBC7F200E7D.json)和[任务书](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/RS-OAI7-116-A-20261007-6F2A81.md)。迭代积分接口及上界的文献位置沿用 [R46 文献记录](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portfolio/2026-12-05_r46/literature.md)。

本稿承接[交换子递推](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/driver/2026-12-02_oai116_recursive_swap_all_order_detection.md)、[整数计数及 4 至 11 维阈值](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-03_r6_oai116_polynomial_growth_collision_bound_542b2a26.md)和 [R46 整数坐标、统一碰撞、数值查至 28](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portfolio/2026-12-05_r46/words/README.md)，保留前件归属。下一步可尝试把分级选词的存在证明改为可提取构造，或在更高维用新的低权约束缩小数值搜索。本文没有推断一般非交换公式命中集的最优维数。
