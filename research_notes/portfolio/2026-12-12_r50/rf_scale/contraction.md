# 二次能量收缩与跨尺度误差的长时上界

本节对任意长度 $n\ge2$ 的周期环和任意 $0<\lambda\le1$，沿用[原更新](risk.md)。写 $h=\lambda/2$，均值 $\mu=n^{-1}\sum_i u_i$，二次能量 $E(u)=\sum_i(u_i-\mu)^2$。

**定理。** 在 $[0,1]^n$ 上，每一步都有
$$
E(F_\lambda u)\le(1-\kappa)E(u),\qquad
\boxed{\quad \kappa=\frac{16\lambda\,\mu(1-\lambda\mu)}{9(n^2-1)}.\quad}
$$
对非恒定场 $\kappa>0$。量级 $\lambda\mu(1-\lambda\mu)/n^2$ 对全部参数是一致最优，未声称前面的数值常数最优。

## 一、耗散恒等式

对相邻 $x=u_i,y=u_{i-1}$，有
$$
2x(x^2-y^2)=\tfrac43(x^3-y^3)+\tfrac23(x+2y)(x-y)^2 .
$$
对全环展开更新后的平方和，均值不变且三次差求和为零，故
$$
E(u)-E(F_\lambda u)
=h\sum_i (x-y)^2\left[\tfrac23(x+2y)-h(x+y)^2\right].
$$
令 $w(z)=z(1-\lambda z)$。方括号至少为 $\tfrac23 w((x+y)/2)$。差为
$$
\tfrac13\big(x+3y-\lambda(x+y)^2\big)
\ge \tfrac13\big(x(1-x)+y(1-y)+2y(1-x)\big)\ge0 .
$$

## 二、把退化权重变成均值处的权重

只取场的有限多个值和 $\mu$，把这些有序数点上的辅助函数 $g$ 定为 $g(\mu)=0$，相邻两值 $a<b$ 满足
$$
g(b)-g(a)=(b-a)\sqrt{w((a+b)/2)} .
$$
这是证明所用的有限代数比较。实际检验能量收缩只需有理数。对任意两值 $x,y$，Cauchy 不等式和 $w$ 的凹性给出
$$
(g(x)-g(y))^2\le(x-y)^2w((x+y)/2),
$$
因为各小段中点按段长加权后的平均就是整段中点。

再对从 $\mu$ 到 $x$ 的分割，用归一化位置 $t$ 描述 $(1-t)\mu+tx$。由 $w\ge0$ 和凹性，位置 $t$ 的权重至少 $(1-t)w(\mu)$。故
$$
|g(x)-g(\mu)|\ge\tfrac23|x-\mu|\sqrt{w(\mu)} .
$$
所用常数由以下有限不等式得到。对 $1\ge a>b\ge0$ 有
$$
(a-b)\sqrt{(a+b)/2}\ge\tfrac23(a^{3/2}-b^{3/2}).
$$
置 $p=\sqrt a,q=\sqrt b$，两边约去 $p-q$ 并平方后，移项相当于 $(p-q)^2(p^2+4pq+q^2)\ge0$。把各分段的 $1-t$ 两端值代入并相加，右端望远镜相消给出 $2/3$。

$g$ 单调，因此
$$
\sum_i(u_i-\mu)(g(u_i)-\overline g)
=\sum_i(u_i-\mu)(g(u_i)-g(\mu))
\ge\tfrac23\sqrt{w(\mu)}\,E(u).
$$
再用 Cauchy 不等式得到 $E(g(u))\ge\tfrac49w(\mu)E(u)$，这里 $E(g(u))$ 围绕新均值 $\overline g$ 定义。若 $E(u)=0$ 原结论直接成立。

## 三、闭环常数与尖锐量级

对任一实向量 $v$，在环上相隔 $k$ 步的两点之间沿两条弧分别用 Cauchy 不等式。若 $G=\sum_i(v_i-v_{i-1})^2$，则
$$
(v_i-v_{i+k})^2\le\frac{k(n-k)}{n}G .
$$
这是因为两条弧对 $G$ 的贡献分别至少为差的平方除以 $k$ 和 $n-k$。对 $i,k$ 求和并除以 $2n$，得到 $E(v)\le(n^2-1)G/12$。将它用在 $v=g(u)$，有
$$
E(u)-E(F_\lambda u)
\ge \frac{2h}3\frac{12}{n^2-1}\frac49 w(\mu)E(u),
$$
即所需收缩因子。这个因子在 $n\ge2$ 上小于一。

反向对每个偶数 $n=2r$，取 $\mu\in(0,1)$，令 $v_i=\min(i,n-i)-r/2$，$0\le i<n$。它的均值为零，梯度平方和为 $2r$，能量为 $r(r^2+2)/6$。对充分小的正有理 $\varepsilon$，取 $u_i=\mu+\varepsilon v_i$。用耗散恒等式直接令 $\varepsilon$ 趋零，得
$$
\frac{E(u)-E(F_\lambda u)}{E(u)}
\longrightarrow
\frac{48\lambda\mu(1-\lambda\mu)}{n^2+8}.
$$
在题设 $4\mid n$ 的全体环上也适用。故任意声称对相同均值所有初值成立的统一单步收缩率，不能具有严格更大的参数阶。

## 四、细粗对照与可审计的尾界

令 $s\mid n$，$m=n/s\ge2$。令 $\kappa_f=\kappa(n,\lambda,\mu)$、$\kappa_c=\kappa(m,\lambda/s,\mu)$。对所有 $t$ 有
$$
\begin{aligned}
\|Q_sF_\lambda^t u-F_{\lambda/s}^t(Q_su)\|_\infty
&\le\sqrt{\frac{n-s}{ns}(1-\kappa_f)^t E(u)}\\
&\quad+\sqrt{\frac{m-1}m(1-\kappa_c)^t E(Q_su)}.
\end{aligned}
$$
因为一块平均减去全体平均，是与 $\mathbf1_{\rm block}/s-\mathbf1/n$ 的内积，该系数向量的平方范数是 $(n-s)/(ns)$。粗网格单点用相同证明。两网格都以同一均值为中心。该上界可与先前逐时累积的缺陷界逐点取小，避免在长时域只得到常数一。

只预测某个固定时刻的块均值时，还可直接用恒定 $\mu$ 作预测。所有初始数据都满足 $E(u)\le n\mu(1-\mu)$，因为 $u_i^2\le u_i$。若
$$
\frac{n-s}{s}\mu(1-\mu)(1-\kappa_f)^t\le\varepsilon^2,
$$
则均值已足以保证从此时起所有读数的绝对误差至多 $\varepsilon$。该判据只需均值、网格、步长、时刻和预算。若以有理数直接重复乘方，指数 $t$ 的结果位数最坏与 $t$ 成正比。也可用 $(1-\kappa_f)^t\le1/(1+t\kappa_f)$ 得到较松但位数仅随 $\log(t+1)$ 增长的充分条件。这些近似证书不判定某两个精确历史最终是否相等，也没有连续极限或物理时间的含义。
