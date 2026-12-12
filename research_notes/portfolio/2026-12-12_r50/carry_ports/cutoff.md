# 硬截断的定量误差

本页考察整个倍增块共用一个实数截点 $y$。仍用 $P(m)=1_{\{m\text{ 为素数}\}}\log m$。令
$$
 G_y(n)=\sum_{y<m\le n}(c_m(n)-\alpha_n)(P(m)-1),\qquad
 J(n)=\sum_{m\le n}(c_m(n)-\alpha_n)(\Lambda(m)-1).
$$
两式保留相同的计数中心和整数背景。取
$$
 C_2=\int_0^1(\kappa(1/t^2)-g)\,dt
      =(\sqrt2-2)\zeta(1/2)-\sqrt2+b,
 \quad g=2\log2-1,\quad b=1-g.
$$
第二个等号由[式 (5)](moving.md)取 $s=1/2$ 得出。

## 1. 断言

有绝对常数 $c_1>0$，对所有 $2\le y\le N$ 一致有
$$
 \boxed{\displaystyle
 \|J-G_y-C_2\sqrt n\|_N
 \ll \frac{y^\Theta\log^3(2N)}{\sqrt N}
                         +e^{-c_1\sqrt{\log N}}.}                       \tag{11}
$$
其中 $\Theta=\sup\Re\rho$ 是未知的右端，$\|f\|_N^2=\sum_{N\le n<2N}|f(n)|^2/n^2$。式 (11) 是无条件的含参界，不能把 $\Theta$ 直接换成 $1/2$。

* 若 RH 成立且 $y\le N/\log^{6+\varepsilon}N$，任一固定 $\varepsilon>0$，右侧为 $o(1)$。校正 $C_2\sqrt n$ 后，在块范数下恢复整行。
* 任意固定 $0<\theta<1$，对每块任取 $2\le y_N\le N^\theta$，有
$$
 \limsup_{k\to\infty}
    \frac{\log(1+\Delta_{2^k}(G_{y_{2^k}};V)^2)}{k\log 2}
              =2\Theta-1                                             \tag{12}
$$
对[式 (9)](aliases.md)允许的全部固定空间 $V$ 成立，包括 $V=0$。确实，若 $\Theta>1/2$，(11) 加上 $\|C_2\sqrt n\|_N\ll1$ 给出的误差增长指数至多为 $\max(0,\theta\Theta-1/2)<\Theta-1/2$，故不改变 $J$ 的距离增长率。若 $\Theta=1/2$，用 (11) 和 $J$ 的有界块范数即可。于是 (12) 不需要预先假定 $\Theta$ 可取得。
* 取 $y=N^\theta$ 且 $\theta>1/2$ 时，余下普通素数均处在一次粗素因子的范围内，因为充分大 $N$ 时 $y^2>4N$。对每个固定 $\epsilon>0$ 可取 $\theta=1-\min(\epsilon,1/4)$，只留 $O(N^\epsilon)$ 个低商口。这里是对整块真实算术的估计，频率上没有把各个素数先取绝对值。

## 2. 越过截点的素数幂

素数定理的经典误差 $\vartheta(X)=X+O(Xe^{-c\sqrt{\log X}})$ 给
$$
 \sum_{p^2\le n}(c_{p^2}(n)-g)\log p
          = C_2\sqrt n+O(\sqrt n\,e^{-c'\sqrt{\log n}}).
$$
事实上对 $x=p/\sqrt n$，先截去 $x<\delta=\exp(-c''\sqrt{\log n})$，代价 $O(\delta\sqrt n)$。余段权总变差 $O(\delta^{-2})$，且 $p$ 所在的实积分区间下端 $\ge n^{1/3}$。取 $c''$ 足够小即可分部求和。三次及更高素数幂的总质量 $O(n^{1/3}\log n)$。再去掉 $p^a\le y$ 的 $a\ge2$ 各项只付 $O(\sqrt y)$，换中心 $g\to\alpha_n$ 的代价也已在误差内。这一节仅需通常的素数定理，指数误差可用经典零点自由区得到。

## 3. 剩余整数背景

用[逐点除数界](../carry_gram/identities.md)，有
$$
 \sum_{m\le y}(c_m(n)-g)
   =\int_0^y(\kappa(n/x)-g)\,dx+O(n^{1/3}\log(2n))
                                      \quad(2\le y\le n).               \tag{13}
$$
若 $y\le\sqrt n$，用 $\kappa(t)=2\{t\}-\{2t\}$ 和该页第 2 节的分数部估计，整数和为 $(1/2-g)y+O(n^{1/3}\log(2n))$。积分偏离 $(1/2-g)y$ 至多 $O(y^2/n)$，因为改元 $t=n/x$ 后，零均值周期函数 $\kappa(t)-1/2$ 有有界原函数。

若 $y>\sqrt n$，对 $z=n,2n$ 有精确差
$$
 \sum_{m>y}\lfloor z/m\rfloor-\int_y^\infty\lfloor z/x\rfloor dx
           =\sum_{k\le z/y}(\{y\}-\{z/k\}).
$$
以 $z=2n$ 的式子减去 $z=n$ 的两倍，$\{y\}-1/2$ 的系数是 $\kappa(n/y)$，其余均由同一分数部估计控制，所需上限至多 $2\sqrt n$。$n<m\le2n$ 全进位且这段的整数和等于积分。再用 $K(n)=O(n^{1/3}\log(2n))$ 与 $\int_0^n(\kappa(n/x)-g)\,dx=0$，即得 (13)。最后的积分恒等式由[式 (5)](moving.md)在 1 处的极限给出。

因此对任意 $y\le N$，
$$
 \sum_{m\le y}(c_m(n)-\alpha_n)(\Lambda(m)-1)
        = F_y(n)+(1/2-g)E(y)+O(n^{1/3}\log(2n)),
 \quad
 F_y(u)=\int_{(0,y]}(\kappa(u/x)-1/2)\,dE(x).                       \tag{14}
$$
这里 $E(x)=\psi(x)-x$。换中心只付 $O(y n^{-2/3}\log(2n))$。由[式 (3) 前的标准估计](moving.md)，$E(y)\ll y^\Theta\log^2(2y)$。故剩余任务是估计 $F_y$。

## 4. 耦合端点的均方

取 $P_0\ge2$，$P_0<x\le2P_0$，$T\ge1$，$H=P_0/T$。设 $x\mapsto x^+(x)$ 在该段光滑，$0\le x^+-x\le C H$，且导数在两个正的绝对常数之间。则
$$
 \int_{P_0}^{2P_0}|E(x^+(x))-E(x)|^2dx
           \ll H P_0^{2\Theta}\log^2(2T).                            \tag{15}
$$
常数可依赖上述界。不要求 $H\ge1$。证明沿用[显式公式的局部收敛](../carry_gram/identities.md)，低频与高频分别处理。

* 对 $|\gamma|>T$，分别在 $x^+$ 与 $x$ 处应用[式 (6)](../carry_gram/identities.md)后的平滑窗不等式，取 $E$ 对应的系数 $m_\rho/\rho$。改回 $dx$ 并去掉 $x^{-1/2}$ 后，得到
$$
 \ll P_0^{2\Theta+1}\sum_{|\gamma|>T}
              \frac{m_\rho\log(2+|\gamma|)}{|\rho|^2}
 \ll P_0^{2\Theta+1}\log^2(2T)/T.
$$
* 对低频，置 $x_\lambda=x+\lambda(x^+-x)$，有
$$
 \frac{(x^+)^\rho-x^\rho}{\rho}
             =(x^+-x)\int_0^1 x_\lambda^{\rho-1}d\lambda.
$$
对 $\lambda$ 用 Cauchy，改元 $x_\lambda$ 的 Jacobian 及其倒数一致有界。在 $\log x_\lambda$ 的固定长度窗上用同一差频估计，得到
$$
 \ll H^2 P_0^{2\Theta-1}
          \sum_{|\gamma|\le T}m_\rho\log(2+|\gamma|)
 \ll H^2 P_0^{2\Theta-1}T\log^2(2T).
$$
这里直接在分部积分前取系数 $m_\rho$，不带 $1/\rho$，因为低频只有有限项。两式同阶。显式公式的平滑修正 $-\log(2\pi)-\tfrac12\log(1-x^{-2})$ 在两端的差为 $O(H/P_0^3)$。因 $H\le P_0$ 其均方也在所列界内。这证明 (15)。

## 5. Fourier 分解与局部质量

将 $P_0<x\le P_1\le2P_0$ 上的 $dE(x)$ 经 $x\mapsto h/x$ 推至实轴，记该有符号测度为 $\mu_h$，先取正整数 $1\le h\le N^6$，$P_0\le N$。令 $\delta=1/(10N)$。卷积 $\mu_h*1_{[0,\delta]}$ 后用 Plancherel，有
$$
 \frac1{N^2}\int_N^{2N}
 \left|\int_{(P_0,P_1]} e^{2\pi i h u/x}\,dE(x)\right|^2du
                  \ll\int_{\mathbb R}|\mu_h([v-\delta,v])|^2dv .     \tag{16}
$$
事实上 $1_{[0,\delta]}$ 的 Fourier 变换模在这段至少为常数倍的 $1/N$。端点约定只改零测集。

若 $[v-\delta,v]$ 碰到支撑区间端点 $h/P_0$ 或 $h/P_1$，这样的 $v$ 总长至多 $2\delta$，局部质量由 $E$ 的点态上界为 $O(P_0^\Theta\log^2(2P_0))$。其余有贡献的 $v$ 对应的局部质量是两端的 $E$ 之差，几乎处处有
$$
     x=h/v,\qquad x^+(x)=x/(1-\delta x/h),\qquad
     |dv|=h x^{-2}dx .
$$
取 $T=hN/P_0$ 与 $H=P_0^2/(hN)$，有 $0\le x^+-x\ll H$，导数介于 1 和 $25/16$。这正是 (15) 所保留的耦合。故 (16) 右侧
$$
 \ll P_0^{2\Theta}\log^4(2N)/N+
      \frac h{P_0^2}H P_0^{2\Theta}\log^2(2T)
 \ll P_0^{2\Theta}\log^4(2N)/N .                                   \tag{17}
$$
负频率由共轭相同。

对 $\kappa(t)-1/2$ 作 Fourier 展开，系数为 $O(1/|h|)$。截到 $|h|\le N^6$ 后绝对系数和 $O(\log(2N))$，用 (17) 和三角不等式。尾部的单位周期 $L^2$ 范数 $O(N^{-3})$。对每个 $x\le N$，$u/x$ 所扫区间长度至少 1，故尾部在 $du$ 下的 $L^2$ 范数 $O(\sqrt N\,N^{-3})$。再用 $d|E|$ 在此层的质量 $O(P_0)$ 即足够。对 $2<x\le y$ 按二进段求和，$P_0^\Theta$ 的和为 $O(y^\Theta)$。$x\le2$ 直接用平凡界。所得
$$
       \frac1N\left(\int_N^{2N}|F_y(u)|^2du\right)^{1/2}
                         \ll y^\Theta\log^3(2N)/\sqrt N .
$$
最后，在每个 $u\in[n,n+1)$，$|F_y(u)-F_y(n)|\ll\log(2N)$。离散质量只可能来自 $m\mid 2n+1$，连续背景中 $x\le1$ 的总量有界，$1<x\le y$ 仍按[式 (4)](moving.md)的跳变长度求和。这就给出所需整数范数界。把它代入 (14)，再加上第 2 节的素数幂贡献，即证 (11)。
