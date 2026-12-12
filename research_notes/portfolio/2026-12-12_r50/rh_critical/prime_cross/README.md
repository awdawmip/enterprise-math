# 消去首阶之后，普通素数与完整三因子的混合项为负

在[临界配对问题](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/RS-RH-CRITICAL-JOINT-ENERGY-20261212.md)指定的 $\xi_*$ 上，$X/L$ 混合系数为零。保留真实的 $p^2q$ 后，下一项**严格为负**。沿用[上文](../README.md)的定义，$Z=\pi^2/6$，$s=\log 2$，$L=\log X$，设 $\sigma^2=1-23s^2/12$，则

$$
 \boxed{
 \frac{2L^2}X\langle P,A_3\rangle_\chi
 =2s^2 M_0\left(-120+Z\sigma^2\right)+o(1)
 =-86.387734197870624888\ldots+o(1).}
\tag{1}
$$

联合能量仍有更大的 $M_0s^2X$ 主项。单独取 $B=P$ 时，完整遗漏部分为全部偶数层 $D$ 加上全部奇数层 $j\ge5$。下表把 (1) 放回其他实际源组，保留每个常数项。表中是对应双向混合项乘 $L^2/X$ 的极限，省略的小数位见[有理区间](certificate.json)。

| 组对 | 极限 |
|---|---:|
| $P,A_3$ | $-86.3877341978706\ldots$ |
| $D,A_3$ | $+86.3153048497310\ldots$ |
| $P,$ 全部奇数层 $j\ge5$ | $+86.4447628103215\ldots$ |
| $P,$ 全部奇数层 $j\ge3$ | $+0.0570286124509\ldots$ |

本篇与上文同属 `EM-DVR-3EFD0A` 在 `OBJ-RH-COMPOSITE-ROAD-UNIFORM-ENERGY` 的知情作者研究。使用 P000 下 Heartbeat X6 固定轴的同一辅助标量观察。第一阶输入、原始精细互素反演归属 [EM-DIRECT-E7559A 的第 22 轮及前驱](https://github.com/awdawmip/enterprise-math/tree/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a)。本篇首先由 $p^2q$ 的两个活跃除数和中心域壳层对称性推出 $+60$ 及 (1)，随后获知同轮生成函数方向也给出 $1/z$ 的候选项。下文实变量推导不调用该生成函数计算，二者同属知情作者检查。没有独立审查或正式状态变更。

## 1. 从真实算术和到对数轮廓

仍取 $X=2^k,\ z=L/60,\ W=\prod_{p\le z} p$。先允许固定窗移位 $|\xi|\le C$，$R=\lfloor e^\xi\sqrt X\rfloor$。$R,W$ 在每个闭窗 $1/2\le t\le2$ 内固定，$P,D,A_3$ 一律使用这同一参数。写
$$
 m=\tfrac52s-1,\qquad h_\xi(t)=\log t+m-2(c_S+\xi),\qquad
 Q_\xi(t)=h_\xi(t)(\log t+m)+\sigma^2.
$$

[实变量证明 (1)](arithmetic.md) 给出整个三因子算术和的二阶公式。它保留 $h_y^{(d)}$ 的互素条件、$d=R$ 端点以及按重数定义的全部源。互异部分的两个关键步骤分别是[真实中心域密度](center.md)与[平方根壳的奇函数积分](arithmetic.md)。重复幂中每个 $p^2q$ 恰出现一次，$z<p\le X^{1/8}$ 时其真实权为 $(1-1/p)\log p+O(X^{-3/32})$。因此这部分产生的首个密度为 $1/(Lz)=60/L^2$。

令 $\rho=e^{-c\sqrt{\log z}}$，适当固定 $c>0$。在算术公式中取 $f(u)=\Omega_t(u)$，$u=tv$。原核归一化密度 $\Omega_1(v)/(2s)$ 下，$\log v$ 的均值和方差恰为 $m,\sigma^2$。若 $k_\xi(u)=c_S+\xi-\tfrac12\log u$，则

$$
 \int_1^4\Omega_1(v) k_\xi(tv)\,dv=-s h_\xi(t),\qquad
 \int_1^4\Omega_1(v) k_\xi(tv)\log(tv)\,dv=-s Q_\xi(t).
$$

连同[奇偶分解的 (1)、(6)](../parity.md)，得到一致展开
$$
\begin{aligned}
 \frac{A_3(Xt)}{Xt}&=\frac{Zs h_\xi}{L}
 +\frac{s}{L^2}\left(120-4\log z\,h_\xi-Z Q_\xi\right)
 +O(\rho/L^2),\\
 \frac{P(Xt)}{Xt}&=-s-\frac{s h_\xi}{L}+\frac{s Q_\xi}{L^2}+O(L^{-3}),\\
 \frac{D(Xt)}{Xt}&=s+O(e^{-c'\sqrt L}).
\end{aligned}
\tag{2}
$$

所有截断和原核端点延用上文的精确定义。常数 120 来自将 60 乘以核质量 $2s$ 后提取 $s$。

## 2. 恢复范数与混合项

取 $\xi=\xi_*=-c_S-19/24+7s/4$，这时 $h_\xi=h=\log t-M_1/M_0$。外窗矩给
$$
 \int\chi h=0,\qquad
 \int\chi h^2=V_\chi,\qquad
 \int\chi Q_{\xi_*}=V_\chi+M_0\sigma^2 .
$$
相乘 (2) 的前两行，$-4\log z\,h$ 的外窗均值为零。$ZQ_{\xi_*}$ 与 $-Zh^2$ 合起来留下 $ZM_0\sigma^2$，故得 (1)，误差实际为 $O(\rho)$。同理
$$
 \frac{2L^2}X\langle D,A_3\rangle_\chi
 =2s^2\{120M_0-Z(V_\chi+M_0\sigma^2)\}+O(\rho).
$$

两式相加得 $-2Zs^2V_\chi$，与[先合并 $P+D$ 时的 (3)](../README.md)一致。用[全奇数层的直接配对 (7)](../parity.md)减去 (1)，得到 $P$ 与所有奇数层 $j\ge5$ 的混合系数为 $2s^2M_0(120+(1-Z)\sigma^2)$。这里是两个完整算术和之差，两边都保留了全部重数。

原样平方 $P+A_3$ 得
$$
 \boxed{
 \frac{E_\chi(P+A_3)}X=
 M_0s^2+\frac{s^2}{L^2}
 \left((Z^2-1)V_\chi-240M_0+2(Z-1)M_0\sigma^2\right)
 +O(\rho/L^2).}
\tag{3}
$$

线性系数为 $0.360339760438651\ldots$，次系数为 $-86.407207941076172\ldots$。因此归一化到 $L^2 E_\chi/X$ 时，(3) 的 $M_0s^2L^2$ 是更高阶障碍。由 $O(X/L)$ 的三因子绝对质量和 $O(X)$ 的普通素数绝对质量，按[闭整数转移](../README.md)计算，未归一化的 (1) 费用为 $O(1/(XL))$，(3) 费用为 $O(1/X)$。含全部偶数层或更高奇数层的配对按 $O(L^4/X)$ 计。故这里所有结论同时适用于连续和闭整数观察。

## 3. 二阶移位及单中心结果

若 $\xi=\xi_*+d/L$，$d$ 有界，在单窗中仍固定，则 $h_\xi=h-2d/L$。由 (2) 一致得到
$$
 \frac{2L^2}X\langle P,A_3\rangle_\chi
 =2s^2M_0(2Zd-120+Z\sigma^2)+O(\rho).
$$

消去这一阶系数的唯一常数为 $d=60/Z-\sigma^2/2=36.43606024957987\ldots$。这是对移位族的附加分析。问题指定的 $\xi_*$ 对应 $d=0$，结论仍为 (1)。所有这些移位下 $L^2 E_\chi(A_3)/X\to M_*$，没有消掉三因子的非恒定对数轮廓。

另取 $\xi_0=m/2-c_S$，只考察固定窗的中心 $t=1$。这时 $h_{\xi_0}(1)=0$。由 (2)，

$$
 \frac{L^2 A_{3,\xi_0}(X)}{X}
 \longrightarrow 120s-Zs\sigma^2=83.0874371472679\ldots .
$$

其中 $-Zs\sigma^2=-0.0902245199255\ldots$ 是[12 月 8 日互异中心和的模型首系数](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/rh_x_dependent_cutoff_profile_cancellation_20261208/REPORT.md)。[中心域证明 (3)](center.md) 给出该中心和的严格首系数，并指出模型余项还要计入 $0.4387994473159\ldots\,X\log z/L^3$。这与完整三因子和的正极限相容，后者另含 $p^2q$ 的 $120s=83.17766166719\ldots$。没有把不同 $x$ 的自适应截断用于固定窗配对。

## 4. 核对与边界

在本目录运行

```sh
python3 -B check.py > rebuilt.json
cmp certificate.json rebuilt.json
```

[check.py](check.py) 使用上级 `verify.py` 的有理区间运算，核对文件 SHA-256 后导入。常数另从 $\log 2=\sum_{n\ge1}1/(n2^n)$ 及 $\pi=16\arctan(1/5)-4\arctan(1/239)$ 计算，前者尾项用几何上界，后者用交错级数上下界。后一恒等式可由 $\tan(4\arctan(1/5))=120/119$ 和正切差公式直接得到。核矩通过
$$
 \int_1^4 \Omega_1(v) v^w\,dv=\frac{4\cdot4^w-6\cdot2^w+2}{w(w+1)}
$$
在 $w=0$ 的导数重算，窗矩另对 $\psi'$ 部分积分求得。程序先在未中心化的源多项式中逐项积分，再核对 (1)–(3) 的化简常数。

有限检查逐个取全部素因子至少为 $5$、$\nu(n)=3$、$n\le30000$ 的整数，三个独立截断 $R=13,29,101$。每档覆盖 787 个互异中心源、580 个互异外部源和 498 个重因子源，核对互补除数配对、局部修正系数、两个活跃除数的真实互素恒等式，包含 $d=R$。这是有限代数核对，渐近式由书面证明给出。输出 [certificate.json](certificate.json) 的 SHA-256 为 `e732521de0b5ee9b9ca9d8b00684ba772b3e2729ab5a04008d70731f0c68b538`。上级 16 份输入见[清单](../sources.json)，另对照的自适应 `REPORT.md` 在 `87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa` 的 SHA-256 为 `1da2c8f347dac3ec24463a4d81e301cab528a79861b6fd71ca11dff7a6e77f51`。

上述结论给出具体组间相关的首项。全部有符号非对角项所需的次多项式界、负节点幂次节省和有理频率锚定相关仍未解决。下一步可分辨 $P$ 与 $A_5$ 的单独贡献，检验 $+86.4447628\ldots$ 在哪些高层间分配。
