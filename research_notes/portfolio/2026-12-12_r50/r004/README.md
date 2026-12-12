# R004 · 固定矩阵下的最小分隔状态

同一份内侧矩阵，外部能选哪些列，可以决定切口到底需要多少信息。取 $R=\mathbb Z/4$，两个目标系数和一个公共边界系数。下文的 $36$ 列固定实例有 $129$ 个可达内侧关系。对所有外部掩码，保留原始目标标签需要 **57** 类，只读完整层向量需要 **15** 类，只读修复质量 $\Delta$ 需要 **12** 类。把外侧换成能实现单条任意齐次方程的固定列簇，这三项同时达到 **127** 类。所有数字都按指定切口计。

本轮归属 OBJ-EARLY-BOTTLENECK-REVISIT-20260930，接续 [实名任务](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_tasks/RS-R004-PADIC-TARGET-DEFECT-RESIDUAL-PROFILE-20260930.md) 及其 [TP2-2F73D1BB1AAA29EF4FCD 发布记录](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_task_records/RS-R004-PADIC-TARGET-DEFECT-RESIDUAL-PROFILE-20260930/TP2-2F73D1BB1AAA29EF4FCD.json)。知情研究驱动者 EM-DVR-3EFD0A。证据为作者证明与有限精确计算，未作独立审查。这里使用普通有限模算术，未声称任何原生 BRC 执行、形式任务领取或登记结论。

## 一、观察规则

令 $p$ 为素数，$K\ge1$，$R=\mathbb Z/p^K$，$q=p^K$。固定 $N$ 列矩阵 $A,B$，$B$ 有 $b\ge1$ 行。允许任意开关每列的激活位，$H$ 是被选列。根部接受集、缺陷、层向量和标量为

$$
 \begin{aligned}
 F_H&=\{u\in R^b:\exists x,\ x A_H=u B_H\},\\
 D_H&=(\operatorname{Row}(A_H)+\operatorname{Row}(B_H))/\operatorname{Row}(A_H)
       \simeq R^b/F_H,\\
 c_j(D_H)&=\dim_{\mathbb F_p}p^{j-1}D_H/p^jD_H,\qquad
 \Delta_H=\sum_{j=1}^K c_j(D_H)=\log_p|D_H|.
 \end{aligned}
$$

商同构由 $u\mapsto [uB_H]$ 得到。具名观测保留每个给定 $u$ 的成员资格，等价于保留 $F_H$。完整层观测和标量观测是明确分开的两种较弱输出，并未用较弱输出替换原具名查询。

把列分成内外两侧。有 $w$ 行观测在两侧均有非零项。内侧关系 $M\le R^b\oplus R^w$ 保留 $u$ 与这 $w$ 行的系数，其余内侧观测系数存在量化。在同一矩阵内，若两个内侧掩码对每一个外部掩码的根部输出都相同，就允许在此切口合并。固定输入和旧列可以共用，外部在查询时只接收切口消息，不能另读内侧的当前激活位。

## 二、主要结论

| 问题 | 证明与结论 |
|---|---|
| 任意给定矩阵的最小类 | [两遍算法与资源](machine.md) 先枚举每个节点可达的不同关系，再按父类和兄弟状态从根向叶划分。每条边的最小定长消息同时可达，能给出区分具体原状态的外部掩码。预编译后单列更新需沿树高查表。 |
| 最多要开多少外部列才能区分 | [最短见证](support.md) 若另有 $s$ 条纯外部观测行，具名差异有长度至多 $w+s$ 的见证。标量、全层或给定单层的差异有长度至多 $b+w+s-1$ 的见证。两界均有同一冻结输入内的尖锐族，含无公共行时的退化说明。 |
| 外部只剩一条含单位边界系数的方程 | [具名、层与标量计数](flags.md) 在全部内侧关系可达时，具名类恰为 $P'\subseteq P$ 且 $P/P'$ 循环的子模对。层类数恰为 $\binom{K+2b}{K}$，标量类数恰为 $(K+1)(bK+1)-K(K+1)/2$。另给连续前缀观察的交错条件。 |
| 外部任选两条方程的相容性 | [完整四元组判据](two.md) 在相邻商循环外，还需检查交集长度和一个仅在 $p=2$ 时出现的禁形。例如 $\mathbb Z/4$ 上两次单选都把目标从整个环缩至 $2R$，双选不可能再缩至零。列出的充要条件使用两条独立坐标测试。 |
| 多个开关达到同一阈值 | [精确长度界](threshold.md) 若单选全接受、任两条合选均缩至同一真子模，缩小的商长 $e$，则开关数至多 $p^{K-e+1}$ 且可达。满长 $e=K$ 时，任意非平凡 $k$ 阈值的开关数至多 $p$，可取等。三开关的六个二维面分别可实现仍不充分。 |
| 单方程一位查询能看见什么 | [一位恢复与精确认证](one_bit.md) 每次只问加入一条任选方程后 $\Delta$ 是否严格上升，已能恢复所有目标投影非零的 $M$。用该接口认证 $M=R^{b+w}$ 的确定性最坏最少次数恰为 $(p^b-1+2(p^w-1))/(p-1)$。 |
| 固定稀疏矩阵能否达到通用最坏值 | [显式构造](sparse.md) 用每列至多三个非零、系数仅为 $\pm1$ 的单份冻结输入实现。令 $d=b+w$，内侧 $O(d^2\log q)$ 列，外侧 $O(d\log q)$ 列。三种输出均恰有 $S_q(d)-S_q(w)+1$ 类，$S_q(j)$ 数 $R^j$ 的子模。只换外部列集合就能显著降低最小状态位数。 |

本轮把固定矩阵、固定树上的精确消息大小和更新方式具体化。所得下界不适用于可以任意重读内侧历史的算法。预处理随切口维数可能很昂贵。旧标量与各层的次模、超模反例仍成立。

## 三、一份可完整复现的矩阵

把 $c=(a_1,a_2,h)$ 读作列 $A_i=(h)$、$B_i=(-a_1,-a_2)^\mathsf T$。在 $R=\mathbb Z/4$ 上，取 $R^3$ 中所有非零向量，按 $c\sim -c$ 分组。每组选字典序最小的代表按序作内侧列。$63$ 个非零向量中 $7$ 个等于其负，故共 $35$ 列。外侧仅一列 $c=(1,0,1)$，与内侧同值的列仍有各自独立的激活位。根按 $35+1$ 切开，两侧递归按列数二分。

每个齐次式都与其中一列给出相同核，故所有子模可达。程序既按可达状态编译，也用有限集合直接枚举所有 $129$ 个子模，验证具名输出对恰为循环商旗。这里每个数字均为精确整数。位长指无额外对齐的编码上界，解码表、原矩阵和中间工作空间另见[资源明细](machine.md)。

| 观察 | 指定切口类数 | 该边位数 | 全树合并后转移条目 | 仅转移表输出位 |
|---|---:|---:|---:|---:|
| 具名 | 57 | 6 | 10,554 | 64,146 |
| 全层 | 15 | 4 | 10,470 | 49,128 |
| 标量 | 12 | 4 | 10,464 | 49,110 |

全树合并前有 $719$ 个节点状态、$11148$ 个转移条目。这里没有逐个枚举 $2^{36}$ 个联合掩码。每个子树的原始转移表由所有可达子状态做直积，故覆盖全部激活组合。

## 四、复算、依据和剩余问题

本目录使用 Python 3.10 或更高版本，只有标准库依赖。运行

```sh
set -eu
tmp=$(mktemp -d)
python3 -B verify.py > "$tmp/checks.json"
cmp "$tmp/checks.json" checks.json
python3 -B two.py > "$tmp/two.json"
cmp "$tmp/two.json" two.json
python3 -B threshold.py > "$tmp/threshold.json"
cmp "$tmp/threshold.json" threshold.json
```

[算法](machine.py) · [固定实例构造](fixtures.py) · [复算](verify.py) · [完整输出](checks.json)

- 对 $1048$ 组矩阵直接枚举系数赋值，按满足列的超集汇总真值，独立比对 $5364$ 个节点、$9440$ 个激活掩码下三类输出和最小划分。含 $\mathbb F_2$ 上 $A,B$ 共三行三列、目标行数一或二的全部矩阵。另验 $25176$ 次单列切换、$20025$ 个外部区分见证。
- 对 $30$ 份尖锐族实例核对全部子集。另以 $12$ 组参数直接枚举 $458$ 个子模及 $21482$ 次单方程一位响应，并以最小覆盖搜索验证全空间认证次数。
- 对七份稀疏固定实例检查 $5475$ 组内侧方程程序及 $111$ 组外部程序，直接比对每份经选择列实现的原关系。对四份单外部实例核对完整旗集合。交错公式另验 $19638$ 对指数列及 $126430$ 个截断坐标。

- [双方程枚举](two.py) 和 [判据复算](two.json) 在 $11$ 组参数下用 $7840$ 个关系独立核对 $1558$ 个可实现四元组、$195$ 个高度排除与 $21$ 个二进制排除。
- [阈值程序](threshold.py) 与 [输出](threshold.json) 枚举 $9072$ 个关系，核对 $282$ 个阈值关系的对偶、$492$ 个满长坐标投影和取等构造的 $4364$ 个子式。一般满长上界用到 [Ball 定理 1.7](https://doi.org/10.4171/JEMS/316)，具体适用条件和单位主元论证见[阈值证明](threshold.md)。

既有依据按原作者保留。[EM-EMF6D046-5A2844 的层单调与具名冲突](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_artifacts/mcp/RS-R004-PADIC-TARGET-DEFECT-RESIDUAL-PROFILE-20260930/MCP-c618a61189764f23846a391a08518a1a/9dde2ba825b63d241e20/R004_PADIC_LAYER_MONOTONICITY_NAMED_FUTURE_COLLISION_20261116.md) 给出早期具名反例。worker 6aca19ad73b48191855f3936035e18f4 的[带标记商与两步反例](https://github.com/awdawmip/enterprise-math/blob/cf23bd466389017c860a283132e0f87764a699e1/research_notes/portable_direct/R004_MARKED_QUOTIENT_TWO_STEP_NO_GO_20261202_afbb5a48.md)和[动态分隔关系](https://github.com/awdawmip/enterprise-math/blob/c2d560c9b23b1c9d2486f9ef77fe796802808e00/research_notes/portable_direct/R004_SEPARATOR_RELATION_DYNAMIC_DEFECT_20261202_3f38023f.md)建立系数核与精确连接。EM-DVR-DEBB5E 的[通用外部分类](https://github.com/awdawmip/enterprise-math/blob/c76f44f875b2de773d16644e50ed5eb14b0e333d/research_notes/driver/2026-12-03_r004_separator_context_minimality_3f7551c2.md)给出任意外部齐次上下文的类数和图族下界，明确留下固定输入情形。标准有限模结构、循环核交错、确定性状态最小化和矩阵消去方法均按已有数学使用。本轮主张限于它们在上述接口中的具体结论。

下一步可问，在 $K>e$ 且 $2<k<t-1$ 时，怎样准确刻画 $t$ 个开关实现 $k$ 阈值的最大长度。另一个实际问题是在不先列出全部可达关系的前提下，按最小类数控制编译时间。
