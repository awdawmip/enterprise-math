# 高阶混合周期数位词的分层构造

**对每个素数 $p>200$，当 $2\le k\le12$ 且 $q\le p^{k-2}$ 时，加入与 $p$ 互素的分量 $q$ 不增加最少测试数。** 对 $p=211$，同一结论覆盖到 $k=15$。更高的指数及更大的互素分量可用下面的整数判据。

## 问题和定理

沿用[冻结双数位词规则](../tiling/slopes.md)第 1 节。列为 $I=\{0,\ldots,p^2-1\}$，字母为 $\mathbb F_p^\times$。一条允许词有整数见证 $a,b$，两者不同时被 $p$ 整除。在 $p\nmid an+b$ 处取 $an+b\bmod p$，恰整除一次时取 $(an+b)/p\bmod p$，被 $p^2$ 整除时可任填非零字母。外层非零仿射式唯一，每个非零字母在它的根块中至多出现两次。

给定 $M=p^kq,\ k\ge2,\ p\nmid q$。数组 $W(n,m)$ 定义在 $I\times\mathbb Z$，竖直周期为 $M$，允许实际周期更小。预先指定参数对 $(d,e)$，每对只检查一条 $W(n,dn+e)$。记 $T(M)$ 为保证任何通过全部检查的数组至少有一列恒定所需的最少检查数。参数选择不依赖观测结果。$\sigma_p$ 表示斜率截距平面上使每个未选点都在经过两个选点的非竖直割线上所需的最少点数。

计算
$$
 D=1+p\left\lfloor\frac{p-1}{22}\right\rfloor,\qquad
 L=\min\{\ell\ge1:q<(p^2-4p)D^{\ell-1}\},
$$
$$
 s=1+\min\{u:\tbinom u2>p\},\qquad
 \rho=1-\frac sp+\frac{\binom s2}{p^2},\qquad
 t=\min\{j\ge3:p^4\rho^j<1\},
$$
$$
 K=\left\lceil\frac{15+8L}{\lfloor p/2\rfloor}\right\rceil,\qquad
 b=\left\lfloor\frac{p-L-3-2K}{t}\right\rfloor .
$$
本次结论为
$$
 \boxed{\quad 2L\le p-3,\quad q\le b p^{k-2}
       \quad\Longrightarrow\quad T(M)=\sigma_p p^{2(k-1)}.\quad}
$$

此前[同批分层稿](../tiling_layers/README.md)在 $k\ge4$ 给出了 $q<p^2$ 的精确式。这里分配到余下每一位的测试都能拼接，且无需分解 $q$。三阶较小分量的已有判据仍可与本文并用。

## 证明

1. [两组平行线](bridge.md)从十五条起始轨迹恢复一个向量仿射式，再按带进位的整数展开，每层各取四条平行线。两侧始终在 $I$ 内逐层比较，末层的截距恰好差 $2q$。在模 $q$ 下两条轨迹完全相同，而在模 $p$ 下截距互异，由此消去互素行号的影响。
2. [最高两位](leaf.md)把辅助线所需的比较落实到实际格。每条辅助线只占八个参数点。剩余方向容纳 $b$ 条逐列覆盖全部高位行的主轨迹。每个参数点都用一份最小割线覆盖，没有重复分配。这一步使用[同批下界](../tiling_lower/geometry.md)的 $\sigma_p\ge s$。
3. [整棵树](tree.md)把前 $k-2$ 位按 $p$ 叉树分配。固定分支的两个低位方向相交时，逐位保住同一条测试的三处相遇。不同分支只比较相邻两组的边界叶，六个列号足以确定共同外层。最后两列全访问排除列列非常值的数组。

## 可直接读出的范围

**全部 $p>200$。** 总有 $t\le p-12$。对于 $211,223,227,229$，整数计算所得 $t$ 依次为 $197,210,215,217$。对 $p\ge233$ 写 $v=\sqrt{2p}+5/2$，有 $\sqrt{2p}+3/2<s\le v$，上界使用三角数 $\binom{s-2}2\le p-1$。由[前件积分界](../tiling_layers/small.md)第 2 节，$\log\rho\le-s/p+s^3/(5p^3)$，因 $s/p<1/6$。从而
$$
 \log(p^4\rho^{p-12})\le4\log p-
  (\sqrt{2p}+3/2)(1-12/p)+v^3/(5p^2)<0.
$$
末式在 $p=233$ 已成立，之后随 $p$ 递减。故 $L\le7$ 时 $K=1$ 且 $b\ge1$。又 $D\ge p^2/25$，从而
$(p^2-4p)D^6>p^{10}$。因此在任意指数上，$q\le\min(p^{k-2},p^{10})$ 总能取到纯幂下界，特别包括开头所述区域。

**大素数。** 若 $k=o(p)$ 且 $q\le p^{k-1}$，则 $L=o(p)$，$K=O(1)$，且
$$
 t\sim 2\sqrt{2p}\log p,\qquad
 b\sim\frac{\sqrt p}{2\sqrt2\log p}.
$$
这是由 $-\log\rho\sim\sqrt{2/p}$ 直接得到。故这一判据还可处理 $q/p^{k-2}$ 无界的情形，实际边界以整数判据为准。

**$p=211$。** 此时 $D=1900,\ t=197$，$L\le9$ 时可取 $b=1$。因为
$(211^2-4\cdot211)1900^8>211^{13}$，故 $q\le\min(211^{k-2},211^{13})$ 时总成立。另有[前件 42 点集](../tiling_mixed/covers.md)给出的具体充分布置。为主轨迹保留 197 个完整方向，恰好去掉
$$
 \{0,1,2,3,-1,-2,-4,-6,-8,-10,-12,-14,-16,-18\}.
$$
所有辅助轨迹所需的方向均在去掉的集合内，额外两方向取 $2,3$。在完整方向 $x$ 上，42 点集平移 $(X,Y)\mapsto(X,Y+x^2)$。在辅助轨迹的四个指定点上按[末两位](leaf.md)式 (4) 平移，使原点集的任意一个固定点落在所需子测试上。其他点直接用原点集即可。该点集每个投影至少有 22 个值，故不需调整投影方向。这样得到 $42\cdot211^{2(k-1)}$ 条完全可指定的测试。精确最少次数仍写为 $\sigma_{211}\cdot211^{2(k-1)}$，没有认定 $\sigma_{211}=42$。

## 复算与边界

[复算程序](checks.py)与[输出](checks.json)用 Python 3.10 以上标准库，在本目录运行

```bash
set -e
out=$(mktemp -d)
python3 -BI checks.py > "$out/checks.json"
cmp checks.json "$out/checks.json"
```

程序以整数比较核对各素数的容量，检查 $211$ 阶末层的全部 210 个非零余数，并对所列十六组参数重建带进位轨迹和实际公共格。具体主轨迹有 1,745,814 条高位测试，沿用[前件位集方法](../tiling/verify.py)检查全部 $211^4=1\,982\,119\,441$ 个列行对。核对的是分层布置，没有把指数多个测试逐条写到磁盘。

当 $q$ 大到所需辅助方向超出预算，本文没有保证。一般混合周期的最优次数仍有缺口，尤其是 $q$ 接近 $\sigma_p p^{k-2}$ 的区域。可继续减少辅助方向占用，或把[颜色容量下界](../tiling_lower/README.md)中的同色限制推进到真实最小覆盖规模。

R50，母题 26 `MP-OAI155-APERIODIC-TRANSLATIONAL-TILING`，EM-DVR-3EFD0A，知情 PORTABLE 作者研究。沿用[任务 A](../../../../research_tasks/RS-OAI7-155-A-20261007-6F2A81.md)、[原始发布](../../../../research_task_records/RS-OAI7-155-A-20261007-6F2A81/TP2-6C1FD92043498EAF6C78.json)及[前件溯源](../tiling_mixed/README.md)的 [OpenAI 冻结原稿第 2 节](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/02-word-rule.tex)。原始词规则及所引 Greenfeld–Tao 方法保留原归属。[本库前件清单](inputs.json)标明提交 `bf07b282974ac945d7a34c0ce2c475dc28c2715f`。仅作者证明与同作者复算，无独立审查、正式领取、Result、准入或控制面变更。结论限外部的预选单词和竖直周期，不推及其他铺砌方向或原生系统。
