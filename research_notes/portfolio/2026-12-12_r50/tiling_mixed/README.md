# 已知周期含互素因子时，最少要测多少条数位词

**周期 $M$ 中 $p$ 的指数不超过二时，互素因子带来的额外成本完全由行数下界决定。** 首个允许素数 $p=211$ 还有新的 42 点覆盖，将[同批前件](../tiling/README.md)的上界 47 降到 42。

取素数 $p>200$，$I=\{0,\ldots,p^2-1\}$，字母为 $\mathbb F_p^\times$。沿用原双数位规则，一条词有整数见证 $a,b$，二者不同时被 $p$ 整除。当 $p\nmid an+b$ 时取 $an+b\bmod p$，恰有一次整除时取 $(an+b)/p\bmod p$，被 $p^2$ 整除时可任填非零字母。数组定义在 $I\times\mathbb Z$，每列都必须非常值。

给定竖直周期 $M=p^kq$、$p\nmid q$，允许实际最小周期更小。预先选一批整数斜率与截距对 $(d,e)$，每对只测试一条 $n\mapsto W(n,dn+e)$ 是否为允许词。记排除一切这样的周期数组所需的最少测试数为 $T(M)$。选择不依赖已读数值。参数可模 $M$ 取值。$M=1$ 时列必恒定，$T(1)=0$。

令 $\sigma_p$ 为在 $\mathbb F_p^2$ 选点，使每个未选点都在一条经过两个选点的非竖直割线上所需的最少点数。对 $M>1$ 得到

| 范围 | 精确次数 $T(p^kq)$ |
|---|---:|
| $k=0,1$，任意互素分量 | $M$ |
| $k=2$，任意互素分量 | $p^2\max(q,\sigma_p)$ |
| $k\ge3$，$q<p$ | $\sigma_p p^{2(k-1)}$ |

尚余 $k\ge3$ 且 $q>p$。该范围有
$$
 \max\{M,\sigma_p p^{2(k-1)}\}\le T(M)
 \le M+\sigma_p p^{2(k-1)}-p^k .
$$
因此上界严格小于下界的两倍。在 $q/(\sigma_p p^{k-2})$ 趋零或趋无穷的族上两界比值趋一。最直接的下一问是交界附近能否一律取到左端。

## 证明入口

1. [互素方向拼接与共同界](common.md)给出恰好 $q$ 条模 $q$ 的线，在两列都排列全部行。只要相交时两条外层同时非零就相同，所有外层都被迫相同。这个引理也适用于向量值仿射式。
2. [有限几何证书](covers.md)给出 $\sigma_{211}\le42$，并证明两个辅助存在性结论。每个 $p$ 都有至多 $\lfloor p/4\rfloor$ 点的覆盖，可要求割线避开三种异常比例。另有三个覆盖能让两个指定方向上的投影合起来各为一次全排列。
3. 对 $k=2$，[小互素分量](small.md)用共同列拼接父类，再把内层的不相容安排在三个不同的交点。[较大互素分量](large.md)把每个模 $q$ 的方向分配到一层或三组低位线，先恢复每层的低位仿射式，再用共同引理消掉层间差异。
4. 对 $k\ge3$，[低位标签](higher.md)用非仿射置换把两列都遍历，同时迫使每条候选根线在两个不同处与同标签线相交。这里调用[纯素数幂构造](../tiling/pairs.md)的加强结论，它能在共同外层非零处确定全部行。

对于 $p=211$，取 $H=\langle34\rangle\subset\mathbb F_{211}^\times$，选点 $(a x,a/x)$，其中 $x\in H,\ a\in\{1,85\}$。共有 42 点，861 条非竖直割线覆盖所有外点。结合[原下界](../tiling/cover.md)，
$$
 23\le\sigma_{211}\le42.
$$
故每个 $q\ge42$ 且 $211\nmid q$ 都有 $T(211^2 q)=211^2q$，在这一区间已不需要知道 $\sigma_{211}$。纯 $211^2$ 的已证充分次数从 2,092,487 降至 1,869,882。$\sigma_{211}$ 的精确值仍未定。

## 验证与边界

* [有限几何核对](covers.py)与[输出](covers.json)包含 42 点覆盖的完整重数表。两项通用覆盖引理在较大素数上用概率证明，在有限区间作严格整数界或直接给出点集。$211\le p<367$ 的 26 份[加强点集](strong.json)还可用[贪心搜索](strong.cpp)重建。
* [混合周期布置核对](mixed.py)与[输出](mixed.json)均取 $p=211$。在 $q=1,42,52,53,70$ 对两列作逐行访问检查，另对每个可能的低位根线及两个根块逐点检查三次相交。$q=71,210$ 的三组构造用零平移就足够，所有相邻层和四个共同列的交点都至少覆盖 203 个不同低位行。另检验双曲线所有投影与任意平移相交、$q=11131,11132,11133$ 的长周期拼接排列及跨接缝窗口、三组高阶标签参数。这些测试核对布置，未枚举周期数组。
* 计数只针对原稿中的竖直周期与指定的外部有限字母规则。不从有限窗口推断无限数组，不把无完全周期铺法扩写成排除任意单方向周期，也不涉及原生空间或时间判定。

在本目录用 Python 3.10 以上标准库运行。仅重建加强点集时需 C++17，核对现有点集不需编译。

```bash
set -e
out=$(mktemp -d)
for n in covers mixed
do
    python3 -BI "$n.py" > "$out/$n.json"
    cmp "$n.json" "$out/$n.json"
done
g++ -O3 -std=c++17 -Wall -Wextra -pedantic strong.cpp -o "$out/strong"
"$out/strong" > "$out/strong.json"
cmp strong.json "$out/strong.json"
```

## 来源及归属

R50，母题 26 `MP-OAI155-APERIODIC-TRANSLATIONAL-TILING`，EM-DVR-3EFD0A，知情 PORTABLE 作者研究。接续[任务 A](../../../../research_tasks/RS-OAI7-155-A-20261007-6F2A81.md)与[原始发布](../../../../research_task_records/RS-OAI7-155-A-20261007-6F2A81/TP2-6C1FD92043498EAF6C78.json)。[原件清单](inputs.json)按本仓库提交 `8cc36bc5901dae0669b6ba5d5bead2ec828e18c8` 钉住路径、Git blob 与 SHA-256。

本次查阅 [OpenAI 原稿导言](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/01-introduction.tex)，blob `b510778639b3a7de12ff039e7b2c7008c1f150a6`，及[完整第 2 节](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/02-word-rule.tex)，blob `6849f44df8cd847a7585d2dba3d1777e2c38f484`。本稿采用其中 `word:definition` 的局部规则。全线模型、无竖直周期证明及其所引 Greenfeld–Tao 方法保留原始归属。项目内沿用[较早的斜率计数](../../../portable_direct/20261118_fair_queue_6b0fba/seventh/sudoku.md)末节、[单词结构](../../../portable_direct/20261118_fair_queue_6b0fba/seventh/word_rule_audit.md)与 [R50 前件](../tiling/README.md)的纯幂结果。本次增量是互素分量下的最少次数、所需覆盖及拼接论证。仅作者证明和同作者复算，无独立审查、正式领取、Result 或准入，无原生操作与控制面变更。
