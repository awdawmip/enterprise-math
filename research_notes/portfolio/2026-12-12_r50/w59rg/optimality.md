# 代理多项式的实际损失只有四阶

[定理 1](comparison.md)用两种比较测度夹住所有次数的极值。还可以单独问，按 $\nu_{k-1/3}$ 选出的多项式放回真实 $\mu_k$ 后，距离真实最优值究竟有多远。以下损失比不含正级数的公共因子，也不含最后一次数值取整。

## 定理 2

设 $t=k-1/3$，$\alpha=1/2$，$p_*=p_{d,t}$，记
$$
 R=\frac{\int p_*^2\,d\mu_k}{\lambda_d(\mu_k,A)} .
$$
$d=0$ 时 $R=1$。当 $k\to\infty$、$1\le d=o(k)$，在 $0<z\le z_0<1$ 一致有

$$
 R-1 =
 \frac{d(d+\alpha)\big[(4d+2\alpha)^2+(d-1)(d-1+\alpha)\big]}
 {2025\,k^4}
 \left(1+O_{z_0}\!\left(\frac{d+1}{k}\right)\right).
 \tag{9}
$$

例如 $d=1$ 的系数为 $1/54$。对于任意有限 $k,d$，下文另给一条可计算的全外点保证 (12)。两者比较的是同一组矩、同一平方余项族中的精确宽度。这里的 $R$ 与 [式 (2)](comparison.md) 的 $G$ 不同，后者比较最优证书与单项式证书。

## 权的二阶接触

取 $y=1-x$。在 $L^2(\nu_t)$ 中写 $Y$ 为乘 $y$，$\Pi_d$ 为次数不超过 $d$ 的正交投影。由 (5)，
$$
 D(y)=1-\frac{d\mu_k}{d\nu_t}
 =1-(1-y)^{1/3}\sum_{j\ge0}\frac{y^j}{2j+1}
$$
满足
$$
 0\le D(y)\le y^2,\qquad D(y)=y^2/45+O(y^3),\quad 0\le y<1.
 \tag{10}
$$
上界由 $(1+y/3)\ge(1+y)(1-y)^{2/3}$ 得出，右侧可用 $(1+y)(1-2y/3)$ 估计。展开到二次项得到 $1/45$。在远离零的部分，$D$ 已经有界，故余项在全区间也有上述界。

在 $y$ 上取首项为正的归一正交多项式 $e_j$。三项递推写为 $Y e_j=a_{j+1}e_{j+1}+b_j e_j+a_j e_{j-1}$，$a_0=0$。记 $r_0=0$ 及
$$
 r_j=\frac{j(j+\alpha)}{2j+t+\alpha-1}\quad(j\ge1).
$$
则
$$
 b_j=r_{j+1}-r_j,\qquad
 a_j^2=\frac{j(j+\alpha)(j+t-1)(j+t+\alpha-1)}
 {(2j+t+\alpha-1)^2(2j+t+\alpha)(2j+t+\alpha-2)}
 \quad (j\ge1).
 \tag{11}
$$
实际 $e_j(y)=(-1)^jJ_{j,t}(1-y)/\sqrt{h_{j,t}}$。将 (6) 用 $x=1-y$ 展开，次首系数除以首系数为 $-r_j$。故乘 $y$ 后比较次高项得 $b_j$。相邻正交首一平方范数之比给 $a_j^2$。其余项由正交性和自伴性消失。

**有限度保证。** 设 $L_m=3\max_{0\le j\le m+1}b_j$，$\varepsilon=L_d^2$。乘 $y$ 是正算子，所以 $a_j\le\sqrt{b_j b_{j-1}}$，截到 $m+1$ 次后的三对角矩阵每行绝对和至多 $L_m$。输入为至多 $m$ 次时，无任何输出被这个截断丢掉。故 $\|Y\Pi_m\|\le L_m$。令 $E=\Pi_dD(Y)\Pi_d$ 并限于次数不超过 $d$ 的空间，得 $0\le E\le\varepsilon I$。

以 $v$ 记外点 $A$ 的单位化取值向量，分量与 $e_j(1-A)$ 成比例。真实二次型在此基下为 $T=I-E$，正定性来自全支撑。将两个极小值按取值向量写出，得 $R=\langle v,Tv\rangle\langle v,T^{-1}v\rangle$。当 $\varepsilon<1$，
$$
 1\le R\le 1+\frac{\varepsilon^2}{4(1-\varepsilon)} .
 \tag{12}
$$
对每个特征值 $\theta\in[1-\varepsilon,1]$ 有 $\theta+(1-\varepsilon)/\theta\le 2-\varepsilon$。按 $v$ 的谱权平均，再用算术几何平均不等式即得上界。若 (12) 的前提不满足，仍可用定理 1 的 $C_{k,d}$。两条界都适用于每个 $A\ge1$。

## 锐系数的证明

令 $\delta=(d+1)/k$。由 (11) 直接化简
$$
 b_j=\frac{(2j+\alpha+1)(t+\alpha-1)+2j(j+1)}
 {(2j+t+\alpha-1)(2j+t+\alpha+1)}.
$$
因此 $0\le j\le d+3$ 一致有 $b_j=(2j+\alpha+1)k^{-1}(1+O(\delta))$，$a_j^2=j(j+\alpha)k^{-2}(1+O(\delta))$。这也给出 $L_{d+i}=O(\delta)$，$i=0,1,2$。式 (10) 的余项按二次型由 $C\Pi_dY^3\Pi_d$ 的正负两侧控制。连续三次使用乘 $y$ 的范数界，可得算子范数意义下
$$
 E=\tfrac1{45}\Pi_dY^2\Pi_d+O(\delta^3).
$$

还需控制取值向量。式 (6) 可写成
$$
 J_{j,t}(A)=(A-1)^j\frac{(t)_j}{j!}
 \sum_{r=0}^j\binom{j+\alpha}{r}
 \frac{j(j-1)\cdots(j-r+1)}{(t)_r}
 \left(\frac{A}{A-1}\right)^r.
$$
这里 $(t)_r$ 为上升阶乘。和式随 $j$ 不减，且 $h_{j,t}/h_{j-1,t}$ 有界。因此 $1\le j\le d$ 时
$$
 \left|\frac{e_{j-1}(1-A)}{e_j(1-A)}\right|
 \le C\,\frac{j}{(t+j-1)(A-1)}=O_{z_0}(\delta).
$$
从最高次往前用几何和，得 $v$ 在改变整体符号后与最后的基向量 $\mathbf e_d$ 相差 $O_{z_0}(\delta)$。

因为 $\|E\|=O(\delta^2)$，展开 $(I-E)^{-1}$ 到二次，得
$$
 \begin{aligned}
 R-1
 &=\langle v,E^2v\rangle-\langle v,Ev\rangle^2+O(\delta^6)\\
 &=\frac1{45^2}\|\Pi_{d-1}Y^2e_d\|^2+O_{z_0}(\delta^5)\\
 &=\frac{a_d^2}{45^2}\big((b_d+b_{d-1})^2+a_{d-1}^2\big)
   +O_{z_0}(\delta^5).
 \end{aligned}
$$

第二行消去的正是 $e_d$ 上的分量，高于 $d$ 的分量在第一次压缩时已删除。第三行用两次三项递推。代入 (11) 的一致估计，主项对所有 $d\ge1$ 都与 $\delta^4$ 同阶，所以得到 (9)。特别是损失的四次幂不能统一换成更高次幂。

## 任意固定轮数的有理改进

还有一种无需精确矩阵求逆的后续做法。将两个内积各除以其总质量。这样即使原 $\nu_t$ 的总质量未计算，两套矩和内积系数都是有理数。写 $\widehat T=T/\langle e_0,Te_0\rangle$，则 $\|I-\widehat T\|\le r=\varepsilon/(1-\varepsilon)$。在 $r<1$ 时，把取值核向量 $v$ 换成
$$
 w_m=\sum_{\ell=0}^{m-1}(I-\widehat T)^\ell v,\qquad m\ge1,
$$
再在 $A$ 处归一。其平方损失比至多 $1/(1-r^{2m})$。事实上 $\widehat T w_m=[I-(I-\widehat T)^m]v$。在 $\widehat T$ 的特征基上以 $|v_i|^2/\widehat\theta_i$ 归一成权，损失比为加权二阶矩除以加权均值的平方，所平均的数 $a_i=1-(1-\widehat\theta_i)^m$ 落在 $[1-r^m,1+r^m]$。由 $(a_i-1)^2\le r^{2m}$，记加权均值为 $u$，便得
$$
 \frac{\mathbb E a_i^2}{u^2}\le\frac{2u-1+r^{2m}}{u^2}\le\frac{1}{1-r^{2m}}.
$$

在未归一正交基 $J_{j,t}$ 下，可省掉 $v$ 的整体标量。这时应用 $\widehat T$ 只需转成幂基、乘以真实归一化矩的 Hankel 矩阵、转回并除以各基向量的归一化平方范数。这三步均可用有理运算，单轮 $O(d^2)$ 次。每个固定 $m$ 的超额损失为 $O_m(\delta^{4m})$，对全部 $A\ge1$ 有效。实装主程序固定 $m=1$，其余轮数只作代数检查，不计作实装性能。
