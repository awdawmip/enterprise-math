# 秩七余差的有限和、精确距离与跨秩核验

使用模四奇特征 $\chi=\chi_4$。给定奇素数 $p$，对正奇数 $Q\in p\mathbf Z$ 记
$$
 S(Q)=\sum_{\substack{1\le j<Q\\p\nmid j}}\frac{\chi(j)}{j^4},\qquad
 Z=\lim_{s\to\infty}S(p^s),\qquad u_Q=\chi(Q)Q.
$$

## 1. 可用有限有理数表述的结论

对 $3\le p\le1601$ 的每个素数，令 $\delta=\mathbf1_{p=37}$。对**任意**两个符合上述要求的长度，
$$
 \boxed{v_p\big(S(Q)-S(R)\big)=\delta+v_p(u_Q-u_R).}
$$
等长时取 $v_p(0)=+\infty$。这也给出 $v_p(Z-S(Q))=\delta+v_p(Q)$。例如 $Q,R$ 模四不同时，用 $Q+R$ 的赋值。若让 $Q$ 遍历 $2p^{b+1}$ 以下的正奇数 $p$ 倍数，对每个 $b\ge0$，
$$
 \frac{S(p)-S(Q)}{p^{1+\delta}}\bmod p^b
 \quad\text{恰为全部剩余类，每个一次。}
$$
[证明](tails.md)只需逐素数计算一个两位数值，无需对长度截断猜测。一般奇素数也有判据和至多 $\max(1,p-6)$ 重的无条件界。对全部奇素数及每个 $d$，计算 $Z$ 的 $d$ 位只需长度 $p$ 的单位剩余类和整系数递推。

精确余差的奇幂展开自首项起为
$$
 Z-S(Q)=\frac{15}{128}\zeta_p(5)u_Q+
           \frac{315}{2048}\zeta_p(7)u_Q^3+O(u_Q^5).
$$
各项整性的含义及 $\zeta_p$ 的单位平均分支在[第 2 节](tails.md)明确给出。三个秩数都可用同组有限和计算。秩七归一化余差的极限为 $-49152 Z$，秩五和秩九由二次、四次逆幂和的余差斜率决定。相应超几何恒等式分别使用[秩五](../pi_residue/README.md)、[秩七](../pi_seven_residue/README.md)、[三进补篇](../pi_three_full/README.md)与[秩九特殊值](../pi_nine_axis/README.md)。

## 2. 核对秩七所印系数

令
$$
 W_M=\sum_{0\le n<M}2^{-20n}\binom{2n}{n}^7(168n^3+76n^2+14n+1),
 \qquad R_p=\frac{W_p-\chi(p)p^3}{p^7}.
$$
$E_n$ 采用 $1/\cosh t=\sum E_n t^n/n!$。对 $p\ge7$，取 $N=1$ 后，[同轮作者公式](../pi_seven_residue/value.md)与 [Guillera，arXiv:2312.16827v14，Example 6.2](https://arxiv.org/pdf/2312.16827v14) 所印公式给 $R_p$ 的值依次为
$$
                    -3 E_{p-5},\qquad 3 E_{p-5}/32\pmod p .
$$
这是因为 $T(1)=2^{-13}$，该版使用的特殊值模 $p$ 为 $E_{p-5}/2$。这里列的是**未再除以 $b_p$** 的量。由[式 (11)](tails.md) 也能直接得到 $2Z\equiv E_{p-5}\bmod p$，因为 $p-5>0$，
$$
 E_{p-5}=\mathcal E((2t+1)^{p-5})
     \equiv\sum_{j=0}^{p-1}(-1)^j (2j+1)^{p-5}
     \equiv2S(p)\pmod p.
$$
第一步将 $2e^x/(1+e^{2x})$ 展开，最后一步把 $2j+1$ 与 $2p-2j-1$ 配对。

| $p$ | $E_{p-5}\bmod p$ | 直接算 $R_p$ | 按所印式 |
|---:|---:|---:|---:|
| 7 | 6 | 3 | 1 |
| 11 | 5 | 7 | 7 |
| 13 | 7 | 5 | 10 |
| 17 | 3 | 8 | 4 |
| 31 | 9 | 4 | 27 |
| 1601 | 391 | 428 | 587 |

对 $7\le p\le1601$ 的全部 249 个素数，直接计算全与 $-3E_{p-5}$ 一致，另一列只在 $p=11$ 一致。另取 $p=233759$，$E_{p-5}\equiv0\bmod p$，两式在这一位均给零。再直接累加原和得
$$
           (W_p+p^3)/p^8\equiv195168\pmod p .
$$
本比较只涉及所链接的预印本版本，作者允许例外。没有核定期刊版，也未证明不一致的素数有无穷多个。

## 3. 重算

在本目录用 Python 3.10 以上标准库运行，保持断言开启。

```sh
python3 -BI original.py | cmp cases.json -
python3 -BI moments.py | cmp moments.json -
python3 -B endpoints.py | cmp endpoints.json -
```

[原和程序](original.py)不调用同组的解析算法。用整数递推 $\binom{2n}n$ 并跟踪 $2^{20n}W_n$，按 $M$ 及中央二项式的准确赋值增补精度，消去分母后再比较。对 251 个奇素数的 4,318 个 $(p,M)$ 比对原始 $W_{pM}-\chi(p)p^3 W_M$，$p=3$ 用三进双变量稿的 $U(0,M)$ 模九，$p\ge5$ 用[单位平均及五进修正](../pi_seven_residue/README.md)。单独的大素数用可逆的下标 $1,\ldots,p-1$ 递推。见[全区间及附加大素数](cases.json)。

[交错和程序](moments.py)按 (11) 在所有这些奇素数上计算 $D_4\bmod p^3$，并验证有限截断与前三次余差项相容。七个素数上另用 $p$ 与 $p^2$ 分块对照四十位原点值、核对差商和七倍精度式，并从有限和直接检验七组完整置换的各级剩余类。见[数据](moments.json)。

[跨秩程序](endpoints.py)从两个中央二项式的整数递推重新计算三个和式。对 $3\le p\le1601$ 且 $p^a\le8005$ 的 289 对 $(p,a)$，取 $M=p^{a-1}$。逐项核对 (13) 至 $p^a$，$p\ge5$ 时同时核对两条 (12)。见[附加核验](endpoints.json)。普通列表散列采用最小非负代表、无空格的 JSON 数组、UTF-8、SHA-256。`cases.json` 的分素数散列对升序 $M$ 的三元组列表 $[M,\text{模数},\text{归一化值}]$ 作同一处理。

EM-PI-POWER-SPECTRAL-SELECTOR，R50，EM-DVR-3EFD0A。作者推导与同组交叉复算。未作独立审查、准入或时隙记账。精确距离的解析证明与有限区间的首位判别分别给出。
