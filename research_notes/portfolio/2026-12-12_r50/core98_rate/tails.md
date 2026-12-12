# 从加权比较到尾概率

使用[正文](README.md)记号。下面均取充分大的 $X$，$u_0$ 固定。对 $|\tau|\le\tau_0$（必要时减小 $\tau_0$）记
$$
         K(\tau)=\log A(\tau),\qquad
         d\nu_\tau=e^{\tau Z-K(\tau)}d\nu .
$$
由[原素数倒数和](../core98_normal/labels.md)，有
$$
  K^{(i)}(\tau)=L\Psi^{(i)}(\tau)+O(1),\qquad 0\le i\le3,\qquad
  K(\tau)-L\Psi(\tau)=O(|\tau|).                                    \tag{14}
$$
确实，每个 $17<p\le z_{u_0}$ 的因子是
$$
    1+\frac4{p+1}(e^\tau-1)
           +\frac{4{\bf1}_{p\equiv1\bmod8}}{p+1}(e^{-\tau}-1).
$$
取对数后保留一阶项，余项及前三阶导数 $O(p^{-2})$，对原式在零处取值再用导数比较得到 (14) 末式。

## 1　正态近似

独立模型均值为 $3L+O(1)$，方差为 $5L+O(1)$，中心三阶绝对矩的逐项和 $O(L)$。由独立非同分布变量的 Berry–Esseen 定理（亦见[前篇](../core98_normal/probability.md)），
$$
       \nu(Z\le k)=\Phi\left(\frac{k-3L}{\sqrt{5L}}\right)+O(L^{-1/2})
$$
对所有整数 $k$ 一致。中心和尺度的有界误差可用 $\Phi'$ 和 $x\Phi'(x)$ 的有界性。取比较定理 (3) 中 $\tau=0$ 转到 $\mu(V\le k)$。在 $|k|>10^4L$ 时用单调性及两个端点处的正态尾界补全。任意实门槛取整至多再花 $O(L^{-1/2})$。

对五个实门槛的最小值 $b$，有
$$
   \{n\le b\}\subseteq\bigcap_i\{N_i\le b_i\}\subseteq\{h\le b\}.
$$
用上述单量结论即得联合上界。将所有门槛取为同一个数，概率为 $\mu(n\le b)$，在 $[\lfloor3L\rfloor,\lfloor3L\rfloor+1)$ 上为常数。对应正态值变化 $\gg L^{-1/2}$，故一致误差的下界同阶。相邻整数作差亦得点概率上界。这证明 (1)。

## 2　实倾斜下的局部估计

设 $m_\tau=K'(\tau),\ \sigma_\tau^2=K''(\tau)\asymp L$。对每个整数 $j$，有一致的
$$
 \nu_\tau(Z=j)=\frac1{\sqrt{2\pi}\sigma_\tau}
       \exp\left(-\frac{(j-m_\tau)^2}{2\sigma_\tau^2}\right)+O(1/L).
                                                                    \tag{15}
$$
[局部筛式 (7)](local.md)证明中的特征函数绝对值界 $\exp(-c L\xi^2)$ 对 $|\xi|\le\pi$ 成立。取 $|\xi|\le L^{-2/5}$，各素数中心化特征函数的对数为负方差乘 $\xi^2/2$ 加 $O(|\xi|^3/p)$，由有界支撑及三阶绝对矩即得。乘积与中心化正态特征函数之差在此段绝对值
$$
          \ll L|\xi|^3 e^{-cL\xi^2},
$$
积分为 $O(1/L)$。其余频率用前述绝对值界，正态积分可延至全实轴，均只损失指数小量 $O(e^{-cL^{1/5}})$。反演得到 (15)。

## 3　单侧尾和

令 $\Psi'(\tau)=k/L$，取 $0<|\tau|\le\tau_0$，设 $\eta=\operatorname{sgn}\tau,\ a_0=|\tau|$。由 (14) 有 $m_\tau=k+O(1)$。则
$$
 \begin{aligned}
 \nu\{\eta(Z-k)\ge0\}
   &=A(\tau)e^{-\tau k}\sum_{j\ge0}e^{-a_0 j}\nu_\tau(Z=k+\eta j)\\
   &=\frac{A(\tau)e^{-\tau k}}{\sqrt{2\pi}\sigma_\tau(1-e^{-a_0})}
       \left(1+O\left(\frac1{\sqrt L}+\frac1{La_0^2}\right)\right).
 \end{aligned}                                                       \tag{16}
$$
事实上 (15) 的绝对误差求和后相对主项为 $O(L^{-1/2})$。把高斯因子换成一，逐项误差至多 $C(j+1)^2/L$，按该几何权平均即得第二项。

下尾直接对 $k$ 用 (3)。上尾对 $k-1$ 用 (3) 再取补集，增加的因子 $e^\tau$ 有界。故 (16) 左边换成 $\mu\{\eta(V-k)\ge0\}$，相对主项只多 $O(a_0)$ 误差。再用 (14) 和 $(1-e^{-a_0})^{-1}=a_0^{-1}(1+O(a_0))$，得到
$$
 \mu\{\eta(V-k)\ge0\}
 = \frac{e^{-L I(k/L)}}{a_0\sqrt{2\pi L\Psi''(\tau)}}
       \left(1+O\left(a_0+\frac1{\sqrt L}+\frac1{L a_0^2}\right)\right).
                                                                    \tag{17}
$$

正文 (2) 的条件保证 $a_0\to0,\ a_0\sqrt L\to\infty$，故相对误差趋零。若 $a_0$ 为足够小的固定正数或保持在一个足够小且离零的闭区间内，则误差对充分大的 $L$ 小于 $1/2$。这里允许再次缩小区间，因为 (17) 的隐常数在先前固定的区间上一致。这就给出小线性偏差的两侧常数倍。

最后令 $x=|k-3L|/\sqrt{5L}$，$x\to\infty,\ x=O(L^{1/6})$。由 $\Psi'(0)=3,\ \Psi''(0)=5,\ \Psi'''(0)=3$ 和反函数展开，
$$
 L I(k/L)=\frac{x^2}2-\frac{\eta\, x^3}{2\cdot5^{3/2}\sqrt L}
                          +O(x^4/L),\qquad
 a_0\sqrt{L\Psi''(\tau)}\sim x .
$$
结合 $1-\Phi(x)\sim e^{-x^2/2}/(x\sqrt{2\pi})$，得到正文的两个比值。门槛改动 $O(1)$ 只使指数变化 $O(a_0+1/L)$，分母相对变化也为 $o(1)$。这解释了正负两侧从何尺度开始分离。
