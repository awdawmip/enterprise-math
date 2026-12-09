# 单节点厚度阶梯的阈值证书

本文补充原作者在 4f008f819845b6b1cbfcb5ddf9810cefcf47daa4 提交的厚度阶梯，沿用原作者的公式、阈值表和冻结输入归属。本文是独立复算和证明补记，按作者检查使用。[原笔记](https://github.com/awdawmip/enterprise-math/blob/4f008f819845b6b1cbfcb5ddf9810cefcf47daa4/research_notes/portable_direct/rh_matching_thickness_ladder_20261209_independent/REPORT.md)

## 系数与单调性

令 $L=\log Z$、$C=4\log 2$、$Z\ge16$、$k\in\mathbb Z_{\ge0}$。在原笔记引用的冻结引理 (2.10) 与 Chebyshev 界下，厚度 $a>0$ 的统一误差系数取为

$$
F_Z(a)=\frac a2\bigl[L(L+C)+(L+C)^2e^{a(L+C)}\bigr].
$$

取 $a_{Z,k}=1/(ZL^k)$，即得原式 $\varepsilon_{Z,k}=F_Z(a_{Z,k})$。因为 $L\ge C$，$L^k\ge1$，且 $2\log Z/Z$ 在 $Z\ge16$ 严格递减，

$$
a_{Z,k}(L+C)\le \frac{2L}{Z}\le\frac{\log 2}{2}.
$$

因此指数因子至多 $\sqrt2$。又 $L(L+C)\le 2L^2$、$(L+C)^2\le4L^2$，所以

$$
\varepsilon_{Z,k}\le \frac{(2+4\sqrt2)L^{2-k}}{2Z}
< \frac{4L^{2-k}}Z.
$$

对固定 $Z$，把 $a$ 缩小为 $a/L$ 会把括号严格缩小，故 $\varepsilon_{Z,k+1}<\varepsilon_{Z,k}/L$。

对固定 $k$，将 $\varepsilon_{Z,k}$ 写作 $(U+Ve^W)/2$，其中

$$
U=e^{-L}L^{1-k}(L+C),\quad
V=e^{-L}L^{-k}(L+C)^2,\quad
W=e^{-L}L^{-k}(L+C).
$$

这三个正函数关于 $L$ 的对数导数分别为

$$
-1+\frac{1-k}L+\frac1{L+C},\qquad
-1-\frac{k}L+\frac2{L+C},\qquad
-1-\frac{k}L+\frac1{L+C}.
$$

在 $L\ge C>2$ 时，三式均严格为负。因此 $\varepsilon_{Z,k}$ 关于 $Z\ge16$ 严格递减。在候选整数处证得 $\varepsilon_{Z,k}<\varepsilon_0$ 且在前一整数处证得 $\varepsilon_{Z-1,k}>\varepsilon_0$，即可核实该候选是公式的最小整数阈值。若候选是 16，只需核验该点。

## 可精确表示的单节点

当 $Z$ 为整数且 $k\ge1$，$a_{Z,k}$ 是超越数。若 $(\log Z)^k$ 是代数数，$\log Z$ 也是代数数，与非零代数数的指数是超越数相矛盾。因此原表的 $\log_2(ZL^k)$ 衡量厚度尺度。取二进制分数

$$
a'=2^{-\lceil\log_2(ZL^k)\rceil}\le a_{Z,k}.
$$

由于 $F_Z(a)$ 随 $a>0$ 严格递增，原上界及其充分阈值对 $a'$ 仍成立。若直接给定目标 $0<\delta\le1$，可取

$$
m=\left\lceil\log_2(4L^2/\delta)\right\rceil,\qquad a'=2^{-m}.
$$

此时 $a'(L+C)\le\delta/(2L)<(\log 2)/2$，所以上述同一估计给出 $F_Z(a')\le4a'L^2\le\delta$。单节点权重仍为 1，节点插值的条件数仍为 1。分母 $2^m$ 直接写成二进制需 $m+1$ 位，其中 $m=\log_2(1/\delta)+2\log_2\log Z+O(1)$。该位数是一个充分的编码成本。原表的最小性只针对原式 $\varepsilon_{Z,k}$。

## 有理数端点复算

取 $n=2^e v$，其中 $1\le v<2$。对 $v$ 与 2 均用 $r=(v-1)/(v+1)$ 对应的 $\log v=2\sum_{j\ge0}r^{2j+1}/(2j+1)$。截取 16 项时，尾部由首个遗漏项除以 $1-r^2$ 控制。指数取 0 至 16 阶 Taylor 多项式，尾部由首个遗漏项除以 $1-x/18$ 控制。已证 $0\le x\le(\log 2)/2<1/2$。以下用 Fraction 保存每个区间端点，通过正量的单调性传播上下界。全程使用标准库，无浮点输入。

```python
from fractions import Fraction as Q


def log_unit(value):
    r = (value - 1) / (value + 1)
    partial = 2 * sum((r ** (2*j + 1) / (2*j + 1) for j in range(16)), Q(0))
    remainder = 2 * r**33 / (33 * (1 - r*r))
    return partial, partial + remainder


log_two = log_unit(Q(2))


def log_integer(n):
    power = n.bit_length() - 1
    lo, hi = log_unit(Q(n, 2**power))
    return power * log_two[0] + lo, power * log_two[1] + hi


def exp_bounds(x):
    assert 0 <= x < Q(1, 2)
    partial = term = Q(1)
    for j in range(1, 17):
        term *= x / j
        partial += term
    first_omitted = term * x / 17
    return partial, partial + first_omitted / (1 - x / 18)


def epsilon_bounds(z, k):
    lo, hi = log_integer(z)
    s_lo = lo + 4 * log_two[0]
    s_hi = hi + 4 * log_two[1]
    d_lo, d_hi = z * lo**k, z * hi**k
    exp_lo = exp_bounds(s_lo / d_hi)[0]
    exp_hi = exp_bounds(s_hi / d_lo)[1]
    return ((lo*s_lo + s_lo**2 * exp_lo) / (2*d_hi),
            (hi*s_hi + s_hi**2 * exp_hi) / (2*d_lo))


thresholds = ((91, 229, 570, 1387), (19, 37, 77, 161),
              (16, 16, 23, 40), (16, 16, 16, 17))
margins = []
for k, row in enumerate(thresholds):
    for denominator, z in zip((2, 4, 8, 16), row):
        target = Q(1, denominator)
        margins.append(target - epsilon_bounds(z, k)[1])
        if z > 16:
            margins.append(epsilon_bounds(z - 1, k)[0] - target)
assert len(margins) == 27
assert min(margins) > Q(6, 10**7)
print("16 thresholds, 27 strict endpoint comparisons, margin > 6e-7")
```

原提交的四份文件与 `REPLAY_RESULT.json` 的原始字节摘要一致。原脚本在 Linux 重放生成 LF，已提交的 `verification_output.json` 使用 CRLF，两者规范化换行后逐字节一致。上面的证书只输出一行结果，便于跨平台复算。
