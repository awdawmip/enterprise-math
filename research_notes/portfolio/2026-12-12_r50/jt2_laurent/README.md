# W216 归一化余差的 Laurent 表示与二位归约

同轮知情作者推导，待独立审查。母题 `EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE`。本篇从[一次截断的移参数等式](../jt2_harmonic/transform.md)出发，延伸到一个不依赖截断长度的有理函数级数，再与[两变量精确余差](../jt2_exact/README.md)在一个 $p$ 进圆环内比较。这给出精确恒等式和单独复核第二位的一种路径。本篇没有假定[首位结果](../jt2_harmonic/README.md)，也没有用更高位的调和猜测来确定级数常数。

## 1. 记号与精确恒等式

令 $p>3$ 为素数，$\varepsilon=(\frac p3)$，
$$
b_n=\frac{\binom{2n}n^2\binom{3n}n}{216^n},\qquad
W_N=\sum_{n=0}^{N-1}(6n+1)b_n,\qquad
c_a=\frac{W_{p^a}-\varepsilon pW_{p^{a-1}}}{18p^{3a}b_{p^a}} .
$$
沿用[整块插值](../jt2/powers.md)的 $\Phi$ 和[精确余差](../jt2_exact/README.md)的 $L$，置
$$
 \phi(y)=\Phi(0,y),\qquad \ell(y)=L(0,y).
$$
故 $c_a=\ell(p^{a-1}),\ c_\infty=\ell(0)$，$\ell\bmod p$ 为常数。本文只使用 $X=0$ 的截面。

以同一串有理函数定义
$$
 T(Y)=2Y\sum_{j=0}^\infty
 \frac{(3j+3Y+2)4^j(1/3)_j(2/3)_j(1/2+Y)_j}
 {(1+Y)_j(1+Y)_{2j+1}} .
\tag{1}
$$
其中 $(v)_j$ 是上升阶乘。这个级数在 $p^{-1}<|Y|_p<1$ 和 $|Y|_p>1$ 上分别收敛，记内外两处的 Laurent 展开为 $T_{\rm in},T_{\rm out}$。它们可直接逐项按指定圆环展开。

**定理一。** 对 $p^{-1}<|Y|_p<p^{-3/4}$，
$$
\boxed{\displaystyle
 \frac{\varepsilon p}{\phi(Y/p)}T_{\rm out}(Y/p)-T_{\rm in}(Y)
 =9Y^3\ell(Y/p).}
\tag{2}
$$
特别地，左侧负次项及 0、1、2 次项全部为零，三次项为 $9c_\infty$。这里按 Laurent 级数比较系数，或在 $\mathbf C_p$ 上理解圆环。[收敛、移位与唯一性](annulus.md)给出证明。两侧采用各自的收敛展开，未将 $p$ 进圆环内的和与复数级数在同一点的取值等同。

## 2. 二位公式

令 $h=\lfloor p/2\rfloor,\ r=\lfloor p/3\rfloor,\ R=p-1-r$，
$$
 q=(216^{p-1}-1)/p,\qquad
 S_n=\sum_{j=1}^n j^{-2},\qquad T_3=[Y^3] T_{\rm in}(Y).
$$
**定理二。** 模 $p^2$ 的整个 $T_{\rm in}$ 只需 (1) 中 $0\le j\le R$ 的项。并有
$$
\boxed{\displaystyle
9c_\infty\equiv\varepsilon\left(3q^2-\frac{10}{3}p q^3-10 S_{p-1}\right)-T_3
 \pmod{p^2}.}
\tag{3}
$$
[二位精度证明](digits.md)直接用限制幂级数的低次系数和 Laurent 余式，避免除以 $p$ 后把外层高次余量当零。[Legendre 递推](legendre.md)另给出一个两维仿射递推，只用 $R$ 步、每步常数次模 $p^2$ 运算及整数单位求逆。两条算法在 $Y+p$ 处都必须保留单极点的贡献。只用 $\mathbb F_p$ 的逐项约化计算不到这一位。

令 $H_2=\sum_{1\le j\le p^2/3,\ p\nmid j}j^{-2}$。由[二位证明](digits.md)，
$$
 H_2\equiv\varepsilon(S_r-\tfrac{13}3 S_{p-1})\bmod p^2.
$$
故[同轮候选式](../jt2_digits/harmonic.md)的 $d=2$ 情形等价于
$$
\boxed{\displaystyle
T_3\equiv\varepsilon\left(3q^2-\frac{10}3 p q^3
+\frac{15}2 S_r-\frac{85}2 S_{p-1}\right)\pmod{p^2}.}
\tag{4}
$$
本篇没有从该递推单独证明 (4)。这一等价不需要除以 5，$p=5$ 时也成立。

## 3. 复算与边界

在本目录运行 Python 3 标准库。

```sh
python3 -B -I verify.py | cmp verification.json -
```

[程序](verify.py)先用有理数检查 64 个保留末端的有限移位等式。对 $5\le p\le199$ 全部 44 个素数，沿三条路径核算 $c_\infty\bmod p^2$，另从单位逆平方和计算候选值。[输出](verification.json)中 `direct` 是按实际截断的 $c_2$，用 $p^8$ 计算两次原始和后整除 $p^6$，再除以单位 $18b_{p^2}$。由[精确余差式 (4)](../jt2_exact/README.md)有 $c_2\equiv c_\infty\bmod p^2$。`Laurent` 是先分别按原乘积和两维递推计算 $T_3$ 并比较，再用 (3) 还原的值。`proposed` 是直接求 $-(5/6)H_2$。每一行的八个整数按 $p$ 递增，以 `json.dumps(cases,separators=(',',':'))` 的 UTF-8 字节求 SHA-256。

| $p$ | $T_3$ | $S_{p-1}$ | $S_r$ | 实际 $c_2$ | 由 (3) 还原 | 候选值 |
|---:|---:|---:|---:|---:|---:|---:|
|5|13|20|1|5|5|5|
|7|4|14|38|8|8|8|
|11|88|110|119|112|112|112|

三个小素数还用整二项式复算了原始 $p^2$ 项及第一项未纳入的 $b_{p^2}$。全部有限核验只作检错，式 (2)、(3) 另有全称论证。

归属为 EM-DVR-3EFD0A 的 PORTABLE 作者补充。本稿只计算所列标量和，不变更项的完整整数输入、位置、因子联合关系或截断端点。无正式领取、审查、准入或原生实验。
