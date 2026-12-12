# Y. Zhao 的 $1/\pi^4$ 权与 Cullen 余差的共同原点

取
$$
 \begin{aligned}
 b_n^*&=\left(-\frac{27}{256}\right)^n
   \frac{(1/2)_n^5(1/4)_n(3/4)_n(1/3)_n(2/3)_n}{(n!)^9}
   =\frac{(-1)^n}{2^{24n}}\binom{2n}n^7\binom{4n}{2n}\binom{3n}n,\\
 W_M^*&=\sum_{n=0}^{M-1} b_n^*(4528n^4+3180n^3+972n^2+147n+9).
 \end{aligned}
$$
[Au，Example II](https://arxiv.org/pdf/2312.14051v4) 已证明该复数级数为 $768/\pi^4$。[Guillera，第 4.1 节末](https://arxiv.org/pdf/2503.00570v1) 指出 Cullen 的 WZ 对经 $k\mapsto k-n$ 可导向此例。这里把同一变换作用到两条已证明的 $p$ 进余差恒等式，得到全层截断的精确关系。

**定理。** 对每个奇素数 $p$ 及任意正整数 $d,N$，有
$$
 \boxed{
 W^*_{p^d N}-p^4 W^*_{p^{d-1}N}
 \in p^{9d+2\mathbf1_{p=3}-\mathbf1_{p=5}}\mathbf Z_p.}
$$
包括基数 $-27/256$ 非单位的 $3$ 及其与一之差非单位的 $283$。取 $N=1$，三进和五进的所列指数对每个 $d$ 都精确。

更具体地，令 $\epsilon=\mathbf1_{p=5}$，$s=9-\epsilon$。[斜向相消 (1)–(8)](diagonal.md) 给出
$$
 \boxed{\displaystyle
 W_{pM}^*-p^4 W_M^*=p^s M^9 b_{pM}^* \ell_p^*(M),\qquad
 \ell_p^*(M)=L_p(-M,M)/64}
 \quad (M\ge1).
$$
同一个 [Cullen 两变量原函数](../pi_nine/quotient.md) 在原权取 $L_p(0,M)$，在此处取 $L_p(-M,M)/64$。由 [Cullen 余差 (28)](../pi_nine/residue.md)，$L_p\bmod p$ 是常数。故两种归一化截断满足
$$
 \frac{W_{pM}-p^4 W_M}{p^s M^9 b_{pM}}
 -64\,\frac{W_{pM}^*-p^4 W_M^*}{p^s M^9 b_{pM}^*}
 \in p M\mathbf Z_p ,
$$
其中无星号表示 [Cullen 权](../pi_nine/README.md)。

## 五阶特殊值

由 [已证原点公式](../pi_nine_axis/README.md)，取
$$
 Z_p(5)=\lim_{r\to\infty}
   \frac1{4p^r}\sum_{\substack{1\le k\le p^r\\p\nmid k}} k^{-4}.
$$
则 $\ell_p^*(0)=3047424\,p^\epsilon Z_p(5)$。因 $\ell_p^*$ 为整限制幂级数且模 $p$ 为常数，
$$
 \boxed{\displaystyle
 \frac{W_{p^d N}^*-p^4W_{p^{d-1}N}^*}{(p^d N)^9 b_{p^d N}^*}
 \equiv3047424\, Z_p(5)
       \pmod{p^{d+v_p(N)-\epsilon}} .}
$$
五进同余指两端之差满足赋值界。$p\ge7$ 时 $Z_p(5)\equiv B_{p-5}/5\bmod p$，$B_k$ 为 Bernoulli 数。取 $N=d=1$，用 $b_p^*/b_1^*\equiv1\bmod p$ 与 $b_1^*=-9/65536$ 得
$$
 \boxed{W_p^*\equiv9p^4-\frac{837}{10}B_{p-5}p^9\pmod{p^{10}}}
 \qquad(p\ge7).
$$

## 赋值与两条根

记
$$
 E_p^*(M)=
 7v_p\binom{2M}M+v_p\binom{4M}{2M}+v_p\binom{3M}M.
$$
若 $\ell_p^*(0)$ 为单位，则所有 $M\ge1$ 同时满足
$$
 v_p(W_{pM}^*-p^4W_M^*)=s+9v_p(M)+E_p^*(M).
 \tag{9}
$$
这利用 [斜向篇 (7)](diagonal.md) 的 $b_{pM}^*/b_M^*$ 为单位。由原点公式，$p=3,5$ 都满足单位条件，$p\ge7$ 时等价于 $p\ne31$ 且 $p$ 不整除 $B_{p-5}$ 的分子。

当 $p=3$ 时，$E_3^*(M)$ 也等于
$$
 6v_3\binom{2M}M+v_3\binom{4M}{2M}+s_3(M),
$$
其中 $s_3(M)$ 是三进制数字和，来自 Legendre 公式 $v_3((3M)!/(M!)^3)=s_3(M)$。前两项至少一，因为 $M+M$ 若无进位，$2M+2M$ 必有进位。因此 $E_3^*(M)\ge2$。$M=3^{d-1}$ 时取等，$E_5^*(5^{d-1})=0$，证明定理中的锐度。

对 $p=31,37$，由 [两变量总次数界 (31)](../pi_nine/residue.md)，$\ell_p^*\bmod p^k$ 次数至多 $k-1$，$1\le k\le6$。取 $M=1,\ldots,6$ 的原始截断，通过端点式与点差为单位的插值，得
$$
 \ell_{31}^*(Y)/31\equiv11+21Y\bmod31,\qquad
 \ell_{37}^*(Y)/37\equiv8+19Y\bmod37 .
$$
由 Hensel 引理，$\ell_p^*/p$ 在整球上有唯一零点 $\eta_p^*$。差商为单位，故这两个素数满足
$$
 \boxed{v_p(W_{pM}^*-p^4W_M^*)=
    10+9v_p(M)+E_p^*(M)+v_p(M-\eta_p^*).}
 \tag{10}
$$
约定 $v_p(0)=+\infty$。由插值得到的模 $p^6$ 系数逐位提升，

| $p$ | 模 $p$ | 模 $p^2$ | 模 $p^3$ | 模 $p^4$ | 模 $p^5$ |
|---|---:|---:|---:|---:|---:|
| 31 | 29 | 370 | 28239 | 832596 | 25767663 |
| 37 | 21 | 1168 | 10751 | 719893 | 62567206 |

例如 $M=832596$ 对 $p=31$ 和 $M=719893$ 对 $p=37$，根距赋值均为四，$E_p^*(M)$ 分别为 $29,18$，因此
$$
 \begin{aligned}
 v_{31}(W^*_{25810476}-31^4W^*_{832596})&=43,\\
 v_{37}(W^*_{26636041}-37^4W^*_{719893})&=32.
 \end{aligned}
$$
两个素数下的根模 $p$ 分别与 [Cullen 的根](../pi_nine/residue.md) $14,25$ 不同。于是同一个 $M$ 不可能让两种归一化余差 $\ell_p(M),\ell_p^*(M)$ 同时被 $p^2$ 整除。

## 复算

在本目录运行 Python 3.10 以上标准库，保持断言开启。

```sh
python3 -BI verify.py | cmp checked.json -
```

[程序](verify.py) 读取 [Cullen 权表和插值函数](../pi_nine/finite.py) 以及 [五阶特殊值的六位记录](../pi_nine_axis/checked.json)。[输出](checked.json) 给出斜向多项式恒等式检验、端点值和两个根的系数。`direct.values` 从原始项比逐项计算，按 $d=1,2,\ldots$ 与 $N=1,\ldots,6$ 排列，内容为 $\ell_p^*(p^{d-1}N)\bmod p^6$。除用于有限证明的多项式恒等式和两组六点插值外，其余数值用作检错。

本篇属 `EM-PI-POWER-SPECTRAL-SELECTOR`，R50 知情 Driver 作者研究 EM-DVR-3EFD0A，PORTABLE，待独立核验。未改任务、屏幕、状态或准入，未执行原生实验，不作优先权主张。
