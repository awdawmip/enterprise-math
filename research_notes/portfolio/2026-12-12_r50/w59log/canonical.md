# 对数端怎样改变相位的典范矩

对 $\mu_k$ 的典范矩 $p_j$ 写 $q_j=1-2p_j$。本页对每个固定整数 $k\ge1$ 证明
$$
 \boxed{\begin{aligned}
 q_{2d-1}&=\frac1{4d}\left(3-2k+\frac1{\log d}
                   +O\left(\frac1{\log^2 d}\right)\right),\\
 q_{2d}&=\frac1{4d}\left(2k+1-\frac1{\log d}
                   +O\left(\frac1{\log^2 d}\right)\right)
 \end{aligned}}\quad(d\to\infty).
 \tag{13}
$$
全稿除明示底数外，$\log$ 为自然对数。逆对数项在奇偶位的符号相反。证明用到[负轴估计](kernel.md)和[前稿的分部积分恒等式](../w59radau/comparison.md)。

## 一、端点附近的质量

写 $\phi(x)=\operatorname{atanh}\sqrt{1-x}/\sqrt{1-x}$。前稿式 (4) 将 $g(x)=-\phi'(x)/\phi(x)$ 表示为总质量至多 $1/2$ 的 Stieltjes 正和的逐点极限。对 $[0,\infty]$ 上的相应有限正测度取弱收敛子列即可得
$$
 g(x)=\int_{[0,\infty)}\frac{d\omega(v)}{x+v},\qquad
 \omega([0,\infty))\le1/2 .
$$
这是紧区间上有界正测度的弱紧性，可先换元 $v\mapsto v/(1+v)$。对固定 $x>0$ 核在无穷处取零，故已去掉那里可能的质量。

设 $R(x)=xg(x)$，$L=\log(1/x)$。由
$$
 R(x)=\frac{1/\phi(x)-x}{2(1-x)},\qquad
 \phi(x)=\tfrac12\log(4/x)+O(xL)
$$
得 $R(x)=1/L+O(1/L^2)$，且 $xR'(x)=O(1/L^2)$。后者可直接求导第一式并用 $2(1-x)\phi'=\phi-1/x$，无需对误差项求导。于是 $\omega$ 在零点无原子。由
$$
 \left|\mathbf1_{v\le x}-\frac{x}{x+v}\right|\le\frac{2xv}{(x+v)^2}
$$
并对 $R$ 的积分式求导，有
$$
 \omega([0,x])=\frac1L+O(1/L^2),\qquad
 \int \min\{\sqrt{v/x},\sqrt{x/v}\}\,d\omega(v)=O(1/L^2).
 \tag{14}
$$
第一式误差由 $2xR'(x)$ 控制。对第二式，$[y,2y]$ 的质量至多 $(9/2)y R'(y)$，因为 $yv/(y+v)^2\ge2/9$ 在此段成立。在 $[x^{3/2},x^{1/2}]$ 内从 $x$ 向两边逐次倍增或减半，所得每段质量为 $O(1/L^2)$，被积函数上界按几何级数相加。窗外被积函数至多 $x^{1/4}$，故同样满足所需估计。

## 二、两个分部积分余项的跃迁

保留前稿四族记号，取 $F=F_{d-1},G=G_{d-1},P=P_d,S=S_{d-1}$。定义
$$
 i_d(v)=\frac{\int x(1-x) FG/(x+v)\,d\mu_k}{h(F)+h(G)},\quad
 j_d(v)=\frac{\int x(1-x) PS/(x+v)\,d\mu_k}{h(P)+h(S)} .
$$
这里 $h$ 分别为各自正交权下的范数平方。由[前稿的核除法](../w59radau/comparison.md)，取 $A=-v$，有
$$
\begin{aligned}
 i_d(v)
 &=(1-p_{2d-1})\left[1-\frac{v}{r_{2d-2}(A)}m_G(v)\right]\\
 &=p_{2d-1}\left[-1+(1+v)r_{2d-2}(A)m_F(v)\right],\\
 j_d(v)
 &=p_{2d}\left[-1+(1+v)r_{2d-1}(A)m_P(v)\right].
\end{aligned}\tag{15}
$$
同时 $|i_d|,|j_d|\le1$。其中 $m_F$ 按 $x\mu_k=\mu_{k+1}$ 计算，$m_G$ 按 $(1-x)\mu_k$ 计算，$m_P$ 按 $\mu_k$ 计算。所有 $r_j$ 均以 $\mu_k$ 的四族定义。

当 $0<v\le d^{-2}$，由 (9)、(10) 及 $p_j=1/2+O(1/j)$ 得
$$
 i_d(v)=1/2+O(1/d+d\sqrt v),\qquad
 j_d(v)=-1/2+O(1/d+d\sqrt v).
$$
当 $v\ge d^{-2}$，两个余项均为 $O(\sqrt{1+v}/(d\sqrt v))$。事实上由 (8) 和 (11)，(15) 后两行的乘积 $(1+v)r m$ 均等于 $1+O(\sqrt{1+v}/(d\sqrt v))$，此时两个因子各自的相对误差已有统一上界。合并两个区域，
$$
 \left|i_d(v)-\tfrac12\mathbf1_{v\le d^{-2}}\right|
 +\left|j_d(v)+\tfrac12\mathbf1_{v\le d^{-2}}\right|
 \ll \frac1d+\min\{d\sqrt v,1/(d\sqrt v)\}.
$$
在 (14) 取 $x=d^{-2}$，于是
$$
 \int i_d\,d\omega=\frac1{4\log d}+O(1/\log^2 d),\qquad
 \int j_d\,d\omega=-\frac1{4\log d}+O(1/\log^2 d).
 \tag{16}
$$
这个近似需要小 $v$ 区间上的质量控制。只对每个固定负轴点取极限会丢掉 (16) 的两项。

## 三、代回典范矩

前稿的导数积分公式除以相应的范数和，给出
$$
 d+k-1-(2d+k-1/2)p_{2d-1}=\int i_d\,d\omega,\qquad
 d-(2d+k+1/2)p_{2d}=\int j_d\,d\omega.
$$
交换积分可由 $x(1-x)/(x+v)\le1$ 和有限总质量直接保证。代入 (16) 即得 (13)。所有误差均针对固定的真实相位密度，未断言在任意随次数变化的倾斜权下一致。
