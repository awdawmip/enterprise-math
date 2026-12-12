# 三次 Gauss 和的两种例外导子与单素元残差

母题 `MP-OAI023-CUBIC-GAUSS`。知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者推导。承接[前稿](https://github.com/awdawmip/enterprise-math/blob/45c92a687e0b3e7aa230fde4981f0c12c3e95cef/research_notes/portfolio/2026-12-12_r50/cubic/README.md)留下的任意单素元权端点问题，关联[校正平方](../../../../research_tasks/RS-OAI7-023-B-20261007-6F2A81.md)及[增长角模](../../../../research_tasks/RS-OAI7-023-D-20261007-6F2A81.md)。解析输入仍按 `EXTERNAL_SOURCE_RESEARCH_NOT_ADMITTED` 处理。以下是条件推导及作者有限核对，未独立审查、未准入。经典复数和 Eisenstein 整数的结论不外推到原生 BRC。

**两种例外导子的结论不同。** 在一端可直接去掉系数结构限制。在另一端，即便对所有小导子加上比 (SW) 更强的测试，仍不能照搬统一的幂次节省。真正的残差能量问题保留在第二步。

## 对象与结果

取 $\mathcal O=\mathbb Z[\omega],\ \omega=e^{2\pi i/3}$，$Nz=|z|^2$。除非明确声明全格求和，只用与 3 互素理想的主生成元 $z\equiv1\bmod3$。分裂素数的共轭标签分开计。$\chi_\pi(x)\equiv x^{(N\pi-1)/3}\bmod\pi$ 是三次剩余符号，非互素取零，分母乘法延拓。沿用[冻结稿的算术规范](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L1-L85)及三次互反，

$$
 G(b)=(Nb)^{-1/2}\sum_{x\bmod b}\chi_b(x)
 \exp(2\pi i\operatorname{Tr}(x/b)),\qquad
 |G(b)|=\mu^2(b),\quad G(ab)=G(a)G(b)\overline{\chi_b(a)}.
$$

记 $D(b)=\sum_n|b_n|^2$，输入支撑 $Nn\asymp Y$。取 $p,q$ 为相互素的平方自由标签，允许 1，$Np\asymp P,Nq\asymp Q$。考虑

$$
 T b(p,q)=\sum_n b_n\chi_n(pq^2)
  =\sum_n b_n\chi_p(n)\overline{\chi_q(n)} .
$$

1. **[混合导子](mixed.md)**。当 $P,Q\asymp Y^{1/3}$，对任意复系数有
   $$
    \sum_{p,q}|Tb(p,q)|^2\ll_\epsilon Y^{11/9+\epsilon}D(b).
   $$
   在两个坐标的指数偏移均不超过 $1/200$ 的邻域仍有 $O(Y^{5/4}D(b))$。不要求素元支撑、除数界或平方自由输入。

2. **[单个长导子](obstruction.md)**。当 $P=Y,\ q=1$，即使只用素元输入，每个 $1\le U\le Y^{1/200}$ 都有维数 $\gg U$ 的子空间，其上
   $$
    \sum_p W(Np/Y)|Tb(p,1)|^2
     \gg \frac{Y^{4/3}}{U^{1/3}\log Y}D(b)
   $$
   对每个向量成立，$W$ 为固定非零非负光滑权，支撑在 $(1,2)$。可令 $|b_\pi|\le1$，同时消去任意 $o(U)$ 条给定线性观测。取 $U=\exp(\sqrt{\log Y})$ 时可满足 (SW) 和文中加强测试，而平方和仍为 $Y^{7/3-o(1)}$ 或更大。因此任意有界单素元权版本的固定幂节省为假。这个下界没有超过 $Y^{4/3}D(b)$。

3. **[合并残差与观测](phase.md)**。若单素元残差为 $\Delta_\pi=\Gamma_{0,\pi}+\overline{G(\pi)}\Gamma_{1,\pi}$，其中两组 $\Gamma$ 为允许增长的角度、范数、有界变差及小导子权，前稿正平方能量上界继续成立，使用**合并后**的 $D(\Delta)$。亦即在 $AB\asymp X,\ X^{0.32}\le B\ll X^{1/2},\ B^2/A\gg1,\ N\pi\asymp B$ 时
   $$
    \sum_a W_A(a)\left|\sum_\pi\Delta_\pi G(\pi)\overline{\chi_\pi(a)}\right|^2
     \ll A^{2/3}B^{5/3}\{D(\Delta)/B+X^{-\kappa}\}.
   $$
   这包含在原相位乘性误差之外叠加独立的角度、径向观测误差。取 $A=B=Y$，第 2 项中取 $U=\exp(\sqrt{\log Y})$ 构造的大值权，放到此正平方并取平方自由 $a$ 时反而有固定幂节省。两处矩的差别来自系数上的 Gauss 相位。文末还给出真实单位相位的小扰动对第 2 项的反例，以及从立方值按固定割线选根的定量误差。

仍开的是任意单素元权在平方根端点的合并能量上界。第 1 项消去原有的一个例外邻域，第 2 项限制把另一个邻域一律估成幂次小的做法。它不排除按实际能量直接估计、保留 Poisson 符号或投影后单独计费的路线。

## 依据和本轮增量

外稿为 [openai/math 冻结版](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections)，各证明附行号链接。本轮对如下四个文件按此版本核对。

| 文件 | blob | 沿用范围 |
|---|---|---|
| `background-type1.tex` | `3d31d5791ef3cf55c9608066997f9dc6c6bb861a` | 算术规范、Heath-Brown 三次大筛及扩张、普通大筛、Type I 和格点主项 |
| `dual.tex` | `8dcddce96894146ca745b8227c922c34f5990dcf` | 原例外矩的光滑素元卷积假设，第 149 至 240 行的单组 Gram 变换 |
| `dispersion.tex` | `033c7021b8bf7ef3d22253e1e8dabf237f177a04` | 尺度、(SW)、正平方的 Poisson 分离 |
| `angular.tex` | `e93fbddf626ab532b7e8fbfac830f1b45370b0e3` | 固定角模的一阶矩、Hecke 函数方程与素元立方相位 |

外稿[例外矩命题](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dual.tex#L10-L67)和[项目内双块](../cubic/two_blocks.md)、[单角模](../cubic/angle.md)、[能量传递](../cubic/dispersion.md)各保留其系数条件。本文由这些输入另推混合导子 Gram 界、单导子大值子空间、低秩移除的限制、允许高频时的 $Y$ 尺度相位正交及两分量残差公式。未据此改写外稿，也不主张文献优先权。

## 复算

在本目录用 Python 3.10 以上标准库执行

```sh
python3 -B check.py | diff -u results.json -
```

[程序](check.py)在模 $3c$ 主生成元剩余类上直接逐项核验 2024 次有限变换，含 842 个非单位频率，共 323432 个剩余类与频率配对。按指数三元组和零因子另核 103680 组导子与互素恢复情形。投影方向用独立形式素元相位及实际三次剩余符号核验 108 个非零、404 个零值例。四个截断上的 Selberg 二次型及指数余量均用有理数。见[输出](results.json)。这些有限核对只用于检错，解析命题由上述条件证明给出。
