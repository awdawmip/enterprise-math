# JT2 的阶乘交叉核验

针对 [R50 的素数幂命题 (21)、(22)](https://github.com/awdawmip/enterprise-math/blob/77957636ee6c3288f488026cf5ef16a3d8972df8/research_notes/portfolio/2026-12-12_r50/jt2/powers.md) 和 [余差命题 (31)](https://github.com/awdawmip/enterprise-math/blob/77957636ee6c3288f488026cf5ef16a3d8972df8/research_notes/portfolio/2026-12-12_r50/jt2/limit.md)，本目录提供第二种有限计算。属于同一知情 Driver 作者组 EM-DVR-3EFD0A 的内部交叉核验，未作正式独立审查。有限实例用于检错，一般 $a,N$ 的论证仍见所引正文。

在本目录用 Python 3.10 以上标准库运行

```sh
python3 -BI verify.py | cmp checked.json -
```

[程序](verify.py)不导入正文的复算模块，不读预存数据。禁用断言时会直接报错。[确定性输出](checked.json)保留矩阵、余差和摘要。

## 终止行与秩

令 $x_r=-r-1/2$，直接由普通阶乘构造
$$
 b_q(x_r)=\frac{(-1)^q r!(3q)!(2r-q)!}
 {(r-q)!\,27^q(q!)^2(2r)!\prod_{i=0}^{q-1}(2r-2i-1)},\qquad 0\le q\le r .
$$
这里用 $(1/3)_q(2/3)_q=(3q)!/(27^q q!)$。各行先核对 [终止乘积 (2)](../jt2/proof.md)，再按总次数、$Y$ 次数递增排列矩 $x_r^i\sum_{q=0}^r b_q(x_r)q^j$，对六列及 [删去 $Y^3$ 的九列](../jt2/fourth.md) 作有理高斯消元。所得两组六阶、九阶子式分子的最大公因数分别为 $2^{16}$ 和 $5\cdot2^{43}$。对 $p=5,7,11,13,17,19$，逐行从实际短积分母求所需的最大 $p$ 进赋值，清分母后九阶行列式模 $p$ 依次为 $2,2,1,3,10,10$，前六行六阶行列式也均为单位。

## 从整阶乘直接求每项

每个素数的最高层记作 $h$。按 $i=1,2,\ldots$ 生成 $i!$ 的赋值和单位部分，后者模 $p^{4h}$ 保留。直接查表计算
$$
 b_i=\frac{(2i)!(3i)!}{216^i(i!)^5},\qquad
 W_M=\sum_{i<M}(6i+1)b_i .
$$
先合成非负总赋值，只对单位部分求模逆。这样各 $b_i$ 都从三个阶乘取得，不沿 $b_{i+1}/b_i$ 递推。置 $\varepsilon=(p/3)$ 为 Legendre 符号，
$$
 D_{a,N}=W_{p^aN}-\varepsilon p W_{p^{a-1}N},\qquad
 c_a=\frac{D_{a,1}}{18p^{3a}b_{p^a}}\pmod{p^a}.
$$
每层先验 $D_{a,1}$ 可除以 $p^{3a}$，且 $18b_{p^a}\equiv1\bmod p$，再算 $c_a$。逐个核实 $D_{a,N}\equiv0\bmod p^{3a}$ 及 $D_{a,N}\equiv18p^{3a} c_a N^3 b_{p^a N}\bmod p^{4a}$，并查邻层 $c_a$ 相容及 (22)。

| $p$ | $h$ | $N$ 从 1 到 | 末层 $c_h\bmod p^h$ |
|---:|---:|---:|---:|
| 5 | 4 | 83 | 255 |
| 7 | 3 | 72 | 155 |
| 11 | 2 | 121 | 112 |
| 13 | 2 | 43 | 35 |
| 29 | 2 | 31 | 280 |
| 41 | 2 | 19 | 1201 |

合计处理 156489 个求和项，复核 976 个 $(p,a,N)$，含 $p\mid N$ 及 $p^2\mid N$ 的边界。与正文的有限范围有交集。每组 SHA-256 依 $a,N$ 递增，把 $p,a,N,D_{a,N}\bmod p^{4a},b_{p^aN}\bmod p^a$ 的十进制非负整数用单个空格分隔，每行以 LF 结束，按 ASCII 计算。
