# 加权 Ramanujan 和的素数幂同余

令
$$
 b_n=\frac{\binom{2n}{n}^{2}\binom{3n}{n}}{216^n},\qquad
 W_N=\sum_{n=0}^{N-1}(6n+1)b_n,\qquad
 \varepsilon=\left(\frac{p}{3}\right).
$$
**本稿给出如下证明。** 对素数 $p>3$、任意正整数 $a,N$，
$$
 \boxed{\displaystyle W_{p^aN}\equiv\varepsilon p\,W_{p^{a-1}N}
                       \pmod{p^{3a}}.}
$$
取 $N=1$ 并递推，得到 $W_{p^a}/p^a\equiv(\frac{p^a}{3})\bmod p^2$。这对应 [Zhi-Wei Sun，Open Conjectures on Congruences，A14(ii)](https://arxiv.org/pdf/0911.5665v41) 中分母为 $6^{3n}$、权为 $6n+1$ 的那一条，包含全部正整数幂次。该处还提出了其他求和式，本稿不主张处理整个 A14(ii)。

对原始 JT2 目标的两个剩余类 $p\equiv13,19\bmod24$，取 $a=N=1$ 得 $W_p\equiv p\bmod p^3$。代回 [已公开的反射式和两位归约](ports.md)，原来剩下的标量变为 $\Delta_p=R_p\bmod p$。这个推论保留二阶参数导数、端点、除以 $p$ 前的精度及两个 Frobenius 位置。

## 最短阅读路径

1. [只看 $a=N=1$ 的初等证明](proof.md)。先对参数取负半整数，得到精确的终止乘积。把终止下标依次取成 $h+rp$，其中 $h=(p-1)/2,\ 0\le r\le6$。每个和按 $p$ 项分块后都给出对同一个二变量二次多项式的线性条件。七条方程的两个六阶子式没有共同的大素因子，因而能在模 $p^2$ 下取回这个多项式的常数项，即 $W_p/p$。这一步只用有理数和有限剩余环。
2. [任意 $a,N$ 的证明](powers.md)。将分块写成作用在两个变量的 $p$ 进限制幂级数上的算子。所有终止等式的公共核保持不变，并且在核上每次作用使系数多出三个 $p$ 因子。由此得到模 $p^{3a}$ 的结论。
3. [回到 Legendre 和 Jacobi 量](ports.md)。仅需第一步的初等定理和已有数学接口。
4. [第四位](fourth.md) 和 [余差极限](limit.md) 进一步证明，设 $D_{a,N}=W_{p^a N}-\varepsilon p W_{p^{a-1}N}$，则
$$
 c_a=\frac{D_{a,1}}{18 p^{3a} b_{p^a}}\in\mathbf Z_p,\qquad
 c_{a+1}\equiv c_a\pmod{p^a},\qquad
 D_{a,N}\equiv18 p^{3a}c_a N^3 b_{p^aN}\pmod{p^{4a}} .
$$
特别，$p=7,N=1$ 时每一层的误差赋值都恰为 $3a$。目前没有给出 $c_\infty$ 的一般特殊函数值或 $c_1\bmod p$ 的独立闭式。

## 复算和证据强度

在本目录内使用 Python 3.10 以上标准库执行

```sh
python3 -BI verify.py --rows | cmp rows.json -
python3 -BI verify.py | cmp checked.json -
python3 -BI powers.py | cmp powers.json -
python3 -BI ports.py | cmp ports.json -
```

* [有理与剩余环计算](verify.py) 逐系数展开终止恒等式的双变量多项式，生成 [七行所需的矩和更高阶矩](rows.json)，核对全部指定子式、三个小素数与第四位命题的小素数插值。[输出](checked.json) 另含有限的整块例子。
* [素数幂检查](powers.py) 计算小素数行的实际分母和秩，按项分开记录单位与赋值。[输出](powers.json) 覆盖 12 个素数，177 组层数与整倍数，合计推进 1,078,044 个原截断项。最高层为 $p=5,a=6$，也包括 $p=239,373$ 的平方。这两个素数整除第一个六阶行列式的分子，第二个子式仍是单位。
* [原始量检查](ports.py) 在七个特定素数上从各自的原式计算 [两位结果](ports.json)。

有限行列式和明列的小素数插值属于证明中的有限代数环节。大范围的数值一致性只用作检错。无限次迭代、插值的整性与精度控制见证明。以上均为 R50 知情 Driver 数学作者材料，EM-DVR-3EFD0A，PORTABLE，尚待独立核验。没有正式领取、独立审查、正式集成、状态更改或准入。未主张优先权，未使用盲验身份或把结果算作原生实验。

## 出发点与归属

* 母题 `EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE`。参照 [研究交接](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/EMW59A_JT2_COMPLETE_RELEASE_AND_DRIVER_HANDOFF_20260909.md)、[第三代任务书](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/EMW59A_JT2_UR_NORM_JET_GEN3_20260920.md) 和 [发布记录](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_task_records/RS-EMW59A-JT2-UR-SUN-PARITY-DEFECT/TP2-0BD864CD45E463BFD09C.json)。[前代结果](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_result_records/RS-EMW59A-JT2-UR-SUN-PARITY-DEFECT/RR-60983E048B55C2AC7F66.json) 给出 Legendre 消元。首位移用及两位正分支接口另列于 [来源与推论](ports.md)。
* 既有 [正参数完整和 WZ 稿](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261024_onhour_d25_original_endpoint_all_m_wz_five_tail.md) 的 $T_{m,n}$，去掉公因子 $A_m$ 后就是 $b_n(2m)(6n+12m+1)$。这里取相同有理参数族，改在 $s=-H-1/2$ 处精确终止，并作一步差分。$H=1$ 的端点单独计算。整数步 $p$ 的分块和共同核的迭代在本稿中自证。
* [已有文献对应](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261027_onhour_d25_cohen_guillera_row30_exact216_p4_harmonic_alignment.md) 辨认了 Cohen–Guillera 表中同一加权对象。该稿把他们提出的下一位公式化为 $c_1\equiv-\tfrac56\varepsilon\sum_{i=1}^{\lfloor p/3\rfloor}1/i^2\pmod p$，这里只引用这一条件等价，不以计算样本断定猜想。另可比较 [Guillera 的复数恒等式，第 2.1 节](https://arxiv.org/pdf/2001.08104)。这里未把复数级数求和、文献中的猜想或有限素数样本作为 (1)、(21) 的证明输入。
* 最需要另行核查之处是 (2) 的终止分母、(23) 的精确整块因子、(24) 和 (26) 的整系数插值，以及公共核在精确有理泛函下的保持性。若继续求第四位，应给出测出 [三次核中的唯一系数](fourth.md) 的算术量，不能只增加同类终止等式。
