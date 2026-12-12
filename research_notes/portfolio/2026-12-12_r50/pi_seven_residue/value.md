# 四次特殊值、余差常数与文献中的系数

令 $\chi_4$ 为模四奇特征，$p\ge5$。本篇把 [原点值 (21)](axis.md) 化成单位平均值和指定插值支的特殊值，再与 [Guillera，arXiv:2312.16827v14，第 6 节](https://arxiv.org/pdf/2312.16827v14) 的字面式比较。

## 1　从平均值到特殊值

记
$$
 A_s(k)=\frac1{4p^s}
    \sum_{\substack{1\le j\le4p^s\\p\nmid j}}\chi_4(j) j^k
      \qquad(k\in\mathbf Z,\ s\ge1).
$$
所有 $A_s(k)$ 都整。确实，写 $j=i+bp^s$，其中 $1\le i\le p^s,\ p\nmid i,\ b=0,1,2,3$。对固定 $i$，四个特征值之和为零。展开单位幂的头两项，直接得到
$$
 A_s(k)\equiv\frac{k}{4}\sum_{\substack{1\le i\le p^s\\p\nmid i}}
     i^{k-1}\sum_{b=0}^{3} b\chi_4(i+bp^s)
                    \pmod{p^s}.
 \tag{22}
$$
从第 $s$ 层升到第 $s+1$ 层，将 $j$ 替为 $j+4p^s t$，$0\le t<p$。第 $r$ 次项对 $A_{s+1}(k)$ 的贡献为
$$
 \binom{k}{r}(4p^s)^r
    \left(\frac1p\sum_{0\le t<p}t^r\right) A_s(k-r).
$$
$r=1$ 时括号整，$r\ge2$ 时只需用其赋值至少为 $-1$。因此 $A_{s+1}(k)\equiv A_s(k)\bmod p^s$，无论 $k$ 正负，且误差界与 $k$ 无关。定义
$$
 I=\lim_{s\to\infty} A_s(-3),\qquad I\equiv A_s(-3)\pmod{p^s}.
 \tag{23}
$$

为避免 $p$ 进特殊值的支约定不一致，取
$$
 \begin{aligned}
 n_r&=(p-1)p^r-3,\\
 B_{n,\chi_4}&=4^{n-1}\sum_{a=1}^4\chi_4(a)B_n(a/4),\\
 Z&=\lim_{r\to\infty}
       -\frac{1-\chi_4(p)p^{n_r-1}}{n_r}\,B_{n_r,\chi_4},
 \end{aligned}
$$
其中 $B_n(x)$ 为 Bernoulli 多项式。由 (22) 后的统一收敛性，$r,s$ 两个极限可交换。固定 $s$ 时，单位的 $n_r$ 次幂趋于负三次幂。固定 $n=n_r\ge2$ 时，按模四分组，不删 $p$ 倍数的平均值极限为 $B_{n,\chi_4}$，可将 $\sum_{t=0}^{p^s-1}(t+a/4)^n$ 写成 Bernoulli 多项式的差，再取差商得到。删去 $p$ 倍数产生因子 $1-\chi_4(p)p^{n-1}$。最后 $n_r\to-3$，故极限存在且
$$
 \boxed{Z=I/3.}
 \tag{24}
$$
这与 [同轮 Gauss 双权稿 (21)–(22)](../jt2_dash/values.md) 中的 $Z_{p,\chi_4}(4)$ 一致。

另一方面，将 $H(x+p^s)-H(x)$ 写成单位倒数和，对 $x$ 求两阶导数再除以 $p^s$，得到
$$
 H'''(x)=2\lim_{s\to\infty}\frac1{p^s}
           \sum_{\substack{1\le j\le p^s\\p\nmid x+j}}\frac1{(x+j)^3}.
$$
在 $I$ 中分别取 $4j-3$ 与 $4j-1$，利用 $H'''(-1-x)=-H'''(x)$，有
$$
 I=\frac{H'''(-3/4)-H'''(-1/4)}{2\cdot4^4}
   =\frac{H'''(-3/4)}{256}.
$$
结合 (21)，
$$
 \boxed{L(0,0)=-16384\, I=-49152\, Z.}
 \tag{25}
$$

## 2　全层公式

令 $a,N$ 为正整数，$\chi=\chi_4(p)$，并设 $d=a+v_p(N)$。由 [整余差式 (6)、(7)](exact.md) 和 (25)，
$$
 \boxed{\displaystyle
 \frac{W_{p^aN}-\chi p^3 W_{p^{a-1}N}}{(p^aN)^7 b_{p^aN}}
 \equiv -49152 Z+\mathbf1_{p=5}\,3p^{a-1}N
            \pmod{p^d}.}
 \tag{26}
$$
这是因为 $\ell(y)-\ell(0)-\mathbf1_{p=5}3y$ 的常数项为零，其余系数均含 $p$。乘回分母后，模数是 $p^{8d+v_p(b_{p^aN})}$，其中
$$
 v_p(b_{p^aN})=7 v_p\binom{2N}{N}
$$
由阶乘逐层计数即得。由 (23)，需要 $d$ 位时可直接使用 $A_d(-3)$，先在模 $p^{2d}$ 下累加再除以 $p^d$ 并乘四的逆。

## 3　首位的标准化与系数比较

以下取 $p\ge7$。由 (22) 取 $s=1$，比较 $k=-3$ 与 $k=p-4$，两者模 $p-1$ 同余。除去 $k$ 后右边一致。再用 (23) 的升层证明和 $p-4\ge3$，得
$$
 Z\equiv-\frac{B_{p-4,\chi_4}}{p-4}
       =L(\chi_4,5-p)=\frac{E_{p-5}}2\pmod p .
 \tag{27}
$$
中间等式是 Dirichlet $L$ 函数负整数值的标准公式，亦由 Hurwitz zeta 的 Bernoulli 多项式值按模四分组得到。末式取 $\operatorname{sech} t=\sum E_j t^j/j!$。确实，
$$
 \sum_n B_{n,\chi_4}\frac{t^n}{n!}
   =\frac{t(e^t-e^{3t})}{e^{4t}-1}
   =-\frac{t}{2}\operatorname{sech}t .
$$

令 $a=1$。整块相邻单位积模 $p$ 为一，故 $b_{pN}\equiv b_N\bmod p$。由 (26)，
$$
 W_{pN}\equiv\chi p^3 W_N
         -49152\, p^7 N^7 b_N\,L(\chi_4,5-p)\pmod{p^8}.
 \tag{28}
$$

[Guillera，arXiv:2312.16827v14，第 6 节 Example 6.2](https://arxiv.org/pdf/2312.16827v14) 印出的系数为 $+1536$，其 $T(\nu)=b_\nu$ 已含 $64^{-\nu}$，该节规定的模 $p$ 值正是 (27) 的 $L(\chi_4,5-p)$。因此在该版字面归一化下，(28) 的系数与所印系数相差乘数 $-32$。两条模 $p^8$ 公式在给定 $p,N$ 上相同，当且仅当
$$
 p\mid 50688\,N^7 b_N E_{p-5}\quad\text{于 }\mathbf Z_p,
 \qquad 50688=2^9\cdot3^2\cdot11 .
$$
于是对 $p\ge7$，两者在该素数的全部 $N$ 上相同，当且仅当 $p=11$ 或 $E_{p-5}\equiv0\bmod p$，必要性取 $N=1$。

下表用 $N=1$，各列取模 $p$。实测列直接用原始有限和计算 $(W_p-\chi p^3)/(p^7 b_p)$，$b_p$ 是单位。[程序](certificate.py) 与 [输出](checked.json) 给出复算。

| $p$ | $L(\chi_4,5-p)$ | 乘 $1536$ | 乘 $-49152$ | 实测 |
|---:|---:|---:|---:|---:|
| 7 | 3 | 2 | 6 | 6 |
| 11 | 8 | 1 | 1 | 1 |
| 13 | 10 | 7 | 10 | 10 |
| 17 | 10 | 9 | 1 | 1 |
| 19 | 17 | 6 | 17 | 17 |
| 23 | 3 | 8 | 20 | 20 |
| 29 | 1 | 28 | 3 | 3 |

这是对所标明预印本版本的逐素数比较。该处允许例外且未列出具体集合。本稿没有证明不一致素数有无穷多个，也未核定期刊版或后续勘误的字面内容。
