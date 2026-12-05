# 平移铺砌的周期秩与带成本的有符号矩提升

原文核至 2026 年 12 月 5 日 UTC。对 OAI155，三维整格的两个独立周期已经足以推出另有满秩周期铺法。对 T6，完整剩余类空间里可以精确计数非奇异解的提升；与指数费用相交后，存在性须另外判定。

## OAI155：两个独立整周期的后果

Meyerovitch、Sanadhya 与 Solomon 的 2025 年期刊论文定理 1.1，给定满射 $\pi:\mathbb Z^d\to\Gamma$、其核的基本域及砖种数 $k$，构造统一的整数缩放 $N$ 和辅助有限图样。对商群中每块包含零的有限砖，构造后的格点多砖铺法集合在归一化后，恰为原铺法集合的逐砖原像再缩放。因而这是对完整格点铺法的编码；欧氏实平移还需图样对齐证明。OAI155 原文第 7 节采用 $\pi(x,y,z)=(x,y,z\bmod Q)$，核由 $(0,0,Q)$ 生成，在构造中同时处理单位立方体增厚后的实平移。有限阿贝尔因子若要保持一个额外循环坐标，需其每个素数的初等分量至多一个循环因子；特别地，循环群直积成为循环群当且仅当各阶两两互素。[商映射定理 1.1](https://arxiv.org/pdf/2211.07140#page=2) · [OAI155 原文第 7 节](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/07-three-dimensions.tex)

Greenfeld 与 Tao 的 2023 年定理 2.1 已证明秩一群 $\mathbb Z\times H$（$H$ 有限）的有限砖组若能铺满周期目标，就有周期解。用周期子群取商，可排除 OAI155 商补集在二维方向上的所有非零周期。进一步核对图方程、堆叠颜色及 R4 对每个原砖铺法的对齐，可排除有限坐标中的短周期，得到每个三维实铺法的精确周期群为 $mQ\,\mathbb Z e_3$。完整论证及原文量词另列一节。[秩一原定理 2.1](https://doi.org/10.1007/s00454-022-00426-4) · [所有铺法的精确周期群](tiling/rank.md)

Greenfeld 与 Tao 的 2025 年定理 1.9 在纯 $\mathbb Z^2$ 上允许任意有限支撑整值核及周期整值目标；存在指示函数解即存在周期指示函数解。若保留非平凡的有限因子，一层含有多个相互耦合的位置，不能把二维纯格的标量定理直接用于这整个系统。2026 年的二维轴平行多边形结果要求区分有限局部复杂度、极小性和代数顶点的不同结论。Demaine 与 Langerman 于 2026 年 11 月修订的三维连通多立方体不可判定定理，处理变化的输入砖及其可铺性。这两个结果的算法量词和 R36 的有效证书界仍照原条件使用。[Greenfeld–Tao 定理 1.9](https://arxiv.org/pdf/2505.06757#page=5) · [二维原文](https://arxiv.org/abs/2610.15785) · [三维修订原文](https://arxiv.org/abs/2610.12392) · [R36 原有证书界](https://github.com/awdawmip/enterprise-math/blob/5ebab46f2257ff539684d3e57faf5b4ed4a0bf96/research_notes/portfolio/2026-12-04_r36/literature/tiling.md)

## T6：六个逆幂余数的精确提升数

Coppersmith、Mossinghoff、Scheinerman 与 VanderKam 的 2024 年期刊论文研究同样大小的两个不交整数多重集，使前 $m$ 个普通幂和相等；理想情形为每侧 $m+1$ 项。这类解可用首一根多项式只相差常数来表达。T6 的筛选量却是单位分母的有符号逆幂和，阶数 $j$ 配模 $p^j$，并且两侧分别限制指数总费用。一份普通 Prouhet–Tarry–Escott 解需经这三项核对才可用于 T6。Wooley 的《A note on simultaneous congruences》定理 1 对同一素数幂模、等数目的整系数方程与变量、雅可比行列式为单位的解给出次数乘积上界。下面按不同模数逐层计算本题的解数。[PTE 原文](https://doi.org/10.1090/mcom/3917) · [Wooley 定理 1](https://www.math.purdue.edu/~twooley/publ/1996%20SIMCON.pdf#page=1)

**局部推论。** 设 $p>6$ 为素数，带符号的整数权重为 $w_1,\ldots,w_s$，给定单位剩余类 $x_i\bmod p$。若至少五个模 $p$ 非零权重所对应的 $x_i$ 两两不同，则对任何首位相容的六个目标 $t_j\bmod p^j$，使下列六个式子成立的有序提升 $(x_i\bmod p^6)$ 恰有 $p^{5s-15}$ 个：
$$
\sum_{i=1}^s w_i x_i^{-j}\equiv t_j\pmod{p^j}, \qquad 1\le j\le6.
$$

首位相容指六式各自模 $p$ 已成立。第 $h$ 位（$1\le h\le5$）写 $x_i'=x_i+p^h u_i$，其中 $u_i\in\mathbb F_p$。只有 $j=h+1,\ldots,6$ 还要多匹配一位，其变化系数是 $-j w_i x_i^{-j-1}$。从指定的互异剩余类中选 $6-h$ 列，提出非零行因子 $-j$ 和列因子 $w_ix_i^{-(h+2)}$ 后即为 $x_i^{-1}$ 上的 Vandermonde 方阵。因此每个目标差都有 $p^{s-(6-h)}$ 个下一位解，五步相乘给出公式。直接以 $p=7$、五个权重全为一、底数 1 至 5 核第一步：穷举 $7^5=16807$ 个下一位向量，得到 16807 个不同的二阶至六阶模 49 输出。

这个计数允许每个变量走遍完整剩余类并记录顺序。对 T6 的 $p=13$ 层，$b=(e+1)/13=13q+r$ 的实际费用是 $e=169q+13r-1$。固定两侧的 $\sum q$ 及各自费用后，绝大部分提升已不可选；相同原子的消去、多重集的无序性以及其余素数的条件也必须分别保留。因此局部提升数解释了为何高阶位单独存在大量解，特定分拆仍需完整预算下的有限核对。R43 处理的是有限整仿射系统的 Smith 因子和自由残差；本题每一位的模同余线性化成立，但其系数依赖已选的单位剩余类，带成本的全局候选仍由逐层计算决定。[冻结 $p=13$ 费用及签名](https://github.com/awdawmip/enterprise-math/blob/152fbe7fca3147669439bf2715a2d8bb648e4a90/research_notes/portable_direct/T6_P13_Q18_EQUAL_FULL_LIFT_JOIN_20261202_b96ab499.md) · [R43 合数模判据](https://github.com/awdawmip/enterprise-math/tree/3d12d9a6ecffcb076ce2f679c99bbf2a4c359b61/research_notes/portfolio/2026-12-05_r43/poincare)
