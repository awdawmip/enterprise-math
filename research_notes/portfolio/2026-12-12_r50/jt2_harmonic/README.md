# W216 的第四位和归一化余差的首位

同轮知情作者证明，待独立审查。母题 `EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE`。承接 [W216 一次截断](../jt2/proof.md)、[二变量第四位归约](../jt2/fourth.md)和[素数幂余差极限](../jt2/limit.md)。原有证明、历史来源及 JT2 负责范围见[前稿](../jt2/README.md)。本篇计算此前三次关系中未定的一个标量。极限余差与调和数的猜测来自同轮整系数插值与数值复算，本文从有限场推导其首位。

## 1. 结果

设 $p>3$ 为素数，
$$
b_n=\frac{\binom{2n}n^2\binom{3n}n}{216^n},\qquad
W_N=\sum_{n=0}^{N-1}(6n+1)b_n,\qquad
\varepsilon=\left(\frac p3\right),\quad
h=\lfloor p/2\rfloor,\quad r=\lfloor p/3\rfloor,\quad s=\lfloor p/6\rfloor .
$$
记 $H_n=\sum_{j=1}^n 1/j,\ S_n=\sum_{j=1}^n 1/j^2$，空和为零。

**定理。** 对所有 $p>3$，
$$
\boxed{\displaystyle W_p\equiv\varepsilon p-\frac56\varepsilon p^3 S_r\pmod{p^4}.}
\tag{1}
$$
因此对任意正整数 $a,N$，若
$$
D_{a,N}=W_{p^a N}-\varepsilon p W_{p^{a-1}N},\qquad
c_a=\frac{D_{a,1}}{18p^{3a}b_{p^a}},
$$
则
$$
\boxed{\displaystyle
 c_\infty\equiv c_a\equiv-\frac56\varepsilon S_r\bmod p,
 \qquad
 D_{a,N}\equiv-15\varepsilon p^{3a}N^3 b_N S_r\bmod p^{3a+1}.}
\tag{2}
$$
特别地，$v_p(D_{a,1})=3a$ 对任一层成立的充要条件是 $p\ne5$ 且 $S_r\not\equiv0\bmod p$，满足时对所有层均成立。

**单位和依赖。** 由 Lucas 逐位约化或[整块抽取](../jt2/fourth.md)式 (18)，$b_{p^a N}\equiv b_N\bmod p$，因为 $216$ 是单位。具体地，$\binom{2pN}{pN}\equiv\binom{2N}N,\ \binom{3pN}{pN}\equiv\binom{3N}N$ 且 $216^{pN}\equiv216^N$。故 $18b_{p^a}\equiv18b_1=1$。由[前稿式 (31)](../jt2/limit.md)，$c_a$ 为整量、$c_{a+1}\equiv c_a\bmod p^a$，且 $D_{a,N}/p^{3a}\equiv18 c_a N^3 b_{p^aN}\bmod p^a$。从而
$$
 c_\infty\equiv c_1\equiv\delta:=\frac{W_p-\varepsilon p}{p^3}\pmod p .
$$
这证明 (1) 推出 (2)，也说明从极限首位回到 (1) 时没有额外单位。对一般 $N$ 并未除以可能含 $p$ 的 $b_N$。以下证明 (1) 只使用前稿关于一次截断的定理和第四位归约，不使用余差极限。

## 2. 计算三次项

令
$$
\mathcal W(Y)=\sum_{i=0}^{p-1}(1+6Y+6i)
\frac{(1/2+Y)_i(1/3+Y)_i(2/3+Y)_i}{2^i(1+Y)_i^3},\qquad
C_3=[Y^3]\mathcal W(Y),\qquad q=\frac{216^{p-1}-1}{p}.
$$
符号 $(u)_i$ 为上升阶乘。由[前稿式 (16)](../jt2/fourth.md)在 $X=0$ 处，比较 $\mathcal W(pY)$ 两边的三次项，得
$$
 C_3\equiv 3\varepsilon q^2-9\delta\bmod p .
\tag{3}
$$
确实，$216^{(p-1)Y}\equiv 1+p qY+p^2q^2\binom Y2\bmod p^3$，乘 $\varepsilon p(1+6Y)$ 后三次系数为 $3\varepsilon p^3q^2$。三次核 $R(0,Y)$ 的首系数是 $-9$。两边模 $p^4$ 的代表次数至多三，比较系数也可只用 $Y=0,1,2,3$ 四个点，分母在 $p=5$ 时仍为单位。

关键是以下两个独立的有限和计算。在 $\mathbb F_p$ 中写
$$
H=H_h,\qquad E=H_s,\qquad B=\sum_{i=1}^s\frac{H_{4i}}i .
$$
[移位求和及 Legendre 系数差分](transform.md)证明
$$
 C_3=\frac{3\varepsilon}{2}
  \left(-4B+10E^2-8HE+3H^2+\frac{15}{2}S_r\right).
\tag{4}
$$
[有限二重对数与消去证书](harmonic.md)证明
$$
 \boxed{8B=4H_r^2+H^2+S_s .}
\tag{5}
$$

还需三个初等关系
$$
 E=H_r+H,\qquad S_s=5S_r,\qquad 2q=H-4E\qquad(\bmod p).
\tag{6}
$$
先将 $1,\ldots,r$ 分成偶数与奇数。偶数贡献 $H_s/2,S_s/4$。奇数 $j$ 映到 $(p-j)/2$，恰遍历 $r+1,\ldots,h$，故贡献 $-(H-H_r)/2,(S_h-S_r)/4$。由全体逆平方和为零，$S_h=0$，得到前两式。

写 $q_p(t)=(t^{p-1}-1)/p$。有限对数 $L(z)=\sum_{j=1}^{p-1}z^j/j$ 由二项式给出 $(1-z^p-(1-z)^p)/p$ 的约化。取 $z=-1$ 得 $H=L(-1)=-2q_p(2)$。令 $\omega$ 为三次本原单位根，由单位根筛，
$$
H_r=L(\omega)+L(\omega^2)
\equiv \frac{3-3\varepsilon(-3)^h}p\equiv-\frac32 q_p(3).
$$
第一步可在整数分圆环计算后约化，因 $(1-\omega)^2=-3\omega$ 和 $(1-\omega)\omega^2=-(1-\omega^2)$，有 $(1-\omega)^p=\varepsilon(-3)^h(1-\omega^p)$，共轭式相同。第二步用 $\varepsilon(-3)^h\equiv1\bmod p$ 且平方为 $3^{p-1}$。由 $q\equiv3(q_p(2)+q_p(3))$ 得 (6) 的末式。

将 (5)、(6) 代入 (4)，括号化为 $2q^2+5S_r$。与 (3) 比较得到 $\delta\equiv-(5/6)\varepsilon S_r$，即 (1)。

## 3. 怎样核验

在本目录运行 Python 3.10 以上标准库。

```sh
python3 -B -I certificate.py | cmp cancellation.json -
python3 -B -I verify.py | cmp verification.json -
```

- [64 行消去证书](certificate.json)和[校验程序](certificate.py)共同给出 (5) 的有限代数证明。完全在 $\mathbb Q(\zeta_{12})$ 中逐列相加，没有以抽样素数取代恒等式。[结果](cancellation.json)含 73 个二重对数变量和 6 个对数乘积，余式全为零，组合系数的分母最小公倍数仅为 3。
- [另编复算](verify.py)只作回归，按赋值与单位分别推进原始 $b_n,W_N$，独立计算移动截断的三次系数、Legendre 差分与调和量。[结果](verification.json)覆盖 $5\le p\le997$ 全部 166 个素数。样本前八列及 $\delta$ 的完整列表用 Python `json.dumps(rows,separators=(',',':'))` 的 UTF-8 字节作 SHA-256。以下单列小素数，$p=5$ 时 $s=0$。

| $p$ | $W_p\bmod p^4$ | $b_p\bmod p$ | $S_r$ | $B$ | $q$ | $C_3$ | $\delta$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
|5|620|2|1|0|2|3|0|
|7|350|2|3|5|3|4|1|
|11|2651|8|9|4|4|0|2|

**更高位边界。** 同轮还提出 $c_\infty\equiv-(5/6)\varepsilon^d \sum_{1\le j\le p^d/3,\ p\nmid j} j^{-2}\bmod p^d$。本篇证明 $d=1$。另用真实 $p^2$ 项截断检验 $d=2$，从 $5$ 至 $97$ 的 23 个素数全部一致，未把 (1) 作为求 $c_2$ 的初值。此处不对 $d\ge2$ 作全称结论。
