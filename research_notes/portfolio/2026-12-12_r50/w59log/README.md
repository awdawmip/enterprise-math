# 相位矩区间的中点方向、对数修正与分支端

**给定从第一项开始的任意 $M\ge1$ 个连续矩，真实相位永远在完整矩区间的下半段内。** 因此对真实密度而言，可把原上界直接换成中点。若再用密度所蕴含的逐项典范矩界，在第一模态窗中，每端多做 $O(\log(M+1))$ 次有理递推，便能将原宽度压到 $1/M$ 以下，无需再读更高次的真实矩。$M$ 表示已知矩数。

这里的收窄利用了实际密度的额外结构。对于只给普通矩和支撑、容许全部正测度的比较类，原最优两端仍各自可达。

## 记号与主要结论

取整数 $k\ge1$，$d\mu_k(x)=x^{k-1}\operatorname{atanh}\sqrt{1-x}\,dx$，$0<z<1$。定义
$$
 F_k=\int\frac{d\mu_k(x)}{1-zx},\quad
 W_{k,M}=U_M-L_M,\quad
 B_{k,M}=\frac{F_k-L_M}{U_M-L_M}.
$$
$L_M,U_M$ 是[完整有限矩最优端点](../w59radau/exact.md)，使用 $\mu_k$ 的零至 $M-1$ 次矩。即相位正级数中从第 $k$ 项开始的 $M$ 个系数，前缀另加回。本文 $B_{k,M}$ 表示真实值的位置比例，非单平方多项式的宽度。

**中点严格方向。** [传递公式](transfer.md)证明对每个 $M\ge1$、每个 $0<z<1$ 有 $0<B_{1,M}<1/2$。将起始项改成 $k\ge2$ 会出现变号。对每个固定 $k\ge2$，充分大偶数 $M$ 仍总在中点以下，充分大奇数 $M$ 恰有一个变号点。记 $a=k-1/2$，则该点满足
$$
 z_{k,M}=1-\frac1a-\frac1{2a^2\log M}+O_k(1/\log^2 M).
$$
较小的 $z$ 对应真实值高于中点。例如 $k=2$ 时该点从左趋向 $1/3$。没有为偏移情形给出起效次数。

**宽度和位置的两个修正项。** 设 $s=\sqrt{1-z},\ t=(1-s)/(1+s)$。对任意固定整数 $k\ge1$，在 $0<z\le z_0<1$ 上一致有
$$
 \begin{aligned}
 \frac{W_{k,M}}{C_k(z)t^M}
 &=1+\frac{1/s+a^2s}{M}
       -\frac{as}{M\log M}
       +O_{k,z_0}\!\left(\frac1{M\log^2 M}\right),\\
 B_{k,M}&=\frac12-\frac1{2M}
 \left[\frac1s+(-1)^M s\left(a-\frac1{2\log M}\right)\right]
       +O_{k,z_0}\!\left(\frac1{M\log^2 M}\right).
 \end{aligned}
$$
$C_k(z)>0$ 由[收敛乘积](expansion.md)定义。对 $k=1$，沿偶数 $M$ 的首项与[第八十七轮](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/eightyseventh/quadrature.md)一致。对数修正来自密度在 $x=0$ 的对数发散。相应的[双资源最优预算](../w59budget/weighted.md)乘积余量也可细化到 $1+5/(4M)-1/(2M\log M)+O(1/(M\log^2 M))$。

**全开区间的单侧误差。** [分支端公式](edge.md)以两个显式有理表达式乘一个 Beta 质量，分别给出 $F_k-L_M$ 与 $U_M-F_k$ 的相对首项。若 $M\to\infty$ 且 $M\sqrt{1-z}\to0$，则 $B_{k,M}\sim M^2(1-z)/3$。结合外区的乘积估计，在全窗 $0<z<1$ 对两个单侧误差分别取得一致 $O_k(M^{-1/2})$ 相对误差。分支端是辅助解析窗口，原第一模态只到 $z\le1/2$。

**额外信息的最优值。** 若将[逐项界 (20)](box.md)作为全部未知典范矩的新约束，则该比较类的最优宽度与原宽度之比，对固定 $k$、$0<z\le z_0<1$ 一致为
$$
 \frac{1+\sqrt{1-z}}{4M\sqrt{1-z}}+O_{k,z_0}(1/M^2).
$$
[该页](box.md)证明两种极端序列均对应正测度，并给出开头所述有限有理算法，有限步的 $1/M$ 保证对全部 $k\ge1$ 成立。

## 证明顺序与复算

[传递公式](transfer.md)和[分支端](edge.md)只需已知的有限矩恒等式与粗典范矩界。为恢复更高精度，[负轴估计](kernel.md)给出到 $d^{-2}$ 尺度的正交多项式比值和 Jacobi 矩阵对角元控制，[分部积分](canonical.md)从两种尺度分离出奇、偶位符号相反的 $1/\log d$ 项，最后[回代](expansion.md)得到宽度、位置和唯一变号点。[有限续算](box.md)只依赖粗界和传递公式，其最优值证明另用谱测度。

在本目录执行

```sh
python3 -BI verify.py | cmp verification.json -
```

[程序](verify.py)先核对[前稿有理矩程序](../w59radau/verify.py)摘要，再直接由有理测试点和多项式系数复算 256 组端点移动、128 个负轴阶次状态、56 组辅助测度的两侧公式及 128 组逐项约束续算。[记录](verification.json)另给 32 个中点位置的严格判别。判别只将若干额外已知矩对应的区间逆推到原区间，未求实际相位值。例如 $k=2,M=17$ 在辅助点 $z=1/100$ 高于中点，在 $z=1/2$ 低于中点。有限测试不用于认定唯一性或渐近误差阶。

母题 5 `EM-FREE-W59A-ISSUE1159-WALLIS-SINE-ROTATION` 下的 `EM-DVR-3EFD0A` 知情作者 PORTABLE 数学材料。沿用[原始交接和前驱归属](../w59rg/sources.md)对[高阶精度任务](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_tasks/EMW59A_1159_HIGH_ORDER_PRECISION_RG_20260909.md)的界定。未运行原生端口或经典数值对照，未以误差项归因物理残差，未独立审查或更改工具。本包的各项渐近式是数学公式，有限阶可证明区间另由严格不等式和有理递推给出。
