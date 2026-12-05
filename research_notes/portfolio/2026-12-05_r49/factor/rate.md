# 两个自然层的定量收敛率与未获逐迹支配的质量

设 $X=2^k$，$L=\log X$，$M=225^{\lfloor L/(20\log225)\rfloor}$，$\phi=\varphi(M)$。沿用正式近层、远层的原区间、阈值及全分母。细观测为 $(u,v)=(pq,\lceil\sqrt{pq}\rceil)\bmod M$，分布记为 $P_0,P_1$。近层参照 $Q_0$ 由两个独立均匀单位 $(a,b)$ 映为 $(ab,(a+b)/2)$，远层参照 $Q_1$ 在 $U(M)\times\mathbb Z/M$ 均匀。本文所有 $\log$ 均为自然对数。[R47 的参照模型和定性极限](https://github.com/awdawmip/enterprise-math/blob/30a0cde0872c9c61925710e2ba42ee295564ba45/research_notes/portfolio/2026-12-05_r47/factor/README.md) · [R48 的异常项审算](https://github.com/awdawmip/enterprise-math/blob/30a0cde0872c9c61925710e2ba42ee295564ba45/research_notes/portfolio/2026-12-05_r48/factor/source_audit.md)

**定理。** 存在常数 $b,C>0$，对所有充分大 $k$，令 $E=L^{1/4}/(\log L)^{3/4}$，则

$$
 \|P_0-Q_0\|_{\rm TV}+\|P_1-Q_1\|_{\rm TV}
 + |B_k-19/288|+|O_k-19/288| \le C e^{-bE} .
$$

记 $\mathcal E_k$ 为那些原点通过、且自然远层质量严格大于近层质量的**完整迹**。其细格原像在均匀远参照中的概率也为 $O(e^{-bE})$。这些例外迹合计至多覆盖 $O(M\phi e^{-bE})$ 个细格；这个个数上界仍不能列出每一个例外。$e^{-bE}$ 优于每一固定负对数幂；未给显式起始 $k$。

## 解析输入与窗口范围

短窗 $H\asymp\sqrt X$，令 $\Delta_a(y,H)$ 为 $(y-H,y]$ 内 $a\bmod M$ 的素数计数减 $\phi^{-1}\int_{y-H}^y dt/\log t$。本模数的素支集固定、实特征的本原导子整除 15。结合 Iwaniec 的无零区、固定模数全特征零密度和 Harm v2 定理 2.11，前件已证

$$
 \sum_a\int_{cX}^{CX}|\Delta_a(y,H)|^2dy \ll H^2X\phi^{-1}e^{-c_0 E}
$$

对固定 $0<c<C$ 及 $H/\sqrt X$ 的任一固定紧正区间一致成立。由 Cauchy–Schwarz，积分的全部类绝对误差和至多 $O(XH e^{-c_0 E/2})$。以实端点的单位区间平均替代整数端点，所有类计数合计至多改变常数个素数，光滑主项的合计误差也有界。所以任意子集的首素数 $p$ 均可取，$\sum_{p}\sum_a|\Delta_a(p+H,H)|\ll XH e^{-c_0 E/2}+X$。所得常数与所选起点集合无关。[短窗原推导](https://github.com/awdawmip/enterprise-math/blob/30a0cde0872c9c61925710e2ba42ee295564ba45/research_notes/portfolio/2026-12-05_r47/factor/smooth_modulus.md) · [Harm，定理 2.11](https://arxiv.org/html/2507.15334v2#S2.SS2)

选定充分小的绝对 $b>0$，写 $\delta=e^{-bE}$。对 $p\asymp X$ 中所有长度 $W\asymp\delta X$ 的区间 $I$，Harm 定理 2.4 给出逐类的一致式

$$
 \#\{p\in I:p\equiv a\pmod M\}
 =\frac{1+O(e^{-c_1 E})}{\phi}\int_I\frac{dt}{\log t} .
$$

具体地，其窗口门槛在密度指数 $A=3$ 下至多 $M^2 X^{2/3+o(1)}\le X^{23/30+o(1)}$。当前 $W=X^{1-o(1)}$。非例外误差除以主项至多 $O(L[M^2X^{2/3}\log(MX)/W]^{1-\tau})$，其中 $1-\tau\gg(L\log L)^{-3/4}$。中括号至多 $X^{-1/5}$，故可用与 $0<b\le1$ 无关的 $c_1>0$；固定实零点项另有幂次节省。取 $b<\min(1,c_0/8,c_1/4)$。全程保留积分主项；把 $1/\log p$ 粗换为 $1/L$ 会引入较大的对数误差。[Harm，定理 2.4](https://arxiv.org/html/2507.15334v2#S2.SS1)

## 近层的全分母

设 $a_0=\sqrt{1.5}$、$a_1=\sqrt{1.53}$，令 $H(p)=2+2\sqrt{2p}$。原点层条件等价于 $0<q-p<H(p)$。在 $p\in[a_0X,a_1X]$ 上暂取整条窗口，与真实乘积区间有别的素数对全落在两端宽 $O(\sqrt X)$ 的带内，两端合计即使用全部整数也只有 $O(X)$ 对；此范围内 $q\le2p$ 自动成立。将该 p 区间分为 $O(\delta^{-1})$ 个等宽箱，每箱宽 $\asymp\delta X$，用 $H$ 在箱内的最小、最大值夹逼。两窗口宽度之差 $O(\delta\sqrt X+1)$，整数及严格端点的误差至多每个首数常数项。

对一个箱 I 和上下窗之一 $h$，用前述短窗所有次类误差界，并把首数按类归组。全体有序类对的 $\ell^1$ 误差不超过 $O(X\sqrt X e^{-c_0E/2}+X)$。主项中对 $p\in I$ 可用 $h/\log p_I$ 替换 $\int_p^{p+h}dt/\log t$，其中 $p_I$ 为箱中点；其相对误差 $O((\delta+X^{-1/2})/L)$ 来自对数的导数。再用上段长窗式，保留首素数主项 $\int_I dt/\log t$，于是该箱、此固定窗口的计数向量距常数向量

$$
 \frac1{\phi^2}\left(\int_I\frac{dt}{\log t}\right)\frac{h}{\log p_I}
$$

的 $\ell^1$ 误差，至多为该箱总主项的 $O(\delta+e^{-c_1E})$ 加该短窗误差。上下窗的常数主项总差相对于 $S=X^{3/2}/L^2$ 为 $O(\delta+X^{-1/2})$。对箱求和，$\delta^{-1}(X^{3/2}e^{-c_0E/2}+X)=O(S\delta)$。故原始全向量距某个均匀向量的 $\ell^1$ 误差是 $O(S\delta)$，该均匀向量的总质量 $\asymp S$。以真实全层总量归一化，仅再增加同阶误差；推前到细格使总变差不增。

## 远层的相位和边界

把紧区域缩放为 $(p/X,q/X)$，用边长 $\asymp\delta$ 的正方形网格。其约束包含产品的两条双曲线、因子比边界、以及 $(\sqrt{q/X}-\sqrt{p/X})^2/2$ 的一个固定正水平集；后者为 $q/X=(\sqrt{p/X}+c)^2$ 的光滑弧。取整位移只加入 $O(1/X)$ 厚的带。与边界相交的格数 $O(\delta^{-1})$。每格两边的长窗素数总数各 $O(\delta X/L)$，故相对整个远层（规模 $\asymp X^2/L^2$）的边界质量 $O(\delta)$。内含的固定正面积小域与长窗下界保证相应的全层下界。

在每个内格和每个指定的因子单位类对中，素数对数 $D\asymp\delta^2 X^2/(\phi^2L^2)$。长窗式使这些类对计数相对均匀主项的误差为 $O(e^{-c_1E})$。取频率上限 $K=\lceil M/\delta\rceil$。前件对 $S_j=\sum_{p,q}\exp(2\pi i j\sqrt{pq}/M)$ 的 Cauchy–Schwarz 一阶差分界，在上述紧范围内为

$$ |S_j|\ll\sqrt{DX\,(1+j/M)(1+L/j)} . $$

常数只取决于最外紧范围：把第二个箱分至多 $O(1+j/M)$ 片，使相位单位增量绝对值不超过 $1/4$；在第一箱对所有整数求和，其长度不超过 $O(X)$。此推导也适用于缩小的箱和不同的两个素数类。每个长 $1/M$ 的相位窗的 Erdős–Turán 误差，除以 $D/M$ 至多

$$
 O\left(\frac M K + M\sqrt{X/D}\,\delta^{-1/2}\sqrt{1+L}\log(2K)\right)
 \ll \delta + X^{-2/5}\delta^{-3/2}L^{5/2} = O(\delta).
$$

这里使用 $M\phi\le X^{1/10}$、$\log K\ll L$。对所有相位及内格相加，保留各格准确的两个长窗积分主项，不会累积相对误差。边界实际直方图的全部质量与均匀填充同样最多相差 $O(\delta)$。再将单位对映到乘积并按全分母归一，得到远层的断言。[一阶差分与调和求和](https://github.com/awdawmip/enterprise-math/blob/30a0cde0872c9c61925710e2ba42ee295564ba45/research_notes/portfolio/2026-12-05_r45/factor/README.md#L37)

## 从细格到统计量和例外完整迹

对任一原点通过细格，近参照概率与远参照概率之比至少为 $M/\phi=15/8$：方程 $(a-v)^2=v^2-u$ 至少有一根，且因 $u$ 为单位，两因子都是单位。每条通过迹的整条细格原像都满足这个比值下界。近层必通过原点。对例外迹求和，写 $P_i(\tau),Q_i(\tau)$ 为对应推前质量，则

$$
 \tfrac78 Q_1(\mathcal E_k) \le \sum_{\tau\in\mathcal E_k}
 [(Q_0(\tau)-P_0(\tau))_+ +(P_1(\tau)-Q_1(\tau))_+]
 \le \|P_0-Q_0\|_{\rm TV}+\|P_1-Q_1\|_{\rm TV} .
$$

特别地 $B_k-O_k\le \|P_0-Q_0\|_{\rm TV}+\|P_1-Q_1\|_{\rm TV}$。均匀远参照在原点的通过概率距其极限 $19/288$ 至多 $3^{-2e}+5^{-2e}$，因为与对应无限素进模型的判断只可能在局部差值整除到顶层时不同。这两个概率分别为 $3^{-2e},5^{-2e}$，其和为 $O(X^{-c})$，某 $c>0$。对自然远分布的单事件再用总变差界即得定理。[局部极限与常数](https://github.com/awdawmip/enterprise-math/blob/30a0cde0872c9c61925710e2ba42ee295564ba45/research_notes/portfolio/2026-12-05_r47/factor/README.md#L39)

在本目录运行 `python -B arithmetic_checks.py`，以有理数核对窗口指数和三个小模数的参照余量。程序在 215 个原点通过细格上分别构造扰动分布，检验质量比、例外质量界与重叠差恒等式。它测试有限代数部分，解析速率来自上文证明。[精确算术检查](arithmetic_checks.py)
