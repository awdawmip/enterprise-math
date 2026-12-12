# 完整整数道路在任意增长幂窗上的精确指数

**知情作者证明，待独立审查。** 母题 `OBJ-RH-COMPOSITE-ROAD-20260905`，接续 [RH-ROAD-TAIL-20260909](../../../../research_tasks/RH-ROAD-TAIL-20260909.md) 和[冻结发布](../../../../research_task_records/RH-ROAD-TAIL-20260909/TP2-DCE65A0EFCE8151C39BD.json)。这里给出一个无条件的有限窗口增长定理。零点最右实部仍未知，不把指数公式当作 RH 证明。

## 定理

令
$$
\Theta=\sup_{\zeta(\rho)=0,\ 0<\Re\rho<1}\Re\rho,\qquad
R_a(n)=\prod_{p\mid n}(1-p^{-a}),\qquad c_a=1/\zeta(1+a).
$$
保留 $R_a(1)=1$、全部整数、合数的联合权重及固定起点。对 $x\ge1$ 写
$$
F_a(x)=\sum_{n\le x}R_a(n)-1-c_ax,\qquad
B_{a,N}=F_a(N+1/2).
$$
任取固定 $0<\eta<1$，$X$ 为正整数，$L=\lceil X^\eta\rceil$。定义
$$
Q_a[L,X]=\int_L^{X+1}|F_a(x)|^2\,\frac{dx}{x^2},
\qquad
D_a[L,X]=\sum_{N=L}^X\frac{B_{a,N}^2}{N^2}.
$$

**无条件地，当 $a\downarrow0$、$X\to\infty$，两者速度不受限制，**
$$
\boxed{\quad
\frac{\log(Q_a[L,X]/a^2)}{\log X},\
\frac{\log(D_a[L,X]/a^2)}{\log X}
\longrightarrow 2\Theta-1 .\quad}
\tag{1}
$$
同一结论适用于 $L=1$，也适用于把 $L=1$ 的积分下限延至 0 并计入首格 $c_a^2$。这里的实部上确界允许不取到，且无须零点单性或间距下界。

### 两个直接用途

- 取 $X=\lfloor a^{-K}\rfloor$，固定 $K>0$。离散能量为 $a^{\,2-K(2\Theta-1)+o(1)}$。当 $K(2\Theta-1)<1$ 时为 $o(a)$，大于 1 时与 $a$ 的比值趋于无穷。若沿某列有 $D_a[L,X]=O(a)$，则排除所有 $\Re\rho>1/2+1/(2K)$ 的零点。指数等号本身不判临界情形。
- 只看 $a=1/k,\ X=2^k,\ L=\lceil 2^{k/2}\rceil$。**RH 等价于这些有限和沿任一选定无穷子列有界，亦等价于存在一条有界子列。** 若 RH 不成立，(1) 使有限和按 $2^{(2\Theta-1+o(1))k}$ 增长。若 RH 成立，[既有全尺度估计](../../../RH_ROAD_AUDIT_20260909/RETURN.md)给出 $O(1/k)$。事实上由[条件对数尺度弱极限](../../../portable_direct/RH_COMPOSITE_ROAD_LOG_SCALE_LIMIT_20261202_202abd55.md)，$kD_{1/k}[L,X]$ 的极限就是其中极限测度在 $[(\log2)/2,\log2]$ 的质量，有限且严格为正。端点无原子，离散换算由下文单格界保证。这条弱极限只用于本项精化。

对任意增长快于 $1/a$ 的一切固定次幂的 $X(a)$，有界子列判据同样成立。任意 $X(a)\to\infty$ 上的 (1) 本身不需要假设母题的全能量估计。

## 证明

[上界和统一解析带](upper.md)证明，对每个固定 $\sigma>\Theta$，充分小 $a>0$ 时
$$
\int_1^\infty |F_a(x)|^2 x^{-1-2\sigma}\,dx\ll_\sigma a^2.
\tag{2}
$$
故 $Q_a[1,X]\ll_\sigma a^2(X+1)^{2\sigma-1}$。这里使用 $\sigma>\Theta$ 的定义，只需在严格较右的带上估计。即使 $\Theta=1$ 也可以应用。

[截断卷积与重零点](lower.md)给出反向估计。每个固定非平凡零点 $\rho=\beta+i\gamma$，重数 $m$，都使下式对所有充分小 $a>0$ 及充分大 $Y$ 成立，
$$
\int_1^Y |F_a(x)|\frac{dx}{x}
\gg_\rho \frac{aY^{\beta-a}}{(1+\log Y)^{m-1}} .
\tag{3}
$$
若 $a\log Y$ 足够小，右侧可去掉全部对数损失。关键是用卷积恢复固定起点，再作两次有限截断之差。旧的无穷范数极点障碍没有给出这里的有限 $Y$ 与 $a$ 的联合下界。

取 $\beta$ 足够接近 $\Theta$，再取 $\sigma>\Theta$ 使 $\eta\sigma<\beta$。由 (2) 和 Cauchy 不等式，$x\le L$ 的绝对积分至多 $O_\sigma(aL^\sigma)$。当 $Y=X+1$ 时它为 (3) 右侧的 $o(1)$ 倍，对任意两尺度联合趋向均成立。因此
$$
\sqrt{YQ_a[L,X]}\ \ge\ \int_L^Y |F_a(x)|\,\frac{dx}{x}
\gg_{\rho,\sigma,\eta}\frac{aY^{\beta-a}}{(1+\log Y)^{m-1}} .
$$
与上界合并，先让两尺度趋向，再分别逼近 $\Theta$，得到连续结论。无须让不同零点的隐常数一致。

在第 $N$ 格有 $F_a(N+u)=B_{a,N}+c_a(1/2-u)$，所以
$$
(1+1/L)^{-2}\left(D_a[L,X]+\frac{c_a^2}{12}\sum_{L\le N\le X}N^{-2}\right)
\le Q_a[L,X]\le
D_a[L,X]+\frac{c_a^2}{12}\sum_{L\le N\le X}N^{-2}.
$$
因 $0<c_a\le a$，加项为 $O(a^2/L)$。由 $\Theta\ge1/2$ 和已证指数，$L=\lceil X^\eta\rceil$ 时它是 $o(Q_a[L,X])$，故 $D_a[L,X]/Q_a[L,X]\to1$。$L=1$ 的离散下界取任意上述子窗，上界取单格界。原始首格同理。这保留了固定起点、背景和离散端点，不涉及平移平均。

## 来源、边界及复算

- 继承 EM-FREE-C4A91D 的[原交接](../../../../research_handoffs/COMPOSITE_ROAD_RH_20260909/START_HERE.md)及[来源清单](../../../../research_handoffs/COMPOSITE_ROAD_RH_20260909/source_manifest.json)。对快照 `9d7c4c6eafc5479a6795a128fc0288fc893bed3c` 的八篇笔记逐一比对 SHA-256，当前字节相同。按入口复跑[有限有理证书](../../../../research_handoffs/COMPOSITE_ROAD_RH_20260909/stage2_verify.py)得到 `EXACT_CHECK_PASS`，不作为 (1) 的论据。
- 沿用[审计账本](../../../RH_ROAD_AUDIT_20260909/claim_audit.json)的原始道路与离散定义，参照 EM-DVR-DEBB5E 的[平移商无穷能量障碍](../../../driver/2026-11-15_rh_road_l2_energy_shifted_zeta_zero_obstruction.md)和[近端增长窗](../../../driver/2026-11-15_rh_road_vinogradov_korobov_extended_nearfield.md)。本稿没有用全局平方可积性推出 (1)。所有量属于固定轴上的辅助算术读数，没有原生重建、独立审查或正式结案主张。
- Python 3 标准库可复算[程序](verify.py)与[结果](verification.json)。检查 96 格除数卷积，在 $a=2$ 的有理代数例、三个独立中心值、三个积分指数下逐一核对 855 个截断互换。另对重数 1 至 20 的形式多项式作 3150 次导数还原检查。这里只验证有限恒等式，$a=2$ 不在渐近论证中使用，程序也没有输入任何声称真实的零点。
- 全尺度 $D_a=O(a)$ 的无条件上界仍未取得。式 (1) 把剩余难点集中到实部上确界，有限实验不决定它。

```sh
python3 -B -I verify.py | cmp verification.json -
```
