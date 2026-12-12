# EC49 真实锚的同锚素数对、局部方差和稀疏二阶项

母题 63，沿用[素数分母题书](../../../../research_tasks/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122.md)、[原相位及允许类定义](../ec49/README.md)。本文取较长的素数窗口，给出同一锚被两枚素数覆盖的总次数的渐近公式。归一化时须保留锚自身的允许类密度。用全体锚的平均密度作同参数 Poisson 近似，在二阶就会出错。

## 1. 结论

固定 $\epsilon>0,\ C>0$。在非空范围内令 $x\to\infty$，取
$$
 L=\log x,\quad x^{11/12+\epsilon}\le\ell\le x/2,\quad
 I=(x-\ell,x+\ell),\quad \Pi=\int_I\frac{du}{\log u},\quad
 2\le B\le x/5,\quad K=\frac{2\ell}B\le L^C,\quad
 \lambda=\frac{\ell}{BL}.
$$
$B$ 是整数。$11/12$ 使用 [Pascadi 预印本定理 1.1](https://arxiv.org/pdf/2611.34917v1)。只用 [Bettin–Chandee 定理 1](https://arxiv.org/pdf/1502.00769v1) 时，本文各式在 $\ell\ge x^{19/20+\epsilon}$ 成立。两种用法见[依据](sources.md)。不假设 GRH。

锚集合 $\mathcal A_B$ 由 $B<b\le2B,\ 1\le a<b,\ (a,b)=1$ 的整数对组成。记 $M=|\mathcal A_B|\sim9 B^2/\pi^2$。对 $p\in I$ 为素数，在
$$
 h=(ap-1)/b\in\mathbb Z,\qquad 0<h<p,\qquad C_{11}(h,p-h)=1
$$
时计一次覆盖。记每锚覆盖次数为 $N=N_{a,b}$，至少获一次覆盖的锚数为 $C_B$。允许的单位类数除以 $\varphi(110b)$ 记作 $\delta=\delta_{a,b}$。下文 $\sum$ 未另指定时遍历 $\mathcal A_B$。

**二阶渐近。** 若 $\lambda\to0$ 且 $K\to\infty$，则
$$
 \boxed{\displaystyle \frac{C_B}M
           =c_1\lambda-c_2\lambda^2+o(\lambda^2),\qquad
 c_1=\frac{4\pi^2}{33},\qquad
 c_2=\frac{2\pi^2\log2}{9}\cdot\frac{29}{50}\cdot\frac{101}{121}
           \prod_{p\nmid110}\left(1+\frac1{p(p-1)}\right).} \tag{1}
$$
乘积取素数。$c_2$ 约为 $0.90006$，严格大于 $c_1^2/2$。此前[稀疏首项](../ec49/README.md)允许更短的 $x^{17/30+\epsilon}$ 窗口。这里 $K$ 若有界，少数几个可能的差值倍数会影响二阶项，见[有限倍数公式 (15)](sparse.md)。

**保留局部数据的二阶矩。** 取任意固定的 $110$ 的正倍数 $H$。允许权
$$
 F=F_{a\bmod H,b\bmod H}(b/B)
$$
在每个剩余类对上是 $[1,2]$ 上任一固定有界变差实函数。可取局部事件和固定分母子段的指示函数。置 $m=\Pi\delta$。对 $j=0,1$ 和每个固定 $A>0$，
$$
 \sum F\delta^j(N-m)\ll_A\Pi B^{1-j}L^{-A}.                       \tag{2}
$$
此外有
$$
 \begin{aligned}
  \sum F\binom N2
    &=\frac12\sum Fm^2+
      O\!\left(\Pi^2\frac{\log(2+K)}{1+K}\right),\\
  \sum F(N-m)^2
    &=\sum Fm+O\!\left(\Pi B\,\frac{\log(2+K)}L\right).
 \end{aligned}                                                       \tag{3}
$$
隐常数允许依赖 $\epsilon,C,H$ 和权的有界变差范数。即使 $\lambda$ 以对数幂增长，第二行误差仍为 $o(\Pi B)$。将 (2) 的两个指数用于第一行展开即得第二行，取 $A>C+3$ 足够。

**临界区的两条覆盖曲线界。** 若 $\lambda\to\lambda_0\in(0,\infty)$，记 $Z$ 为等权取锚时 $B\delta$ 的极限随机变量，[局部概率](curve.md)给出其独立素数因子表示。写
$$
 m_0=2\lambda_0 Z,\qquad
 g(t)=\max_{j=1,2,\ldots}\frac{t(2j-t)}{j(j+1)} .
$$
则
$$
 \boxed{\displaystyle
 \mathbb E g(m_0)\le\liminf\frac{C_B}M
 \le\limsup\frac{C_B}M\le\mathbb E\min(1,m_0).}                    \tag{4}
$$
下界严格强于只将无权前两矩代入 Cauchy 所得的界。这里尚未得到固定 $\lambda_0$ 的极限覆盖率，也没有证明带局部参数的 Poisson 分布。

## 2. 推导次序

1. [局部纤维与一次矩](local.md)把每个锚的允许类精确写成模 $H$ 的行列式解，保留原观察器，不另作移相。固定一枚素数的逆元和给 (2)。
2. [两枚素数的联合计数](pairs.md)先固定差值倍数 $k$。约束 $q-p=kb$ 自动消去锚，原来的逆元类恰由 $\lfloor H[-k/(Hq)]_p/p\rfloor$ 决定。以双线性 Kloosterman 分数和处理这一步。再平均 $k\bmod H$ 时，沿行列式解的平移恰扫完整条直线，给出 $\delta^2$，由此证 (3)。
3. [稀疏端点](sparse.md)算出实际局部乘积，另用二重平方权上界估计同锚三素数。容斥给 (1) 及其有限倍数版本。
4. [临界区](curve.md)将局部矩在有限分划上取极限，再增加可见的素因子数。用整值上成立的二次不等式得 (4)。

R50，知情 Driver `EM-DVR-3EFD0A` 作者线，子代理 weil 推导和复算。无独立审查、无状态更改、不外推到原生 X6 动力学或 P000。[依据与复算](sources.md)列出输入、代码和检查范围。
