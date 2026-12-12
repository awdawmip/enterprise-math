# 从临界线的奇重零位置到全局单极点

取[正文](README.md)的
$$
 \Delta_B=\frac1{6(6B+1)},\qquad
 \mathcal D_B(J)=\{1/3+\Delta_B<\Re x<1/2,\ \Im x\in J\},\qquad
 \mathcal N=\frac{3}{\pi}|J| B^2\log B .
$$
$J$ 在固定紧区间内且 $w=|J|\ge B^{-1/400}$。以下 $o(1)$ 对这些窗口一致。记 $L=\log B$。对 $a=1,2$ 和 $j\ge1$，考虑
$$
     L_{a,j}=L(s,\xi^j\eta^{a+6j})_{\rm prim},\qquad I_{a,j}=(a+6j)J .
$$
按 $\eta$ 的阶分成固定个等差数列，每类上的有限特征固定。[式 (10)](critical.md)对每类分别适用。记 $\rho=\beta+i\gamma$ 为对应的非平凡零点。

## 1. 需要比较的零点总数

对 $a=1$，在 $1\le j<B$、$\gamma\in I_{1,j}$ 内，记 $N$ 为总重数，$N_{\rm odd}$ 为临界线奇重零的位置数，$S_1$ 为其中的单零数。则
$$
     N=(1+o(1))\mathcal N,\quad
     N_{\rm odd}\ge(0.36+o(1))\mathcal N,\quad
     S_1\ge(0.35+o(1))\mathcal N .                                        \tag{17}
$$
事实上 $N$ 由[辐角计数](critical.md)第 1 节逐个 $j$ 求和，主项为
$\sum_{j<B}(6j+1)w\log j/\pi$，误差 $O(w B^2+B\log B)$。有界的 $j$ 只涉及固定紧集。对另两式先在固定比例区间 $uB\le j<B$ 上使用 (10)，再令 $u\downarrow0$。

称 $|\beta-1/2|\le\delta_B=L^{-9/10}$ 为中间带。对任一固定 $C>0$，在 $j\le CB$、$\gamma\in I_{a,j}$ 内，中间带外的总重数为 $o(\mathcal N)$，这里**未乘**通道重数 $M(a,j)$。具体地，$j\le B^{4/5}$ 用逐单位高窗界至多付 $O(B^{8/5}\log B)$。余下按二进层 $j\asymp B'$ 用 (10) 的实部总偏差界，每层至多 $O((B')^2 w/\delta_B)$，因为 $B'\gg B^{4/5}$，有 $w\ge(B')^{-1/300}$。求和后至多 $O(B^2w L^{9/10})=o(\mathcal N)$。同样地，所有通道中 $\gamma=0$ 的位置及重数在不乘 $M$ 时总共 $O(B\log B)$。

若分母项在 $\mathcal D_B(J)$ 有零，则
$$
               \beta>a/3+(a+6j)\Delta_B .
$$
所以 $j\le 5B$ 对充分大 $B$ 成立。$a=0$ 只有一项，在固定紧高度窗至多 $O(1)$ 个零。$a=2$ 所涉位置全在中间带外，故至多 $o(\mathcal N)$ 个位置。$a=1$ 在中间带内需 $j\le B+O(B\delta_B)$，超出 $j<B$ 的部分按逐项计数为 $o(\mathcal N)$。反之 $1\le j< B-20B\delta_B$ 的 $a=1$ 中间带零点全落进所需区域，舍去的边缘指标总共也是 $o(\mathcal N)$。

因此由[阶数式 (15)](rigidity.md)得到不同极点的上界 $(1+o(1))\mathcal N$。这里不能用同一估计上界极点总重数，因为 $M(2,j)$ 可能大。

## 2. 不同位置和总重数

由[实部排除](rigidity.md)，所有 $a=1$ 临界线零点映至
$$
    \Re x=c_j=\frac13+\frac1{6(6j+1)},\qquad
    \Im x=\frac\gamma{6j+1},
$$
都不会遇到局部根。不同 $j$ 的直线不同。故至少有 $N_{\rm odd}$ 个不同全局极点。

若按极点总重数计，则在 $a=1$ 的中间带内，临界线零点全部贡献，离线的非实零点可按 $\rho,1-\bar\rho$ 配对，由[反射对证明](rigidity.md)第 3 节知每对至少保留一半的重数。只取第 1 节中两者都在区域内的指标，丢弃的总量为 $o(\mathcal N)$。多个分母项在同点相遇时此下界仍可逐项相加，具体可只保留完全不遇局部根的那些位置。故
$$
       \sum_{x\in\mathcal D_B(J)}(-\operatorname{ord}_x H_\eta)_+
              \ge\tfrac12(N+N_{\rm odd})-o(\mathcal N)
              \ge (0.68+o(1))\,\mathcal N .                               \tag{18}
$$

## 3. 一对离线零点何时能同时落到两条临界线像上

要在 $S_1$ 个候选中找真实的单极点，还要扣去来自别的通道的重合。第 1 节中所有额外位置只损失 $o(\mathcal N)$ 个候选，包括重数可能很大的 $a=2$ 项。余下危险来自 $1\le j<B$、$a=1$ 的中间带离线零点。一个位置至多击中一个候选。下面证明，除去 $o(B)$ 个指标 $j$，每个反射对的两个位置至多一处能击中候选。

令 $n=6j+1$。若两个位置都落在某条临界线像上，则有**不同的**正整数 $m_1,m_2$，其中 $m_i\equiv1\bmod6$，使
$$
       \frac{\beta-1/3}n=\frac1{6m_1},\qquad
       \frac{2/3-\beta}n=\frac1{6m_2},\qquad
       \frac2n=\frac1{m_1}+\frac1{m_2}.                                  \tag{19}
$$
必要时交换，令 $m_1<m_2$。写 $m_1=g u,\ m_2=g v$，$(u,v)=1$。则 $u+v\mid2g$，令 $h=2g/(u+v)$。得到
$$
               n=h u v,\qquad u<v\le(1+20\delta_B)u.                     \tag{20}
$$
最后一个界用 $\max(m_1,m_2)/\min(m_1,m_2)\le(1+6\delta_B)/(1-6\delta_B)$。

### 满足 (20) 的整数为零密度

以下仅用有理整数。记 $\Omega(k)$ 为含重数的素因子数，$f(k)=2^{-\Omega(k)}$。对任意 $T\ge2$，
$$
 \sum_{k\le T} f(k)/k\ll (1+\log T)^{1/2},\qquad
 \sum_{k\le T} f(k)\ll T(1+\log T)^{-1/2}.
$$
第一式用 Euler 积和 Mertens 素数倒数和。第二式用完全乘性，
$$
    \sum_{k\le T} f(k)\log k
       =\sum_{m\le T} f(m)
          \sum_{p^a\le T/m}2^{-a}\log p\ll T\sum_{m\le T}f(m)/m ,
$$
再分开 $k\le\sqrt T$ 即可。这里用 Chebyshev 的素数幂估计。

除 $o(B)$ 个例外外，$n\le 7B$ 有 $\Omega(n)\le1.1\log\log B$。为见这一点，先只数 $p\le B^{1/4}$ 是否整除 $n$。在 $1\le n\le7B$ 的均匀分布下，其和的均值为 $\log\log B+O(1)$，方差 $O(\log\log B)$，两两展开的取整损失至多 $O(B^{1/2}/B)$。更大的不同素因子至多常数个，重复素因子额外次数的期望至多 $\sum_p\sum_{a\ge2}p^{-a}<\infty$。Chebyshev 与 Markov 不等式给结论。

暂不计上述例外。对 (20) 的整数按三元组计数，乘上界 $L^{1.1\log 2} f(n)\ge1$，并只丢掉 $f(v)\le1$。对每个 $u$，$v$ 至多 $20\delta_B u$ 种，$h\le 7B/u^2$。因此总数至多常数倍的
$$
  L^{1.1\log 2} B\delta_B
       \sum_{u\le\sqrt{7B}}
          \frac{f(u)}{u(1+\log(7B/u^2))^{1/2}} .
$$
和号部分为 $O(1)$。按 $e^k\le u<e^{k+1}$ 分组，置 $M=\lfloor\tfrac12\log(7B)\rfloor$，使用第二个 $f$ 界，所得和由
$\sum_{k=0}^M(1+k)^{-1/2}(1+M-k)^{-1/2}\ll1$
控制。因 $1.1\log 2<9/10$，总数是 $o(B)$。这证完 (20) 所需的零密度断言。

## 4. 实际单极点

第 3 节的例外指标在 $I_{1,j}$ 中共至多 $o(B)\cdot O((1+B w)L)=o(\mathcal N)$ 个零点。其余离线反射对每对最多损失一个候选，且可按重数上界。临界线上的总重数至少是
$$
                   S_1+3(N_{\rm odd}-S_1)=3N_{\rm odd}-2S_1
$$
因为非单的奇重零点至少占三份。临界线内各个候选互不重合。故全局单极点数至少为
$$
   S_1-\frac12\big(N-3N_{\rm odd}+2S_1\big)-o(\mathcal N)
     =\frac{3N_{\rm odd}-N}{2}-o(\mathcal N)
     \ \ge\ (0.04+o(1))\,\mathcal N .                                    \tag{21}
$$
这里使用奇重零位置的 $0.36$ 下界，并未将它当成单零比例。即使一个高重数离线零点击中候选，也只损失这一个单极点位置。
