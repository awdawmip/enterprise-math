# 逆条件数、二选一与连续参数估计

本节 $P_\tau$ 是一次终端读数的概率律，$p_\tau$ 是一次正步次数的概率律。取 $\tau\in[a,b]\subset(0,\infty)$，$a<b$ 均固定。令 $\varphi,\Phi$ 为标准一维 Gaussian 密度及其分布函数，$z_p=\Phi^{-1}(p)$。定义
$$
 C_k=\tfrac12\int |B|\gamma,\qquad
 H^2(P,Q)=\sum_y(\sqrt{P(y)}-\sqrt{Q(y)})^2 .
$$
这里的 $H^2(P,Q)$ 是平方 Hellinger 距离，与隐藏分量 $H_i$ 的符号按参数区分。$I_k=\int B^2\gamma>0$ 保证 $C_k>0$。样本之间重新独立抽取整条符号与选轴路径。

## 1　输入与输出 TV

记 $\delta=\tau'-\tau$。由[格点展开 (1)](local.md) 的一次导数版，在中心区域一阶导数除以 $n^{-k/2-2}/3$ 等于
$\gamma(x)\{B(x)+O(n^{-1}(1+|x|)^M)\}$。沿两参数间积分，对每个平移格的绝对值求和。三个格各有 $n^{-1/2}$ 的坐标网格步长，各贡献三分之一，Riemann 和误差趋于零。尾部用同文第 4 节。故在所有不同参数对上一致有
$$
  \mathrm{TV}(P_{\tau'},P_\tau)
        =(C_k+o(1))\,|\delta|/n^2 .                                    \tag{1}
$$
同样由[次数局部式 (4)](local.md)，输入满足
$$
 \mathrm{TV}(p_{\tau'},p_\tau)
     =\tfrac12\int|\varphi_{\tau'}-\varphi_\tau|+o(|\delta|),
$$
其中 $\varphi_v$ 表示方差 $v$ 的一维中心 Gaussian 密度。此处 Gaussian 除差在 $\delta=0$ 用导数连续延拓，受统一多项式乘 Gaussian 控制，故绝对值的 Riemann 和也一致。由
$$
     \tfrac12\int|\partial_\tau\varphi_\tau|
         =\frac{\mathbb E|Z^2-1|}{4\tau}=\frac{\varphi(1)}{\tau},
               \qquad Z\sim\varphi,
$$
输入与输出 TV 比值的上确界为
$$
                      \left(\frac{\varphi(1)}{a C_k}+o(1)\right)n^2 .
$$
上界将导数沿区间积分。下界令两个参数从右侧靠近 $a$。如果把输入距离改成参数差 $|\tau'-\tau|$，相应常数为 $1/C_k$。

## 2　完整概率律的信息与两点检验

同一中心区域内，用 (1) 推导中绝对质量导数的展开除以[格点概率](local.md)，得到
$$
 \partial_\tau\log P_\tau(r,y)
      =n^{-2}\{B(x)+O(n^{-1}(1+|x|)^M)\}.
$$
尾部的信息有任意固定多项式衰减。因此单次 Fisher 信息和平方根距离一致满足
$$
 \sum_{P_\tau>0}\frac{(\partial_\tau P_\tau)^2}{P_\tau}
                 =(I_k+o(1))/n^4,\qquad
 H^2(P_\tau,P_{\tau'})
                  =(I_k/4+o(1))\,\delta^2/n^4 .                        \tag{2}
$$
第二式可把平方根质量的导数沿参数积分。在中心区，该导数的首项是 $\tfrac12 n^{-2} B$ 乘共同首项质量的平方根，方向不依赖参数。尾部用平方根差的统一界。这解释了 (2) 对极小 $\delta$ 仍有效。

取 $N=N_n$ 使 $N\delta^2/n^4\to c\in(0,\infty)$。在第一种假设下定义一次样本的
$W=\sqrt{P_{\tau'}/P_\tau}-1$。则
$$
       \mathbb EW=-H^2/2,\qquad
       N\mathbb E W^2\longrightarrow cI_k/4=:A .
$$
内部参数的支撑相同。中心区 $W=O(|\delta|n^{-2}(1+|x|)^M)=o(1)$，而区域外 $N\mathbb E(W^2\mathbf1_{\rm out})=o(1)$。这给出三角阵的 Lindeberg 条件，所以
$\sum_{l=1}^N W_l\Rightarrow\mathcal N(-A/2,A)$。同时 $\max_l|W_l|\to0$ 依概率成立，$\sum_l W_l^2\to A$ 依概率成立。后者可在 $|W_l|\le u$ 处截断，方差至多 $u^2 N\mathbb EW^2$，其余部分期望趋零，再令 $u\downarrow0$。因此
$$
    \log\frac{dP_{\tau'}^{\otimes N}}{dP_\tau^{\otimes N}}
        =2\sum_l\log(1+W_l)\ \Rightarrow\ \mathcal N(-2A,4A).           \tag{3}
$$
交换两参数可知第二种假设下极限为 $\mathcal N(2A,4A)$。端点比较中若支撑仅在远尾不同，只要两侧异支撑质量均为 $o(1/N)$，仍可使用该证明。此时第二矩须扣去另一律在本律支撑外的质量，极限不变。

等先验最小平均错误由零阈值的对数似然比检验达到，两侧错误都趋于 $\Phi(-\sqrt{cI_k}/2)$。这同时是最小最大错误的极限。故双方错误均至多 $1/3$ 所需的最少样本数为
$$
                   N_{\rm pair}
                   \sim \frac{4z_{2/3}^2}{I_k}\frac{n^4}{\delta^2}.    \tag{4}
$$
对常数任取两侧小扰动，用上述极限及最小错误对样本量的单调性夹逼即可。证明允许 $\delta$ 随 $n$ 任意趋零，只需保持非零且参数留在固定紧区间。

## 3　一个无需似然表的有效估计量

按[统计量 (3)](scores.md)，令 $\overline B$ 为样本均值，
$$
          \widehat v=1+\frac{n^2\overline B-b_k}{I_k},\qquad
          v_n(\tau)=\frac{\mathbb E S^2}{n}
               =\tau-\frac{2\rho(1-\rho^n)}{n(1-\rho)^2}.
$$
$\widehat v$ 对 $v_n$ 恰好无偏。由[统一矩控制](local.md)，$\operatorname{Var} B\to I_k$，且第三绝对矩一致有界。故对任意 $N_n\to\infty$，由独立样本中心极限定理一致有
$$
     \sqrt{N_n I_k}(\widehat v-v_n)/n^2\Rightarrow\mathcal N(0,1).
$$
在给定紧区间上 $v_n'(\tau)=1+O(n^{-1})$，故充分大的 $n$ 时可将 $\widehat v$ 投影到 $v_n([a,b])$ 再取逆，得到 $\widehat \tau$。投影不会放大绝对误差。在二选一时直接用两参数的 $v_n$ 中点作界，亦达 (4)。

设未知参数在 $[a,b]$ 中，要求对每个参数以至少 $2/3$ 概率达到 $|\widehat \tau-\tau|\le\epsilon$。对任意 $\epsilon=\epsilon_n\downarrow0$，最少样本数为
$$
                 \boxed{\quad N_{\rm est}\sim
                     \frac{z_{5/6}^2}{I_k}\frac{n^4}{\epsilon^2}.\quad} \tag{5}
$$
上界来自上述估计量。当 $N\epsilon^2/n^4\to c>0$，失败概率的上极限至多 $2\Phi(-\sqrt{c I_k})$。若把误差度量改为原参数 $|\widehat\rho-\rho|$，(5) 右端还要乘 $4/(1+a)^4$，这是逆映射 $\rho=(\tau-1)/(\tau+1)$ 最大导数的平方。

下界在任一内点附近放置 $m$ 个相隔 $u\epsilon$ 的参数，$u>2$、$m$ 固定。估计成功时按最近点分类必正确。记各候选的 $N$ 样本质量为 $p_j(y)$。任一分类器的平均错误至少
$$
 \frac1m\sum_y\left(\sum_j p_j(y)-\max_j p_j(y)\right)
 \ \ge\ \frac1m\sum_{j=1}^{m-1}\sum_y\min(p_j(y),p_{j+1}(y)).
$$
取最大项的位置，在它左边的每对用左项界最小值，右边的每对用右项界，便是第二个不等式。每一重叠和是相邻等先验最优平均错误的两倍，由 (3) 趋于 $2\Phi(-u\sqrt{c I_k}/2)$。先取极限再令 $m\to\infty,\ u\downarrow2$，即得匹配的下界。若用 $\rho$ 误差，就在 $\rho$ 中等距排布，再让所选内点趋于左端，得到前述导数因子。最后和 (4) 一样用样本数单调性推出 (5)。

(5) 给出误差趋零的常数。固定较大误差时，参数区间长度对最优分类有影响，不能直接沿用这个常数。[原六值](six.md)是一个单独的有限分类问题。
