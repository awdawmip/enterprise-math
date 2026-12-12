# 交替端点附近，余类与六阶信息在哪个尺度相遇

沿用[游程参数](runs.md) $s=nt,\ t=(1+\rho)/2$。$P_t$ 是一次终端 $k$ 分量读数的概率律。$r=A\bmod3$ 和整数格坐标 $y$、标准化坐标 $x$ 与[内部局部展开](../h5_markov/local.md)相同。$B,\gamma,I_k$ 见[六阶统计量](../h5_markov/scores.md)。为避免混淆，本节的点表示对 $s$ 求导，$V=\mathbb E S^2$。

## 1　直接可读的余类信号

取非实三次单位根 $\omega$，令 $\theta$ 满足 $e^{2i\theta}=\omega,\ e^{i\theta}+e^{-i\theta}=1$。使用形式特征函数
$$
 M_n(w)=\mathbb E e^{wS},\qquad
       \mathbb E\omega^A=e^{in\theta}M_n(i\theta).
$$
由全局反号对称性，$M_n(i\theta)$ 为实数。令 $D_r=e^{i(n-2r)\theta}+e^{-i(n-2r)\theta}$。整数三元组 $(D_r)_r$ 在偶步时是 $(2,-1,-1)$ 的排列，奇步时整体反号。有
$$
           \Pr(A\equiv r\bmod3)=(1+D_r M_n(i\theta))/3 .
$$
因此只靠余类，两种参数的 TV 已至少为 $2|\Delta M_n(i\theta)|/3$。

由两态传递矩阵，$M_0=1,\ M_1=\cosh w$，递推特征方程为
$$
             \lambda^2-2t\cosh(w)\lambda+2t-1=0 .
$$
可直接由 [两态公式](../h5_markov/local.md) 的 $j=0$ 矩阵使用 Cayley–Hamilton 恒等式，$M_2$ 验证起点。$t$ 接近零时，记两解析根为 $\lambda_\pm(t,w)$，零处取 $\pm1$。有
$$
 M_n(w)=a_+(t,w)\lambda_+(t,w)^n+a_-(t,w)\lambda_-(t,w)^n,\qquad
 a_+=\frac{\cosh w-\lambda_-}{\lambda_+-\lambda_-},\quad a_-=1-a_+ .
$$
在 $i\theta$ 处，$a_+(0)=3/4,\ a_-(0)=1/4$，且 $\log\lambda_+=-t/2+O(t^2),\ \log(-\lambda_-)=-3t/2+O(t^2)$。故对任意固定 $K>0$、$0\le s\le K\log n$，$j=0,1,2$，一致有
$$
 \frac{d^j}{ds^j} M_n(i\theta)=
   \tfrac34(-1/2)^j e^{-s/2}
   +(-1)^n\tfrac14(-3/2)^j e^{-3s/2}
   +O\big((1+s)^2e^{-s/2}/n\big).                                     \tag{1}
$$
这是在解析系数中代 $t=s/n$ 后逐项求导得到。

这里有一个对极小参数差也适用的结论。存在常数 $c>0$，充分大 $n$ 在上述全段满足
$$
                   -\dot M_n(i\theta)\ge c e^{-s/2}\dot V.           \tag{2}
$$
确实由[方差式 (7)](runs.md)，$\dot V,\ddot V$ 一致有界。当 $n$ 偶或 $s\ge1/4$ 时，(1) 给出 $-\dot M_n\gg e^{-s/2}$。当 $n$ 奇且 $s\le1/4$，由[游程式 (4)](runs.md)在零处 $\dot V=\dot M_n=0$，且 (1) 的二次导数至多为固定负数，故 $-\dot M_n\gg s$ 而 $\dot V=O(s)$。这就解释了为什么不能在奇步端点直接用一个非零一阶导数比较。

## 2　临界窗的局部概率

令
$$
               s=6\log n+u,\qquad |u|\le K\log\log n ,
$$
其中 $K$ 为任意固定正常数。对任意固定 $A_0$，在 $|x|\le A_0\sqrt{\log n}$ 上，有某个固定 $M$ 使
$$
 \begin{aligned}
 \frac{3 n^{k/2}P_t(r,y)}{\gamma(x)}
       &=1+O((1+\log n)^M/n),\\
 \frac{3 n^{k/2+3}\dot P_t(r,y)}{\gamma(x)}
       &=B(x)-\frac38 D_r e^{-u/2}
           +O((1+\log n)^M/n).
 \end{aligned}                                                        \tag{3}
$$

为证 (3)，取[内部局部展开](../h5_markov/local.md)的 $L,D$。在原点邻域，余类特征函数为
$$
 \tfrac13 e^{nL(z)}
   \left\{M_n(D(z))+
     \sum_{\epsilon=\pm1}e^{i\epsilon(n-2r)\theta}
                         M_n(i\epsilon\theta+D(z))\right\} .
$$
令 $z=v/\sqrt n$，则 $D(z)=-i\kappa(v)/(6n^{3/2})+O(|v|^5/n^{5/2})$。分别在 $w_0=0,i\theta,-i\theta$ 展开。函数
$$
       b_\pm(t,w)=\frac{\log(\pm\lambda_\pm(t,w))}{t}
$$
在 $t=0$ 处可去奇点，值为 $-1\pm\cosh w$。因此每一项可写为
$$
       (\pm1)^n e^{s b_\pm(0,w_0)}
       a_\pm(t,w_0+D)\exp\{s[b_\pm(t,w_0+D)-b_\pm(0,w_0)]\}.          \tag{4}
$$

- 在 $w_0=0$ 的正根项，$a_+(t,0)=1$，$b_+(t,0)=0$，两者在 $w$ 中偶。由 $b_+(0,w)=\cosh w-1$，对 $s$ 求导后，首项为 $D^2/2$，即 $-\kappa(v)^2/(72n^3)$，误差为 $O(n^{-4})$ 乘 $s,v$ 的固定多项式上界。负根的外因子为 $e^{-2s}$。
- 在 $w_0=\pm i\theta$ 的正根项，外因子为 $e^{-s/2}=n^{-3}e^{-u/2}$，振幅首项为 $3/4$。求导后首项为 $-3e^{-s/2}/8$，其余多付至少一次 $n^{-1}$ 和多项式因子。负根的外因子为 $e^{-3s/2}$。

这里的相对误差可照[内部局部展开第 3 节](../h5_markov/local.md)严格取得。具体令 $h=n^{-1/2}$，将 (4) 的外因子提出，另在 $e^{nL}$ 提出 Gaussian 因子。对 $|h|\le c/((1+s)(1+|v|)^3)$，代 $t=sh^2,\ z=hv$ 后，余下解析振幅及一次 $s$ 导数一致有界，因为 (4) 的指数绝对值至多 $C s(s|h|^2+|hv|^3)$。用 Cauchy 估计展开到任意固定高阶，误差为任意高次 $n^{-1}$ 乘固定对数幂。有限个系数是 $v,s$ 的多项式，其逆变换可精确保留 Gaussian 因子。实际参数下 $|v|$ 大于足够大倍数的 $\sqrt{\log n}$ 后，由轴包的模界使积分任意多项式小。此处对 $s$ 求导至多多付 $O(n)$，因 $s\ge1$ 且 $t<1/2$ 时每条符号路径的对数导数绝对值至多 $C n$。有限高阶截断先选得足以支付中心区 $\gamma^{-1}$，再保留所需项。由[统计量定义](../h5_markov/scores.md)，$-\kappa^2/72$ 的读出是 $B$。合并后即 (3)。区域外概率和信息同样可做到任意多项式小，仍用原条件轴尾界与路径导数界。

## 3　两种信息的交接

对任意两个有界 $u,u'$，令 $t=(6\log n+u)/n,\ t'=(6\log n+u')/n$，定义
$$
       c(u,u')=\tfrac34\frac{e^{-u'/2}-e^{-u/2}}{u'-u},
       \qquad c(u,u)=-\tfrac38 e^{-u/2}.
$$
将 (3) 沿参数积分、对三个平移格分别求和，得到
$$
 \begin{aligned}
 \frac{n^3\,\mathrm{TV}(P_{t'},P_t)}{|u'-u|}
       &=\tfrac16\sum_{r=0}^2\int |B+c(u,u')D_r|\gamma+o(1),\\
 \frac{4n^6 H^2(P_{t'},P_t)}{(u'-u)^2}
       &= I_k+2c(u,u')^2+o(1).
 \end{aligned}                                                        \tag{5}
$$
这里 $u\ne u'$，允许差随 $n$ 任意趋零，平方根距离用[前稿约定](../h5_markov/testing.md)。第二式的交叉项消失，因为三个 $D_r$ 平均为零，平方平均为二。故对 $s$ 的单样本 Fisher 信息为
$$
                   n^{-6}\{I_k+\tfrac9{32}e^{-u}+o(1)\}.
$$
对固定 $u$，第一项和第二项分别来自六阶统计量和余类。两点检验两边错误至多 $1/3$ 的最少样本数为
$$
          \frac{4z_{2/3}^2 n^6}
               {(u'-u)^2\{I_k+2c(u,u')^2\}}(1+o(1)).
$$
证明直接用[平方根似然极限](../h5_markov/testing.md)第 2 节。这里中心区的单次平方根比减一是 $O(|u'-u|n^{-3}(1+\log n)^M)$，尾部平方和除以 $(u'-u)^2$ 后可为任意多项式小量，故同样满足 Lindeberg 条件。对变动的 $u,u'$ 可提取收敛子列再用常数连续性。

当 $u,u'\to+\infty$ 但仍在 (3) 的范围内时，第一式仍由同样的积分成立，右端趋于 $C_k=\int |B|\gamma/2$。这将用于[全区间条件数](uniform.md)的下界。
