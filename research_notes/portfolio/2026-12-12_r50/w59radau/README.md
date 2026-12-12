# 单一平方多项式至多损失一倍宽度

**给定内部相位从第一项开始的任意个连续系数，最优单平方余项区间严格窄于完整矩最优区间的两倍。** 两个区间都只用同一组矩和支撑 $[0,1]$。常数二不能改小。结论对全部 $0<z<1$ 成立，包括首模所用 $0<z\le1/2$。这是取根及数值舍入以前的宽度。

例如给定奇数个矩时，下端最优的多项式在 $x$ 加权后正交，上端最优的多项式在 $1-x$ 加权后正交。若强制两端只用同一个多项式，就回到[原平方余项](../w59rg/comparison.md)。本文同时定量回答两种选择的代价怎样随矩数、起始序号和评价点而变。

## 输入和结果

记 $c_i=2/(i^2\binom{2i}i)$，$M_i=4^{i-1}c_i$。固定 $k\ge1$ 和 $N\ge0$，已知连续的 $N+1$ 个矩 $M_k,\ldots,M_{k+N}$。支撑在 $[0,1]$ 上，真实测度及目标为
$$
 d\mu_k(x)=x^{k-1}\operatorname{atanh}\sqrt{1-x}\,dx,\qquad
 F_k(z)=\int\frac{d\mu_k(x)}{1-zx}.
$$
由[原系数归一](../w59rg/comparison.md)，$\int x^j d\mu_k=M_{k+j}$。内部相位 $\ell(4z)$ 在已知前 $k-1$ 项后余下 $4z^k F_k(z)$。当 $k>1$ 时本文只在这段连续矩上优化，前 $k-1$ 项用于加回已知数。若要把前面的矩一并当作限制，应改取 $k=1$ 并相应增加 $N$。

- $W_N$ 是允许满足所给有限矩的全部正测度时 $F_k(z)$ 的值域宽度。偶数 $N=2d$ 用两个 Radau 求积，奇数 $N=2d-1$ 用 Gauss 与 Lobatto 求积。
- $B_N$ 是单平方余项的最优宽度。偶数 $N$ 直接用 $d$ 次，奇数 $N$ 先取出常数项，再对 $x\mu_k$ 用 $d-1$ 次。
- $R_N=W_N/B_N$ 是保留的宽度比例，$\delta_N=1-R_N$ 是节省的比例。$N=0$ 时 $\delta_0=0$，$N>0$ 时 $\delta_N>0$。

[有限恒等式](exact.md)从范数比递推出精确的 $R_N$。由[真实密度的对数导数和两侧 Jacobi 夹逼](comparison.md)，
$$
 \boxed{\qquad 1\le B_N/W_N<2
 \quad\text{若 }k=1\text{ 或 }N\text{ 为偶数}.\qquad}
$$
奇数 $N$ 配任意 $k$ 时没有绝对上界。例如 $N=1$ 有 $B_1/W_1=1+(1-z)\,2k^2/(3k+1)$。故不能把原相位的前缀结论无条件套到任意截出的块。

## 全部层次的相对首项

设 $N=2d$ 或 $2d-1$，$w=1-z$，$\Lambda=d(k+d)w$，$M=\sqrt{4\Lambda+k^2w^2}$。当 $0<z\le z_0<1$ 时，令
$$
 g=
 \begin{cases}
 (1-kw/M)/2,&N=2d,\\
 (1+kw/M)/2,&N=2d-1 .
 \end{cases}
$$
则对所有起始项 $k\ge1$ 一致有
$$
 \frac{\delta_N}{g}=1+O_{z_0}(1/d),\qquad
 \frac{R_N}{1-g}=1+O_{z_0}(1/d).
$$
固定 $k,z$，两种预算下都趋向节省一半，证明常数二的锐性。若 $k/d\to\infty$，偶数 $N$ 时节省比例趋零，奇数 $N$ 时留下的比例趋零。分别给相对误差使这两种小量都能被辨认。

在完整开区间 $0<z<1$，只需在 $\Lambda\le d$ 时将上式的 $g$ 换为
$$
 b(\Lambda)=\Lambda\frac d{d\Lambda}
 \log\frac{\displaystyle\sum_{j\ge0}\Lambda^j/[j!(3/2)_j]}
               {\displaystyle\sum_{j\ge0}\Lambda^j/[j!(5/2)_j]} .
$$
此时两式的全窗相对误差为 $O(d^{-1/2})$。$b(v)\sim4v/15$ 在 $v\downarrow0$ 成立。[全窗证明](uniform.md)给出过渡区的绝对误差和两端分量的比较。这个辅助窗口不要求原首模能抵达 $z=1$。

## 复算、来源和边界

在当前目录执行

```sh
python3 -BI verify.py | cmp verification.json -
```

[复算器](verify.py)直接由归一化有理矩构造四族首一正交多项式，对 $k=1,2,3,8,29,251,104729$，$0\le N\le20$ 和五个有理测试点独立计算端点插值、平方余项极值、典范矩递推和两侧比较。另从 Jacobi 多项式导数核验微分方程。[校验记录](verification.json)保留 735 组规范行的累计摘要和 16 组完整有理宽度及比例。只做辅助矩恒等式检验，不生成实际首模数据，不计算完成常数，不运行经典数值对照，不据此判定原生残差。

本稿属母题 5 `EM-FREE-W59A-ISSUE1159-WALLIS-SINE-ROTATION`，对应[高阶精度与缩放 RG 任务](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_tasks/EMW59A_1159_HIGH_ORDER_PRECISION_RG_20260909.md)，在 `EM-DVR-3EFD0A` 统属下作 PORTABLE 知情作者研究。遵循[原交接](https://github.com/awdawmip/enterprise-math/blob/66f3b5693fecfe1d357dd15552c8e34731383640/research_notes/EM_FREE_W59A_ISSUE1159_STATE_MACHINE_HANDOFF_20260909.md)对有限谱与后继研究的区分。首模输入、正相位系数、历史分支与各位作者归属见[精确来源表](../w59rg/sources.md)。[第十二轮](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/twelfth/wallis.md)已有偶数个矩的最优区间，[第八十七轮](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/eightyseventh/quadrature.md)已有该区间在 $k=1$ 时的尖锐宽度渐近。[同批前稿](../w59rg/README.md)研究了单平方余项与单项式之比及显式 Jacobi 构造的损失。本稿比较两个不同的最优化问题，保留这些前驱的证明边界。未作独立审查，未修改 T5 正式接口或任何准入记录。
