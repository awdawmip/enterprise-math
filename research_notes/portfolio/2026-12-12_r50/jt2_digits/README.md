# 用 $4d$ 个取值计算 JT2 余差极限的前 $d$ 位

接续[素数幂同余](../jt2/powers.md)与[极限](../jt2/limit.md)，母题 `EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE`。这是 `EM-DVR-3EFD0A` 的知情作者证明和内部复算，待独立核验。本文只处理经典整数、有限剩余环和 $p$ 进级数。未替代固定输入的原生执行或准入。

素数 $p>3$，$\varepsilon=(\frac p3)$，令
$$
 b_n=216^{-n}\binom{2n}{n}^2\binom{3n}{n},\quad
 W_N=\sum_{n<N}(6n+1)b_n,\quad
 c_a=\frac{W_{p^a}-\varepsilon p W_{p^{a-1}}}{18p^{3a} b_{p^a}}.
$$
沿用前稿的 $c_\infty\equiv c_a\bmod p^a$。

**算法定理。** 给定 $p,d\ge1$（$p$ 取上述素数），可用 $4d$ 行和 $4dp$ 个块内位置，计算 $c_\infty\bmod p^d$。矩阵构造和迭代共需 $O(pd^2+d^3)$ 次剩余环运算，另有 $O(pd)$ 次单位求逆，主模数至多 $p^{4d}$。空间为 $O(d^2)$ 个剩余数。处理大下标的附加整数计算见第 3 节。这一界按 $p$ 的数值收费。

**另有一个待证公式。** [调和和比较](harmonic.md)把 Cohen–Guillera 原来的一位猜想延伸到任意精度。下述算法没有使用其值或假定其正确。两种计算在九个素数的 265 个精度上都吻合，最高对 $5,7$ 达到 48 位。

## 1. 只在一条直线上传递

取[前稿](../jt2/powers.md)式 (23)–(30) 的 $X=0$。记
$$
 v(y)=V(0,y),\quad u(y)=\Phi(0,y),\quad
 B_i(y)=\prod_{t=0}^{i-1}
 \frac{(2z+1)(3z+1)(3z+2)}{36(z+1)^3},\quad z=py+t,
$$
其中 $z$ 在乘积中随 $t$ 变化，$0\le i<p$。有 $u(0)=1$ 和 $u(y+1)=v(y)u(y)$。对非负整数 $y$ 有 $u(y)=b_{py}/b_y$，但计算时不直接除以可能含 $p$ 的 $b_y$。在每个 $y$ 的整块中去掉三个分子各自唯一的 $p$ 倍数，及分母在 $t=p-1$ 的 $(z+1)^3$，常数改用 $36^{1-p}$，即为 $v(y)$。这是因为去掉的因子连同一次 $36^{-1}$ 恰好组成 $b_{y+1}/b_y$，与 $p\bmod3$ 无关。

令
$$
 (Lf)(y)=u(y)\sum_{i=0}^{p-1} B_i(y) f(py+i),\qquad w(y)=1+6y,
$$
$$
 f_1=(Lw-\varepsilon p w)/p^3,\qquad f_{j+1}=L f_j/p^3.
$$
这是[前稿](../jt2/limit.md)中 $F_j(0,y)$ 的递推，因 $G(0)=1$。所以所有 $f_j\in\mathbf Z_p\langle y\rangle$，除以 $p^3$ 的条件已经由前稿在整个核内证明。具体地，
$$
 f_a(0)=\frac{W_{p^a}-\varepsilon p W_{p^{a-1}}}{p^{3a}},\qquad
 18 b_{p^a}=\prod_{s=0}^{a-1}u(p^s)\in1+p\mathbf Z_p .
$$
第二式使用 $18b_1=1$。本篇的 $L$ 已计入符号，准确地说是 $\varepsilon\mathcal L$ 在 $X=0$ 上诱导的算子。

## 2. 差分阶数控制精度

写 $\Delta f(y)=f(y+1)-f(y)$。对一切非负整数 $y,k$ 有
$$
 \Delta^k u(y)\in p^k\mathbf Z_p,\qquad
 \Delta^k f_a(y)\in p^{\max(0,k-3)}\mathbf Z_p .
 \tag{1}
$$
关键在于 $v$ 的非恒定项能多取一个 $p$。确切地说，存在 $J(T)\in\mathbf Z_p[[T]]$ 使
$$
 v(y)=1+pJ(py).
$$
用前稿的 $U_c$ 把 $py$ 替换成形式变量 $T$。对每个 $c\in\{1,1/2,1/3,2/3\}$，保留的 $p-1$ 个常数在模 $p$ 下都恰好遍历全体非零元。因此四种多项式都约化为 $T^{p-1}-1$。分子与分母各自有三个，分母常数为单位，外因子 $2^{1-p}\equiv1\bmod p$。在形式幂级数环取商后约化为一，得证。

对 $J(py)$ 作 $k$ 次差分时，次数低于 $k$ 的项消失，其余项自带 $p^k$，所以 $\Delta^k(v-1)\in p^{k+1}\mathbf Z_p$。用
$$
 \Delta^{k+1}u=\Delta^k((v-1)u),\qquad
 \Delta^k(gh)(y)=\sum_{i=0}^k\binom ki\,\Delta^ig(y)\,\Delta^{k-i}h(y+i)
$$
即得 $u$ 的断言。这个论证对每个差分阶用一次归纳，包含 $k\ge p$ 的情形。

若 $f\in\mathbf Z_p\langle y\rangle$，每个 $B_i(y)f(py+i)$ 都可写成 $H_i(py)$，$H_i\in\mathbf Z_p[[T]]$。这是因为 $i<p$，乘积的分母常数项为单位，$f$ 的整数平移也有整系数。再用一次乘积差分式，$\Delta^k Lf\in p^k\mathbf Z_p$。扣去 $\varepsilon p w$ 时结论不变，因其二阶及以上差分为零。除以 $p^3$ 并使用第 1 节的整性，就得到 (1)。

## 3. 有限计算及其成本

置 $M=4d$。已知 $f(0),\ldots,f(M-1)$ 后，可以加减取出 $\Delta^k f(0)$，$0\le k<M$。对每个非负整数 $n$，精确 Newton 展开为
$$
 f(n)=\sum_{k=0}^n\binom nk\Delta^kf(0).
$$
因此对每个 $j\ge1$，保留 $k<M$ 的项在模 $p^{M-3}$ 下始终足够。对初始 $w$，两项已经精确。

预先构造矩阵
$$
 A_{y,k}=u(y)\sum_{i=0}^{p-1}B_i(y)\binom{py+i}k\pmod{p^M},
 \qquad 0\le y,k<M .
$$
按 $py+i=0,\dots,pM-1$ 扫描，同时按 Pascal 递推更新前 $M$ 个二项式系数。每个位置只需 $O(M)$ 次环运算和至多常数次单位求逆。要进入下一行，只乘上本行同一遍计算出的 $v(y)$。

以 $w$ 开始，第 $j$ 步把当前差分列乘 $A$，第一步另减 $\varepsilon p w$。此时已知模数为 $p^{M-3(j-1)}$，对 $j\ge2$ 不超过 $p^{M-3}$，正好满足上面的截断条件。取最小非负剩余后各行都能被 $p^3$ 整除。作确切整数除法，就得到 $f_j$ 的前 $M$ 个值模 $p^{M-3j}$。共做 $d$ 步，末步还剩 $d$ 位。每步计算差分及矩阵乘列分别需要 $O(M^2)$ 次运算。

最后用 $u$ 的前 $d$ 个差分和 (1)，在 $n=p^s$ 求 $u(n)\bmod p^d$，$0\le s<d$。[$\mathtt{evaluate}$](digits.py) 先把 $n(n-1)\cdots(n-k+1)$ 对 $p^d(d-1)!$ 取余再除 $k!$。余数能整除，截去的商的贡献仍是 $p^d$ 的倍数。这样用 $O(d^2)$ 次 $O(d\log(pd))$ 位整数运算，避开非单位求逆。乘积为单位，最后再除一次即得 $c_\infty\bmod p^d$。算法只要求 $p$ 是素数，附带的输入试除检验不计入矩阵成本。

## 4. 复算

在本目录下用 Python 3.10 或更新版本的标准库。

```sh
python3 -BI digits.py 7 48
python3 -BI check.py | cmp - results.json
python3 -BI harmonic.py | cmp - harmonic.json
```

* [主程序](digits.py) 的输出是 $c_\infty$、$f_d(0)$ 和 $18b_{p^d}$ 在模 $p^d$ 下的最小非负剩余。主程序不读任何已知高位或调和值。
* [验证程序](check.py) 与[前篇逐项求和](../jt2/powers.json)的 40 层核对。另用整数二项式对 15 层直接复算完整的两项归一化，核对 600 个矩阵位置、57 次大下标求值。矩阵对照中先给两端乘回 $b_y$，多算 $v_p(b_y)$ 位再比较。
* [结果](results.json)中每个高精度例都再用 $4d+3$ 行和相应的额外三位精度计算，逐层比对。$p=7,d=48$ 时只扫描 $1,344$ 个块内位置，直接求和有 $7^{48}$ 项。所得 $c_\infty$ 的最小非负剩余为 $18579321634926374742804986230986688234541$。这是两种宽度同一算法的回归检查。
* [调和和试验](harmonic.py)从另一条算式出发。[比较表](harmonic.json)只支持[猜想](harmonic.md)，无论精度多高均不构成证明。
