# 奇数倒数和的余差是一个奇解析函数

令 $p$ 为任一奇素数，$\nu=v_p$，$\chi=\chi_4$。对正偶数 $k$ 与奇正整数 $Q\in p\mathbf Z$ 定义
$$
 S_k(Q)=\sum_{\substack{0<j<Q\\ p\nmid j}}\chi(j)j^{-k},\quad
 Z_k=\lim_{s\to\infty} S_k(p^s),\qquad u_Q=\chi(Q)Q .
$$
下文给出极限、完整余差与精确距离的直接证明。最后把 $k=4$ 的结果接到秩七超几何和，另把两条斜率接到秩五与秩九的归一化常数。全部求和都保留对 $p$ 倍数的排除。

## 1. 交错求和

对连续函数 $f:\mathbf Z_p\to\mathbf Z_p$ 记
$$
 \mathcal E(f)=\lim_{s\to\infty}\sum_{a=0}^{p^s-1}(-1)^a f(a).
$$
逐层按低位分块。同一低位的所有符号相加就是该低位的符号，故一致连续性给出极限，且算子范数至多一。把越界的指标按原区间平移得
$$
 \mathcal E(f(t+h))=(-1)^h\Big(\mathcal E(f)-
                  2\sum_{a<h,\ a\ge0}(-1)^af(a)\Big)
 \quad(h\in\mathbf Z_{\ge0}).
 \tag{1}
$$
将顺序反过来还给出 $\mathcal E(f(-1-t))=\mathcal E(f(t))$。结合 $h=1$ 可得 $\mathcal E(f(-t))=2f(0)-\mathcal E(f(t))$。

记 $[x]_{-k}=x^{-k}$ 在单位上成立，其他处取零。令
$$
 C_{b}=\mathcal E([2t]_{-b}),\qquad
 F_k(x)=\tfrac12\,\mathcal E([2t+x]_{-k})\quad(x\in p\mathbf Z_p).
$$
正偶数 $b$ 时 $C_b=0$。由于 $x$ 不改变单位条件，一致收敛的二项式展开给出
$$
 F_k(x)=-\tfrac12\sum_{\substack{r\ge1\\r\ \rm odd}}
     \binom{k+r-1}{r} C_{k+r}x^r\in x\mathbf Z_p[[x^2]].
 \tag{2}
$$
对 $f(t)=[2t+1]_{-k}$ 在 (1) 中取 $h=(Q-1)/2$。得到
$$
 \tfrac12\mathcal E(f)-S_k(Q)=\chi(Q)F_k(Q)=F_k(u_Q).
$$
令 $Q=p^s$ 即证 $Z_k=\tfrac12\mathcal E(f)$，并有**全部奇正倍数**上的精确式
$$
 \boxed{Z_k-S_k(Q)=F_k(u_Q).}
 \tag{3}
$$

秩七中使用的是
$$
 I=\lim_{s\to\infty}\frac1{4p^s}
       \sum_{\substack{1\le j\le4p^s\\ p\nmid j}}\chi(j)j^{-3}.
$$
这里 $I=3Z_4$。取 $Q=p^s$，分子配对 $j,j+2Q$，后项特征相反。分子模 $Q^2$ 变成 $6Q\sum_{j<2Q,\ p\nmid j}\chi(j)j^{-4}$。再将 $j$ 和 $2Q-j$ 配对，两项模 $Q$ 相同。除以 $4Q$ 取极限即可，含 $p=3$。由[秩七特殊值](../pi_seven_residue/value.md)和[三进水平式](../pi_three_full/horizontal.md)，所有奇素数均有
$$
                       L(0,0)=-49152 Z_4 .
 \tag{4}
$$
$k=4$ 的 $Z_4$ 与上式的特征有关，下节的 $\zeta_p(5)$ 采用不带特征的单位平均。两者在本问题中分别给截断极限与误差首项。

## 2. 余差首项是下一个无特征值

写 $q=p^s$，$A_k(x)=\sum_{1\le j\le x}[j]_{-k}$。采用
$$
 \zeta_p(k+1)=\lim_{s\to\infty}\frac{A_k(q)}{kq}.
$$
对 $b=2,p$，按 $j+iq$ 分成 $b$ 段。由二项式展开
$$
 A_k(bq)=bA_k(q)-k\binom b2q A_{k+1}(q)+O(q^2)
          =bA_k(q)+O(q^2),
$$
其中 $O(q^2)$ 属于 $q^2\mathbf Z_p$，最后一步用 $j\leftrightarrow q-j$ 得 $A_{k+1}(q)\in q\mathbf Z_p$。取 $b=p$ 给出 Cauchy 性，除以固定 $k$ 不影响收敛。极限本身可以有分母。

将交错和按奇偶分组，再按长度 $q$ 配对，
$$
 \begin{aligned}
 2^{1-k}A_k(q)-A_k(2q)
  &=\sum_{j=1}^{2q}(-1)^j [j]_{-k}\\
  &=\sum_{j=1}^q(-1)^j\big([j]_{-k}-[j+q]_{-k}\big)\\
  &=kq\sum_{j=1}^q(-1)^j[j]_{-k-1}+O(q^2).
 \end{aligned}
$$
除以 $kq$ 取极限。于是
$$
 C_{k+1}=2^{-k-1}(2^{1-k}-2)\zeta_p(k+1),
 \qquad D_k:=F_k'(0)=-\tfrac{k}2 C_{k+1}.
 \tag{5}
$$
特别地，
$$
 D_2=\frac{3}{16}\zeta_p(3),\qquad
 D_4=\frac{15}{128}\zeta_p(5),\qquad
 F_4(x)=D_4x+\frac{315}{2048}\zeta_p(7)x^3+x^5\mathbf Z_p[[x^2]] .
 \tag{6}
$$
最后一个式子按余项包含关系理解。所有显示的乘积均为整系数，即使 $\zeta$ 自身有分母。

因此用原始的两个截断值也能恢复 $D_k$。例如，$Q=p^s$ 时让 $R=pQ$，则
$$
 \boxed{\frac{S_k(Q)-S_k(R)}{u_R-u_Q}\equiv D_k\pmod {p^{2s}}.}
 \tag{7}
$$
三次及以上的奇次幂差除以一次差后均在 $p^{2s}\mathbf Z_p$。同一证明允许任意不同的奇正整数 $Q,R$ 为 $p^s$ 的倍数，不必增加到 $p^{s+1}$ 的长度。例取 $R=3Q$，则 $u_R=-3u_Q$ 且分母恰含 $s$ 个 $p$ 因子。模 $p^{3s}$ 算出原和足够。

## 3. 精确距离及所有层的置换

设 $\delta=\nu(D_k)<2$。在 $p\mathbf Z_p$ 上，(2) 给每对不同的 $x,y$ 以
$$
 \frac{F_k(x)-F_k(y)}{x-y}\in D_k+p^2\mathbf Z_p .
$$
故对正奇数 $Q,R$ 且 $p$ 同时整除两者，
$$
 \boxed{\begin{aligned}
 \nu(Z_k-S_k(Q))&=\nu(Q)+\delta,\\
 \nu(S_k(Q)-S_k(R))&=\nu(u_Q-u_R)+\delta .
 \end{aligned}}
 \tag{8}
$$
第一式取 $y=0$。第二式也含 $Q=R$，约定 $\nu(0)=+\infty$。同余模四时右边用 $Q-R$，不同余时用 $Q+R$。

对每个 $b\ge0$，让 $Q$ 取 $0<Q<2p^{b+1}$ 中全部正奇数 $p$ 倍数。恰有 $p^b$ 项。$u_Q$ 模 $p^{b+1}$ 互异。确实，两符号相同时，若 $p^{b+1}\mid Q-R$，差为偶数迫使相等。异号时，若 $p^{b+1}\mid Q+R$，只可能 $Q+R=2p^{b+1}$，但异号之和被四整除。由 (8)，
$$
 \left\{\frac{Z_k-S_k(Q)}{p^{1+\delta}}\bmod p^b\right\}_{Q}
   =\mathbf Z/p^b\mathbf Z\qquad\text{每项一次}.
 \tag{9}
$$
取 $Q=p$ 的 $S_k(p)$ 替代共同中心 $Z_k$ 仍成立。因而置换可完全用有限有理数描述。

这个判据可逐素数核验。对 $k=4$，用下一节的两位算法，在 $3\le p\le1601$ 的 251 个奇素数中，只有 $37$ 满足 $D_4\equiv0\bmod p$，且
$$
 D_4\equiv7659\bmod37^3,\qquad D_4/37\equiv22\bmod37 .
$$
所以在此区间，(8) 和 (9) 对**所有长度及所有层**成立，$\delta=\mathbf1_{p=37}$。素数范围外仍可先算 $D_4\bmod p^2$ 作判别。一般地，若 $\nu(D_k)=\delta<\infty$，只需两长度都被 $p^s$ 整除且 $2s>\delta$，(8) 同样精确。

## 4. 任意素数的有限重数与快速求值

即使不知道 $D_4$ 是否非零，仍有一个全素数结论。给定 $c\in\mathbf Q_p$，方程 $F_4(x)=c$ 在 $p\mathbf Z_p$ 内的解数至多
$$
                          \max(1,p-6).
 \tag{10}
$$
当 $p=3,5$ 已由第 3 节得到。令 $p\ge7$。在 (2) 取奇数 $r=p-6$，则
$$
 C_{4+r}=C_{p-2}\equiv\mathcal E(2t)=-1\bmod p ,
$$
因为每个剩余类上 $[2t]_{-(p-2)}\equiv2t$，最后的等号由 (1) 得到。$\binom{p-3}3$ 是单位。故 $F_4(pT)-c$ 的 $T^{p-6}$ 系数赋值为 $p-6$，再往后的系数赋值都更高。由 Strassmann 定理即得 (10)。这里所需的简单形式可直接验证。设收敛到零的系数列的绝对值最大处最末下标为 $d$，若 $a\in\mathbf Z_p$ 为根，将 $\sum_m c_m T^m$ 除以 $T-a$，所得第 $j$ 个系数为 $\sum_{m>j}c_m a^{m-1-j}$。模长峰值不增，第 $d-1$ 项达到原峰值，更高项严格较小。$d=0$ 时不可能有根，如此归纳即可计重数。由于 $u_Q$ 对不同正奇数 $Q$ 互异，$S_4(Q)$ 的每个给定值也至多出现这么多次。

数位计算只需 $p$ 的一次长度。置 $c_r=\mathcal E((2t)^r)$，则
$$
 c_0=1,\qquad c_r=-\sum_{j<r}\binom rj 2^{r-j-1}c_j
 \quad(r>0).
$$
这是 (1) 的 $h=1$，指数生成函数为 $2/(1+e^{2x})$，故正偶次系数为零。对单位 $a$ 和 $Q=p^s$ 令
$$
 P_{k,Q}(a)=\sum_{r\ge0}\binom{-k}{r} c_r Q^r a^{-k-r}.
$$
按 $t=b+Qv$ 分块，符号分解为 $(-1)^b(-1)^v$。于是
$$
 \begin{aligned}
 C_k &=\sum_{\substack{0<b<Q\\p\nmid b}}(-1)^b P_{k,Q}(2b),\\
 Z_k &=\sum_{\substack{0<j<Q\\p\nmid j}}\chi(j) P_{k,Q}(j)
                       \qquad(k\text{ 为正偶数}).
 \end{aligned}
 \tag{11}
$$
第一行也适用于奇 $k$。第二行把 $j=2b+1$ 与 $2Q-j$ 配对，利用 $v\mapsto-1-v$ 下的交错和不变性以及 $k$ 偶。中间项 $Q$ 已排除。求模 $p^d$ 时只保留 $sr<d$ 的项。取 $Q=p$，先用递推生成 $c_0,\ldots,c_{d-1}$，每个剩余类只需一次求逆和一次 Horner 求值。固定 $k$ 时，环运算次数为 $O(d^2+pd)$，另有 $O(p)$ 次单位求逆。若同时需要许多 $k$，可共享这些逆元。

例如，
$$
 Z_4\equiv S_4(Q)+4Q S_5(Q)-40Q^3 S_7(Q)
                       +896Q^5 S_9(Q)\pmod{Q^7},
$$
奇指数的 $S_j$ 仍指同一有限和。这个式子也适用于 $p=3$。

## 5. 三条超几何端点之间的对应

秩七用 (4)。秩五与秩九采用各自稿件中的原始 $b_n,W_M$，不混用缩放。令 $M\to0$ 表示过正整数并令 $\nu(M)\to\infty$。

**秩五。** 对 $p\ge5$，记 $\mathcal H_p$ 为[秩五精确余差](../pi_residue/README.md)所用常数。配对 $j$ 和 $q-j$，
$$
 2\sum_{1\le j<q}[j]_{-1}=-q A_2(q)-q^2 A_3(q)+O(q^3)
                           =-q A_2(q)+O(q^3).
$$
由该文的调和极限，$\mathcal H_p=-2\zeta_p(3)$。分别取 $\kappa=256,16$ 对应 A、B 两族，得
$$
 \lim_{M\to0}\frac{W_{pM}-p^2 W_M}{(pM)^5 b_{pM}}
      =-14\kappa\mathcal H_p=\frac{448\kappa}3 D_2 .
 \tag{12}
$$

**秩九。** 对任一奇素数，记 $\epsilon=\mathbf1_{p=5}$。用[Cullen 五阶特殊值定理](../pi_nine_axis/README.md)和 (6)，
$$
 \lim_{M\to0}\frac{W_{pM}-p^4 W_M}{p^{9-\epsilon}M^9 b_{pM}}
  =195035136\,p^\epsilon\zeta_p(5)
  =\frac{2^{28}\cdot31}{5^{1-\epsilon}}D_4 .
 \tag{13}
$$
此处 $p=5$ 时最后分母为一。对 $3\le p\le1601$，该极限在 $31,37$ 恰有赋值一，其余为单位。$31$ 来自显式常数，$37$ 来自余差斜率。与[秩九两条单根](../pi_nine/residue.md)的角色不同，(13) 只确定原点。

(7) 可直接给出两个原点值的有限调和计算法。例如，求 (13) 的 $d$ 位，取 $s=\lceil d/2\rceil$，只计算 $p^s$ 至 $3p^s$ 间的四次逆幂和，除以 $-4u_{p^s}$ 后乘 (13) 的有理因子。由所引两篇的余差精度，当 $M=p^{d-1}N$，$N$ 为任意正整数时，(12)、(13) 左边的有限比值已经分别与极限同余模 $p^d$。可任选 (7) 的较短证明或 (11) 的一次长度算法求出这个近似。
