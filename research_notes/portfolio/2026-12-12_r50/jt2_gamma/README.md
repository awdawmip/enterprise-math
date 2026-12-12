# W216 归一化余差极限的调和公式

设 $p>3$ 为素数，$\varepsilon=(\frac p3)$，令
$$
 b_n=\frac{\binom{2n}n^2\binom{3n}n}{216^n},\quad
 W_m=\sum_{n=0}^{m-1}(6n+1)b_n,\qquad
 H_d=\sum_{\substack{1\le x\le\lfloor p^d/3\rfloor\\p\nmid x}}\frac1{x^2}.
$$
沿用 [JT2 归一化余差](../jt2/limit.md)
$$
 c_d=\frac{W_{p^d}-\varepsilon p W_{p^{d-1}}}{18p^{3d}b_{p^d}},
 \qquad c_\infty=\lim_{d\to\infty}c_d .
$$
本稿证明 [同轮整列猜想](../jt2_digits/harmonic.md)。
$$
 \boxed{\displaystyle c_\infty=-\frac56\lim_{d\to\infty}\varepsilon^d H_d,\qquad
        c_d\equiv c_\infty\equiv-\frac56\varepsilon^d H_d\bmod p^d.}
$$
于是对任意整数 $d,m\ge1$，
$$
 \boxed{\displaystyle
 W_{p^d m}-\varepsilon p W_{p^{d-1}m}
 \equiv -15\,\varepsilon^d p^{3d}m^3 b_{p^d m} H_d\pmod{p^{4d}} .}
$$
特别地，$d=m=1$ 时得到 $W_p\equiv\varepsilon p-\frac56\varepsilon p^3 H_1\bmod p^4$。$p=5$ 处无需除以 5。

## 证明串联

1. [双向差分](dual.md) 使用 [已证的两变量余差函数](../jt2_exact/README.md)。其 $L(0,0)=c_\infty$。对参数 $X$ 作一步及 $p$ 步 WZ 差分，在截断变量趋于零时取一阶，余下的是 $L(M,0)$。这一步将原来的 $1/2$ 基数替换成一个基数为一的和。
2. [有理插值](interpolation.md) 令 $C_k=(1/3)_k(2/3)_k/(k!)^2$。对 $v=1$ 和 $v=(2k+1)^{-1}$，在 $-j(j+1)$ 的 Legendre 节点上对 $S_N(v)=\sum_{k<N} C_k v(k)$ 作插值，出现同一中心二项系数的两种符号。求和分部后，反射性使连续余项在极限中消失。
3. [两个极限](limit.md) 在插值式中先把有 $p$ 分母的项与上一层对应项精确配对。单位积的对数在二次项上相消，使剩余部分可以在整个点集上一致取极限。用 $H_*=\lim_d\varepsilon^d H_d$ 表示调和极限，则
   $$
   \lim_{d\to\infty}
   \frac{S_{p^d}(v)-\varepsilon S_{p^{d-1}}(v)}{p^{2d} C_{p^d}}
     =\begin{cases}-3H_*&v=1,\\-6H_*&v=(2k+1)^{-1}.\end{cases}
   $$
   [有限精度加强](finite.md) 还证明两个对偶权各自的第 $d$ 层表达式就给出这两个极限的前 $d$ 位。主结论只需要前面的极限证明。
4. 双向差分式 (1) 的权恰为 $f(k)=3/2+1/(2(2k+1))$。在该式中取 $M=p^{d-1}$，除以 $p^{2d} C_{p^d}$，由限制幂级数的连续性，
   $$
   9c_\infty=9\lim_d L(p^{d-1},0)
      =\left(-\tfrac32\cdot3-\tfrac12\cdot6\right)H_* .
   $$
   这给出系数 $-5/6$。再用 [调和相容式 (14)](limit.md) 与 [归一化余差式 (4)](../jt2_exact/README.md) 即得首段全部结论。

## 来源与复算

* 原始猜想的一位文献背景见 [Cohen–Guillera，表 30 和第 8 节](https://arxiv.org/pdf/2101.12592) 与 [已有的对象对齐稿](../../../portable_direct/20261027_onhour_d25_cohen_guillera_row30_exact216_p4_harmonic_alignment.md)。同轮 [第四位有限场推导](../jt2_harmonic/README.md) 给出首位的另一条路线，本稿的论证不依赖它。
* [同轮多位猜想和 Bernoulli 对应](../jt2_digits/harmonic.md) 由同组的快速算法及调和比对提出，并给出广义 Bernoulli 特殊值的等价式。按该处式 (3)，本稿还推出 $c_\infty=-\frac{15}{4}\lim_d L(\chi,1-k_d)$，其中 $\chi(n)=(\frac n3)$，$k_d=p^{d-1}(p-1)-1$。这个 $L$ 值与双变量余差函数分属不同定义。
* WZ、整块转移及两变量余差依赖链为 [初等终止和](../jt2/proof.md)、[公共核收缩](../jt2/powers.md)、[秩三精确余差](../jt2_exact/README.md) 及其中引用的 [商上的初等因子](../pi_power/quotient.md)。没有假设先验的 $p^4$ 同余。

本目录以 Python 3.10 以上标准库运行

```sh
python3 -BI verify.py | cmp checked.json -
```

[程序](verify.py) 用有理数检查小型 WZ、插值和求和分部等式，再以原始项比核对主同余与两个对偶权的精度。对每个层数 $d$，主同余检验 $m=1,2,3$。[输出](checked.json) 中每行依次是 $d$、$\varepsilon^d H_d$、(21) 的正号与负号左侧，以及 $c_\infty$ 的公式值，后四项都取模 $p^d$。有限数值只作检错。

归属为 `EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE` 的 R50 知情 Driver 作者研究，EM-DVR-3EFD0A，PORTABLE，尚待独立核验。未主张优先权，没有正式领取、状态操作、准入或原生实验。
