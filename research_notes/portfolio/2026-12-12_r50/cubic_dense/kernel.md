# 保留小三次类和公因子的有符号主项

取[正文](README.md)的区间 (II)，$0<\theta<\min(\delta/500,1/1000)$。本节把频率和原变量的平方因子分开，再组装成有限个秩一项。所有误差均对输入单位球一致。

## 1. 各标签的定义

沿用[上界证明](upper.md)的 $f,m,l,F,M,V$，另设 $d$ 为行变量的平方因子标签。$f,m,l,d$ 均为平方自由主生成元，$m\mid f,\ (l,f)=1$。取
$$
          v=\eta t,\qquad
          \eta\in\{1,-3,-3\omega,-3\omega^2\},\qquad t\in\mathcal T.
$$
记 $w(b)=(Nb/B)^{-1/6}$，$\Phi(p)=\prod_{\rho\mid p}(1-1/N\rho)$。定义
$$
 \begin{split}
 L_{fmlvd}(\beta)
    &=\sum_{\substack{b=fp\\l\mid p}}
           \beta_b\,w(b)\,\Phi(p)\,\chi_p(v)\overline{\chi_p(fm)}
                                                 \chi_b(d),\\
 c_{fmlvd}
    &=\mu(m)\mu(l)\mu(d)\,F^{1/3}M^{-2/3}(Nv)^{-1/3}(Nd)^{-4/3}.
 \end{split}                                                              \tag{9}
$$
$B\le Nb\le2B$ 且 $b$ 平方自由，所以始终有 $(f,p)=1$。若 $(d,f)\ne1$ 该项为零。令 $\mathcal J(T)$ 为 $F,V,Nt,Nd\le T$ 的标签集。则对平方自由行有
$$
 \boxed{\displaystyle
  \frac{\|F_\beta\|_*^2}{C_W R}
     =\frac1B\sum_{\mathcal J(T)}
           c_{fmlvd}|L_{fmlvd}(\beta)|^2
          +O\big((B^{-\kappa}+T^{-1/3})D\big),\quad 1\le T\le B^\theta.}   \tag{10}
$$
全行版本只取 $d=1$。当 $T=B^\theta$ 时，任意删去一部分指标，只要所删每项含有范数超过 $Z$ 的素因子，附加误差都为 $O(Z^{-1/3}D)$。这里的 $F_\beta$ 是[正文矩阵](README.md)的输出，$F=Nf$ 则始终表示一个范数。

## 2. 从 Poisson 公式提取所有保留的三次类

先取全行。由[上界证明末段](upper.md)，只需算该文式 (7) 内 $F,Nt\le B^\theta$ 的原互素对。频率分解
$$
   y=\zeta\lambda^{i+3r}t j^3,\qquad r\ge0,\quad0\le i\le2
$$
中需保留 $(j,p_1p_2)=1$。令
$$
              K=\left(\frac{N p_1 N p_2\,M}{A\cdot3^i Nt}\right)^{1/3}
                    \gg B^{(\delta-3\theta)/3}.
$$
按[单素元证明第 3 节](../cubic_spectrum/poisson.md)在 $j$ 上作立方格点计数。这里逐一反演公因子 $k\mid p_1p_2$，$j=k j'$。对每个 $k$，删去剩余符号和加性相位后，固定 $r$ 的主项与误差为
$$
    \frac{K3^{-r}}{3Nk}\int\widehat W(z^3)d\mathfrak m(z)
               +O\left((K3^{-r}/Nk)^{1/2}\right).
$$
尺度平方为 $3K3^{-r}/Nk$，主生成元的格密度为 $1/9$。当尺度平方小于一时，非零格点的 Schwartz 衰减和被该误差控制，主项自身也受控。故误差可对 $r$ 几何求和，并对 $k$ 取除数界。主项因互素性恰多出
$\Phi(p_1p_2)=\Phi(p_1)\Phi(p_2)$。

立方积分为 $9C_W$，见[冻结稿第 540 至 566 行](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L540-L566)。相位仍须带符号相加。写 $\zeta\lambda^i=a+b\omega$，$r=0$ 时 $j^3\equiv1\bmod3\lambda$ 且 $t\equiv1\bmod3$，相位为 $\exp(2\pi i b/3)$。$r>0$ 时相位为 1。把 $\zeta,-\zeta$ 配对，剩余符号不变，总乘子为 $2\cos(2\pi b/3)+2\sum_{r\ge1}3^{-r}=3[3\mid b]$。恰有第 1 节的四种 $\eta$ 存活。对一对保留符号，$j,r$ 主项为 $9C_W K\Phi(p_1)\Phi(p_2)$。乘回外因子后标量为
$$
 C_W A^{2/3}(Np_1 Np_2)^{-1/6}M^{-2/3}(Nv)^{-1/3}
 =\frac{C_W R}B F^{1/3}M^{-2/3}(Nv)^{-1/3}w(b_1)w(b_2).
$$

对格点误差，固定 $f,m,t$，用 $\big(\sum_{f\mid b}|\beta_b|\big)^2\ll (B/F)D_f$。计入原核的前因子和对 $k$ 的除数损失后，此组误差
$$
   \ll_\epsilon B^\epsilon\frac{AF}{MB}
             \left(\frac{HM}{F^2}\right)^{1/6}\frac B F D_f
   = B^\epsilon R H^{-1/6}F^{-1/3}M^{-5/6}D_f .
$$
按 $t$ 付 $O(B^\theta)$，按 $f,m$ 只付除数损失，因 $H\ge B^\delta$ 仍省固定幂。

## 3. 重取互素条件与截断

现在主项已含分离的 $\Phi(p_1)\Phi(p_2)$，再以 $\sum_{l\mid(p_1,p_2)}\mu(l)$ 恢复互素条件即可得到 (9) 的全行版本。注意是在原互素对上先取得可分离表达式，再把该表达式代入反演。

若 $V>B^\theta$，写 $p=l n$。$Nn\asymp B/(FV)$，其余列扭转和 $\Phi$ 均有界，行因子 $\chi_l(v)$ 的模至多为一。按四种 $\eta$ 分开用[普通大筛](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L181-L196)，删去 $(Nv)^{-1/3}$ 的限制后按 $v$ 求和的代价，在 (10) 的归一化下至多为
$$
  C\frac{F^{1/3}}B
        \big(B/(FV)+B^{2\theta}\big)D_{fl}.
$$
第一部分含 $V^{-1}$，第二部分有 $F\le B^\theta$，故求和后均省固定幂。

当 $F,V,Nt\le B^\theta$，对每个固定 $d$，用[上界证明式 (5)、(6)](upper.md) 得到更强的绝对可和性
$$
 \frac1B
 \sum_{f,m,l,v}
      |c_{fmlvd}|\,F^{1/2} V^{2/3}(Nt)^{1/3}|L_{fmlvd}(\beta)|^2
                       \ll (Nd)^{-4/3}D .                                 \tag{11}
$$
确实 $(Nt)^{1/3}$ 抵消三次类的权，$p=ln$，固定 $f,m,l,d,\eta$ 后，只需对 $\chi_n(t)$ 用加权估计，$\chi_b(d)$ 也可并入有界列因子。此式给出 (10) 的全行截断及按任意大素因子删除的界。

## 4. 行平方因子

沿用[单素元平方自由恢复第 1 节](../cubic_spectrum/squarefree.md)的原变量尾法，现只用非平衡区间 (II)，说明一般输入下仍成立。若 $d^2\mid a,\ d$ 平方自由且 $Nd>B^\theta$，写 $a=pq^2 j^3$，范数长度 $P,Q,J$，则 $d\mid qj$，$QJ\gg B^\theta$。固定 $j$，把 $(j,b)=1$ 放进输入，因 $b$ 平方自由，仍可直接用三次大筛。

当 $P\ge Q$，固定 $q$，包含 $j$ 个数后的三项除以 $R D$ 为任意小幂乘
$$
 \left(P^2Q/(AB^2)\right)^{1/3},\quad
 \left(BQ/(AP)\right)^{1/3},\quad
 \left(PQ/A\right)^{1/3}.
$$
由 $PQ^2J^3\asymp A$，首项 $\ll(A/B^2)^{1/3}$，第二项 $\ll(B/A)^{1/3}$，末项 $\ll(QJ^3)^{-1/3}$，均省固定幂。$Q>P$ 时固定 $p$，首项不变，后两项成为 $(BP^2/(AQ^2))^{1/3},(P^2/A)^{1/3}$，也省固定幂。因此即使算入 $\tau(a)$ 次重复，尾部仍为 $O(RB^{-\kappa}D)$。

对其余 $d$ 作 Möbius 反演，代入 $a=d^2 x$，全行的尺度换为 $A'=A/(Nd)^2$，输入换为 $\beta_b\chi_b(d)$。这是因为 $\overline{\chi_b(d^2)}=\chi_b(d)$，非互素时两边都为零。全行证明在 $\delta/2$ 及同一 $\theta$ 下仍然有效，$R'=(Nd)^{-4/3} R$。从而得到 (9) 中的 $d$ 因子，一致误差乘 $(Nd)^{-4/3}$ 可和。若 $Nd>T$ 则由 (11) 代价 $O(T^{-1/3}D)$，若其余 $F,V,Nt$ 中至少一个超过 $T$，也由 (11) 得同一代价。由此完成 (10)。

**秩的另一种直接上界。** 对全行，(11) 还允许只保留 $F^{3/2}V^2 Nt\le T$，尾部代价同样为 $O(T^{-1/3}D)$。此时标签数至多
$$
           C T \sum_{f,l}\frac{\tau(f)}{F^{3/2}V^2}\ll T.
$$
在这些线性泛函的共同核上只剩尾部。极小极大原理立刻给出平方奇异值上界 $O(R(j^{-1/3}+B^{-\kappa}))$，缩小 $\kappa$ 可覆盖从第一项到全部输入维数。加上行平方自由限制也保持此上界。本文下一步求其实际主常数和全部极限权。
