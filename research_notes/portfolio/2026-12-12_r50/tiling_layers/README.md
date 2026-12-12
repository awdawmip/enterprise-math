# 高阶数位词的混合周期测试

**当 $k\ge4$ 时，互素分量 $q$ 只要小于 $p^2$，就无需在纯 $p^k$ 的最少次数上再加测试。** 在三阶，本文还给出足够大的 $q$ 使行数下界精确可达，包括 $p=211$ 时所有与 $211$ 互素的 $q\ge11183$。

## 问题和结论

取素数 $p>200$，$I=\{0,\ldots,p^2-1\}$，字母为 $\mathbb F_p^\times$。一条允许词有整数见证 $a,b$，二者不同时被 $p$ 整除。在 $p\nmid an+b$ 处取 $an+b\bmod p$，恰一次整除时取 $(an+b)/p\bmod p$，被 $p^2$ 整除时可任填非零字母。故每个词有唯一非零外层仿射式。外层的根块 $n=r+p j$ 上，每个非零字母至多出现两次。详见[前件词规则](../tiling/slopes.md)第 1 节。

给定 $M=p^kq$，$p\nmid q$。数组 $W(n,m)$ 定义在 $I\times\mathbb Z$，竖直周期为 $M$，实际周期可更小。预先指定若干参数对 $(d,e)$，每对测试一条 $W(n,dn+e)$。记 $T(M)$ 为使任何通过全部测试的数组至少有一列恒定所需的最少次数。选择与已观测字母无关。记 $\sigma_p$ 为参数平面 $\mathbb F_p^2$ 中的最小点数，要求每个未选点都在经过两个选点的非竖直割线上。

[前件](../tiling_mixed/README.md)给出 $k\le2$ 的完整答案，以及 $k\ge3$ 时
$$
 \max(M,\sigma_p p^{2(k-1)})\le T(M)\le
 M+\sigma_p p^{2(k-1)}-p^k.
$$
该稿在 $k\ge3$ 只证明 $q<p$ 取到下界。本文增加下表中的精确区间。

| 指数 | 互素分量 | 精确次数 |
|---|---|---:|
| $k\ge4$ | $q<p^2$ | $\sigma_p p^{2(k-1)}$ |
| $k=3$ | $q\le pB_p$ | $\sigma_p p^4$ |
| $k=3$ | $q\ge p\lceil p/\ell\rceil$ | $M$ |

* $B_p$ 由[短递推](small.md)式 (1) 给出，$B_p\ge(2\sqrt2+o(1))\sqrt p/\log p$。
* $\ell$ 是[匹配判据](packing.md)给出的可行组数。每个 $p$ 都可用 $\ell=3$，大素数上可取 $\ell=(1+o(1))\sqrt{p/(3\log p)}$。故行数下界从 $(\sqrt3+o(1))p^{3/2}\sqrt{\log p}$ 这一充分阈值起成立。另对每个 $q>p$ 都有上界
$$
 T(p^3q)\le p^3\max(q,p\lceil p/\ell\rceil).
$$
* $p=211$ 时 $B_p=5$。额外的[四组证书](example.md)使 $\ell=4$ 可行。故 $q\le1055$ 或 $q\ge11183$ 时各有精确式。前一区间仍带 $\sigma_{211}$，目前知道 $23\le\sigma_{211}\le42$。后一区间给出完全指定的参数，不需知道 $\sigma_{211}$。

## 证明路线

1. [分色引理](labels.md)把 $q$ 条互素方向的线等分为 $p$ 色，各色和整批都能由相交一致性强制共同的向量仿射式。即便 $q$ 无上界，仍只使用 $I$ 内的实际列。
2. [分层归约](layers.md)把第一低位参数按颜色排列，再用第二低位的完整方向拼接。$k\ge4$ 时剩余至少两位，纯幂构造能提供完整的高位覆盖，得到第一行结论。
3. [$k=3$ 的较小分量](small.md)先用投影平移覆盖两个端点列，再给每份测试留两个方向，保证共同格与根块相交。[$k=3$ 的较大分量](large.md)把高位参数取成两张排列的匹配。用到同一张随机表的两组相交事件，通过一个删边后成为森林的匹配圈验证独立性。
4. [匹配与修补](packing.md)第 3 节保留两批坐标，待统计全部漏点后逐一补足。这样达到与[纯幂覆盖估计](../tiling/cover.md)相同的充分常数 $\sqrt3$。

尚未由本文确定的范围是三阶两阈值之间的部分，以及 $k\ge4$ 且 $q>p^2$ 的一般情形。下一步可尝试在互素坐标的同一布置上，再按第二低位拆分颜色，仍要求分组本身足以确定向量仿射式。本文没有证明所有 $M$ 都取通用下界，也不把测试次数等同于自适应查询的最小次数。

## 复算

在本目录用 Python 3.10 以上标准库运行。C++17 用于另一种穷举，采用同一组输入点。两种实现都不需要网络。

```bash
set -e
out=$(mktemp -d)
python3 -BI checks.py > "$out/checks.json"
cmp checks.json "$out/checks.json"
python3 -BI checks.py --emit-four > "$out/points"
g++ -O3 -std=c++17 -Wall -Wextra -pedantic columns.cpp -o "$out/columns"
"$out/columns" < "$out/points" > "$out/columns.json"
cmp columns.json "$out/columns.json"
```

[Python 核对](checks.py)与[输出](checks.json)记录分色的首段和接缝、有限概率界、多个素数的充分区间以及 $211$ 阶的四组匹配。输出中 `integer_bound_examples` 的 $\ell$ 仅来自一般整数判据或三组兜底，单独的 `four_explicit` 给出 $211$ 阶的改进。对 $211^3$ 个高位访问集合，Python 用进位分段，[C++](columns.cpp)直接遍历 $211^4$ 个低位格计数。[逐格汇总](columns.json)与 Python 共同字段逐项一致。最小访问数为 25892，总和为 263918711937。两种程序均为同作者复算，核对布置及整数界，不把有限计算当成一般定理的替代。

## 来源及边界

R50，母题 26 `MP-OAI155-APERIODIC-TRANSLATIONAL-TILING`，EM-DVR-3EFD0A，知情 PORTABLE 作者研究。接续[任务 A](../../../../research_tasks/RS-OAI7-155-A-20261007-6F2A81.md)和[原始发布](../../../../research_task_records/RS-OAI7-155-A-20261007-6F2A81/TP2-6C1FD92043498EAF6C78.json)。[本仓库前件清单](inputs.json)使用提交 `67bc6e5e867d611c84d500d58ce355f31d240670` 及逐文件 Git blob、SHA-256。

沿用[前件溯源](../tiling_mixed/README.md)的 [OpenAI 冻结原稿第 2 节](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/02-word-rule.tex)局部词规则，原稿和其引 Greenfeld–Tao 方法保留原归属。本文增加混合周期的最少测试区间及所需有限几何论证。只研究外部有限数组，不把结论延伸到任意单方向铺砌周期或原生系统。无独立审查、正式领取、Result、准入或控制面变更。
