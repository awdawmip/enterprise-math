# R6　固定一条截距后，哪些斜率能反复出现三点窗

[前一份任意点数判据](../r6_cheb/many.md)允许每个窗单独选择参数，所求最大近点数与 $\sqrt L$ 同阶。这里要求同一个 $(\rho,c,d)$ 沿用到所有窗。参数一旦固定，近点数总为 $o(\sqrt L)$。是否还能无界增长，甚至其精确幂指数所对应的斜率集合有多大，都由截距的一侧有理逼近控制。

沿用 [PREFIX-1117](../../../portable_direct/2026-11-27_r6_prefix1117_arithmetic_separation.md) 和 [1118](../../../portable_direct/2026-11-27_r6_prefix1118_determinant_collinearity.md) 提出的近整数问题。令 $H(L)$ 数出整数 $m\in[L,2L)$ 中满足
$$
              m^2\operatorname{dist}(\rho m+c+d/m,\mathbb Z)\le400000
$$
的个数。取 $9<d<10$，可只看 $L=10^8\cdot2^j$，也可看任意实起点 $L\ge10^8$。下列结论对两种口径分别成立，也允许把近点条件改成严格不等式。

## 结果

固定无理 $c$。令 $\mu=\mu_+(c)$ 为从上方逼近的指数，即 $0<h/q-c<q^{-\nu}$ 对无界正整数分母可解的 $\nu$ 的上确界。$2\le\mu\le\infty$，取 $1/\infty=0$。限制到任意非空开斜率区间，令 $\mathcal T_c$ 表示有无界多个三点窗的斜率集，则
$$
             \dim_{\rm H}\mathcal T_c=\frac{1-1/\mu}{3}.
$$
所以每个无理截距都有这样的斜率，维数在 $1/6$ 到 $1/3$ 之间。若 $c$ 或 $\rho$ 有理，每个固定三元组最终至多有两点。

进一步，记 $\beta=\limsup_{L\to\infty}\log\max(1,H(L))/\log L$。对 $\mathcal T_c$ 中的斜率，可取的 $\beta$ 恰为 $[0,1/2-1/\mu]$。每一层都能取到，且
$$
 \boxed{\qquad
  \dim_{\rm H}\{\rho\in\mathcal T_c:\beta=\alpha\}
                =\frac{1-2\alpha-1/\mu}{3}.
 \qquad}
$$
$\beta=0$ 也可能有无界点数。对给定无理截距，存在固定斜率使点数无界的充要条件是
$$
                \liminf_{q\to\infty}q(\lceil qc\rceil-qc)=0 .
$$
满足条件时，若另要求点数无界且 $\beta=0$，斜率集仍有维数 $(1-1/\mu)/3$。最后，固定 $d$ 同时看 $(\rho,c)$，任意开矩形内的反复三点窗参数集的 Hausdorff 维数恰为 $7/6$。

## 证明与核验

[三点几何](geometry.md)给出直接可用于原数的必要条件。若同一窗中有 $n\ge3$ 个近点且整线为 $qj=pm+h$，则
$$
 \left|\rho-\frac pq-\frac{(h/q-c)^2}{4d}\right|
                    \le \frac{425\cdot400000^2}{d\,n^2q^2L^2}.
$$
对于无界多个三点窗，由此可把原来宽 $O(q^{-4})$ 的斜率限制改为以显式校正值为中心、宽 $O(q^{-6})$ 的区间。反向构造在同一加倍窗内给出整段斜率的共同命中点。[维数证明](dimension.md)用截距约分后的倍数计数和嵌套闭区间的质量估计给出匹配的上下界。

[examples.py](examples.py) 只需 Python 标准库，在本目录运行

```bash
set -eo pipefail
python3 -BI -S examples.py | cmp - examples.json
```

[记录](examples.json)含 120 个有理完成平方检验、四种分母倍数限制下的中心间距和计数。另用 [r6_cheb 的 1050 位盒](../r6_cheb/parameters.json) 与[最短整线](../r6_cheb/relations.json)，令 $h/q-c=q^{-2},q^{-3},q^{-4}$，分别核对盒内整段斜率的近点构造。程序按同余类计数，用统一余项界覆盖整段，并将斜率两端与首、中、末三个近点代回原式。有限例子采用有理参数，只验证单窗构造。维数和无穷次命中的结论来自证明。

## 归属与范围

2026-12-13，知情可移植作者 `EM-DVR-3EFD0A`。[分配图](../../../../research_controls/mother_problem_allocation_map.json) 第 31 组 `MP-R6-BFIXODD32`。沿用 `EM-DIRECT-780BBE` 公开的辅助整数窗问题，遵守[前稿的 Stage46 与 P000 V5 边界](../r6_cheb/README.md)。未重跑原生传播，未作独立复核、登记或接纳。此处没有证明真截距无理或测得它的逼近指数。集合维数也不能决定真参数是否在集合中。

下一步可把近点必要条件的中心 $\rho-p/q-(h/q-c)^2/(4d)$ 作为单个标量，在真根与各阶导数的联合区间上直接定界。这样可以利用误差相关性，同时保留本节的二次抵消。
