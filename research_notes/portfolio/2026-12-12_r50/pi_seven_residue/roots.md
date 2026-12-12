# 五进额外零点与代数高度排除

采用 [整余差公式 (6)](exact.md)，记
$$
 \Delta_p(m)=W_{pm}-\chi_4(p)p^3W_m,\qquad
 \ell(m)=\frac{\Delta_p(m)}{(pm)^7 b_{pm}}\qquad(m\ge1).
$$
已知 $\ell\in\mathbf Z_p\langle y\rangle$。对所有 $p\ge5$ 及 $m\ge1$，$\Delta_p(m)$ 不为零。因为 $1\le W_n<6$，其上界由 $b_j\le64^{-j}$、$w_0(j)\le259j^3$ 对 $j\ge1$ 成立，及 $1+259\sum_{j\ge1}j^3/64^j<6$ 得到。

## 1　精确赋值

由 [式 (7)](exact.md)，$\ell(y)\equiv3y\bmod5$ 是系数同余。故有唯一的 $\omega\in\mathbf Z_5$ 满足 $\ell(\omega)=0$。存在性由 Hensel 提升，唯一性可直接从
$$
 \frac{\ell(s)-\ell(t)}{s-t}\equiv3\bmod5
     \qquad(s,t\in\mathbf Z_5,\ s\ne t)
$$
得到。于是 $s=m,\ t=\omega$ 给出
$$
 \boxed{\displaystyle
 v_5(\Delta_5(m))=
      7+7v_5(m)+7v_5\binom{2m}{m}+v_5(m-\omega).}
 \tag{29}
$$
同时 $\omega\equiv15\bmod25,\ \omega\equiv115\bmod125$，特别 $v_5(\omega)=1$。第一层 $5\nmid m$ 时最后一项为零，$25\mid m$ 时恒为一。仅 $v_5(m)=1$ 时能取得任意深的额外整除。$\omega$ 不是正整数。

## 2　五进前 128 位的证书

[certificate.py](certificate.py) 的 `normalized` 用 $b_{n+1}/b_n=(2n+1)^7/(8192(n+1)^7)$ 计算原始和。将每个项比的单位和赋值分别保存。设所需精度为 $p^D$，最大截断为 $n_0$。取 $h$ 使 $p^h>2n_0$。每个 $b_n$ 的赋值至多 $7h$，因为每条 $p^j$ 层的中央二项式赋值增量至多一。除去 $(pm)^7$ 再损失至多 $7h$ 位，所以计算模数取 $p^{D+14h}$。每次除去 $p$ 幂都显式验证整除。

取 $p=5,\ D=128$，只需 $m=1,\ldots,640$ 的值。写 $\delta_j=\Delta^j\ell(1)$，此处 $\Delta$ 是前向差分。对每个整数系数多项式，$\delta_j$ 被 $j!$ 整除，可用降阶乘基证明。由限制幂级数连续逼近，结论对 $\ell$ 也成立。于是
$$
 \ell(y)\equiv\sum_{j=0}^{639}\delta_j\binom{y-1}j\pmod{5^{128}}
    \qquad(y\in\mathbf Z_5).
$$
这是因为 $v_5(640!)\ge128$，所有广义二项式值都整。等式先对正整数成立，再连续延拓。对当前根的近似 $u$，已知 $\ell(u)\equiv0\bmod5^r$ 时，下一位为
$$
 u\longmapsto u+5^r t,\qquad
 t\equiv-3^{-1}\ell(u)/5^r\bmod5.
$$
[输出](checked.json) 中 `root5` 给出首个根 $0\bmod5$ 以后的 127 个提升步骤，所得 $\omega\bmod5^{128}$ 为

```text
258474383755481891321988025477306292575872690397888700373963834868860282084862823502049865
```

## 3　小高度代数数排除

对次数上限 $d$，令上面的余数为 $u$，考虑格
$$
 \Lambda_d=\{(c_0,\ldots,c_d)\in\mathbf Z^{d+1}:
                 \sum_j c_j u^j\equiv0\bmod5^{128}\}.
$$
其指数恰为 $5^{128}$，因为 $c_0$ 可自由给出任意剩余类。程序用整系数行变换得到短基，再直接验证各行同余与行列式绝对值。故 [输出](checked.json) 中 `small_polynomial_exclusion` 给出的每组行确为整格基。以下检验无需依赖约化算法的近似质量。

设这些行的 Gram–Schmidt 正交分量为 $b_j^*$。取任一非零整线性组合，考虑最后一个非零系数的位置，可知该向量的欧氏长度至少为 $\min_j\|b_j^*\|$。因此如果
$$
 (d+1)H^2<\min_j\|b_j^*\|^2 ,
$$
就排除任一非零、次数至多 $d$、最大系数绝对值不超过 $H$ 的整多项式在 $\omega$ 处消失。右边全用有理数计算。下面列出向下取整后的若干界，完整记录含 $d=1,\ldots,10$。

| $d$ | 1 | 2 | 3 | 4 | 6 | 8 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 已排除的 $H$ | $10^{44}$ | $10^{29}$ | $10^{21}$ | $10^{17}$ | $10^{12}$ | $10^9$ | $10^7$ |

这包括分子分母绝对值均不超过 $10^{44}$ 的有理数。有限高度排除不推出无理性或超越性。

## 4　$E_{p-5}\equiv0$ 的大素数实例

另取
$$
 p=233759.
$$
它是素数。由 [式 (22)](value.md) 的单位逆四次幂和直接计算，$E_{p-5}\equiv0\bmod p$，所以 $\ell\bmod p$ 是零多项式。该素数的 $p$ 进额外根还可给出任意截断的精确赋值。

**低次系数界。** 对 $p\ge11$，有
$$
 \deg_y(\ell\bmod p^{d+1})\le d\qquad (0\le d\le p-6).
 \tag{30}
$$
证明沿用 [秩五余差中的次数方法](../pi_residue/orders.md)，只取 $x=0$。一变量 $\phi^{\pm1}$ 模 $p^t$ 的次数至多 $t-1$，$1\le t\le p-1$。这是因为对数中编号 $r\ge1$ 的逆幂项次数至多 $r+1$，一变量界给出赋值至少 $r+1-v_p(r)-\lfloor\log_p(r+1)\rfloor$，即至少 $\min(r+1,p-1)$。取指数时，低于 $p$ 个因子的阶乘分母是单位，$k\ge p$ 个因子的下界 $k-v_p(k!)\ge p-1$ 也足够。

在 [式 (2)](exact.md) 中，$p^7 g/\phi$ 的短和部分模 $p^{8+d}$ 次数至多 $7+d$，另一项 $-\chi_4(p)p^3w/\phi$ 只用到 $\phi^{-1}\bmod p^{5+d}$，故次数至多 $3+4+d=7+d$。由于这些次数界对各个 $d$ 同时成立，取逐位乘积可见乘回 $\phi$ 后 $g\bmod p^{d+1}$ 次数仍至多 $7+d$。用 $\mathcal D y^j$ 的单位首项 $(z-1)y^{j+7}$ 对 (4) 降幂，得 $\phi\ell\bmod p^{d+1}$ 次数至多 $d$。再乘回 $\phi^{-1}$ 即得 (30)。

**有限计算。** [large.py](large.py) 对此素数独立核验素性、(22) 中的零值，并只对 $m=1,\ldots,5$ 计算 $W_{pm},W_m$。令
$$
 d_n=8192^n(n!)^7,\qquad a_n=d_n W_n,\qquad c_n=d_n b_n.
$$
则 $a_0=0,\ c_0=d_0=1$，更新式为
$$
 \begin{aligned}
 u_n&=8192(n+1)^7,\\
 a_{n+1}&=u_n(a_n+c_n w_0(n)),\\
 c_{n+1}&=c_n(2n+1)^7,\qquad d_{n+1}=u_n d_n .
 \end{aligned}
$$
全部在模 $p^{47}$ 下计算。因 $m\le5$，$v_p(c_{pm})=v_p(d_{pm})=7m$。所以 $a_{pm}d_m-\chi_4(p)d_{pm}p^3 a_m$ 除以 $p^{7m+7}$ 后仍有至少五位。再除以单位 $d_m m^7 c_{pm}/p^{7m}$，即得 $\ell(m)\bmod p^5$。

由 [输出](large.json)，$\ell(1),\ell(2)\bmod p^2$ 分别为 $32365102345,5191086113$。由 (30)，
$$
 \ell(y)/p\equiv20944+117511y\bmod p.
$$
因斜率是单位，$\ell(y)/p$ 有唯一的 $p$ 进根 $\eta$。再由 (30) 取 $d=4$，$\ell(y)/p\bmod p^4$ 至多四次，故 $m=1,\ldots,5$ 的五个值足以插值。提升得
$$
 \eta\equiv218364+18615p+44536p^2+95708p^3\bmod p^4 .
$$
同第 1 节的差商论证，对所有正整数 $m$，
$$
 \boxed{\displaystyle
 v_p(\Delta_p(m))=8+7v_p(m)+7v_p\binom{2m}{m}+v_p(m-\eta).}
 \tag{31}
$$
例如 $m=218364$ 时 $v_p\binom{2m}{m}=1$，$v_p(m-\eta)=1$，故 $W_{51044550276}+p^3 W_{218364}$ 的赋值恰为十六。这个例子只用至 $5p=1168795$ 的截断。
