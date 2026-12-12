# 余差极限的候选值与整列广义 Bernoulli 特殊值

沿用[算法定理](README.md)与[余差极限](../jt2/limit.md)。令 $p>3$ 为素数，$\chi(n)=(\frac n3)$，$\varepsilon=\chi(p)$，并记
$$
 H_d=\sum_{\substack{1\le x\le\lfloor p^d/3\rfloor\\p\nmid x}}\frac1{x^2},\quad
 k_d=p^{d-1}(p-1)-1,\quad
 L(\chi,1-k)=-\frac{3^{k-1}}k\big[B_k(1/3)-B_k(2/3)\big].
$$
最后一个记号只在正整数 $k$ 上按右边定义，$B_k$ 是 Bernoulli 多项式。记 $D_{a,N}=W_{p^aN}-\varepsilon pW_{p^{a-1}N}$。

**猜想。** 以下式子对所有素数 $p>3$ 及 $d\ge1$ 成立，
$$
 c_\infty\overset{?}\equiv-\frac56\varepsilon^d H_d\pmod{p^d}.      \tag{2}
$$
这里的“所有”需要证明。已有[本项目的文献对齐稿](../../../portable_direct/20261027_onhour_d25_cohen_guillera_row30_exact216_p4_harmonic_alignment.md)将 [Cohen–Guillera 第 6 节第 30 行和第 8 节](https://arxiv.org/pdf/2101.12592v1) 的第四位提议转为 $d=1$ 这一式。本文提出的检验使用 $18b_{p^d}$ 归一化，去掉逆平方和中的 $p$ 倍数，并按幂次变更符号。未将整列公式归于原文。

**以下等价关系有证明。** 每个 $L(\chi,1-k_d)$ 都是 $p$ 整的，而且
$$
 L(\chi,1-k_d)\equiv\frac29\varepsilon^d H_d\pmod{p^d}.            \tag{3}
$$
这些特殊值收敛，故 (2) 对全部 $d$ 等价于一个等式
$$
 c_\infty\overset{?}=-\frac{15}4\lim_{d\to\infty}L(\chi,1-k_d)
 \quad\text{于 }\mathbf Z_p .                                      \tag{4}
$$
也等价于对所有 $a,N\ge1$ 有
$$
 D_{a,N}\overset{?}\equiv-15\,\varepsilon^a p^{3a} N^3 b_{p^a N}H_a
                                      \pmod{p^{4a}} .              \tag{5}
$$
正向直接代入[已证的余差式 (31)](../jt2/limit.md)。逆向取 $N=1$ 即可，因 $18b_{p^a}$ 为单位。以上变换不用除以 $5$，在 $p=5$ 时也成立。

## 一、相容的逆平方和

令 $P=p^r$，$r\ge1$。全体模 $P$ 单位的逆平方和为零模 $P$，因为乘二置换单位且 $4-1$ 可逆。把 $pP/3$ 按长 $P$ 切段。若 $p\equiv1\bmod3$，余段给 $H_r$。若 $p\equiv-1\bmod3$，最后一段从完整的一段中少了末尾 $\lceil P/3\rceil$ 个数。末点为 $p$ 的倍数而不计，其余缺项经 $x\mapsto P-x$ 给 $H_r$。故
$$
 H_{r+1}\equiv\varepsilon H_r\pmod{p^r}.
$$
因此 $\varepsilon^r H_r$ 有极限，每项已给出该极限的前 $r$ 位。

## 二、无需假设高阶 Bernoulli 系数的分母界

固定 $d$，置 $k=k_d$，它是奇数且为 $p$ 单位。先让 $r\ge d$ 变化。按模 3 分组，用 $B_{k+1}(x+1)-B_{k+1}(x)=(k+1)x^k$，有
$$
 \lim_{r\to\infty}\frac1{3P}\sum_{a=1}^{3P}\chi(a)a^k
   =3^{k-1}\big[B_k(1/3)-B_k(2/3)\big]\quad\text{于 }\mathbf Q_p .
$$
因为右边来自固定多项式在 $1/3,2/3$ 处步长 $P$ 的差商，导数为 $(k+1)B_k$。删去 $p$ 倍数使极限多因子 $1-\varepsilon p^{k-1}$。所以
$$
 T_r=-\frac1{3kP}\sum_{\substack{1\le a\le3P\\p\nmid a}}\chi(a)a^k
 \longrightarrow (1-\varepsilon p^{k-1})L(\chi,1-k).               \tag{6}
$$

对每个 $1\le n\le P,\ p\nmid n$，同时取 $a=n+jP$，$j=0,1,2$。三个字符值之和为零，故在分子展开后常数项消失，$T_r$ 为 $p$ 整数，且
$$
 T_r\equiv-\tfrac13\sum_n n^{k-1}
       \sum_{j=0}^2 j\chi(n+jP)\pmod P .
$$
内项查三种剩余类即为 $\chi(P)(3\mathbf1_{n\equiv-P\bmod3}-1)$。又 $n^{k-1}\equiv n^{-2}\bmod p^d$。对 $n\equiv0\bmod3$ 的逆平方和是 $H_r/9$，对 $n\equiv P\bmod3$ 经反射也是 $H_r/9\bmod P$。第三类只能是 $-2H_r/9\bmod P$。合起来得
$$
 T_r\equiv\tfrac29\varepsilon^r H_r
       \equiv\tfrac29\varepsilon^d H_d\pmod{p^d}.
$$
由 (6) 取极限，再用 $k-1\ge d$ 即得 (3)。同一计算把 $a^k$ 换成 $a^{-1}$、前因子换成 $1/(3P)$，给出更直接的读数
$$
 \frac1{3P}\sum_{\substack{1\le a\le3P\\p\nmid a}}\frac{\chi(a)}{a}
  \equiv \tfrac29\varepsilon^r H_r \pmod P .
$$
上述两种读数属于同一个调和候选。还须把它接到超几何余差上才能证明 (2)。

## 三、快速精确核验

[程序](harmonic.py)按 $x=b+pj$ 分组，$1\le b<p$。把
$$
 (b+pj)^{-2}\equiv
 \sum_{i=0}^{d-1}(-p)^i(i+1)b^{-i-2}j^i\pmod{p^d}
$$
对各组求和。每组长度只取相邻的两个整数。程序对整幂和用二项式差分递推，以整数求和后再取模，不使用超几何计算。对 $p^d\le10^6$ 的 40 项还逐项直接求逆。与[矩阵算法](digits.py)的各精度比较如下。

| $p$ | 5 | 7 | 11 | 13 | 23 | 31 | 97 | 239 | 373 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 最高 $d$ | 48 | 48 | 32 | 32 | 25 | 24 | 24 | 16 | 16 |

[全部 265 个比较](harmonic.json)均一致。同一个素数的低位比较彼此相容，因而不作为 265 个独立样本。这一检查不解决 (2)，也不执行固定输入的原生实验。
