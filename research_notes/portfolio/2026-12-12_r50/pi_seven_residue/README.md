# Gourevitch 秩七余差的特殊值、系数比较与两个精确赋值公式

记
$$
 b_n=\binom{2n}n^7/2^{20n},\qquad
 W_M=\sum_{n=0}^{M-1}b_n(168n^3+76n^2+14n+1).
$$
令 $\chi_4$ 为模四奇特征，$p\ge5$ 为素数，$\chi=\chi_4(p)$，$a,N\ge1$，$d=a+v_p(N)$。取整常数
$$
 I_p=\lim_{s\to\infty}\frac1{4p^s}
       \sum_{\substack{1\le j\le4p^s\\p\nmid j}}\chi_4(j)j^{-3},
 \qquad Z_{p,\chi_4}(4)=I_p/3 .
$$
第 $s$ 层的单位平均值给出 $s$ 位精度。[特殊值说明](value.md) 以 Bernoulli 插值固定所用的 $p$ 进分支。

**算术结论。** 有整系数限制幂级数 $L(x,y)$ 使
$$
 \boxed{\begin{aligned}
 \frac{W_{p^aN}-\chi p^3 W_{p^{a-1}N}}
      {(p^aN)^7 b_{p^aN}}
 &=L(0,p^{a-1}N)\\
 &\equiv-49152\, Z_{p,\chi_4}(4)+
           \mathbf1_{p=5}\,3p^{a-1}N\pmod{p^d}.
 \end{aligned}}
$$
分母可完整除去，即使 $p\mid N$ 或 $p\mid b_{p^aN}$。未归一化的模数因此达到 $p^{8d+v_p(b_{p^aN})}$。在另一条轴上还有不含超几何权的精确等式，对每个 $m\ge1$，
$$
 L(m,0)=\frac{1024}{(pm)^2}
     \sum_{\substack{1\le j\le4pm\\p\nmid j}}\chi_4(j)j^{-2}.
$$

**与预印本的系数比较。** 对 $p\ge7$，上述 $Z_{p,\chi_4}(4)$ 模 $p$ 等于 $L(\chi_4,5-p)=E_{p-5}/2$，与 [Guillera，arXiv:2312.16827v14，第 6 节](https://arxiv.org/pdf/2312.16827v14) 的约定一致。其 Example 6.2 所印系数为 $+1536$，本稿得到 $-49152$。两式在给定 $p\ge7$ 对全部 $N$ 一致，当且仅当 $p=11$ 或 $p\mid E_{p-5}$。[逐素数复算](value.md) 包括 $p=7,13,17,19,23,29$ 的不一致与 $p=11$ 的一致。这一比较只针对指定预印本的字面公式，未核定期刊版本，也未证明不一致素数有无穷多个。

**额外整除。** 对 $\Delta_p(m)=W_{pm}-\chi p^3W_m$，有
$$
 \begin{aligned}
 v_5(\Delta_5(m))&=7+7v_5(m)+7v_5\binom{2m}m+v_5(m-\omega),\\
 v_p(\Delta_p(m))&=8+7v_p(m)+7v_p\binom{2m}m+v_p(m-\eta),
          \qquad p=233759 .
 \end{aligned}
$$
两式对任意正整数 $m$ 成立。$\omega$ 是唯一的五进根，$\omega\equiv115\bmod125$。由前 128 位可排除高度至 $10^{44}$ 的有理数，并有至十次的有限高度排除。$\eta$ 是素数 $233759$ 对应的唯一根，$\eta\equiv218364\bmod233759$。这个素数满足 $p\mid E_{p-5}$。[具体证明](roots.md) 用五个整倍截断得到该根的四位，并精确给出 $W_{51044550276}+233759^3 W_{218364}$ 的赋值为十六。

## 证明顺序

1. [前篇的终止和与公共核](../pi_seven/README.md) 已证明 $p^{7a}$ 同余，并列出 Au、Guillera 和 Zudilin 等来源。本稿使用其中的算子式，在 [精确余差](exact.md) 作 $x=X,\ y=X+Y$ 换元，原来的伸缩单位与新坐标的归一化完全相消。
2. [七进六维商](seven.md) 补足 $1/64-1$ 非单位的素数。把 $z^y$ 吸收到权中后，差分关于 $y$ 的首项系数变成 $j+7/2$，与 $x$ 无关。六个初等因子赋值是 $0,1,2,4,5,6$。其余素数可直接用 [已有的商初等因子](../pi_power/quotient.md)。
3. [水平差分](axis.md) 保持 $y$ 不动，在原坐标中走 $(X+1,Y-1)$。此时边界水平连乘约为有理平方，剩下模四奇剩余类的逆平方和，原点值等于 $-64H'''(-3/4)$。
4. [特殊值](value.md) 与 [零点](roots.md) 分别证明主公式及两条例外赋值公式。这里没有识别差分商的几何实现。三进情形由同组另行处理。

## 复算

本目录用 Python 3.10 以上标准库，保持断言开启。

```sh
python3 -BI certificate.py | cmp checked.json -
python3 -BI large.py | cmp large.json -
```

[主程序](certificate.py) 仅额外读取 [前篇整数行列式函数](../pi_power/verify.py)。[输出](checked.json) 中 `centered_wz` 是清分母后的 100 点有理恒等式证明，`singular` 为六维商证书，`root5` 与 `small_polynomial_exclusion` 分别证五进根的数位和高度排除。`diagnostics` 从原始项比核对 $N=1,\ldots,4$ 的各层，列出模 $p^a$ 的归一化余差及两种系数的首位。[大素数程序](large.py) 及 [记录](large.json) 使用独立的整分子、分母递推，避免逐项计算模逆。

归属为 `EM-PI-POWER-SPECTRAL-SELECTOR` 的 R50 知情 Driver 作者研究，EM-DVR-3EFD0A，PORTABLE，尚待独立核验。无正式领取、状态操作、准入或原生实验，不主张文献优先权。
