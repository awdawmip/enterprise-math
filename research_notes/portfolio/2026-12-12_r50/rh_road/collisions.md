# 互异高度的近距项与逆间距极限

本页假设 RH，使用[原始留数分解](analytic.md)式 (6)。下标 $i,j$ 分别指互异、有正负号的零点高度 $\lambda_i,\lambda_j$，重数 $m_i,m_j$。记
$$
\delta_i=a\sqrt{m_i},\qquad
b_i(t)^2=(t-\lambda_i)^2+\delta_i^2,\qquad
q_i(t)=\delta_i^2/b_i(t)^2,\qquad
p_{ij}=\frac{\delta_j^2}{(\lambda_i-\lambda_j)^2+\delta_i^2+\delta_j^2}.
$$
令 $s_i=\min(1,\sum_{j\ne i}p_{ij})$，则定理中的 $S(a)=\sum_i W_i\sqrt{m_i}\,s_i$，$W_i=W(\lambda_i)$。由 Bernoulli 不等式及 $1-(1-v)^m\le\min(1,mv)$ 得
$$
q_i(t)\le e_i(t)=1-\left(\frac{(t-\lambda_i)^2}{(t-\lambda_i)^2+a^2}\right)^{m_i}\le 2q_i(t).
$$

## 1. 为什么必须计入多个近邻

写 $K=\prod_i(1-e_i)-1+\sum_i e_i$，先取有限指标。引入相互独立、成功率分别为 $e_i$ 的辅助 Bernoulli 试验，令 $N$ 是成功数。这里只用随机变量验证有限多项式恒等式，不假设实际零点有任何随机性。则
$$
K=\mathbb E(N-1)_+,\qquad
K\le\mathbb E[N\mathbf1_{N\ge2}]\le 2K.
$$
中项等于 $\sum_i e_i(1-\prod_{j\ne i}(1-e_j))$。用 $1-x\le e^{-x}$ 和并集界可得
$$
\frac14\sum_i e_i\min(1,\sum_{j\ne i} e_j)
\le K\le\sum_i e_i\min(1,\sum_{j\ne i} e_j).
\tag{9}
$$
写成有序试验时还有 $K=\sum_i e_i(1-\prod_{j<i}(1-e_j))$。故加入新指标只会增加 $K$。从任意截断集 $T$ 扩到全体的增量最多是所有至少一个指标在 $T$ 外的无序对 $e_i e_j$ 之和。无限情形由单调极限给出。

按 $b_i(t)$ 降序排列有限指标，每个 $j<i$ 均有 $b_j\ge b_i$，故
$$
(\lambda_i-\lambda_j)^2+\delta_i^2+\delta_j^2
\le2(b_i^2+b_j^2)\le4b_j^2,\qquad q_j\le4p_{ij}.
$$
由有序式 $K\ll\sum_i q_i(t)s_i$。另一方面当 $|t-\lambda_i|\le\delta_i$，有 $q_i\ge1/2$ 且 $q_j\ge p_{ij}/2$。将此代入式 (9) 下界，得到
$$
\sum_i \mathbf1_{|t-\lambda_i|\le\delta_i}s_i
\ll K(t)\ll\sum_i q_i(t)s_i .
\tag{10}
$$
高重数使有效宽度增至 $a\sqrt{m_i}$。若把许多靠得很近的高度只按无序对直接累加，上界会损失式 (10) 中的截断。

## 2. 带原始权积分

设 $H_i=2+|\lambda_i|$。由 Stirling 及紧区间上无极点、无零点，
$$
U_a(t)\asymp(2+|t|)^{-2+a}
$$
对 $0<a\le1/8$ 一致。先看 $H_i\le\exp(1/a)$，则 $H_i^a\le e$，而 $m_i\ll\log H_i$ 给 $\delta_i\ll\sqrt a<1$。因此
$$
\int_{|t-\lambda_i|\le\delta_i} U_a(t)dt
\gg \delta_i W_i,\qquad
\int_{\mathbb R} q_i(t)U_a(t)dt\ll\delta_i W_i .
\tag{11}
$$
上界在 $|t-\lambda_i|\le H_i/2$ 用 $U_a\ll W_i$ 和 $\int q_i=\pi\delta_i$，外部用 $q_i\ll \delta_i^2W_i$ 与 $\int U_a\ll1$。对更高的 $H_i$，同样分拆给
$$
\int q_i U_a\ll \delta_i H_i^{-2+a}+\delta_i^2 H_i^{-2}.
$$
由单位区间零点数，所有这类项的和与 $S(a)$ 对应尾部都是 $O_B(a^B)$，任意固定 $B>0$ 都成立。任取一对固定的互异高度就有 $S(a)\gg a^2$，故高尾在双向比较中均可吸收。把式 (10)、(11) 合并便是
$$
I(a)=\langle K U_a\rangle\asymp a S(a).
$$
对固定 $i$ 有 $\sum_{j\ne i} m_j/(\lambda_i-\lambda_j)^2<\infty$，因此 $s_i\to0$。$S(a)=o(1)$ 由可和控制 $\sum W_i\sqrt{m_i}<\infty$ 得出。

## 3. 精确三阶余量，允许发散

先固定有限指标集 $T$。在每个 $\lambda_i$ 周围取固定且不相交的小区间。其内其余指标都满足 $e_j=O_T(a^2)$。于是该区间内
$$
K_T=e_i\sum_{j\in T,\ j\ne i} e_j+O_T(a^4).
$$
取 $t=\lambda_i+av$，对每个 $j\ne i$ 有
$$
e_i=g_{m_i}(v),\qquad
e_j/a^2\longrightarrow m_j/(\lambda_i-\lambda_j)^2,\qquad
U_a(t)\longrightarrow W_i.
$$
后两项在区间内有界，$g_{m_i}$ 可积。区间外远离所有所选高度，$K_T\ll_T a^4$。支配收敛与 $\langle g_m\rangle=d_m$ 给出
$$
a^{-3}\langle K_T U_a\rangle\longrightarrow
\sum_{i\in T} W_i d_{m_i}\sum_{j\in T,\ j\ne i}\frac{m_j}{(\lambda_i-\lambda_j)^2}.
\tag{12}
$$
$K\ge K_T$ 已给出全体的下极限。右侧随 $T$ 耗尽全体若趋无穷，则 (5) 直接成立。

现设右侧总和有限。由中心二项式的 Stirling 估计 $d_m\asymp\sqrt m$，故
$$
\sum_i W_i\sqrt{m_i}\sum_{j\ne i}\frac{m_j}{(\lambda_i-\lambda_j)^2}<\infty .
$$
先去掉 $H_i>\exp(1/a)$ 的指标。单调增量至多这些指标的 $e_i$ 之和，积分后为任意次幂小。再对剩下的 $K-K_T$ 用第一节的无序对上界。每一对按 $b_i(t)\le b_j(t)$ 或反向分配，前者有 $e_i e_j\le16 q_i(t)p_{ij}$。由式 (11)，除以 $a^3$ 的积分至多常数乘
$$
\sum_{i\ne j,\ i\notin T\ {\rm or}\ j\notin T}
 W_i\sqrt{m_i}\frac{m_j}{(\lambda_i-\lambda_j)^2}.
$$
该尾和趋零，不需要再加高度的小正幂。这证明[式 (5)](README.md)。
