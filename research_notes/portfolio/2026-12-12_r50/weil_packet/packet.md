# 角向平移、整函数乘子和未知零点

参数与变换约定见[主文](README.md)。记 $\operatorname{sinc}z=\sin z/z$，在 0 处取 1。构造
$$
 h=(1-\delta)h_1+\delta h_2 .
$$
$h_1$ 负责未验证高度的精度，$h_2$ 只需给出容易计算的质量下界。两者都能正分解成前 $M$ 阶矩为零的分量。整个论证只用有限高度验证。

## 1. 角向投影

令
$$
 c_k=\int_0^{2\pi}\sin^{2k}\theta\,\frac{d\theta}{2\pi}
 =4^{-k}\binom{2k}{k}\ge\frac1{2k+1},\qquad
 u_n(z)=\frac1{\sqrt{c_k}}
 \int_0^{2\pi}\sin^k\theta\,e^{iaz\cos\theta-in\theta}\frac{d\theta}{2\pi}.
$$
这是实轴位移 $a\cos\theta$ 的复加权平均所对应的乘子。定义
$$
 h_1(z)=1-\sum_{|n|<M+k}u_n(z)u_n^\#(z)
       =\sum_{|n|\ge M+k}u_n(z)u_n^\#(z).
$$
第二个等号由分别取 $z,\bar z$ 的周期函数作 Parseval 配对得到，两边乘积中的相位恰好相消。级数也在任意紧集上一致绝对收敛，可对积分分部两次。特别地 $0\le h_1(t)\le1$ 对实 $t$ 成立。由第一式，$h_1G$ 是光滑函数的变换，物理支撑在 $[-2A,2A]$。由第二式，可取 $\widehat g_n=u_n F$，其物理支撑在 $[-A,A]$。因 $\sin^k\theta\cos^j\theta$ 的频次至多 $k+j$，所留各 $u_n$ 在原点均至少有 $M$ 阶零，给出主文 (2)。

几何侧的逐项求和如下。伽马积分可对 $|D(t)|$ 用 Tonelli，因 $\sum_n|u_n(t)|^2=1$ 且 $F$ 快速下降。每个平移的自相关绝对值至多 $\|g_n\|_2^2$，其和至多 1。等价地，将每个实轴模方乘以一个单位模相位后作反演，有限多个平移项都可交换积分和级数。极项在固定复点取值，按上述绝对收敛列入。

## 2. 复带内的低阶尾

设 $z=t+iy$，$|t|\ge H$，$|y|\le1/2$，记
$$
 r=|t|/H,\qquad \eta=k/(aH)<10^{-5},\qquad s=|\sin\theta|.
$$
在 $u_n$ 的积分中将路径移至 $\theta-i\eta\sin\theta\,\operatorname{sgn}(t)$。被积函数为整函数，两端点不动，路径导数绝对值至多 2。新路径上
$$
 |\sin(\theta-i\eta\sin\theta\,\operatorname{sgn}(t))|^2
 =s^2+\sinh^2(\eta\sin\theta)\le s^2(1+4\eta^2).
$$
新余弦虚部与 $t$ 同号或为零，绝对值至少 $\eta s^2$，实部绝对值至多 2。对 $|n|<M+k<(1-\epsilon)aH$，连同 $\sin^k$ 后的模长上界为
$$
 \exp(2k\eta^2+a)\,s^k\exp\!\big(k((1-\epsilon)s-rs^2)\big).
$$
其中 $2k\eta^2+a<1$。分出 $s^2e^{-k(r-1)s^2}\le1/r$，这是由
$r s^2 e^{-r s^2+s^2}\le1$ 得到。余下有
$$
 \begin{aligned}
 \log s+(1-\epsilon)s-s^2
 &\le -(1-s)^2-\epsilon s\le-\epsilon+\epsilon^2/4,\\
 (1-\epsilon)s-s^2&\le1/4 .
 \end{aligned}
$$
第一式用于 $k-2$ 次幂，$s=0$ 直接由原式取零。因 $(k-2)(\epsilon-\epsilon^2/4)>998$，得
$$
 |u_n(z)|,\ |u_n^\#(z)|\le 2\sqrt{2k+1}\,2^{-995}/r.
$$
把小于 $2(M+k)$ 项加起来，得
$$
 |1-h_1(z)|\le 10^{19}2^{-1990}r^{-2}<10^{-60}r^{-2}.
$$

## 3. 补入正质量

记 $b=a/M$，$s_0(z)=\operatorname{sinc}(bz)$，令
$$
 v=1-s_0^2,\qquad h_2=v^M .
$$
实轴有 $0\le v\le1$。取 $U,V$ 独立均匀分布于 $[-b,b]$，有 $v(t)=\mathbb E|\sqrt2\sin(t(U-V)/2)|^2$。将 $F$ 乘以 $M$ 个独立的上述正弦因子（每个含 $\sqrt2$），再取模方平均，即给 $h_2|F|^2$。各分量位移总开销至多 $Mb=a$，原点零阶数至少为 $M$。复带内的恒等式按整函数延拓，合成后 $h_2G$ 的反变换支撑在 $[-2A,2A]$。因 $M$ 有限，每个因子的物理卷积测度有统一有限总变差，所有几何侧积分及取值均可与期望交换。

在第 2 节的复带内，
$$
 |s_0(z)|^2\le\frac{\cosh^2(b/2)}{(b|t|)^2}
 \le\frac{(1-b^2/4)^{-2}}{(bH)^2}r^{-2}\le r^{-2},
 \qquad |\Im s_0(z)|\le (b/2)e^{b/2}\le b .
$$
第二式由均匀分布的积分表示得出。于是
$$
 |v(z)|^2=(1-|s_0(z)|^2)^2+4(\Im s_0(z))^2\le1+4b^2.
$$
由 $Mb^2<1/8$，有 $|v|^j\le2$ 对 $0\le j\le M$ 成立，故
$$
 |1-h_2(z)|\le |s_0(z)|^2\sum_{j=0}^{M-1}|v(z)|^j\le2M r^{-2}.
$$
和第 2 节合并得 $|1-h|\le (10^{-60}+2M\delta)r^{-2}<10^{-50}r^{-2}$，即主文 (3)。

最后，$0<bB<1$，且
$$
 1-\left(1-(bB)^2/6+(bB)^4/120\right)^2>7/100000.
$$
$\operatorname{sinc}x$ 在 $[0,\pi]$ 单调下降至零，此后模长至多 $1/\pi$。故实轴 $|t|\ge B$ 时 $v(t)>7/100000$。用[紧支撑强制带外质量的估计 (3)](../weil/README.md)，
$$
 Z\ge \delta\int_{|t|\ge B} v(t)^M |F(t)|^2\frac{dt}{2\pi}
 \ge \tfrac12\delta(7/100000)^M e^{-2LB}.
$$
这就完成主文 (4)。
