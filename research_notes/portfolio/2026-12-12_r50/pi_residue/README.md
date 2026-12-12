# 两条秩五超同余的精确余差、调和常数及七进零点

令 $W_M=\sum_{n=0}^{M-1} b_n w(n)$。

| 族 | $b_n$ | $w(n)$ | $\kappa$ |
|---|---|---|---:|
| A | $\binom{2n}n^4\binom{4n}{2n}/2^{16n}$ | $120n^2+34n+3$ | 256 |
| B | $(-1)^n\binom{2n}n^5/2^{12n}$ | $20n^2+8n+1$ | 16 |

设素数 $p\ge5$，$a,N$ 为任意正整数。取 $H$ 为 [单位倒数和的连续延拓](../jt2_gamma/limit.md)，置 $\mathcal H_p=H''(0)$。由 [中央参数式 (9)](../gauss_dual/central.md)，取 $r=\lceil(d+1)/2\rceil$ 便有
$$
 \mathcal H_p\equiv\frac{2}{p^{2r}}
           \sum_{\substack{1\le j<p^r\\p\nmid j}}\frac1j\pmod{p^d}.
$$

**主结果。** 对两种族各有一个 $L\in\mathbf Z_p\langle X,Y\rangle$，模 $p$ 为常数，满足
$$
 \boxed{\displaystyle
 \frac{W_{p^a N}-p^2 W_{p^{a-1}N}}{(p^a N)^5 b_{p^a N}}
   = L(0,p^{a-1}N)
   \equiv -14\kappa \mathcal H_p\pmod{p^{a+v_p(N)}} .}
$$
分母即使含任意高次的 $p$ 也可完整除去。$p=5$ 包含在内。特别地，
$$
 W_{p^a N}\equiv p^2 W_{p^{a-1}N}
     -14\kappa\,\mathcal H_p (p^a N)^5 b_{p^a N}
       \pmod{p^{6a+6v_p(N)+v_p(b_{p^a N})}} .
$$

在另一条坐标轴上有精确等式。对所有正整数 $m$，令 $c_k=\binom{2k}k^2/16^k,\ B_m^*=\sum_{k<m}c_k/(2k+1)$，则
$$
 L(m,0)=-2\kappa\,\frac{B_{pm}^*-p^{-1}B_m^*}{(pm)^2 c_{pm}} .
$$
因此 $L_{\rm A}(X,0)=16 L_{\rm B}(X,0)$。在原点，$L(0,0)=-14\kappa\mathcal H_p$。

**额外七因子。** $p=7$ 时，每族各有唯一 $\omega\in\mathbf Z_7$ 使 $L(0,\omega)=0$。A 族 $\omega\equiv173\bmod 2401$，B 族 $\omega\equiv968\bmod 2401$。主结果中归一化左侧的七进赋值精确为
$$
 1+v_7(7^{a-1}N-\omega).
$$
特别地，$a\ge2$ 时恒为一，$a=1$ 时可由整倍数 $N$ 取得任意大的赋值。

## 阅读顺序

1. [两变量差分](transfer.md) 证明精确端点式 (9)，包含非零参数 $X$ 的一般情形。$p\ge7$ 时公共核与差分像相等，用到了同轮 [整块转移商上的初等因子](../pi_power/quotient.md) 与 [秩三两变量证明](../jt2_exact/README.md) 的参数除法。
2. [水平差分](horizontal.md) 将 WZ 对沿第二个方向走一步与走 $p$ 步，计算 $L(X,0)$。调和常数由 [中央参数的二重极点定理](../gauss_dual/central.md) 确定。
3. $p=5$ 时 $z-1$ 非单位。先读水平差分前两节，再读 [四维商](singular.md) 与 [参数提升](lifting.md)。前者将基数吸收到权中，四个初等因子赋值为 $0,1,3,4$。后者处理参数分母，区分在零点的逐阶消失与 Gauss 赋值下的消失，最后用水平差分恢复整系数。只对本稿的余差证明该整除，没有断言 $p=5$ 的整个公共核已被刻画。
4. [赋值与唯一零点](orders.md) 用前几阶系数的整除性给出短层插值和精确七进赋值。

## 来源与复算

两种族分别对应 [Zudilin，定理二与式 (25)](https://arxiv.org/pdf/0805.2788)，WZ 对的来源和归一化见 [前篇秩五证明第 1 节](../pi_power/rank5.md)。此前 [秩五全层定理](../pi_power/README.md) 已有 $p^{5a}$ 整除，以及 $p\ge7$ 的一变量余差函数。这里处理两变量、$p=5$、余差常数与额外赋值。没有据此得到秩七全称命题，也没有将差分商认定为某个晶体实现。

在本目录用 Python 3.10 以上标准库运行

```sh
python3 -BI residues.py | cmp checked.json -
```

[程序](residues.py) 依赖 [前篇整数行列式与原权](../pi_power/verify.py)。[输出](checked.json) 的 `singular` 给出 $p=5$ 的四维商矩阵及各阶最小赋值子式，`zero7` 给出两组初值和根的数位，这两段承担有限代数证明。`layers` 用原始有理数截断平行计算两个坐标轴，`mixed` 检查 $L(X,Y)$ 在非负整数网格的非零阶混合差分被 $p\,i!j!$ 整除，后两段只作检错。

归属为 `EM-PI-POWER-SPECTRAL-SELECTOR` 的 R50 知情 Driver 作者研究，EM-DVR-3EFD0A，PORTABLE，尚待独立核验。无正式领取、状态操作、准入或原生实验，不主张文献优先权。
