# 固定整数的 Möbius 对角极限

## 1. 三个观察量

取自然对数，$L=\log 2$，$g=2L-1$，$b=1-g$。沿用[母题任务](../../../../research_tasks/RH_BRC_COUNT_CENTERED_CARRY_CLOSURE_20260909.md)、[已公开 V17 分支的公式](README.md)与[前稿](../rh_carry/shells.md)的定义。对 $n\ge1$，
$$
 c_m(n)=\lfloor 2n/m\rfloor-2\lfloor n/m\rfloor,\quad
 A_n=\sum_{m\le n}c_m(n),\quad \alpha_n=A_n/n,\quad
 J(n)=\sum_{m\le n}(c_m(n)-\alpha_n)\Lambda(m).
$$
原观察的能量为 $W(N)=\sum_{N\le n<2N}J(n)^2/n^2$。对实数 $x\ge1$，定义
$$
 K(x)=\sum_{m\le x}\big(\lfloor2x/m\rfloor-2\lfloor x/m\rfloor-g\big),
 \qquad a_d(n)=\mu(d)K(n/d)\log(n/d)\quad(d\le n).
$$
在 $n$ 处取形式平方的全部项、对角项和非对角项，依次为
$$
 Y(n)^2=\left(\sum_{d\le n}a_d(n)\right)^2,\quad
 D(n)=\sum_{d\le n}a_d(n)^2,\quad
 X(n)=Y(n)^2-D(n)=\sum_{d\ne e}a_d(n)a_e(n).
$$
这里 $Y(n)=\sum_{d\le n}a_d(n)$ 保留正负。非对角用有序对。它与[前稿的两壳内积](../rh_carry/shells.md)分组方式不同。

令 $\psi(x)=\sum_{m\le x}\Lambda(m)$，$E(x)=\psi(x)-x$，$\mathcal J(n)=\sum_{m\le n}(c_m(n)-g)\Lambda(m)$。有
$$
\begin{aligned}
 Y(n)&=\mathcal J(n)-g\log n
      =J(n)+K(n)\psi(n)/n-g\log n\\
     &=b E(n)-E(2n)+\log{2n\choose n}-2nL-g\log n.             \tag{1}
\end{aligned}
$$
确实，写 $K(n/d)=\sum_{d\mid m,\ m\le n}(c_m(n)-g)$。对给定 $m$，
$\sum_{d\mid m}\mu(d)\log(n/d)=1_{m=1}\log n+\Lambda(m)$。特别是 $c_1(n)=0$。末行由全部 $m\le2n$ 的进位经 $\Lambda$ 加权后得到 $\log{2n\choose n}$，而 $n<m\le2n$ 全进位。这也保留了 $N<p\le n$ 这部分素数。Stirling 公式给末行后三项之和 $O(\log(2n))$。

## 2. 逐点对角及其误差

**命题。** 有绝对常数
$$
 \boxed{\displaystyle
 D_*=\frac6{\pi^2}\int_1^\infty\frac{K(x)^2\log^2 x}{x^2}\,dx
 >\frac{73}{10},\qquad
 D(n)=D_*n+O\!\left(n^{6/7}\log^4(2n)\right).}                \tag{2}
$$
特别地，这里在单个 $n$ 处取极限，没有对 $n$ 先作块平均。

写 $D_0(x)=\sum_{j\le x}\lfloor x/j\rfloor$，$\Delta(x)=D_0(x)-x\log x-(2\gamma_E-1)x$，$\gamma_E$ 为 Euler 常数。则
$$
 K(x)=D_0(2x)-2D_0(x)-\lfloor2x\rfloor+b\lfloor x\rfloor
     =\Delta(2x)-2\Delta(x)+\{2x\}-b\{x\}.
$$
以下使用经典界 $\Delta(x)\ll x^{1/3}\log(2x)$。为明确所需精度，给出从二阶导数法及 Erdős–Turán 不等式的推导。双曲线法以 $\lfloor\sqrt x\rfloor$ 分割，并把调和数展开到 $1/(2\lfloor\sqrt x\rfloor)$，给
$$
 \Delta(x)=-2\sum_{m\le\sqrt x}(\{x/m\}-1/2)+O(1).
$$
$m\le 2x^{1/3}$ 用平凡界。其余按 $M<m\le 2M$ 分段，允许裁短。令 $H=\lfloor M x^{-1/3}\rfloor\ge1$。对任一整数 $h\ge1$，相位 $hx/t$ 在这段的二阶导数 $\asymp hx/M^3$，故
$$
 \left|\sum_m e^{2\pi i hx/m}\right|
 \ll (hx/M)^{1/2}+(M^3/(hx))^{1/2}.
$$
此二阶导数估计也可令 $\lambda=hx/M^3<1/16$，把一阶导数到整数的距离小于 $\sqrt\lambda$ 的片段单列。至多 $O(1+M\lambda)$ 段，各长 $O(1/\sqrt\lambda)$。余段用一阶导数检验各付 $O(1/\sqrt\lambda)$，由相邻相位差单调且到整数距离至少 $\sqrt\lambda$ 后分部求和即得。$\lambda\ge1/16$ 时平凡界足够。对分数部应用 Erdős–Turán 并积分分布函数，段误差
$$
 \ll M/H+(xH/M)^{1/2}+M^{3/2}/\sqrt x\ll x^{1/3}.
$$
于是 $K(x)\ll x^{1/3}\log(2x)$。特别地由 (1) 与 Chebyshev 界 $\psi(n)\ll n$，
$$
 |Y(n)-J(n)|\ll n^{1/3}\log(2n).                              \tag{3}
$$

置 $F(x)=K(x)^2\log^2 x$。有 $F(x)\ll x^{2/3}\log^4(2x)$，且在 $[M,2M]$ 上总变差
$\ll M^{4/3}\log^4(2M)$。这是因为 $K$ 由四个单调项线性组合，总变差 $\ll M\log(2M)$。用
$\sum_{d\le z}\mu^2(d)=6z/\pi^2+O(\sqrt z)$，按 $n/d\in[M,2M]$ 分部求和，
$$
 \sum_{d:\ n/d\in I}\mu^2(d)F(n/d)
    =\frac{6n}{\pi^2}\int_I F(x)x^{-2}dx
       +O\!\left(\sqrt n\, M^{5/6}\log^4(2M)\right)
$$
对该段的任意子区间 $I$ 成立，两端点可取可舍。平方自由计数式由 $\mu^2(d)=\sum_{q^2\mid d}\mu(q)$ 求和得到。将上式按二进段累加到 $M\asymp n^{3/7}$。剩余尾部 $n/d>n^{3/7}$ 用 $F$ 的点态界，每段的和与相应积分主项均为 $O(n M^{-1/3}\log^4(2M))$。从而得到 (2) 的误差和积分收敛性。

[有理数证书](check.py)证明 (2) 中积分的下界。对 $2\le j<65536$ 在 $[j/2,(j+1)/2)$ 取 $K(j/2)$ 和对数下界 $\log(j/2)$，每项的 $x^{-2}$ 积分为 $2/(j(j+1))$。由 (1) 前的定义，
$$
 K(j/2)=D_0(j)-2D_0(\lfloor j/2\rfloor)-j+b\lfloor j/2\rfloor.
$$
用 $\pi<22/7$，对有限和按定点整数向下取整仍得到严格大于 $73/10$ 的下界。舍去的无限尾为非负。

## 3. Mellin 极点与增长上界

取 $\Theta=\sup\{\Re\rho:\zeta(\rho)=0,\ 0<\Re\rho<1\}$，保留上确界可能不取得的情况。令
$$
 \mathcal Y(s)=\int_1^\infty Y(\lfloor x\rfloor)x^{-s-1}dx.
$$
它在 $\Re s>1$ 绝对收敛，并在 $\Re s>0$ 有亚纯延拓
$$
 \mathcal Y(s)=(2^s-b)
   \left(\frac{\zeta'(s)}{s\zeta(s)}+\frac1{s-1}\right)+H(s),       \tag{4}
$$
$H$ 在此半平面全纯。由 (1)，以 $b E(x)-E(2x)$ 替换被积函数的算术部分只付 $O(\log(2x))$，再用 $\int_1^\infty\psi(x)x^{-s-1}dx=-\zeta'(s)/(s\zeta(s))$ 即得。$s=1$ 处可去，每个不同非平凡零点 $\rho$ 无论重数 $m_\rho$ 多大均给简单极点，留数为 $m_\rho(2^\rho-b)/\rho\ne0$。

对 $N\ge2$ 另有
$$
 \|Y\|_N:=\left(\sum_{N\le n<2N}\frac{|Y(n)|^2}{n^2}\right)^{1/2}
 \ll N^{\Theta-1/2}.                                             \tag{5}
$$
逐个零点记 $\rho=\beta+i\gamma$。在 $s\ge0$ 的对数坐标设 $y(s)=e^{s/2}Y(\lfloor e^s\rfloor)/\lfloor e^s\rfloor$。由 (1) 和 von Mangoldt 显式公式，在每个紧窗按高度作 $L^2$ 极限有
$$
 y(s)=\sum_\rho A_\rho e^{(\rho-1/2)s}+O((1+s)e^{-s/2}),\qquad
 A_\rho=\frac{m_\rho(2^\rho-b)}{\rho},\qquad s\ge1.               \tag{6}
$$
固定整数和 $e^s$ 之间的切换对 $E$ 的损失为 $O(1+s)$。平滑修正和级数的识别见[前稿第 3 节](../rh_carry/shells.md)。具体地，对任意有限零点子集 $\mathcal A$，有
$$
 \int_{\log N}^{\log N+2}
 \left|\sum_{\rho\in\mathcal A} A_\rho e^{(\rho-1/2)s}\right|^2ds
 \ll\sum_{\rho\in\mathcal A}
 \frac{m_\rho\log(2+|\gamma|)}{|\rho|^2} N^{2\beta-1}.
$$
取光滑紧支撑上界覆盖长度 2 的窗，两次分部积分给差频衰减 $(1+|\gamma-\gamma'|)^{-2}$，按单位高窗卷积并用每窗零点总重数 $O(\log(2+|\gamma|))$ 即得。这也适用于把 $2^\rho-b$ 换成任一一致有界系数。右端在全部零点上绝对收敛且 $\ll N^{2\Theta-1}$，从而得 (5)。式 (6) 只要求几乎处处成立。
