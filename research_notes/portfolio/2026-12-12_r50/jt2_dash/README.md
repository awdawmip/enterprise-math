# 两个 Gauss 权的双变量精确余差

令 $p\ge5$ 为素数，固定整数 $0\le i<p$。在整个参数分支上写
$$
 a=-i+pA,\qquad b=1-a,\qquad
 C_n(a)=\frac{(a)_n(b)_n}{(n!)^2},\qquad
 S_{n,\sigma}(a)=\sum_{j=0}^{n-1} C_j(a)v_\sigma(j).
$$
$(u)_n$ 为上升阶乘。这里 $A\in\mathbf Z_p$，即 $a$ 的 Dwork 后继参数。取
$$
 v_+(j)=1,\qquad v_-(j)=\frac1{2j+1},\qquad
 \lambda_+=(-1)^i,\qquad
 \lambda_-=\frac{1-2A}{1-2a}.
$$
当 $i=h=(p-1)/2$ 时，$\lambda_-$ 在整个分支上恒取 $1/p$，包括 $A=1/2$。其他分支的 $1-2a$ 为单位。

## 定理

存在唯一的 $L_\sigma\in\mathbf Z_p\langle A,X\rangle$，使任意正整数 $M$、$N=pM$ 满足
$$
\boxed{\displaystyle
 S_{N,\sigma}(a)-\lambda_\sigma S_{M,\sigma}(A)
 = N^2 C_N(a)\,L_\sigma(A,M).}
\tag{1}
$$
这里 $\mathbf Z_p\langle A,X\rangle$ 是整系数限制幂级数环，系数随总次数趋于零。每个 $L_\sigma$ 模 $p$ 为常数。更具体地，
$$
\begin{aligned}
 L_+(A,0)&=-\frac{H'(a/2-1)+H'(b/2-1)}2,\\
 L_-(A,0)&=\frac{2H'(-a)}{1-2a}.
\end{aligned}
\tag{2}
$$
$H$ 是[单位调和原函数](../jt2_gamma/limit.md)中的 $H(0)=0,\ H(x)-H(x-1)=\mathbf1_{p\nmid x}/x$，非单位处右边按零解读。$a=1/2$ 时第二式延拓为 $H''(-1/2)=7H''(0)$。

因此对 $d=v_p(N)$，
$$
 \boxed{\displaystyle
 \frac{S_{N,\sigma}(a)-\lambda_\sigma S_{M,\sigma}(A)}
      {N^2 C_N(a)}
 \equiv L_\sigma(A,0)\pmod{p^d\mathbf Z_p\langle A\rangle}.}
\tag{3}
$$
分式先作为有理函数，再取可去延拓。结论对所有 $A$ 的每一个 Taylor 系数成立，即使 $C_N(a)$ 有任意大的赋值，或在该点恰为零。取 $A=A_0+p^s T$（$s\ge0$）后，第 $j$ 次系数的误差属于 $p^{d+sj}\mathbf Z_p$。这是因为 $L_\sigma(A,M)-L_\sigma(A,0)$ 有因子 $pM$，整平移不降系数赋值。式 (1) 保留了原来的 $N$、$C_N(a)$ 及上一层校正，故可同时读取全部整倍截断。

## 证明与进一步读数

1. [单位积和半点](block.md)用单位逆幂的平均值控制总次数 $t$ 的阶乘损失，并在 $X=-1/2$ 处精确消去第二个权的极点。
2. [差分整除](division.md)证明式 (1)。这里基数为一，差分最高项的乘数是 $j+1$。逐层计入其分母，再用全部整数终止和消去一维余项。证明不需要把 $C_N(a)$ 当成单位。
3. [原点值与特殊值](values.md)用稠密有理参数和[双权插值法](../jt2_gamma/interpolation.md)求出 (2)。当 $a=1/2+pT$ 时，(3) 两边均为 $T$ 的偶函数。右侧 $T^{2r}$ 系数依次为
   $$
   \begin{aligned}
    &-p^{2r}(2r+1)2^{2r+3}Z_{p,\chi_4}(2r+2),\\
    &-p^{2r}(2r+2)(2^{2r+3}-1)Z_{p,1}(2r+3)
   \end{aligned}
   \qquad(r\ge0).
   \tag{4}
   $$
   这里 $Z$ 的插值分支在该页用 Bernoulli 值明确指定。特别第二个权的常数项为 $-14 Z_{p,1}(3)$，每一阶都由实际截断的归一化商给出逐层逼近。

本稿与同组 [Gauss 两权研究](../gauss_dual/README.md) 沿用相同对象。该稿对整数截断作分层估计，本篇独立建立整枝上可除去全部端项的解析式。原点值计算继承 [JT2 调和公式](../jt2_gamma/README.md) 的插值与反射，并给出其参数推广。对象归于 `EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE` 的辅助读数。EM-DVR-3EFD0A 的 PORTABLE 作者研究，待独立审查，无正式领取、准入、状态变更或原生实验。

## 复算

在本目录运行 Python 3.10 以上标准库。

```sh
python3 -B -I verify.py | cmp verification.json -
```

[程序](verify.py)和[输出](verification.json)含两类检验，均直接从两层原始截断求商。表中 $N=mp^d$，$p\nmid m$。每类摘要按程序列出的顺序，将该类所有行作 `json.dumps(cases,separators=(',',':'))` 的 UTF-8 字节串后取 SHA-256。

* `boundary` 包含 58 个分支和截断组合。在 $A=0$，$C_N(-i+pA)$ 总有一个单零点。程序用有理数从零次算到四次，先验算两权分子的常数均为零，再同时去掉一次因子 $A$。输出为商的 $0,1,2,3$ 次系数模 $p^d$。右侧按[式 (6)](block.md)的单位逆幂平均值另算。对固定 $c$，长度 $p^s$ 的平均值误差属于 $p^{s-1}\mathbf Z_p$，可在[式 (22) 的升层证明](values.md)中把 $j$ 换为 $j+c$。取 $s=d+2$，多留一位供中央分支的 $1+2i=p$ 使用。
* `center` 包含 11 个中央分支算例。令 $a=1/2+pT$，输出依次为商的 $0,2,4,6$ 次系数模 $p^d$。右侧用两个特征的直接平均值取 $s=d+1$。例如 $p=5,N=5^6$，第二个权的四个数为 $(3967,380,625,3125)$。$p=5,N=5\cdot313$ 时 $v_5(C_N(1/2))=8$，仍在完整除去该因子后作比较。

为说明 `center` 中的精度，设 $e=\lfloor\log_p(2N)\rfloor$，把两层的变量都缩放为 $T=p^e t$。将常数端项的赋值和单位分开保存，另乘常数为 1 的多项式
$\prod_{j<n}(1-4s^2 p^{2e}t^2/(2j+1)^2)$，两层分别用 $s=p,1$。其中每一因子都整。给原和另乘 $p^e$ 以清除权的分母，再乘 $p$ 处理上一层负号权的 $1/p$。最后在 $t^{2r}$ 处除去的 $p$ 次幂指数为
$1+e+2d+2er+v_p(C_N(1/2))$。由阶乘计数，中央二项式的赋值至多 $e$，故最后一项至多 $2e$。程序按 $r=3$ 的上界再留 $d$ 位。所有整除均显式检查余数，有限样本只用于检错。
