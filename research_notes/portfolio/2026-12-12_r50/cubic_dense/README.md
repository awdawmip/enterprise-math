# 平方自由三次大筛在非平衡区间的锐常数和谱

母题 `MP-OAI023-CUBIC-GAUSS`。关联[校正平方](../../../../research_tasks/RS-OAI7-023-B-20261007-6F2A81.md)。承接 [R50 单素元极限谱](https://github.com/awdawmip/enterprise-math/blob/b84680b5f94fed6a43169d9b0305f405d0146ae8/research_notes/portfolio/2026-12-12_r50/cubic_spectrum/README.md)和[初稿的除数加权能量](https://github.com/awdawmip/enterprise-math/blob/45c92a687e0b3e7aa230fde4981f0c12c3e95cef/research_notes/portfolio/2026-12-12_r50/cubic/dispersion.md)。知情研究驱动者 `EM-DVR-3EFD0A` 的 PORTABLE 作者推导，沿用 `EXTERNAL_SOURCE_RESEARCH_NOT_ADMITTED`，尚未独立审查、未准入。以下在经典复数与 Eisenstein 整数上工作。

**本稿结果。** 在较长一边至少比较短一边大一个固定幂时，对任意平方自由复系数去掉三次大筛的任意小幂损失。若同时离长度平方的分界也有固定幂间隔，则双侧平方自由矩阵有显式最佳渐近常数。给出全部序号一致的归一化平方奇异值加性幂误差和前正幂个序号的相对渐近。**仍未处理长度比小于任意固定正幂的平衡端点。**

## 1. 规范和两个区间

取 $\mathcal O=\mathbb Z[\omega]$，$\omega=e^{2\pi i/3}$，$\lambda=\sqrt{-3}=1+2\omega$，$Nz=|z|^2$。除了明确的全格和分歧因子，以下字母都按与 3 互素理想的唯一 $1\bmod3$ 主生成元计，分裂的共轭标签各算一个。素元处 $\chi_\rho(u)$ 是模 $\rho$ 同余于 $u^{(N\rho-1)/3}$ 的三次单位根，非互素取零，分母乘法延拓。用[冻结稿规范](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L24-L64)
$$
  G(b)=\frac1{\sqrt{Nb}}\sum_{u\bmod b}\chi_b(u)e^{2\pi i\operatorname{Tr}(u/b)},
  \qquad |G(b)|=\mu^2(b),\qquad G(bc)=G(b)G(c)\overline{\chi_c(b)}.
$$
$\mu$ 为理想 Möbius 函数。记 $\mathcal T$ 为无立方因子的主生成元，包含 1。$\mathcal T$ 中每个元素唯一写作 $pq^2$，其中 $p,q$ 互素且平方自由。

$B\to\infty$，取 $0<\delta<1/2$ 固定。输入 $\beta_b$ 支撑于 $B\le Nb\le2B$ 的全部平方自由主生成元，可取任意复数。记
$$
  D=\sum_b|\beta_b|^2,\quad
  F_\beta(a)=\sum_b\beta_bG(b)\overline{\chi_b(a)},\quad
  R=(AB)^{2/3},\quad H=B^2/A .
$$
$W$ 为固定非负非零光滑径向函数，紧支撑在避开 0 的复环带内，$W_A(a)=W(a/\sqrt A)$。输出的两种平方范数为
$$
    \|F_\beta\|_0^2=\sum_a W_A(a)|F_\beta(a)|^2,\qquad
    \|F_\beta\|_*^2=\sum_a\mu^2(a) W_A(a)|F_\beta(a)|^2 .
$$
也允许硬截断 $W(z)=1_{1\le Nz\le2}$。以行权的平方根乘矩阵行。因 $|G(b)|=1$ 且 $\chi_b(a)=\chi_a(b)$，所得矩阵与相同支撑和行权下的 $\chi_a(b)$ 矩阵有完全相同的奇异值。

**区间 (I)。** 当 $B^{1+\delta}\le A\le B^2$，
$$
          \boxed{\displaystyle \|F_\beta\|_*^2\le\|F_\beta\|_0^2
                      \ll_{\delta,W} R D .}                               \tag{1}
$$
无须假定输入坐标有界、除数有界、素元支撑、无小素因子或对小导子有相消。硬截断的上界只需取固定光滑上包络。若 $A\ge B^2$，由普通特征大筛对偶得 $O_W(AD)$。若双侧平方自由且硬截断，互反和转置还可交换 $A,B$。见[上界证明](upper.md)。

**区间 (II)。** 当 $B^{1+\delta}\le A\le B^{2-\delta}$，令 $\sigma_j$ 为平方自由行矩阵的奇异值，按重数降序，不足时补零。令
$$
 \nu=\frac{2\pi}{9\sqrt3},\qquad
 J_0=\int_1^2 u^{-1/3}\,du,\qquad
 c_*=\frac{(2\pi)^{2/3}}{3\Gamma(2/3)},\qquad
 C_W=\frac{c_*^2}9\int_\mathbb C W(z)|z|^{-2/3}\,d\mathfrak m(z),
 \quad d\mathfrak m(z)=\frac2{\sqrt3}\,d\Re z\,d\Im z.
$$
对主素元 $\rho$ 记 $x=N\rho$，定义
$$
   q_x=\frac{x+2+\sqrt{x^2+4x}}2,\qquad
   \alpha_x=\frac{(1-1/x)q_x}{x+1},\qquad
   \mathcal D=\prod_{\rho\nmid3}(1-x^{-2}),\qquad
   \Lambda=\prod_{\rho\nmid3}\alpha_x .
$$

构造一列正数。先从 $1,9^{-1/3},9^{-1/3},9^{-1/3}$ 中选一项，再对每个主素元独立选下列五项之一，仅有限多个素元选取非 1 项。
$$
                 1,\quad q_x^{-2},\quad
                 x^{2/3}/q_x,\quad x^{1/3}/q_x,\quad x^{1/3}/q_x .
$$
所有选择的乘积按重数降序排成 $r_1,r_2,\ldots$。有 $r_1=1$，$r_2=r_3=r_4=9^{-1/3}$，$r_5=4^{2/3}/(3+2\sqrt2)$。两组重复值均按所列重数计。

存在只依赖 $\delta$ 的 $\kappa>0$ 使
$$
 \boxed{\displaystyle
     \sup_{j\ge1}
       \left|\frac{\sigma_j^2}{R}
                - C_W\nu J_0\,\mathcal D\,\Lambda\, r_j\right|
           \ll_{\delta,W}B^{-\kappa}.}                                    \tag{2}
$$
特别地，取双侧硬截断，最佳平方常数为
$$
  \boxed{\displaystyle
   \sup_{\beta\ne0}
    \frac{\displaystyle\sum_{A\le Na\le2A}\mu^2(a)
                     \left|\sum_b\beta_b\chi_a(b)\right|^2}
         {(AB)^{2/3}\displaystyle\sum_b|\beta_b|^2}
        = c_*^2\nu^2 J_0^2\,\mathcal D\,\Lambda+O_\delta(B^{-\kappa}).}    \tag{3}
$$
另有 $r_j\sim (C/j)^{1/3}$，$C$ 的正收敛积见[式 (20)](limit.md)。故对某个 $\xi>0$，(2) 对 $1\le j\le B^\xi$ 还给出一致的相对渐近。$j$ 项也描述最佳秩至多 $j-1$ 的逼近误差平方。只删掉一个方向后，第二至第四项同时给出剩余谱的上端。

## 2. 为什么合成标签改变谱

- [任意复输入的上界](upper.md)重做公因子和小导子的费用分配。余下系数在小导子 Bessel 估计中除以乘法权 $g$，原标签每个大素因子在四种位置的权相加恰为 1。这还留下可用于截断的正幂因子。
- [有符号主项](kernel.md)保留共同因子 $f$、互素反演 $l$、两侧各自的除数标签 $m,d$ 和分歧处的三种非平凡扭转。立方频率中的互素比例按两个原输入分开。行平方因子反演用原变量的大平方尾，全部误差对任意输入单位球一致。
- [局部矩阵](local.md)按有效三次指数分块。每个未分歧素元还要记录输入是否被它整除。三次指数为零时这两个状态耦合，产生 $q_x$。指数为二时两状态有相同特征值。正负校正同时保留才得到这些局部权。
- [极限和误差](limit.md)先在固定素元集上取极限，然后按各因子的范数重新截断。每一对列分别只涉及一个多项式小模，因而能给出全部序号统一的加性误差，无需一个包含所有小素元的大模。

## 3. 证据边界与复算

冻结外稿为 [openai/math 的 adc7f12](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections)。[依赖表](../cubic_prime/README.md)记录逐文件 blob。此处用到的解析输入为其三次互反和有限特征判据、[Heath-Brown 三次大筛及普通大筛](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L158-L196)、[外变量扩张](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L246-L257)、[非对角 Poisson 计算](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L167-L213)及[立方积分常数](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L540-L566)。大筛输入带任意小幂，正文无损结论只限所述非平衡区间。本文没有使用外稿的校正色散命题去证明本身的校正公式，未作文献优先权断言。

[有限程序](check.py)固定同轮[环运算程序](https://github.com/awdawmip/enterprise-math/blob/b70ea47f0df3e1903e3fcf12a5b6e05384dce326/research_notes/portfolio/2026-12-12_r50/cubic_prime/check.py)的 SHA-256，以 $x^{1/3}$ 的 Laurent 多项式核对局部块。另以高斯权对照 10 个含非平凡公因子的 Poisson 非对角项，涉及 28 个反演项、14,635 个原格点及 41,172 个对偶格点，范数比截断 8，浮点容差 $10^{-10}$。用真实小素元符号核对 9,216 个分配的消失条件，含 6,080 个零项，以及 16,384 个存活有序对的相位消去。在六个形式范数上准确合并 4,096 个费用分配。用有理上下界计算范数至 600 的 105 个主素元因子之积，落在 $[0.736231153540,0.736231153541]$。这是 $\Lambda$ 的有限截断，未估计该处的无限尾误差。见[结果](results.json)。高斯权只核归一化。这些有限计算没有代替渐近证明。

在本目录用 Python 3.10 以上标准库复算。

```sh
python3 -BI -S check.py | cmp results.json -
```
