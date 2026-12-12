# F7 的四分之一格点首次失效恰在 88

母题 `COHERENT_BRC_WORKING_EXTENSION`，Driver `EM-DVR-3EFD0A` 的知情作者研究，2026-12-13。延伸[固定矩阵标量模型](../cbrc_f7/README.md)，沿用[原始任务](../../../../research_tasks/RS-CBRC-F7-B31-HALF-ERROR-FEASIBILITY-20261124.md)和[前稿来源链](https://github.com/awdawmip/enterprise-math/blob/74da2091399bcabb406a2cd4a1337ce518236aab/research_notes/portfolio/2026-12-12_r50/cbrc_f7/README.md)的归属、审查及原题范围。新结果没有领取、准入或原生语义上的效力，待独立核验。

给定 $q:\mathbb Z^2\to\mathbb R$ 满足
$$
 q(-x,y)=q(x,y),\quad q(0,0)=0,\quad q(x,0)=1\ \ (x\ne0),\quad
 q(x,y)\ge1/2\ \ (y\ne0),\quad q(2,1)=q(-1,-1)=1/2 .
$$
记 $k=a-2b-c+2d$，
$$
 D_q=q(a+k,b+k)+q(c-k,d-k)-q(a,b)-q(c,d),\qquad
 L_B(q)=\max_{|a|,|b|,|c|,|d|\le B}|D_q|.
$$

**结论一。** 若要求 $4q$ 处处为整数，最小的 $L_B$ 对 $1\le B\le87$ 恰为 $1/2$，对 $B\ge88$ 恰为 $3/4$，全整数域的最小上确界也为 $3/4$。无需值域上限，也无需整条特殊射线取定值。

**结论二。** 允许所有实值。令
$$
 \varepsilon=L_{88}(q)-1/2,\qquad
 \eta=\max_{y\in\{-4,-8\}}\operatorname{dist}\big(q(8,y),\tfrac14\mathbb Z\big).
$$
则
$$
 \boxed{17559\varepsilon+1350\eta\ge1.}                              \tag{1}
$$
若仅要求这两个点位于四分之一格上，就已有 $L_{88}\ge17561/35118>1/2$。若要在 88 保住半误差，则至少一个点距离这个格子不小于 $1/1350$。本式不排除另选两个实值后达到半误差。

## 1. 三次相加

置 $u=4q-2$，则 $u(0,0)=-2$，非原点水平轴值为 2，两个标记为零，其余值非负。记 $U=u(8,-4), V=u(8,-8)$。由原行 $(1,-1,0,0)$ 有
$D_q=q(4,2)+q(-3,-3)-1/2\ge1/2$，故 $\varepsilon\ge0$。对箱内任意输入有 $|D_u|\le2+4\varepsilon$。

每个文件首行是目标系数的最大绝对值，其余各行 $a,b,c,d,w$ 表示取 $wD_u(a,b,c,d)$。令 $M=\sum |w|$。展开时只合并 $(|x|,y)$ 相同的坐标。记轴贡献为 $A$，包括原点。

| 文件 | 原行数 | 最大输入 | $M$ | $A$ | 目标 |
|---|---:|---:|---:|---:|---|
| [u.txt](u.txt) | 36 | 84 | 129 | 252 | $7U$ |
| [v.txt](v.txt) | 69 | 88 | 263 | 508 | $19V$ |
| [joint.txt](joint.txt) | 196 | 88 | 17559 | 35122 | $-700U-650V$ |

每一组除目标、两标记和轴外的系数全为非负，故 $A+\text{目标}\le M(2+4\varepsilon)$。详见[整数相加程序](check.py)与[逐表结果](checked.json)。于是
$$
 7U\le6+516\varepsilon,\qquad
 19V\le18+1052\varepsilon,\qquad
 700U+650V\ge4-70236\varepsilon.                                      \tag{2}
$$
若 $4q$ 为整数且 $\varepsilon=0$，前两式立即给 $U=V=0$，与末式冲突。若 (1) 失败，则 $\varepsilon<1/17559$ 且 $\eta<1/1350$。前两式给 $0\le U,V<1-4/1350$。因两点到整数的距离都至多 $4\eta$，只可能靠近零。故 $U,V\le4\eta$，末式给 $5400\eta+70236\varepsilon\ge4$，仍矛盾。

## 2. 两个达到下界的构造

半径 87 的[已有构造](../cbrc_f7/witness.cpp)处处取四分之一的整数倍，且 $L_{87}=1/2$。配合上面的单行下界，这也解决所有更小的正半径。半径 88 起，四分之一格点使每条 $D_q$ 都在该格上，严格超过半误差即至少为 $3/4$。

给出全域匹配的简单上界。轴上按定义赋值，其余点取
$$
 Q(x,y)=4q(x,y)=
 \begin{cases}
 2,& |x|=|y|\ \text{或}\ |x|=2|y|,\\
 3,& \text{其余}.
 \end{cases}
$$
令 $F(i,v)=Q(2i-v,i-v)$。由 $i=a-b,j=c-d,v=a-2b,w=c-2d$，
$$
 4D_q=F(i,w)+F(j,v)-F(i,v)-F(j,w).
$$
行或列重合时为零。若矩形有原点，另外两个相邻角为 $F(i,0)=2$ 和 $F(0,v)=2$（这里用 $i,v$ 指非零行、列），故绝对值至多 2。其余情形各角都在 $\{2,3,4\}$ 中，超过 3 必有一条对角两项都是 4，另一条两项都是 2。

值 4 的位置只有 $F(i,i)$，$i\ne0$。因此只需排除非零不同行 $i,j$ 满足 $F(i,j)=F(j,i)=2$。解
$|2i-j|=|i-j|$ 或 $|2i-j|=2|i-j|$，去掉零行后得 $i/j\in\{2/3,3/4\}$。交换两行则要求 $j/i$ 也在该集合内，不能成立。于是处处 $|D_q|\le3/4$。

## 3. 复算

在本目录运行下列命令。先验证三组整数不等式和 (1) 所用常数，再按[前稿复算说明](../cbrc_f7/README.md)重建 87 的表并直接枚举原行。

```sh
set -eu
python3 -BI check.py | cmp - checked.json
out=$(mktemp -d)
g++ -O3 -std=c++17 -Wall -Wextra -pedantic ../cbrc_f7/witness.cpp -o "$out/b87"
"$out/b87"
```

寻找不等式时先用包围区间传播，选取部分点，把其余点按最有利于满足约束的一端代入。对整数阈值作布尔求解，再将候选送回全行传播，收集发生冲突的原行。最后只保留能给 (2) 的线性组合并清分母。发现步骤不参与证明，核验无需浮点优化器、整数求解器或未公开文件。
