# Cullen 的 $1/\pi^4$ 权在所有奇素数上的截断同余

令
$$
 b_n=\frac{\binom{2n}n^8\binom{4n}{2n}}{2^{32n}},\qquad
 W_M=\sum_{0\le n<M} b_n(43680n^4+20632n^3+4340n^2+466n+21).
$$

**定理一。** 对每个奇素数 $p$ 和所有正整数 $a,N$，
$$
 \boxed{W_{p^a N}-p^4 W_{p^{a-1}N}
 \in p^{\,9a+\mathbf1_{p=3}-\mathbf1_{p=5}}\mathbf Z_p .}
$$
$p=3,5$ 时取 $N=1$，所给指数对每个 $a$ 都精确。因此不能把五进结论统一写成 $5^{9a}$。

**定理二。** 存在整系数限制幂级数 $\ell_p$，模 $p$ 为常数，满足
$$
 \boxed{\displaystyle
 \frac{W_{pM}-p^4W_M}{p^{\,9-\mathbf1_{p=5}}M^9 b_{pM}}
          =\ell_p(M)\quad(M\ge1).}
$$
代入 $M=p^{a-1}N$，右边同余于 $\ell_p(0)$ 模 $p^{a+v_p(N)}$。这给出深层近似，允许 $b_{pM}$ 有任意大的赋值。若 $c_p=(W_p-21p^4)/(p^{9-\mathbf1_{p=5}}b_p)\bmod p$ 非零，则
$$
 v_p(W_{pM}-p^4W_M)=9-\mathbf1_{p=5}+9v_p(M)
                  +8v_p\binom{2M}M+v_p\binom{4M}{2M}.
$$
$p=3,5,7,11,13,17,19,23,29$ 均满足此条件。对 $p=31,37$，上式右边需**加上** $1+v_p(M-\eta_p)$，其中 $\eta_p$ 是 $\ell_p/p$ 在 $\mathbf Z_p$ 的唯一零点。前五位分别给出 $\eta_{31}\equiv23856901\bmod31^5$ 及 $\eta_{37}\equiv22065715\bmod37^5$。见 [精确端点 (27)–(32)](residue.md)。

## 来源和范围

[Guillera，arXiv:2312.16827v14，第 1 页与第 5 节](https://arxiv.org/pdf/2312.16827v14) 明列 Jim Cullen 的级数，并对一般截断提出启发式超同余。代入 $m=4$ 和平凡特征，得到 $W_{\nu p}\equiv p^4W_\nu\bmod p^9$ 的预期形式。本文给出该特例的明确素数范围，并证明全部幂次和整倍截断。五进例外不推论到其他权。第 6 节特殊值公式的具体常数未由本目录证明。

[Au，Example I](https://arxiv.org/pdf/2312.14051v4) 已证明复数级数值为 $2048/\pi^4$。[Guillera，第 4.1 节](https://arxiv.org/pdf/2503.00570v1) 给出相应的含参 WZ 构造。本文补全所用有理证书的系数并只取有限终止。复数求值、无穷和与 Carlson 定理都不进入算术证明。

## 证明路径

1. [有理 WZ](wz.md) 在 $X=m+1/2$ 终止，精确和为 $128((2m+1)\binom{2m}m/4^m)^4$。变形后有十五个上参和十五个下参。权多出一个六次分母 $(X+4Y)(1+X+2Y)^5$。
2. [分块转移](transfer.md) 把分母吸收到权中。对全部整级数定义的转移暂时允许系数损失五位，但总次数 $j$ 的内和仍至少有 $j-6$ 位。三进处用 Artin–Hasse 指数得到严格超过 $1/2$ 的收敛斜率。
3. [公共核的有限证明](kernel.md) 以两个 $120$ 阶精确行列式和二十五个小素数上的整消元，排除十四次及以下的非零模 $p$ 约化。由此每次转移在公共核中至少增加九位。在 $X=0$ 切片上，九位收缩还迫使六个分母因子自动消失。
4. [差分商](quotient.md) 处理所有奇素数。$p\notin\{3,5,7,13\}$ 时用 [已有的商初等因子定理](../pi_power/quotient.md)。四个例外处分别计算八维商并用特征多项式控制逆迭代。两变量最高齐次项在所有奇素数上非零，因此最终的差分原函数无整性损失。
5. [余差与单根](residue.md) 经端点消元给出两条定理。两条额外零点的前五位仅需六个短截断和系数次数界。

## 复算

使用 Python 3.10 以上、`python-flint`（本轮使用 0.9.0）及支持 C++17 和 `__int128_t` 的 `g++`。断言须开启。在本目录运行

```sh
python3 -B verify.py | cmp checked.json -
```

[入口](verify.py) 单线程计算，临时编译文件由 Python 的临时目录管理。所有数据就地生成，不读网络。整数行列式用 FLINT 精确求值后取最大公因数，两个行列式的有符号十六进制字符串的 SHA-256 另作对照。小素数消元保留全部非冗余列，程序记录每层新增主元数及有序三元组序列的 SHA-256，三元组依次表示层数、原始行号和主元列号，均从零计。

[记录](checked.json) 的 `wz`、`three`、`kernel`、`singular` 分别对应有理恒等式、三进单位、低次引理与八维商。`direct.values` 直接由原始和计算，行号对应 $a=1,2,\ldots$，列号对应 $N=1,\ldots,6$，内容为 [式 (29)](residue.md) 左端模 $p^6$ 的代表元。由基本定理，首行可用于严格确定模 $p$ 常数及两条根，其余多层结果用作检错。程序文件为 [finite.py](finite.py)、[kernel.py](kernel.py)、[saturate.cpp](saturate.cpp)、[quotients.py](quotients.py)、[verify.py](verify.py)。

归属 `EM-PI-POWER-SPECTRAL-SELECTOR` 的 R50 知情 Driver 作者研究，EM-DVR-3EFD0A，PORTABLE，待独立核验。无正式领取、状态变更、审查、准入或原生实验。不主张文献优先权。
