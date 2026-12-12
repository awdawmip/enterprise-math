# 零矩给出的局部频率门槛及其 Schur 证书

用[主文](README.md)的参数，先取满足其中 (2) 的 $g$，$\|g\|_2=1$。以下只使用几何侧，零点位置不参与。

## 1. 局部估计

写 $x=A\cos\theta$，$s=|\sin\theta|=\sqrt{1-x^2/A^2}$。我们需要
$$
 \int_{|t|\ge T/u}|\widehat g(t)|^2\frac{dt}{2\pi}
 \ge \int_{s\le(1-2\epsilon)u}|g(x)|^2dx-3\cdot10^{-15},
 \qquad 1/K\le u\le1, \tag{1}
$$
以及 $\int_{|t|\le T}|\widehat g(t)|^2dt/(2\pi)\le10^{-30}$。

构造实偶 $2\pi$ 周期函数 $m=m_u$。从集合 $s\le(1-3\epsilon/2)u$ 的示性函数起，依次卷积 $q+1$ 个 $[-b,b]$ 上的均匀概率，其中
$$
 q=24,\qquad b=\frac{\epsilon}{2(q+1)K}.
$$
因 $s$ 为 1-Lipschitz，$0\le m\le1$，在 $s\le(1-2\epsilon)u$ 处等于 1，支撑包含于 $s\le(1-\epsilon)u$。均匀概率的分布导数是总变差 $1/b$ 的两点差，故 $m$ 有 $q$ 阶连续导数且 $\|m^{(j)}\|_\infty\le b^{-j}$ 对 $0\le j\le q$ 成立。末个均匀概率卷积保证了连续性。由偶性，可把 $m$ 看成 $x$ 的函数。

对 $|t|\le T/u$，把
$$
 m(\theta)e^{itA\cos\theta}
$$
按角变量的傅里叶展开截在 $|n|<M$，这是 $x/A$ 的次数小于 $M$ 的多项式，因为各对称项合成 $\cos(n\theta)$。下面证明一致误差小于 $10^{-23}$。对 $m\equiv1$、$|t|\le T$ 也有同一界。

考虑 $|n|\ge M$，相位 $\phi=(At\cos\theta-n\theta)/|n|$，记 $\omega=\phi'$。在所论支撑上 $|\omega|\ge\epsilon$，因 $A|t|s/|n|\le(1-\epsilon)^2$，对常数 $m$ 则上界为 $1-\epsilon$。$\omega$ 的各阶正阶导数模长至多 $K$。取 $C=4K/\epsilon$，在所论支撑上使用
$$
 \|v\|_r=\sup_\theta \sum_{j=0}^r\frac{|v^{(j)}(\theta)|}{C^j j!}.
$$
这满足乘积上界 $\|vw\|_r\le\|v\|_r\|w\|_r$ 和导数界 $\|v'\|_{r-1}\le rC\|v\|_r$。逐点把截断 Taylor 多项式视为模 $X^{q+1}$ 的多项式，用系数在 $1/C$ 处的绝对和作范数。$\omega$ 的非常数部分范数至多 $K(e^{1/C}-1)\le2K/C=\epsilon/2$，常数项绝对值至少 $\epsilon$。展开倒数的几何级数给 $\|1/\omega\|_q\le 2/\epsilon$。同时 $\|m\|_q\le e^{1/(bC)}=e^{(q+1)/2}<3^{13}$。

分部积分 $q$ 次，每次把振幅 $v$ 换成 $(v/\omega)'$ 并付出 $1/|n|$。只须在支撑的邻域取倒数，乘积在支撑外取零，周期边界项相消。利用上述范数，每个系数的模长至多 $3^{13}q!(8K/(\epsilon^2|n|))^q$。对正负频率求和，一致误差至多
$$
 E=\frac{2\cdot 3^{13}q!}{q-1}
       \left(\frac{8K}{\epsilon^2}\right)^q(M-1)^{1-q}<10^{-23}.
$$

由零矩，$|\widehat{mg}(t)|\le \|g\|_1 E\le\sqrt{2A}E$。对应低频带在 $dt/(2\pi)$ 下的平方范数不超过 $2ATK E^2<10^{-30}$。取 $m\equiv1$ 就得所需的全局估计。对局部的 $m_u$，将 $g=mg+(1-m)g$，用三角不等式及 Plancherel，得
$$
 \int_{|t|\le T/u}|\widehat g(t)|^2\frac{dt}{2\pi}
 \le(\|(1-m)g\|_2+10^{-15})^2
 \le1-\int_{s\le(1-2\epsilon)u}|g|^2dx+3\cdot10^{-15}.
$$
这就证明 (1)。

## 2. 积成势函数

沿用[伽马界](../weil/README.md) $D(t)>-7$ 及 $|t|\ge4$ 时 $D(t)\ge\log(|t|/(2\pi))-1/|t|$。设 $D_0=\log(T/(2\pi))-1/T$。用 $3<\pi<22/7$ 可验 $22.645<D_0<23$。于是全轴有
$$
 D(t)\ge D_0+\int_{1/K}^1\mathbf1_{\{|t|\ge T/u\}}\frac{du}{u}
       -30\mathbf1_{\{|t|<T\}}.
$$
将 (1) 按 $du/u$ 积分，用 $\log K<4$。每个 $x$ 处的积分权至少为
$$
 V(x)-\log(500/499),\qquad V(x)=-\log\max(s,1/K),
$$
因为把条件 $s\le u$ 换成 $s\le(1-2\epsilon)u$ 所损至多 $\log(1/(1-2\epsilon))$。故伽马积分下界为
$$
 D_0+\int_{-A}^A V(x)|g(x)|^2dx
       -\log(500/499)-12\cdot10^{-15}-30\cdot10^{-30}.
$$
在两极点，以 $e^{\mp x/2}$ 的 39 次 Taylor 多项式用尽其相应零矩，余项给
$$
 |\widehat g(\pm i/2)|^2\le2A e^A (2^{40}/40!)^2<10^{-40}.
$$
所以极项和最多再损 $2\cdot10^{-40}$。利用 $\log(500/499)<0.0021$，恢复范数即得主文第 3 节第一个不等式。

## 3. 带势 Schur 估计

令 $D_*=16384$，$S=10^{24}$，按 $x$ 递增把 $[-A,A]$ 分为 $D_*$ 个等长格，编号自 0 起。对每格给出正整数 $w_i$，全体越界指标取零。每个素数幂 $n=p^j\le429$ 计算
$$
 k_n=\left\lfloor\frac{D_*\log n}{2A}\right\rfloor,\qquad
 U_n\ge S\frac{\log p}{\sqrt n}.
$$
这里 $429<e^{2A}<430$。在第 $i$ 格令
$$
 d_i=\max(0,|2i+1-D_*|-1),\qquad
 0\le v_i\le\frac S2\log\frac{D_*^2}
                   {\max(D_*^2-d_i^2,D_*^2/K^2)}.
$$
因该格 $|x|/A\ge d_i/D_*$，所以 $v_i\le S V(x)$。记
$$
 B_i(w)=\sum_n U_n\big(\max(w_{i+k_n},w_{i+k_n+1})
                        +\max(w_{i-k_n},w_{i-k_n-1})\big).
$$
[整数复算](verify.py)对 101 个素数幂和全部格给出
$$
 \frac{B_i(w)-v_iw_i}{S w_i}\le22.635827989< R. \tag{2}
$$
正向、负向平移的落格各只有所示两个可能，故以 $w$ 为分段常数，几乎处处 $P_Aw\le (R+V)w$。对每个平移配对用
$2|g(x)g(y)|\le |g(x)|^2w(y)/w(x)+|g(y)|^2w(x)/w(y)$
后换元积分，得 $\langle g,P_A g\rangle\le\int (R+V)|g|^2dx$，即主文第 3 节第二个不等式。这里没有把 $g$ 限制到分段常数空间。

为复现 (2)，对数沿用[此前证书第 4 节](../weil/README.md)的 28 项有理包围。程序验证 $k_n$ 的上下界一致。$U_n$ 使用对数上界和 $\lfloor S\sqrt n\rfloor/S$，向上取整。$v_i$ 使用对数下界向下取整。从全部 $w_i=10^{10}$ 开始，同时做 35 步
$$
 w_i\longleftarrow
 \left\lfloor\frac{(RS-v_i)w_i+B_i(w)}{2RS}\right\rfloor .
$$
这只用于产生候选。程序随后从头检验正性及 (2)，不依赖迭代收敛。
