# 显式的周长常数

在 [下界证明](lower.md) 的冻结解析输入下，$\alpha=1$ 时有一个易于复算的具体版本

$$
 \mathcal D_\Omega(k_1)\ \ge\ \frac3{1000}(P+S)-2^{30}B_\partial .
 \tag{31}
$$

以下推导的常数较宽。它同时给出每个正参数的计算公式，不需要在有限网格外假设函数仍有相同符号。

## 1. 用谱列总变差给出点态包络

在冻结稿的 [列谱公式](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex#L763-L875) 中写 $\kappa=\pi/36$，$P_l$ 是正弦积的 Fourier 系数，与本稿短边缺陷 $P$ 无关。由 [矩阵范数约定](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex#L1068-L1075) 和 [有限证书](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex#L1295-L1337)，两类尾列的谱总变差分别至多

$$
 w_c=4\kappa^2\sum_{l=1}^{15}l^2|P_l|<119,\qquad
 w_d=4\kappa\sum_{l=1}^{15}l|P_l|<119 .
$$

零是正弦积的零点，故 $|P_0|\le2\sum_{l>0}|P_l|$。直接对折叠原子质量求绝对值，有限双极列至多 $w_c$，因为
$l+2\sum_{j=1}^{l-1}(l-j)=l^2$。
有限单极列至多 $\kappa|P_0|+w_d\le 3w_d/2<179$。正弦积本身的谱总变差至多 $w_d/\kappa<1428$。这些界已经包含折叠，零频质量只取一次。

[两侧系数列表和修正](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex#L1719-L1726) 给出每侧完整输入 $U_i$ 的总谱质量上界

$$
 179(3+10^{-5})+119\cdot 3\cdot10^{-9}+1428\cdot 0.006<550.
$$

[高斯波的变换式](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex#L922-L979) 中每枚波及其变换的衰减均至少为 $e^{-\pi b h_0|x|^2}$，即绝对值分别至多该量和该量乘 $1/(bh_0)<7/2$。又 $\pi b h_0>9/10$。对 $t\ge1$，$1/(Q_1 z e^{1/z})\le1/(0.157e)$，所以 $f_t$ 与 $\widehat f_t$ 的绝对值均至多 $6000e^{-0.9|x|^2}$。这里已把 $U_1+\widehat U_2$ 或 $U_2+\widehat U_1$ 的两份谱质量计入。

取

$$
 B=6001\max(1,\alpha^{-1}),\qquad
 \beta=\min(\pi\alpha,9/10).
$$

若 $\alpha<1$ 用 $f_\alpha=k_\alpha-\alpha^{-1}\widehat f_{1/\alpha}$。又因 $\widehat f_\alpha\ge0$，有 $|f_\alpha(x)|\le f_\alpha(0)\le1$。于是全范围内

$$
 |f_\alpha(x)|\le\min(1,B e^{-\beta |x|^2}).
 \tag{32}
$$

## 2. 箱计数与显式余量

置 $\ell=d/4$，$r_*=\sqrt{\log B/\beta}$，$D=\pi(1+\log B)/\beta$，并令

$$
 u=r_*+\sqrt2\,\ell,\quad
 m_1=u+\tfrac12\sqrt{\pi/\beta},\qquad
 m_2=u^2+u\sqrt{\pi/\beta}+1/\beta .
$$

由 (32) 的极坐标积分，
$\int_{|x|\ge s}|f_\alpha(x)|\,dx\le D w(s)$，
其中 $w(s)=e^{-\beta(s-r_*)_+^2}$。对 $s\le r_*$ 用总积分，对较大 $s$ 用 $s^2-r_*^2\ge(s-r_*)^2$ 即可。把 $w(s)$ 写成非负随机变量 $r_*+T$ 的尾概率，$T$ 的尾为 $e^{-\beta t^2}$。这里仅用层积分公式，$m_1,m_2$ 是 $u+T$ 的一、二阶矩。

设周长 $L=\operatorname{per}(\Omega)$，小方箱 $i$ 中 $w_i$ 为 $w(\operatorname{dist}(x,\partial\Omega))$ 在其窗内部分的上确界，空箱置零。距边界至多 $r$ 的窗内带面积至多 $Lr$。内外合计至多 $2Lr+\pi r^2$，对圆和正方形都可直接计算。所有碰到内带的方箱均在厚度 $r+\sqrt2\,\ell$ 的双侧带内。因此

$$
 \sum_i w_i\le (2Lm_1+\pi m_2)/\ell^2,\qquad
 \int_\Omega w(\operatorname{dist}(x,\partial\Omega))dx\le Lm_1 .
$$

同箱两点有 $h\ge7/8$，所以 $\sum_i n_i(n_i-1)\le64 P/49$。离散积分两倍的代价至多
$2D(\sum_i w_i+(8/7)\sqrt{P\sum_i w_i})$。
用 $g_\alpha P/2$ 吸收根式，再加连续积分误差，故 [式 (L)](lower.md) 中可取

$$
 C_\alpha=\frac{2m_1+\pi m_2}{\ell^2}
       \left(2D+\frac{128D^2}{49g_\alpha}\right)+D m_1 .
 \tag{33}
$$

## 3. 参数一的有理上界

以 $333/106<\pi<22/7$ 和 $12/7<\sqrt3<1351/780$ 为界。$Q_1$ 的有限乘积中每个正弦都可反射到 $[0,\pi/2]$。在端点直接取一，其余用 $\pi$ 上界代入，再用到九次的正弦 Taylor 上多项式，得到 $Q_1<1/3$。由 $\pi(d^2-h_0)>5/2$、$\pi d^2<11/3$ 及 $e^{11/3}<40$，得 $g_1>0.006$。另外 $e^9>6001$，故 $\log B<9$、$D<35$、$u<3.6$、$m_1<4.6$、$m_2<21$，且 $\ell^{-2}<14$。代入 (33) 得

$$
 C_1<14(2\cdot4.6+21\cdot22/7)
 \left(70+\frac{128\cdot35^2}{49\cdot0.006}\right)+35\cdot4.6<2^{30}.
$$

[有理复算](verify.py) 对这些终值使用分数、不等式的平方以及指数级数的几何余项。上游输入的证据边界不随这一复算改变。
