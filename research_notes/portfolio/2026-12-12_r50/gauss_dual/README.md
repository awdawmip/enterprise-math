# Gauss 互补参数和的三倍精度及中央参数加强

设素数 $p\ge5$，$N$ 为正的 $p$ 倍数，$M=N/p,\ d=v_p(N)$。令
$$
 C_n(a)=\frac{(a)_n(1-a)_n}{(n!)^2},\qquad
 S_N^+(a)=\sum_{n<N} C_n(a),\qquad
 S_N^-(a)=(1-2a)\sum_{n<N}\frac{C_n(a)}{2n+1}.
$$
从 [W216 的对偶和](../jt2_gamma/README.md) 出发，这里将两种权推广到任意 $a\in\mathbf Z_p$ 和一般整倍截断，另处理两个极点重合时的新权。求和下标均从零开始。

**任意参数。** 取 $i\in\{0,\ldots,p-1\}$ 使 $a+i\in p\mathbf Z_p$，置 $a'=(a+i)/p$。设 $H$ 为 [单位调和和的连续延拓](../jt2_gamma/limit.md)，即在非负整数 $n$ 上 $H(n)=\sum_{1\le j\le n,\ p\nmid j}j^{-1}$。有
$$
 \begin{aligned}
 S_N^+(a)-(-1)^i S_M^+(a')
 &\equiv-\frac{N^2 C_N(a)}2
        \big[H'(a/2-1)+H'((1-a)/2-1)\big]\pmod{p^{3d}},\\
 S_N^-(a)- S_M^-(a')
 &\equiv2 N^2 C_N(a)H'(-a)\pmod{p^{3d}}.
 \end{aligned}
$$
[证明](general.md) 将插值权与末项一起分层计数。它还利用单位对数的反射，在整条剩余支上精确消去极点，允许 $j+a$ 的赋值任意深。$H'(n)$ 等于单位逆平方和的负数，保持同余。

**中央参数。** 当 $a=1/2$，$S_N^-$ 恒零。取
$$
 C_n=C_n(1/2)=\binom{2n}n^2/16^n,\qquad
 B_N=\sum_{n<N}\frac{C_n}{2n+1},\qquad \mathcal H_p=H''(0).
$$
这时有加强
$$
 \boxed{\displaystyle
 B_N-p^{-1}B_M\equiv 7\mathcal H_p N^2 C_N\pmod{p^{3d}}.}
$$
[证明](central.md) 在中心利用奇偶性将消去阶数提高到二，并处理 $p=5$ 的系数损失和一个有限域二阶和。这个结果还可用于计算两种秩五加权和的余差常数。令 $r=\lceil(d+1)/2\rceil$，则 $\mathcal H_p\equiv 2H(p^r)/p^{2r}\bmod p^d$。

## 依据与复算

依赖 [有理插值](../jt2_gamma/interpolation.md)、[离散原函数与单位支](../jt2_gamma/limit.md) 和 [有限精度界](../jt2_gamma/finite.md)。上述结论是各个参数点的同余。文中在求和变量上使用限制幂级数估计，没有据此将参数 $a$ 的任意 Taylor 系数一律判为满足相同精度。

在本目录用 Python 3.10 以上标准库运行

```sh
python3 -BI verify.py | cmp checked.json -
```

[程序](verify.py) 直接按上升阶乘项比更新单位与赋值，逐项处理 $2n+1$ 的分母，不使用插值等式。[输出](checked.json) 共 1914 组参数检查，其中 `central_over_p2d` 按 $m=N/p^d$ 给出 $(B_N-p^{-1}B_M)/p^{2d}\bmod p^d$。包括 $p=5$ 至 $d=5$、提前终止参数、逼近一重与二重极点的参数和 $m>p$ 的截断。有限检查用于检错。

归属为 `EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE` 与 `EM-PI-POWER-SPECTRAL-SELECTOR` 之间的 R50 知情 Driver 作者研究，EM-DVR-3EFD0A，PORTABLE，尚待独立核验。没有正式领取、状态操作、准入或原生实验，不主张文献优先权。
